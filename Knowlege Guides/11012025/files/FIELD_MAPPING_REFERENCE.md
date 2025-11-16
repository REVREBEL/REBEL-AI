# REST API V2 vs Python SDK — Complete Field Mapping Reference

## 🎯 Purpose
This document provides a **definitive mapping** of field names between Zilliz Cloud REST API V2 and PyMilvus Python SDK to eliminate confusion and debugging time.

---

## 📊 Complete Field Name Mapping

### **Collection Operations**

| **Operation** | **REST API V2** | **Python SDK** |
|---------------|-----------------|----------------|
| Collection name parameter | `collectionName` | `collection_name` |
| Database name parameter | `dbName` | `db_name` |
| Primary key field in data | `primary_key` | `primary_key` |
| Vector field parameter | `annsField` | `anns_field` |
| Output fields parameter | `outputFields` | `output_fields` |
| Filter expression | `filter` | `filter` |
| Limit parameter | `limit` | `limit` |
| Offset parameter | `offset` | `offset` |

### **Search Operations**

| **Operation** | **REST API V2** | **Python SDK** |
|---------------|-----------------|----------------|
| Search data (query vectors) | `data` | `data` |
| Vector field to search | `annsField` | `anns_field` |
| Top K results | `limit` | `limit` |
| Filter expression | `filter` | `filter` |
| Fields to return | `outputFields` | `output_fields` |
| Search parameters | `searchParams` | `search_params` |
| Metric type | `metricType` | `metric_type` |

### **Insert/Upsert Operations**

| **Operation** | **REST API V2** | **Python SDK** |
|---------------|-----------------|----------------|
| Collection name | `collectionName` | `collection_name` |
| Entity data array | `data` | `data` |
| Within data: Primary key | `id` | `primary_key` |
| Within data: Vector | `vector` | `vector` |
| Partition name | `partitionName` | `partition_name` |

### **Query Operations**

| **Operation** | **REST API V2** | **Python SDK** |
|---------------|-----------------|----------------|
| Collection name | `collectionName` | `collection_name` |
| Filter expression | `filter` | `filter` |
| Fields to return | `outputFields` | `output_fields` |
| Result limit | `limit` | `limit` |
| Result offset | `offset` | `offset` |

### **Delete Operations**

| **Operation** | **REST API V2** | **Python SDK** |
|---------------|-----------------|----------------|
| Collection name | `collectionName` | `collection_name` |
| Filter expression | `filter` | `filter` |

---

## 💻 Side-by-Side Code Examples

### **Example 1: Insert Operation**

#### REST API V2
```bash
curl --request POST \
  --url "${CLUSTER_ENDPOINT}/v2/vectordb/entities/insert" \
  --header "Authorization: Bearer ${TOKEN}" \
  --header "Content-Type: application/json" \
  --data '{
    "collectionName": "persona_revrebel",
    "data": [
      {
        "id": "entry_123",
        "vector": [0.1, 0.2, 0.3],
        "status": "active"
      }
    ]
  }'
```

#### Python SDK
```python
client.insert(
    collection_name="persona_revrebel",
    data=[
        {
            "primary_key": "entry_123",
            "vector": [0.1, 0.2, 0.3],
            "status": "active"
        }
    ]
)
```

### **Example 2: Search Operation**

#### REST API V2
```bash
curl --request POST \
  --url "${CLUSTER_ENDPOINT}/v2/vectordb/entities/search" \
  --header "Authorization: Bearer ${TOKEN}" \
  --header "Content-Type: application/json" \
  --data '{
    "collectionName": "persona_revrebel",
    "data": [[0.1, 0.2, 0.3]],
    "annsField": "vector",
    "limit": 5,
    "outputFields": ["id", "module", "status"],
    "filter": "status == \"active\""
  }'
```

#### Python SDK
```python
results = client.search(
    collection_name="persona_revrebel",
    data=[[0.1, 0.2, 0.3]],
    anns_field="vector",
    limit=5,
    output_fields=["primary_key", "module", "status"],
    filter='status == "active"'
)
```

### **Example 3: Query Operation**

#### REST API V2
```bash
curl --request POST \
  --url "${CLUSTER_ENDPOINT}/v2/vectordb/entities/query" \
  --header "Authorization: Bearer ${TOKEN}" \
  --header "Content-Type: application/json" \
  --data '{
    "collectionName": "persona_revrebel",
    "filter": "module == \"Brand Core\"",
    "outputFields": ["id", "module", "submodule"],
    "limit": 10
  }'
```

#### Python SDK
```python
results = client.query(
    collection_name="persona_revrebel",
    filter='module == "Brand Core"',
    output_fields=["primary_key", "module", "submodule"],
    limit=10
)
```

---

## 🔍 Quick Reference Mnemonics

### **REST API V2 (camelCase)**
Think: **JSON conventions, JavaScript-friendly**
- Start lowercase, capitalize each new word
- Example: `collectionName`, `annsField`, `outputFields`

### **Python SDK (snake_case)**
Think: **PEP 8 Python style, Pythonic**
- All lowercase, separate words with underscores
- Example: `collection_name`, `anns_field`, `output_fields`

### **The ONE Exception**
- `vector` field stays the same in both
- `filter` parameter stays the same in both
- `limit` parameter stays the same in both

---

## 🎨 Color-Coded Cheat Sheet

### **REST API V2 Parameters** (Use with GPTs)

```
🔵 collectionName
🔵 dbName
🔵 annsField
🔵 outputFields
🔵 searchParams
🔵 partitionName
🔵 metricType

🟢 id (primary key in data)
🟢 vector (same in both)
🟢 filter (same in both)
🟢 limit (same in both)
```

### **Python SDK Parameters** (Use in Scripts)

```
🟠 collection_name
🟠 db_name
🟠 anns_field
🟠 output_fields
🟠 search_params
🟠 partition_name
🟠 metric_type

🟢 primary_key (in data)
🟢 vector (same in both)
🟢 filter (same in both)
🟢 limit (same in both)
```

---

## ⚠️ Common Mistakes & Fixes

### **Mistake #1: Using Python Naming in REST API**

```
❌ WRONG:
{
  "collection_name": "persona_revrebel",
  "anns_field": "vector"
}

✅ CORRECT:
{
  "collectionName": "persona_revrebel",
  "annsField": "vector"
}
```

### **Mistake #2: Using REST Naming in Python**

```python
❌ WRONG:
client.search(
    collectionName="persona_revrebel",
    annsField="vector"
)

✅ CORRECT:
client.search(
    collection_name="persona_revrebel",
    anns_field="vector"
)
```

### **Mistake #3: Primary Key Field Confusion**

```
❌ WRONG (REST API):
"data": [{"primary_key": "abc", "vector": [...]}]

✅ CORRECT (REST API):
"data": [{"id": "abc", "vector": [...]}]

❌ WRONG (Python SDK):
"data": [{"id": "abc", "vector": [...]}]

✅ CORRECT (Python SDK):
"data": [{"primary_key": "abc", "vector": [...]}]
```

---

## 🧪 Testing Your Understanding

### **Quiz 1: What's the correct REST API V2 syntax?**

```
A) { "collection_name": "test", "anns_field": "vector" }
B) { "collectionName": "test", "annsField": "vector" }
C) { "CollectionName": "test", "AnnsField": "vector" }
```

**Answer:** B ✅

### **Quiz 2: What's the correct Python SDK syntax?**

```python
A) client.search(collectionName="test", annsField="vector")
B) client.search(collection_name="test", anns_field="vector")
C) client.search(CollectionName="test", AnnsField="vector")
```

**Answer:** B ✅

### **Quiz 3: Primary key in REST API data?**

```
A) "primary_key": "abc123"
B) "id": "abc123"
C) "primaryKey": "abc123"
```

**Answer:** B ✅

### **Quiz 4: Primary key in Python SDK data?**

```python
A) "id": "abc123"
B) "primary_key": "abc123"
C) "primaryKey": "abc123"
```

**Answer:** B ✅

---

## 📚 Complete Conversion Table

| **Concept** | **REST API V2** | **Python SDK** | **Notes** |
|-------------|-----------------|----------------|-----------|
| Collection reference | `collectionName` | `collection_name` | Required in all operations |
| Database reference | `dbName` | `db_name` | Optional, defaults to "default" |
| Primary key in data | `id` | `primary_key` | Different in data objects! |
| Vector search field | `annsField` | `anns_field` | Specifies which field to search |
| Return fields | `outputFields` | `output_fields` | Array of field names |
| Filter conditions | `filter` | `filter` | Same syntax in both |
| Result count | `limit` | `limit` | Same in both |
| Result offset | `offset` | `offset` | Same in both |
| Partition reference | `partitionName` | `partition_name` | For partitioned collections |
| Distance metric | `metricType` | `metric_type` | COSINE, L2, IP |
| Search parameters | `searchParams` | `search_params` | Advanced search config |
| Auto ID generation | `autoId` | `auto_id` | Boolean flag |
| Dynamic field enable | `enabledDynamicField` | `enable_dynamic_field` | Schema config |
| Field name in schema | `fieldName` | `field_name` | Field definition |
| Data type in schema | `dataType` | `data_type` | Field type |
| Is primary key | `isPrimary` | `is_primary` | Schema field flag |

---

## 🎯 Decision Matrix

### **When to Use REST API V2:**
- ✅ Building GPT custom actions (GPTs can't call Python)
- ✅ Web applications (standard HTTP)
- ✅ Language-agnostic integrations
- ✅ Simple CRUD operations
- ✅ Quick testing with curl

### **When to Use Python SDK:**
- ✅ Python applications and scripts
- ✅ Complex data processing pipelines
- ✅ Jupyter notebooks and data science work
- ✅ Better error handling and type safety
- ✅ Batch operations and performance

---

## 🔗 Official Documentation Links

- **REST API V2 Reference:** [docs.zilliz.com/reference/restful](https://docs.zilliz.com/reference/restful)
- **Python SDK Reference:** [docs.zilliz.com/reference/python](https://docs.zilliz.com/reference/python)
- **Filter Expression Syntax:** [docs.zilliz.com/docs/boolean](https://docs.zilliz.com/docs/boolean)

---

## 📝 Print This Page

**Recommendation:** Print or bookmark this page for quick reference during development. The field name mapping table is your single source of truth.

---

**Document Version:** 1.0  
**Last Updated:** October 31, 2025  
**Maintained By:** REVREBEL Technical Team