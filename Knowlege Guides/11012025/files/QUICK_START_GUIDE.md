# REVREBEL Persona Database — 5-Minute Quick Start

## 🚀 For GPT Creators (REST API V2 Only)

### **Step 1: Get Credentials**
```
CLUSTER_ENDPOINT: https://in03-xxxxx.api.gcp-us-west1.zillizcloud.com
TOKEN: your_api_key_here
```

### **Step 2: Test Connection**
```bash
curl --request GET \
  --url "${CLUSTER_ENDPOINT}/v2/vectordb/collections/list" \
  --header "Authorization: Bearer ${TOKEN}" \
  --header "accept: application/json" \
  --header "content-type: application/json" \
  -d '{}'
```

### **Step 3: Search Brand Personality**
```bash
curl --request POST \
  --url "${CLUSTER_ENDPOINT}/v2/vectordb/entities/search" \
  --header "Authorization: Bearer ${TOKEN}" \
  --header "Content-Type: application/json" \
  --data '{
    "collectionName": "persona_revrebel",
    "data": [[0.1, 0.2, ...1536 dimensions]],
    "annsField": "vector",
    "limit": 5,
    "filter": "status == \"active\" && module == \"Brand Core\""
  }'
```

### **⚠️ Critical Rules for GPTs:**
- ✅ Use `collectionName` (not `collection_name`)
- ✅ Use `id` (not `primary_key`)
- ✅ All endpoints start with `/v2/`
- ✅ Use `camelCase` for all fields

---

## 🐍 For Python Developers (PyMilvus SDK)

### **Step 1: Install**
```bash
pip install pymilvus==2.5.14
```

### **Step 2: Connect**
```python
from pymilvus import MilvusClient

client = MilvusClient(
    uri="https://in03-xxxxx.api.gcp-us-west1.zillizcloud.com:443",
    token="your_api_key"
)
```

### **Step 3: Search**
```python
results = client.search(
    collection_name="persona_revrebel",
    data=[[0.1, 0.2] + [0.0]*1534],  # 1536-dim vector
    anns_field="vector",
    limit=5,
    filter='status == "active" && module == "Brand Core"',
    output_fields=["primary_key", "module", "submodule", "dynamic_field"]
)

for hit in results[0]:
    print(f"Match: {hit['entity']['primary_key']}")
    print(f"Score: {hit['distance']}")
```

### **⚠️ Critical Rules for Python:**
- ✅ Use `collection_name` (not `collectionName`)
- ✅ Use `primary_key` (not `id`)
- ✅ Use `snake_case` for all fields

---

## 🔍 Common Filter Patterns

### **Get Active Brand Core Content**
```
filter: "status == \"active\" && module == \"Brand Core\""
```

### **Get Voice Rules (DO/DON'T)**
```
filter: "submodule == \"Voice Matrix\" && status == \"active\""
```

### **Get Recent Content**
```
filter: "created_ym >= \"2025-10\" && status == \"active\""
```

### **Get High-Confidence Content**
```
filter: "confidence_score >= 0.8 && status == \"active\""
```

---

## 📋 Decision Tree: Which Protocol?

```
Are you building with GPT?
│
├─ YES → Use REST API V2 (camelCase, id)
│
└─ NO → Are you using Python?
    │
    ├─ YES → Use Python SDK (snake_case, primary_key)
    │
    └─ NO → Use REST API V2
```

---

## 🚨 Top 3 Gotchas

### **1. Field Name Mismatches**
```
❌ WRONG (mixing conventions):
   collectionName in Python
   collection_name in REST

✅ RIGHT:
   REST: collectionName, id, annsField
   Python: collection_name, primary_key, anns_field
```

### **2. Filter Syntax Errors**
```
❌ WRONG:
   status = "active" and module = "Brand Core"

✅ RIGHT:
   status == "active" && module == "Brand Core"
```

### **3. Vector Dimensions**
```
Text collections: 1536-dim (OpenAI text-embedding-3-small)
Image collection: 512-dim (CLIP model)
```

---

## 📖 Full Documentation

[View Complete Guide](computer:///mnt/user-data/outputs/REVREBEL_Persona_Vector_Database_COMPLETE_GUIDE.md)

---

**Ready to implement?** Start with the connection test, then try a search!