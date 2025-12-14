import re
import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Optional

import pandas as pd
import spacy
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from tortoise import fields, models
from tortoise.contrib.fastapi import register_tortoise

# ==================== CONFIGURATION ====================

EXCEL_FILE_PATH = "output.xls"
DATABASE_PATH = "biogpt.db"

# Column mapping: Excel columns (A, B, C...) to actual column names
COLUMN_MAPPING = {
    "A": "Id",
    "B": "Length",
    "C": "kDa",
    "D": "Isoelectric_Point",
    "E": "Hydropathy",
    "F": "Aromaticity",
    "G": "Localization",
    "H": "TMHMM_2",
    "I": "Phobius_TM",
    "J": "PredGPI",
    "K": "Membrane_evidences",
    "L": "Membrane_evidences_detail",
    "M": "SignalP5",
    "N": "Phobius_SP",
    "O": "ER_Retention_Total",
    "P": "NGlyc_Total",
    "Q": "ER_Retention_Domains",
    "R": "NGlyc_Domains",
    "S": "Header",
    "T": "Local_alignment_description",
    "U": "Gene_Ontology",
    "V": "Interpro_Annotation",
    "W": "PFAM_Annotation",
    "X": "Panther_Annotation",
    "Y": "Sequence",
}


# ==================== MODELS ====================


class ProteinData(models.Model):
    """ORM Model representing protein data from Excel"""

    id = fields.IntField(pk=True)
    protein_id = fields.CharField(max_length=255, null=True)
    length = fields.IntField(null=True)
    kda = fields.FloatField(null=True)
    isoelectric_point = fields.FloatField(null=True)
    hydropathy = fields.FloatField(null=True)
    aromaticity = fields.FloatField(null=True)
    localization = fields.TextField(null=True)
    tmhmm_2 = fields.IntField(null=True)
    phobius_tm = fields.IntField(null=True)
    predgpi = fields.CharField(max_length=50, null=True)
    membrane_evidences = fields.IntField(null=True)
    membrane_evidences_detail = fields.TextField(null=True)
    signalp5 = fields.CharField(max_length=50, null=True)
    phobius_sp = fields.CharField(max_length=50, null=True)
    er_retention_total = fields.IntField(null=True)
    nglyc_total = fields.IntField(null=True)
    er_retention_domains = fields.TextField(null=True)
    nglyc_domains = fields.TextField(null=True)
    header = fields.TextField(null=True)
    local_alignment_description = fields.TextField(null=True)
    gene_ontology = fields.FloatField(null=True)
    interpro_annotation = fields.FloatField(null=True)
    pfam_annotation = fields.FloatField(null=True)
    panther_annotation = fields.FloatField(null=True)
    sequence = fields.TextField(null=True)

    class Meta:
        table = "protein_data"


class QueryRequest(BaseModel):
    """Request model for natural language queries"""

    pergunta: str = Field(..., description="Natural language question about the data")


class QueryResponse(BaseModel):
    """Response model containing query results"""

    pergunta: str
    colunas_solicitadas: List[str]
    total_registros: int
    dados: List[Dict[str, Any]]


# ==================== NLP PROCESSOR ====================


class NLPQueryProcessor:
    """Processes natural language queries to extract column information"""

    def __init__(self):
        """Initialize spaCy model for Portuguese language processing"""
        try:
            self.nlp = spacy.load("pt_core_news_sm")
        except OSError:
            # Fallback to English if Portuguese model not available
            self.nlp = spacy.load("en_core_web_sm")

        # Keyword patterns for column identification
        self.column_keywords = {
            "id": ["id", "identificador", "identifier"],
            "length": ["comprimento", "tamanho", "length"],
            "kda": ["kda", "peso molecular", "molecular weight"],
            "isoelectric_point": ["ponto isoelétrico", "isoelectric", "pi"],
            "hydropathy": ["hidrofobicidade", "hydropathy", "hidropático"],
            "aromaticity": ["aromaticidade", "aromaticity"],
            "localization": ["localização", "localization", "local"],
            "sequence": ["sequência", "sequence", "seq"],
            "header": ["cabeçalho", "header", "título"],
            "gene_ontology": ["gene ontology", "ontologia", "go"],
            "annotation": ["anotação", "annotation"],
        }

    def extract_columns_from_query(self, query: str) -> List[str]:
        """
        Extract requested columns from natural language query

        Args:
            query: Natural language question

        Returns:
            List of column names to retrieve
        """
        query_lower = query.lower()
        requested_columns = []

        # Strategy 1: Extract explicit column letters (A, B, C, etc.)
        letter_pattern = r"\b([A-Y])\b"
        letter_matches = re.findall(letter_pattern, query.upper())

        for letter in letter_matches:
            if letter in COLUMN_MAPPING:
                col_name = COLUMN_MAPPING[letter]
                requested_columns.append(col_name)

        # Strategy 2: Match keywords to column names
        for col_key, keywords in self.column_keywords.items():
            for keyword in keywords:
                if keyword in query_lower:
                    # Find the actual column name that contains this key
                    for col_name in COLUMN_MAPPING.values():
                        if col_key in col_name.lower():
                            if col_name not in requested_columns:
                                requested_columns.append(col_name)

        # Strategy 3: Extract column names mentioned directly
        for col_name in COLUMN_MAPPING.values():
            # Check if column name appears in query (case-insensitive)
            if col_name.lower().replace("_", " ") in query_lower:
                if col_name not in requested_columns:
                    requested_columns.append(col_name)

        # Strategy 4: Look for "todas" or "all" keywords
        if any(
            word in query_lower
            for word in ["todas", "todos", "all", "everything", "tudo"]
        ):
            return list(COLUMN_MAPPING.values())

        # Default: return Id and first few columns if nothing specific found
        if not requested_columns:
            requested_columns = ["Id", "Length", "kDa", "Localization"]

        return requested_columns


# ==================== DATA LOADER ====================


class ExcelToSQLiteLoader:
    """Handles loading Excel data into SQLite database"""

    @staticmethod
    def load_excel_to_db(excel_path: str, db_path: str) -> int:
        """
        Load Excel file data into SQLite database

        Args:
            excel_path: Path to Excel file
            db_path: Path to SQLite database

        Returns:
            Number of records loaded
        """
        # Read Excel file
        df = pd.read_excel(excel_path)

        # Normalize column names for database (lowercase, replace spaces)
        df.columns = [col.lower().replace(" ", "_") for col in df.columns]

        # Connect to SQLite and load data
        conn = sqlite3.connect(db_path)
        df.to_sql("protein_data", conn, if_exists="replace", index=False)

        record_count = len(df)
        conn.close()

        return record_count


# ==================== FASTAPI APPLICATION ====================

app = FastAPI(
    title="BioGPT API",
    description="Intelligent API for querying biological protein data using natural language",
    version="1.0.0",
)

# Initialize NLP processor
nlp_processor = NLPQueryProcessor()


@app.on_event("startup")
async def startup_event():
    """Initialize database and load Excel data on startup"""
    # Load Excel data into SQLite
    if Path(EXCEL_FILE_PATH).exists():
        record_count = ExcelToSQLiteLoader.load_excel_to_db(
            EXCEL_FILE_PATH, DATABASE_PATH
        )
        print(f"✓ Loaded {record_count} records from {EXCEL_FILE_PATH}")
    else:
        print(f"⚠ Warning: {EXCEL_FILE_PATH} not found. Database will be empty.")


@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "BioGPT API - Intelligent Protein Data Query System",
        "version": "1.0.0",
        "endpoints": {
            "/query": "POST - Send natural language queries",
            "/columns": "GET - List available columns",
            "/health": "GET - Check API health",
        },
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    db_exists = Path(DATABASE_PATH).exists()
    excel_exists = Path(EXCEL_FILE_PATH).exists()

    return {
        "status": "healthy" if db_exists else "degraded",
        "database": "connected" if db_exists else "missing",
        "excel_file": "found" if excel_exists else "missing",
    }


@app.get("/columns")
async def list_columns():
    """List all available columns with their letter mappings"""
    columns_info = []
    for letter, name in COLUMN_MAPPING.items():
        columns_info.append(
            {
                "letter": letter,
                "name": name,
                "example_query": f"Quero ver os dados da coluna {letter}",
            }
        )

    return {"total_columns": len(COLUMN_MAPPING), "columns": columns_info}


@app.post("/query", response_model=QueryResponse)
async def query_data(request: QueryRequest):
    """
    Process natural language query and return relevant data

    Examples:
    - "Quero ver os dados da coluna A e B"
    - "Mostre informações das colunas C, D e E"
    - "Preciso do Id e Sequence de todas as proteínas"
    """
    try:
        # Extract columns from natural language query
        requested_columns = nlp_processor.extract_columns_from_query(request.pergunta)

        if not requested_columns:
            raise HTTPException(
                status_code=400,
                detail="Não foi possível identificar colunas na pergunta. "
                "Exemplo: 'Quero os dados da coluna A e B'",
            )

        # Query database
        conn = sqlite3.connect(DATABASE_PATH)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        # Build SQL query with requested columns
        columns_sql = ", ".join(
            [col.lower().replace(" ", "_") for col in requested_columns]
        )
        query_sql = f"SELECT {columns_sql} FROM protein_data"

        cursor.execute(query_sql)
        rows = cursor.fetchall()

        # Convert to list of dictionaries
        data = []
        for row in rows:
            data.append(dict(row))

        conn.close()

        return QueryResponse(
            pergunta=request.pergunta,
            colunas_solicitadas=requested_columns,
            total_registros=len(data),
            dados=data,
        )

    except sqlite3.Error as e:
        raise HTTPException(
            status_code=500, detail=f"Erro ao consultar banco de dados: {str(e)}"
        )
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Erro ao processar consulta: {str(e)}"
        )


# ==================== MAIN EXECUTION ====================

if __name__ == "__main__":
    import uvicorn

    print("🚀 Starting BioGPT API...")
    print(f"📊 Excel file: {EXCEL_FILE_PATH}")
    print(f"💾 Database: {DATABASE_PATH}")
    print("\n" + "=" * 50)

    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
