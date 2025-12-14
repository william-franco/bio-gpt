# 🎯 BioGPT - Exemplos de Uso Visual

## 📱 Interface do Usuário (Postman)

### Exemplo 1: Query Simples (Colunas A e B)

```
┌───────────────────────────────────────────────────────────────────┐
│ POST http://localhost:8000/query                                  │
├───────────────────────────────────────────────────────────────────┤
│ Headers:                                                          │
│   Content-Type: application/json                                  │
├───────────────────────────────────────────────────────────────────┤
│ Body (raw JSON):                                                  │
│                                                                   │
│   {                                                               │
│     "pergunta": "desejo receber os dados da coluna A e B"         │
│   }                                                               │
└───────────────────────────────────────────────────────────────────┘
                                ⬇️
┌───────────────────────────────────────────────────────────────────┐
│ Response (200 OK)                                                 │
├───────────────────────────────────────────────────────────────────┤
│ {                                                                 │
│   "pergunta": "desejo receber os dados da coluna A e B",          │
│   "colunas_solicitadas": ["Id", "Length"],                        │
│   "total_registros": 124,                                         │
│   "dados": [                                                      │
│     {                                                             │
│       "id": "A0A1A8VSY9",                                         │
│       "length": 567                                               │
│     },                                                            │
│     {                                                             │
│       "id": "A0A1A8VWP3",                                         │
│       "length": 623                                               │
│     },                                                            │
│     {                                                             │
│       "id": "A0A1A8W300",                                         │
│       "length": 89                                                │
│     },                                                            │
│     ... (121 registros restantes)                                 │
│   ]                                                               │
│ }                                                                 │
└───────────────────────────────────────────────────────────────────┘
```

---

### Exemplo 2: Query com Múltiplas Colunas (C, D, E)

```
┌────────────────────────────────────────────────────────────────────┐
│ POST http://localhost:8000/query                                   │
├────────────────────────────────────────────────────────────────────┤
│ Body:                                                              │
│                                                                    │
│   {                                                                │
│     "pergunta": "quero saber quais dados estão na coluna C, D e E" │
│   }                                                                │
└────────────────────────────────────────────────────────────────────┘
                                ⬇️
┌────────────────────────────────────────────────────────────────────┐
│ Response (200 OK)                                                  │
├────────────────────────────────────────────────────────────────────┤
│ {                                                                  │
│   "pergunta": "quero saber quais dados estão na coluna C, D e E",  │
│   "colunas_solicitadas": [                                         │
│     "kDa",                                                         │
│     "Isoelectric_Point",                                           │
│     "Hydropathy"                                                   │
│   ],                                                               │
│   "total_registros": 124,                                          │
│   "dados": [                                                       │
│     {                                                              │
│       "kda": 62.34,                                                │
│       "isoelectric_point": 9.45,                                   │
│       "hydropathy": 0.123                                          │
│     },                                                             │
│     {                                                              │
│       "kda": 68.79,                                                │
│       "isoelectric_point": 5.12,                                   │
│       "hydropathy": -0.234                                         │
│     },                                                             │
│     ... (122 registros restantes)                                  │
│   ]                                                                │
│ }                                                                  │
└────────────────────────────────────────────────────────────────────┘
```

---

### Exemplo 3: Query em Linguagem Natural

```
┌────────────────────────────────────────────────────────────────────┐
│ POST http://localhost:8000/query                                   │
├────────────────────────────────────────────────────────────────────┤
│ Body:                                                              │
│                                                                    │
│   {                                                                │
│     "pergunta": "Mostre o Id e a Sequence de todas as proteínas"   │
│   }                                                                │
└────────────────────────────────────────────────────────────────────┘
                                ⬇️
┌────────────────────────────────────────────────────────────────────┐
│ Response (200 OK)                                                  │
├────────────────────────────────────────────────────────────────────┤
│ {                                                                  │
│   "pergunta": "Mostre o Id e a Sequence de todas as proteínas",    │
│   "colunas_solicitadas": ["Id", "Sequence"],                       │
│   "total_registros": 124,                                          │
│   "dados": [                                                       │
│     {                                                              │
│       "id": "A0A1A8VSY9",                                          │
│       "sequence": "MGIKGLTKFIADAAPNAIKEIKIENLMGRIIAIDASM..."       │
│     },                                                             │
│     {                                                              │
│       "id": "A0A1A8VWP3",                                          │
│       "sequence": "MKVDTDESKNSSSDCLVKTMSVILRDNECEYNLEE..."         │
│     },                                                             │
│     ... (122 registros restantes)                                  │
│   ]                                                                │
│ }                                                                  │
└────────────────────────────────────────────────────────────────────┘
```

---

### Exemplo 4: Query com Palavras-chave

```
┌────────────────────────────────────────────────────────────────────┐
│ POST http://localhost:8000/query                                   │
├────────────────────────────────────────────────────────────────────┤
│ Body:                                                              │
│                                                                    │
│   {                                                                │
│     "pergunta": "Preciso ver a localização e o peso molecular"     │
│   }                                                                │
└────────────────────────────────────────────────────────────────────┘
                                ⬇️
┌────────────────────────────────────────────────────────────────────┐
│ Response (200 OK)                                                  │
├────────────────────────────────────────────────────────────────────┤
│ {                                                                  │
│   "pergunta": "Preciso ver a localização e o peso molecular",      │
│   "colunas_solicitadas": ["Localization", "kDa"],                  │
│   "total_registros": 124,                                          │
│   "dados": [                                                       │
│     {                                                              │
│       "localization": "Cytoplasm",                                 │
│       "kda": 62.34                                                 │
│     },                                                             │
│     {                                                              │
│       "localization": "Nucleus",                                   │
│       "kda": 68.79                                                 │
│     },                                                             │
│     ... (122 registros restantes)                                  │
│   ]                                                                │
│ }                                                                  │
└────────────────────────────────────────────────────────────────────┘
```

---

### Exemplo 5: Solicitar Todas as Colunas

```
┌────────────────────────────────────────────────────────────────────┐
│ POST http://localhost:8000/query                                   │
├────────────────────────────────────────────────────────────────────┤
│ Body:                                                              │
│                                                                    │
│   {                                                                │
│     "pergunta": "Quero todas as colunas disponíveis"               │
│   }                                                                │
└────────────────────────────────────────────────────────────────────┘
                                ⬇️
┌────────────────────────────────────────────────────────────────────┐
│ Response (200 OK)                                                  │
├────────────────────────────────────────────────────────────────────┤
│ {                                                                  │
│   "pergunta": "Quero todas as colunas disponíveis",                │
│   "colunas_solicitadas": [                                         │
│     "Id", "Length", "kDa", "Isoelectric_Point",                    │
│     "Hydropathy", "Aromaticity", "Localization", "TMHMM_2",        │
│     "Phobius_TM", "PredGPI", "Membrane_evidences",                 │
│     "Membrane_evidences_detail", "SignalP5", "Phobius_SP",         │
│     "ER_Retention_Total", "NGlyc_Total",                           │
│     "ER_Retention_Domains", "NGlyc_Domains", "Header",             │
│     "Local_alignment_description", "Gene_Ontology",                │
│     "Interpro_Annotation", "PFAM_Annotation",                      │
│     "Panther_Annotation", "Sequence"                               │
│   ],                                                               │
│   "total_registros": 124,                                          │
│   "dados": [                                                       │
│     {                                                              │
│       "id": "A0A1A8VSY9",                                          │
│       "length": 567,                                               │
│       "kda": 62.34,                                                │
│       "isoelectric_point": 9.45,                                   │
│       ... (21 campos adicionais)                                   │
│     },                                                             │
│     ... (123 registros restantes)                                  │
│   ]                                                                │
│ }                                                                  │
└────────────────────────────────────────────────────────────────────┘
```

---

## 📊 Outros Endpoints

### GET /health - Verificar Status

```
┌────────────────────────────────────────────────────────────────────┐
│ GET http://localhost:8000/health                                   │
└────────────────────────────────────────────────────────────────────┘
                                ⬇️
┌────────────────────────────────────────────────────────────────────┐
│ Response (200 OK)                                                  │
├────────────────────────────────────────────────────────────────────┤
│ {                                                                  │
│   "status": "healthy",                                             │
│   "database": "connected",                                         │
│   "excel_file": "found"                                            │
│ }                                                                  │
└────────────────────────────────────────────────────────────────────┘
```

### GET /columns - Listar Colunas

```
┌────────────────────────────────────────────────────────────────────┐
│ GET http://localhost:8000/columns                                  │
└────────────────────────────────────────────────────────────────────┘
                                ⬇️
┌────────────────────────────────────────────────────────────────────┐
│ Response (200 OK)                                                  │
├────────────────────────────────────────────────────────────────────┤
│ {                                                                  │
│   "total_columns": 25,                                             │
│   "columns": [                                                     │
│     {                                                              │
│       "letter": "A",                                               │
│       "name": "Id",                                                │
│       "example_query": "Quero ver os dados da coluna A"            │
│     },                                                             │
│     {                                                              │
│       "letter": "B",                                               │
│       "name": "Length",                                            │
│       "example_query": "Quero ver os dados da coluna B"            │
│     },                                                             │
│     ... (23 colunas adicionais)                                    │
│   ]                                                                │
│ }                                                                  │
└────────────────────────────────────────────────────────────────────┘
```

---

## 🎨 Variações de Perguntas Aceitas

### Estilo 1: Letras Explícitas
```json
{"pergunta": "Coluna A"}
{"pergunta": "Colunas A, B e C"}
{"pergunta": "Dados da coluna A e B"}
{"pergunta": "A até E"}
```

### Estilo 2: Nomes de Colunas
```json
{"pergunta": "Id e Length"}
{"pergunta": "Sequence"}
{"pergunta": "Localization e kDa"}
```

### Estilo 3: Palavras-chave em Português
```json
{"pergunta": "localização"}
{"pergunta": "peso molecular"}
{"pergunta": "sequência e comprimento"}
{"pergunta": "identificador"}
```

### Estilo 4: Frases Naturais
```json
{"pergunta": "Mostre informações sobre proteínas"}
{"pergunta": "Preciso de dados de localização"}
{"pergunta": "Quero ver sequências"}
{"pergunta": "Me dê tudo"}
```

---

## ⚡ Performance

```
┌────────────────────────────────────────────────────────────┐
│ Métrica                 │ Valor Típico                     │
├────────────────────────────────────────────────────────────┤
│ Tempo de startup        │ 2-3 segundos                     │
│ Primeira query          │ 300-500ms (carrega spaCy)        │
│ Queries subsequentes    │ 50-100ms                         │
│ Query com todas colunas │ 100-150ms                        │
│ Memória RAM             │ ~200MB                           │
│ Tamanho do banco        │ ~500KB                           │
└────────────────────────────────────────────────────────────┘
```

---

## 🔍 Debug Mode

Para ver detalhes do processamento:

```python
# Adicionar prints temporários em main.py

@app.post("/query")
async def query_data(request: QueryRequest):
    print(f"📝 Pergunta recebida: {request.pergunta}")
    
    requested_columns = nlp_processor.extract_columns_from_query(request.pergunta)
    print(f"🔍 Colunas extraídas: {requested_columns}")
    
    # ... resto do código
```

Saída no console:
```
📝 Pergunta recebida: desejo receber os dados da coluna A e B
🔍 Colunas extraídas: ['Id', 'Length']
INFO:     127.0.0.1:52341 - "POST /query HTTP/1.1" 200 OK
```

---

## 📱 Swagger UI (Documentação Interativa)

Acesse: `http://localhost:8000/docs`

```
┌────────────────────────────────────────────────────────────────────┐
│ 📚 BioGPT API Documentation                                        │
├────────────────────────────────────────────────────────────────────┤
│                                                                    │
│ ▼ default                                                          │
│                                                                    │
│   GET  /          Root endpoint                                    │
│   GET  /health    Health check                                     │
│   GET  /columns   List available columns                           │
│   POST /query     Query data with natural language                 │
│                                                                    │
│ [Try it out] ← Clique para testar diretamente                      │
│                                                                    │
│ Schemas:                                                           │
│   • QueryRequest                                                   │
│   • QueryResponse                                                  │
│                                                                    │
└────────────────────────────────────────────────────────────────────┘
```

---

## 💻 Exemplo com cURL

```bash
# Health Check
curl http://localhost:8000/health

# Query simples
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"pergunta": "Coluna A e B"}'

# Query complexa
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"pergunta": "Mostre Id, Length, Sequence e Localization"}' | jq
```

---

## 🎯 Casos de Uso Reais

### 1. Pesquisa Biológica
```json
{
  "pergunta": "Quero ver Id, Sequence e Gene Ontology para análise"
}
```

### 2. Análise de Proteínas
```json
{
  "pergunta": "Mostre kDa, Isoelectric_Point e Localization"
}
```

### 3. Exportação de Dados
```json
{
  "pergunta": "Todas as colunas"
}
// Copiar response.dados para Excel/CSV
```

### 4. Validação de Dados
```json
{
  "pergunta": "Id e Length"
}
// Verificar integridade dos dados
```

---

## 🌟 Dicas Pro

1. **Favorite suas queries** no Postman
2. **Use variáveis** para ambiente ({{baseUrl}})
3. **Salve exemplos** de responses
4. **Configure testes** automáticos
5. **Monitore performance** com Postman Monitor

```javascript
// Postman Test Script
pm.test("Status code is 200", () => {
    pm.response.to.have.status(200);
});

pm.test("Response has data", () => {
    const jsonData = pm.response.json();
    pm.expect(jsonData.dados).to.be.an('array');
    pm.expect(jsonData.total_registros).to.be.greaterThan(0);
});
```
