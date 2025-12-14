# BioGPT - Intelligent Protein Data Query API

## 📋 Descrição

API REST inteligente que processa consultas em linguagem natural para recuperar dados de proteínas de um arquivo Excel. Utiliza NLP (spaCy) e regex para interpretar perguntas do usuário e retornar dados relevantes em formato JSON.


## 🚀 Instalação

## 1. Criar o .venv

```bash
python3.12 -m venv .venv && source .venv/bin/activate
```


### 2. Instalar dependências

```bash
pip install -r requirements.txt
```


### 3. Baixar modelo spaCy (Português)

```bash
python -m spacy download pt_core_news_sm
```

Se preferir usar inglês (fallback automático):
```bash
python -m spacy download en_core_web_sm
```


### 4. Colocar arquivo Excel

Coloque o arquivo `output.xls` no mesmo diretório do `main.py`

## ▶️ Executar

```bash
python main.py
```

A API estará disponível em: `http://localhost:8000`

Documentação automática: `http://localhost:8000/docs`


## 📡 Endpoints

### 1. **POST /query** - Consulta com linguagem natural

**Exemplos de perguntas:**

```json
{
  "pergunta": "Quero ver os dados da coluna A e B"
}
```

```json
{
  "pergunta": "Mostre as informações das colunas C, D e E"
}
```

```json
{
  "pergunta": "Preciso do Id, Length e Sequence"
}
```

```json
{
  "pergunta": "Quero todas as colunas"
}
```

### 2. **GET /columns** - Listar colunas disponíveis

### 3. **GET /health** - Verificar saúde da API

## 🧪 Testar com Postman

### Exemplo 1: Consultar colunas A e B

**Request:**
```
POST http://localhost:8000/query
Content-Type: application/json

{
  "pergunta": "desejo receber os dados da coluna A e B"
}
```

**Response:**
```json
{
  "pergunta": "desejo receber os dados da coluna A e B",
  "colunas_solicitadas": ["Id", "Length"],
  "total_registros": 124,
  "dados": [
    {
      "id": "A0A1A8VSY9",
      "length": 567
    },
    ...
  ]
}
```


### Exemplo 2: Consultar colunas C, D e E

**Request:**
```json
{
  "pergunta": "quero saber quais dados estão na coluna C, D e E"
}
```

**Response:**
```json
{
  "pergunta": "quero saber quais dados estão na coluna C, D e E",
  "colunas_solicitadas": ["kDa", "Isoelectric_Point", "Hydropathy"],
  "total_registros": 124,
  "dados": [
    {
      "kda": 62.3,
      "isoelectric_point": 9.45,
      "hydropathy": 0.123
    },
    ...
  ]
}
```


### Exemplo 3: Perguntas em linguagem natural

**Requests válidas:**
- "Mostre o Id e a sequência de todas as proteínas"
- "Quero ver localização e peso molecular"
- "Me dê informações sobre Gene Ontology"
- "Preciso de todos os dados"


## 🏗️ Arquitetura

### Componentes Principais:

1. **NLPQueryProcessor**: Processa linguagem natural usando spaCy + Regex
2. **ExcelToSQLiteLoader**: Carrega Excel para SQLite automaticamente
3. **ProteinData**: Modelo ORM (Tortoise) para dados de proteínas
4. **FastAPI Endpoints**: API REST com validação Pydantic


### Fluxo de Dados:

```
Excel (.xls) → Pandas → SQLite → Tortoise ORM → FastAPI → JSON
                ↑
            NLP Processing (spaCy + Regex)
```


## 📊 Mapeamento de Colunas

| Letra | Nome da Coluna              |
|-------|-----------------------------|
| A     | Id                          |
| B     | Length                      |
| C     | kDa                         |
| D     | Isoelectric_Point           |
| E     | Hydropathy                  |
| F     | Aromaticity                 |
| G     | Localization                |
| H     | TMHMM_2                     |
| I     | Phobius_TM                  |
| J     | PredGPI                     |
| K     | Membrane_evidences          |
| L     | Membrane_evidences_detail   |
| M     | SignalP5                    |
| N     | Phobius_SP                  |
| O     | ER_Retention_Total          |
| P     | NGlyc_Total                 |
| Q     | ER_Retention_Domains        |
| R     | NGlyc_Domains               |
| S     | Header                      |
| T     | Local_alignment_description |
| U     | Gene_Ontology               |
| V     | Interpro_Annotation         |
| W     | PFAM_Annotation             |
| X     | Panther_Annotation          |
| Y     | Sequence                    |


## 🧠 Estratégias de NLP

O sistema usa 4 estratégias para extrair colunas:

1. **Regex**: Detecta letras explícitas (A, B, C...)
2. **Keywords**: Palavras-chave mapeadas para colunas
3. **Column Names**: Nomes de colunas mencionados diretamente
4. **Fallback**: Retorna colunas padrão se nada for encontrado


## ⚙️ Configurações

Edite no início do `main.py`:

```python
EXCEL_FILE_PATH = "output.xls"  # Caminho do arquivo Excel
DATABASE_PATH = "biogpt.db"     # Caminho do banco SQLite
```

## 🔧 Troubleshooting

**Erro: "pt_core_news_sm not found"**
```bash
python -m spacy download pt_core_news_sm
```

**Erro: "output.xls not found"**
- Verifique se o arquivo está no mesmo diretório do main.py

**Erro: "No module named 'xlrd'"**
```bash
pip install xlrd
```


## 📝 Princípios Clean Code Aplicados

- ✅ Funções com responsabilidade única
- ✅ Nomes descritivos e claros
- ✅ Comentários em inglês nas partes complexas
- ✅ Separação de concerns (NLP, DB, API)
- ✅ Validação com Pydantic
- ✅ Tratamento de erros consistente
- ✅ Código modular e testável


## 📦 Estrutura do Projeto

```
biogpt/
├── main.py              # Arquivo único com toda a aplicação
├── requirements.txt     # Dependências Python
├── output.xls          # Arquivo de dados Excel
└── biogpt.db           # Banco SQLite (gerado automaticamente)
```


## License

MIT License

Copyright (c) 2025 William Franco

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
