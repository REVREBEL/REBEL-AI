# REVREBEL Persona Vector Database — Complete Implementation Guide

**Version:** 2.0  
**Last Updated:** October 31, 2025  
**Zilliz Cloud API:** V2  
**Status:** Production-Ready Documentation

---

## 🎯 Executive Summary

This document provides **comprehensive, production-ready instructions** for AI assistants to interact with the REVREBEL brand persona vector database hosted on Zilliz Cloud. It has been meticulously updated to reflect:

- ✅ **Zilliz Cloud REST API V2** (not V1)
- ✅ **Accurate field naming conventions** (camelCase for REST, snake_case for Python)
- ✅ **Python SDK (PyMilvus) availability** on serverless free tier
- ✅ **Clear protocol distinctions** between REST and Python implementations
- ✅ **Zero ambiguity** in API calls and parameters

---

## 📋 Table of Contents

1. [Critical API Protocol Information](#critical-api-protocol-information)
2. [Connection Methods](#connection-methods)
3. [Collection Schema Reference](#collection-schema-reference)
4. [Core Operations](#core-operations)
5. [Advanced Query Patterns](#advanced-query-patterns)
6. [Brand Content Upload Workflows](#brand-content-upload-workflows)
7. [Error Handling & Troubleshooting](#error-handling--troubleshooting)
8. [Best Practices](#best-practices)

---

## 🚨 Critical API Protocol Information

### **Key Differences: REST API vs Python SDK**

| Feature | REST API V2 | Python SDK (PyMilvus) |
|---------|-------------|----------------------|
| **Field Naming** | `camelCase` | `snake_case` |
| **Primary Key** | `primary_key ` | `primary_key` | * exception
| **Collection Name** | `collectionName` | `collection_name` |
| **Availability** | ✅ All tiers | ✅ All tiers (including serverless free) |
| **Use in GPTs** | ✅ REQUIRED | ❌ Cannot make external calls |
| **Use in Claude** | ✅ Supported | ✅ Supported |
| **Authentication** | Bearer token in header | Token in client config |

### **⚠️ CRITICAL RULES FOR AI ASSISTANTS**

1. **GPT-based AI MUST use REST API V2** (Python SDK cannot make external API calls from GPTs)
2. **Claude can use either REST or Python SDK** depending on context
3. **NEVER mix naming conventions** — REST uses `camelCase`, Python uses `snake_case`
4. **Field names are DIFFERENT** — `collectionName ` (REST) vs `collection_name ` (Python)
5. **Always specify API version** — All endpoints use `/v2/` path prefix

---

## 🔌 Connection Methods

### **Method 1: REST API V2 (Required for GPTs)**

#### Authentication

```bash
export CLUSTER_ENDPOINT="https://in03-xxxxx.serverless.gcp-us-west1.cloud.zilliz.com"
export TOKEN="your_api_key_or_username:password"
```

#### Basic Connection Test

```bash
curl --request GET \
  --url "${CLUSTER_ENDPOINT}/v2/vectordb/collections/list" \
  --header "Authorization: Bearer ${TOKEN}" \
  --header "accept: application/json" \
  --header "content-type: application/json" \
  -d '{}'
```

**Response Format:**
```json
{
  "code": 200,
  "data": ["persona_revrebel", "prod_doc_search", "prod_asset_embeddings", "prod_recommendations"]
}
```

### **Method 2: Python SDK (PyMilvus)**

#### Installation

```bash
# Install PyMilvus (compatible with Zilliz Cloud Serverless)
pip install pymilvus==2.5.14

# Verify installation
python -m pip list | grep pymilvus
```

#### Connection Code

```python
from pymilvus import MilvusClient, connections

# Method A: Using MilvusClient (Recommended for simplicity)
client = MilvusClient(
    uri="https://in03-xxxxx.serverless.gcp-us-west1.cloud.zilliz.com:443",
    token="your_api_key_or_username:password"
)

# Method B: Using connections (For advanced operations)
connections.connect(
    alias="default",
    uri="https://in03-xxxxx.serverless.gcp-us-west1.cloud.zilliz.com:443",
    token="your_api_key_or_username:password"
)
```

---

## 📊 Collection Schema Reference

### **Available Collections**

| Collection Name | Purpose | Vector Dim | Primary Use Case |
|----------------|---------|-----------|------------------|
| `persona_revrebel` | Brand personality, voice, cultural DNA | 1536 | AI personality modeling |
| `prod_doc_search` | Discoveries, insights, conversation logs | 1536 | Knowledge retrieval |
| `prod_asset_embeddings` | Visual brand assets (logos, colors) | 512 | Visual asset search |
| `prod_recommendations` | Best practices, recommendations | 1536 | Strategic guidance |

### **Collection: `persona_revrebel`**

#### Required Fields (All Collections)

| Field Name (REST) | Field Name (Python) | Data Type | Description |
|-------------------|---------------------|-----------|-------------|
| `primary_key ` 	| `primary_key` 		  | VARCHAR(255) | Unique identifier (e.g., `revrebel_core_personality_v1`)           |
| `vector` 			| `vector` 			  | FLOAT_VECTOR | Embedding array (1536-dim for text, 512-dim for images) |

#### Standard Metadata Fields

| Field Name | Data Type | Description | Example Values |
|------------|-----------|-------------|----------------|
| `persona_id` | VARCHAR(100) | Persona identifier | `revrebel_core` |
| `persona_version` | VARCHAR(20) | Version tracking | `v2.0` |
| `module` | VARCHAR(100) | Top-level category | `Brand Core`, `Voice & Style` |
| `submodule` | VARCHAR(100) | Subcategory | `Brand Personality`, `Voice Principles` |
| `status` | VARCHAR(20) | Approval status | `active`, `draft`, `deprecated` |
| `tone` | ARRAY<VARCHAR (24)>[10] | Voice characteristics | `["witty", "technical", "confident"]` |
| `use_case` | VARCHAR(100) | Application context | `brand_identity_foundation` |
| `audience` | ARRAY<VARCHAR (32)>[10] | Target users | `["technical-decision-makers"]` |
| `platform` | ARRAY<VARCHAR (24)>[8] | Platforms | `["all"]`, `["web", "email"]` |
| `channel` | ARRAY<VARCHAR (24)>[8]


| Communication Channels |  Data Type  | Description.        | Example Values          | 
|------------------------|-------------|---------------------|-------------------------|
| `severity` 				  | VARCHAR(20) | Importance level    | `must`, `should`, `may` |
| `author`   				  | VARCHAR(100)| Content creator     | `REVREBEL`              |
| `language` 				  | VARCHAR(10) | Language code       | `en`                    |
| `created_ym` 			  | VARCHAR(7)  | Creation month      | `2025-10`               |
| `confidence_score` 	  | FLOAT 	   | Accuracy confidence | `0.0` to `1.0`          |
| `weight` 				  | FLOAT 	   | Retrieval priority  | `0.0` to `1.0`          |
| `metadata` 				  | JSON 		   | Flexible metadata   | `{}`                    |


#### Dynamic Field Structure (Recommended)

The `metadata` JSON object stores flexible, searchable metadata:

```json
{
  "section_title": "BRANDSCAPE - Brand Personality Foundation",
  "content_type": "personality_definition",
  "full_text": "Complete text content for reference",
  "cultural_references": {
    "entertainment": ["Star Wars", "Sheldon Cooper"],
    "technical": ["Linux developer", "bash script"],
    "business": ["boutique hotelier"]
  },
  "keywords": ["brandscape", "personality", "technical", "retro"],
  "search_phrases": ["REVREBEL brand personality", "what is REVREBEL like"],
  "version_info": {
    "version": "1.0",
    "created_date": "2025-10-28",
    "status": "approved"
  },
  "usage_guidelines": {
    "when_to_use": ["Establishing brand personality", "Creating brand content"],
    "how_to_apply": ["Reference these archetypes when writing"]
  }
}
```

---

## 🔧 Core Operations

### **1. Insert Vectors**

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
        "primary_key": "revrebel_core_personality_brandscape_v1",
        "vector": [0.123, 0.456, ... 1536 dimensions],
        "persona_id": "revrebel_core",
        "persona_version": "v2.0",
        "module": "Brand Core",
        "submodule": "Brand Personality",
        "status": "active",
        "tone": ["witty", "technical", "confident"],
        "use_case": "brand_identity_foundation",
        "audience": ["tech-savvy-founders"],
        "platform": ["all"],
        "channel": ["all"],
        "severity": "must",
        "author": "REVREBEL",
        "language": "en",
        "created_ym": "2025-10",
        "confidence_score": 1.0,
        "weight": 1.0,
        "metadata": {
          "section_title": "BRANDSCAPE",
          "full_text": "Complete personality description...",
          "keywords": ["brandscape", "personality"]
        }
      }
    ]
  }'
```

**Success Response:**
```json
{
  "code": 200,
  "data": {
    "insertCount": 1,
    "insertIds": ["revrebel_core_personality_brandscape_v1"]
  }
}
```

#### Python SDK

```python
from pymilvus import MilvusClient

client = MilvusClient(uri=CLUSTER_ENDPOINT, token=TOKEN)

# Prepare data
data = [{
    "primary_key": "revrebel_core_personality_brandscape_v1",
    "vector": [0.123, 0.456] + [0.0] * 1534,  # 1536 dimensions total
    "persona_id": "revrebel_core",
    "persona_version": "v2.0",
    "module": "Brand Core",
    "submodule": "Brand Personality",
    "status": "active",
    "tone": ["witty", "technical", "confident"],
    "use_case": "brand_identity_foundation",
    "audience": ["tech-savvy-founders"],
    "platform": ["all"],
    "channel": ["all"],
    "severity": "must",
    "author": "REVREBEL",
    "language": "en",
    "created_ym": "2025-10",
    "confidence_score": 1.0,
    "weight": 1.0,
    "metadata": {
        "section_title": "BRANDSCAPE",
        "full_text": "Complete personality description...",
        "keywords": ["brandscape", "personality"]
    }
}]

# Insert
result = client.insert(
    collection_name="persona_revrebel",
    data=data
)

print(f"Inserted {result['insert_count']} entities")
```

### **2. Upsert Vectors** (Insert or Update)

#### REST API V2

```bash
curl --request POST \
  --url "${CLUSTER_ENDPOINT}/v2/vectordb/entities/upsert" \
  --header "Authorization: Bearer ${TOKEN}" \
  --header "Content-Type: application/json" \
  --data '{
    "collectionName": "persona_revrebel",
    "data": [
      {
        "primary_key": "revrebel_core_personality_brandscape_v1",
        "vector": [0.789, 0.012, ... updated vector],
        "status": "active",
        "persona_version": "v2.1"
      }
    ]
  }'
```

#### Python SDK

```python
result = client.upsert(
    collection_name="persona_revrebel",
    data=[{
        "primary_key": "revrebel_core_personality_brandscape_v1",
        "vector": [0.789, 0.012] + [0.0] * 1534,
        "status": "active",
        "persona_version": "v2.1"
    }]
)
```

### **3. Search Vectors** (Semantic Similarity)

#### REST API V2

```bash
curl --request POST \
  --url "${CLUSTER_ENDPOINT}/v2/vectordb/entities/search" \
  --header "Authorization: Bearer ${TOKEN}" \
  --header "Content-Type: application/json" \
  --data '{
    "collectionName": "persona_revrebel",
    "data": [[0.1, 0.2, 0.3, ... 1536 dimensions]],
    "annsField": "vector",
    "limit": 5,
    "outputFields": ["id", "persona_id", "module", "submodule", "tone", "metadata"],
    "filter": "status == \"active\" && module == \"Brand Core\""
  }'
```

**Response Format:**
```json
{
  "code": 200,
  "data": [
    {
      "primary_key": "revrebel_core_personality_brandscape_v1",
      "distance": 0.95,
      "persona_id": "revrebel_core",
      "module": "Brand Core",
      "submodule": "Brand Personality",
      "tone": ["witty", "technical", "confident"],
      "metadata": { "section_title": "BRANDSCAPE" }
    }
  ]
}
```

#### Python SDK

```python
# Generate query vector (use your embedding model)
query_vector = [0.1, 0.2, 0.3] + [0.0] * 1533  # 1536 dimensions

results = client.search(
    collection_name="persona_revrebel",
    data=[query_vector],
    anns_field="vector",
    limit=5,
    output_fields=["primary_key", "persona_id", "module", "submodule", "tone", "metadata"],
    filter='status == "active" && module == "Brand Core"'
)

for hit in results[0]:
    print(f"ID: {hit['entity']['primary_key']}")
    print(f"Score: {hit['distance']}")
    print(f"Module: {hit['entity']['module']}")
```

### **4. Query Vectors** (Metadata Filtering Only)

#### REST API V2

```bash
curl --request POST \
  --url "${CLUSTER_ENDPOINT}/v2/vectordb/entities/query" \
  --header "Authorization: Bearer ${TOKEN}" \
  --header "Content-Type: application/json" \
  --data '{
    "collectionName": "persona_revrebel",
    "filter": "created_ym == \"2025-10\" && status == \"active\"",
    "outputFields": ["id", "module", "submodule", "created_ym"],
    "limit": 100
  }'
```

#### Python SDK

```python
results = client.query(
    collection_name="persona_revrebel",
    filter='created_ym == "2025-10" && status == "active"',
    output_fields=["primary_key", "module", "submodule", "created_ym"],
    limit=100
)

for entity in results:
    print(f"ID: {entity['primary_key']}")
    print(f"Module: {entity['module']}")
```

### **5. Delete Vectors**

#### REST API V2

```bash
curl --request POST \
  --url "${CLUSTER_ENDPOINT}/v2/vectordb/entities/delete" \
  --header "Authorization: Bearer ${TOKEN}" \
  --header "Content-Type: application/json" \
  --data '{
    "collectionName": "persona_revrebel",
    "filter": "id == \"revrebel_test_entry\""
  }'
```

**⚠️ WARNING:** Deletion is PERMANENT. Always query first to verify what will be deleted.

#### Python SDK

```python
# ALWAYS query first to verify
check = client.query(
    collection_name="persona_revrebel",
    filter='primary_key == "revrebel_test_entry"',
    output_fields=["primary_key", "module"]
)

print(f"About to delete: {check}")

# Proceed with deletion
result = client.delete(
    collection_name="persona_revrebel",
    filter='primary_key == "revrebel_test_entry"'
)

print(f"Deleted {result['delete_count']} entities")
```

### **6. Get Collection Stats**

#### REST API V2

```bash
curl --request POST \
  --url "${CLUSTER_ENDPOINT}/v2/vectordb/collections/get_stats" \
  --header "Authorization: Bearer ${TOKEN}" \
  --header "Content-Type: application/json" \
  --data '{
    "collectionName": "persona_revrebel"
  }'
```

**Response:**
```json
{
  "code": 200,
  "data": {
    "rowCount": 1247
  }
}
```

#### Python SDK

```python
stats = client.get_collection_stats(collection_name="persona_revrebel")
print(f"Total entities: {stats['row_count']}")
```

### **7. Describe Collection** (Get Schema)

#### REST API V2

```bash
curl --request POST \
  --url "${CLUSTER_ENDPOINT}/v2/vectordb/collections/describe" \
  --header "Authorization: Bearer ${TOKEN}" \
  --header "Content-Type: application/json" \
  --data '{
    "collectionName": "persona_revrebel"
  }'
```

#### Python SDK

```python
schema = client.describe_collection(collection_name="persona_revrebel")
print(f"Collection: {schema['collectionName']}")
print(f"Fields: {schema['fields']}")
```

---

## 🎯 Advanced Query Patterns

### **Filter Expression Operators**

| Operator | Usage | Example |
|----------|-------|---------|
| `==` | Equality | `status == "active"` |
| `!=` | Not equal | `status != "deprecated"` |
| `>`, `>=` | Greater than | `confidence_score > 0.8` |
| `<`, `<=` | Less than | `weight <= 0.5` |
| `in` | Array membership | `id in ["key1", "key2"]` |
| `contains` | String contains | `module contains "Brand"` |
| `&&` | Logical AND | `status == "active" && module == "Brand Core"` |
| `||` | Logical OR | `module == "Brand Core" || module == "Voice & Style"` |
| `not` | Negation | `not status == "deprecated"` |

### **Common Query Patterns**

#### Pattern 1: Find All Active Content from a Time Period

**REST:**
```json
{
  "collectionName": "persona_revrebel",
  "filter": "created_ym >= \"2025-10\" && status == \"active\"",
  "limit": 100
}
```

#### Pattern 2: Get Content by Severity Level

**REST:**
```json
{
  "collectionName": "persona_revrebel",
  "filter": "severity in [\"must\", \"should\"] && module == \"Voice & Style\"",
  "limit": 50
}
```

#### Pattern 3: Search with Tone Filter

**REST:**
```json
{
  "collectionName": "persona_revrebel",
  "data": [[query_vector]],
  "annsField": "vector",
  "filter": "tone contains \"witty\" && status == \"active\"",
  "limit": 5
}
```

#### Pattern 4: Get All Content for Specific Audience

**Python:**
```python
results = client.query(
    collection_name="persona_revrebel",
    filter='audience contains "tech-savvy-founders" && status == "active"',
    output_fields=["primary_key", "module", "submodule", "metadata"]
)
```

---

## 📤 Brand Content Upload Workflows

### **Workflow 1: Upload Brand Personality Description**

**Step 1: Generate Embedding**

```python
import openai

text = """
BRANDSCAPE
We're the lovechild of a Star Wars production designer, a Linux developer, 
a boutique hotelier, and a rebellious revenue strategist...
"""

response = openai.Embedding.create(
    model="text-embedding-3-small",  # 1536 dimensions
    input=text
)

vector = response['data'][0]['embedding']  # Extract 1536-dim vector
```

**Step 2: Prepare Entity**

```python
entity = {
    "primary_key": "revrebel_core_personality_brandscape_v1",  # REST
    # OR "primary_key": "..." for Python SDK
    "vector": vector,
    "persona_id": "revrebel_core",
    "persona_version": "v2.0",
    "module": "Brand Core",
    "submodule": "Brand Personality",
    "status": "active",
    "tone": ["witty", "technical", "rebellious", "confident"],
    "use_case": "brand_identity_foundation",
    "audience": ["tech-savvy-founders", "data-driven-leaders"],
    "platform": ["all"],
    "channel": ["all"],
    "severity": "must",
    "author": "REVREBEL",
    "language": "en",
    "created_ym": "2025-10",
    "confidence_score": 1.0,
    "weight": 1.0,
    "metadata": {
        "section_title": "BRANDSCAPE - Brand Personality Foundation",
        "content_type": "personality_definition",
        "full_text": text,
        "cultural_references": {
            "entertainment": ["Star Wars", "Sheldon Cooper", "Dennis Nedry"],
            "technical": ["Linux developer", "bash script", "Linux kernel"],
            "business": ["boutique hotelier", "revenue strategist"]
        },
        "keywords": ["brandscape", "personality", "technical", "retro", "arcade"],
        "search_phrases": [
            "REVREBEL brand personality",
            "what is REVREBEL like",
            "REVREBEL cultural references"
        ]
    }
}
```

**Step 3: Insert**

```bash
# REST API V2
curl --request POST \
  --url "${CLUSTER_ENDPOINT}/v2/vectordb/entities/insert" \
  --header "Authorization: Bearer ${TOKEN}" \
  --header "Content-Type: application/json" \
  --data '{
    "collectionName": "persona_revrebel",
    "data": [entity]
  }'
```

### **Workflow 2: Upload Voice & Style Rules**

For atomic voice rules (DO/DON'T patterns):

```python
# Example: Upload a "DO" rule
do_rule = {
    "id": "vm_strategist_voice_do",
    "vector": generate_embedding("Write like a strategist, not a marketer"),
    "persona_id": "revrebel_core",
    "persona_version": "v2.0",
    "module": "Brand Voice & Style",
    "submodule": "Voice Matrix",
    "status": "active",
    "tone": ["strategic", "professional"],
    "use_case": "copywriting_rules",
    "audience": ["copywriters", "ai_systems"],
    "severity": "must",
    "author": "REVREBEL",
    "language": "en",
    "created_ym": "2025-10",
    "metadata": {
        "attribute": "Strategist Voice",
        "rule_type": "do",
        "example_good": "Here's what matters and why.",
        "principle": "Write like a seasoned strategist, not a marketer"
    }
}

# Example: Upload a "DON'T" rule
dont_rule = {
    "primary_key": "vm_hype_marketing_speak_dont",
    "vector": generate_embedding("Don't use hype or generic marketing speak"),
    "persona_id": "revrebel_core",
    "persona_version": "v2.0",
    "module": "Brand Voice & Style",
    "submodule": "Voice Matrix",
    "status": "active",
    "tone": ["anti-hype", "grounded"],
    "use_case": "copywriting_constraints",
    "audience": ["copywriters", "ai_systems"],
    "severity": "must",
    "author": "REVREBEL",
    "language": "en",
    "created_ym": "2025-10",
    "metadata": {
        "attribute": "Hype Marketing Speak",
        "rule_type": "dont",
        "example_bad": "Revolutionize your business with cutting-edge solutions!",
        "principle": "Avoid hype and generic marketing language"
    }
}
```

### **Workflow 3: Batch Upload Multiple Entities**

```python
# REST API supports batch insert
batch_entities = [entity1, entity2, entity3, ...]  # Up to 1000 per request

curl --request POST \
  --url "${CLUSTER_ENDPOINT}/v2/vectordb/entities/insert" \
  --header "Authorization: Bearer ${TOKEN}" \
  --header "Content-Type: application/json" \
  --data '{
    "collectionName": "persona_revrebel",
    "data": batch_entities
  }'
```

---

## 🚨 Error Handling & Troubleshooting

### **Common Errors & Solutions**

#### Error 1: Field Name Mismatch

**Error Message:**
```
"field 'collection_name' not found"
```

**Cause:** Using Python naming (`collection_name`) in REST API

**Solution:**
- REST API V2 uses `collectionName` (camelCase)
- Python SDK uses `collection_name` (snake_case)

#### Error 2: Primary Key Field Name

**Error Message:**
```
"field 'primary_key' not found"
```

**Cause:** Using Python naming (`primary_key`) in REST API

**Solution:**
- REST API V2 uses `primary_key` as primary key field
- Python SDK uses `primary_key`

#### Error 3: Vector Dimension Mismatch

**Error Message:**
```
"vector dimension mismatch: expected 1536, got 512"
```

**Cause:** Using wrong embedding model dimensions

**Solution:**
- `persona_revrebel`: Use 1536-dim (OpenAI `text-embedding-3-small`)
- `prod_asset_embeddings`: Use 512-dim (CLIP model)

#### Error 4: Invalid Filter Expression

**Error Message:**
```
"invalid filter expression"
```

**Common Causes:**
- Using `=` instead of `==` for equality
- Missing quotes around string values
- Using Python `and`/`or` instead of `&&`/`||`

**Solution:**
```
✅ Correct: status == "active" && module == "Brand Core"
❌ Wrong: status = "active" and module = "Brand Core"
```

#### Error 5: Authentication Failed

**Error Message:**
```
"authentication failed"
```

**Solution:**
```bash
# Correct format for REST API
export TOKEN="your_api_key"
# OR
export TOKEN="username:password"

# Include in header
--header "Authorization: Bearer ${TOKEN}"
```

---

## ✅ Best Practices

### **1. Primary Key Naming Convention**

**Format:** `{entity_type}_{descriptor}_{version}`

**Examples:**
- `revrebel_core_personality_brandscape_v1`
- `revrebel_voice_do_strategist_v1`
- `revrebel_voice_dont_hype_v1`
- `revrebel_color_palette_primary_v2`

### **2. Versioning Strategy**

- Use `persona_version` field for major brand updates
- Increment version in `primary_key`/`primary_key` for content revisions
- Mark old versions as `status: "deprecated"`

### **3. Embedding Best Practices**

#### For Text (1536-dim)

```python
# Use OpenAI text-embedding-3-small
import openai

def generate_text_embedding(text: str) -> list:
    response = openai.Embedding.create(
        model="text-embedding-3-small",
        input=text
    )
    return response['data'][0]['embedding']
```

#### For Images (512-dim)

```python
# Use CLIP model
from transformers import CLIPProcessor, CLIPModel
import torch
from PIL import Image

model = CLIPModel.from_pretrained("openai/clip-vit-base-patch32")
processor = CLIPProcessor.from_pretrained("openai/clip-vit-base-patch32")

def generate_image_embedding(image_path: str) -> list:
    image = Image.open(image_path)
    inputs = processor(images=image, return_tensors="pt")
    with torch.no_grad():
        image_features = model.get_image_features(**inputs)
    return image_features[0].tolist()
```

### **4. Query Optimization**

**Use Filters to Narrow Results:**
```python
# ✅ Good: Filtered search
results = client.search(
    collection_name="persona_revrebel",
    data=[query_vector],
    filter='module == "Brand Core" && status == "active"',
    limit=5
)

# ❌ Avoid: Unfiltered search on large collections
results = client.search(
    collection_name="persona_revrebel",
    data=[query_vector],
    limit=100  # Too many results without filter
)
```

### **5. Metadata Completeness**

**Always Include:**
- `status` — For filtering active vs. deprecated content
- `created_ym` — For time-based queries
- `confidence_score` — For quality filtering
- `weight` — For prioritizing important content
- `metadata` with `full_text` — For reference and debugging

### **6. Testing Before Production**

```python
# 1. Insert test entity
test_entity = {
    "primary_key": "test_entry_delete_me",
    "vector": [0.1] * 1536,
    "status": "test",
    "module": "Test",
    # ... other fields
}

client.insert(collection_name="persona_revrebel", data=[test_entity])

# 2. Verify insertion
result = client.query(
    collection_name="persona_revrebel",
    filter='primary_key == "test_entry_delete_me"'
)
print("Test entity found:", len(result) > 0)

# 3. Clean up
client.delete(
    collection_name="persona_revrebel",
    filter='primary_key == "test_entry_delete_me"'
)
```

---

## 📚 Quick Reference Cards

### **REST API V2 Cheat Sheet**

| Operation | Endpoint | Method |
|-----------|----------|--------|
| List Collections | `/v2/vectordb/collections/list` | GET |
| Insert | `/v2/vectordb/entities/insert` | POST |
| Upsert | `/v2/vectordb/entities/upsert` | POST |
| Search | `/v2/vectordb/entities/search` | POST |
| Query | `/v2/vectordb/entities/query` | POST |
| Delete | `/v2/vectordb/entities/delete` | POST |
| Get Stats | `/v2/vectordb/collections/get_stats` | POST |
| Describe | `/v2/vectordb/collections/describe` | POST |

### **Python SDK Cheat Sheet**

```python
from pymilvus import MilvusClient

client = MilvusClient(uri=ENDPOINT, token=TOKEN)

# Insert
client.insert(collection_name="...", data=[...])

# Upsert
client.upsert(collection_name="...", data=[...])

# Search
client.search(collection_name="...", data=[[vector]], ...)

# Query
client.query(collection_name="...", filter="...", ...)

# Delete
client.delete(collection_name="...", filter="...")

# Stats
client.get_collection_stats(collection_name="...")

# Describe
client.describe_collection(collection_name="...")
```

---

## 🎓 Complete Working Examples

### **Example 1: GPT Tool Implementation (REST API V2)**

```javascript
// OpenAI GPT Action Schema
{
  "openapi": "3.0.0",
  "info": {
    "title": "REVREBEL Persona Database",
    "version": "2.0.0"
  },
  "servers": [
    {
      "url": "https://in03-xxxxx.serverless.gcp-us-west1.cloud.zilliz.com"
    }
  ],
  "paths": {
    "/v2/vectordb/entities/search": {
      "post": {
        "operationId": "searchPersona",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "properties": {
                  "collectionName": {
                    "type": "string",
                    "default": "persona_revrebel"
                  },
                  "data": {
                    "type": "array",
                    "items": {
                      "type": "array",
                      "items": {"type": "number"}
                    }
                  },
                  "annsField": {
                    "type": "string",
                    "default": "vector"
                  },
                  "limit": {
                    "type": "integer",
                    "default": 5
                  },
                  "filter": {
                    "type": "string"
                  }
                },
                "required": ["collectionName", "data"]
              }
            }
          }
        }
      }
    }
  }
}
```

### **Example 2: Claude MCP Server (Python SDK)**

```python
from pymilvus import MilvusClient
import openai

class REVREBELPersonaDB:
    def __init__(self, endpoint: str, token: str):
        self.client = MilvusClient(uri=endpoint, token=token)
        
    def search_brand_personality(self, query: str, limit: int = 5):
        """Search for brand personality content"""
        # Generate embedding
        response = openai.Embedding.create(
            model="text-embedding-3-small",
            input=query
        )
        vector = response['data'][0]['embedding']
        
        # Search
        results = self.client.search(
            collection_name="persona_revrebel",
            data=[vector],
            anns_field="vector",
            limit=limit,
            filter='module == "Brand Core" && status == "active"',
            output_fields=["primary_key", "module", "submodule", "metadata"]
        )
        
        return results[0]  # Return first query's results
    
    def get_voice_rules(self, rule_type: str = None):
        """Get voice and style rules"""
        filter_expr = 'submodule == "Voice Matrix" && status == "active"'
        if rule_type:
            filter_expr += f' && metadata["rule_type"] == "{rule_type}"'
        
        results = self.client.query(
            collection_name="persona_revrebel",
            filter=filter_expr,
            output_fields=["primary_key", "metadata"],
            limit=100
        )
        
        return results

# Usage
db = REVREBELPersonaDB(
    endpoint="https://in03-xxxxx.serverless.gcp-us-west1.cloud.zilliz.com:443",
    token="your_token"
)

# Search personality
results = db.search_brand_personality("What's REVREBEL's personality like?")
for hit in results:
    print(f"Match: {hit['entity']['primary_key']}")
    print(f"Score: {hit['distance']}")

# Get DO rules
do_rules = db.get_voice_rules(rule_type="do")
print(f"Found {len(do_rules)} DO rules")
```

---

## 📖 Additional Resources

### **Official Zilliz Documentation**

- [REST API V2 Reference](https://docs.zilliz.com/reference/restful)
- [Python SDK Documentation](https://docs.zilliz.com/reference/python)
- [Query Filter Syntax](https://docs.zilliz.com/docs/boolean)
- [Vector Index Types](https://docs.zilliz.com/docs/index-vector-fields)

### **Embedding Models**

- **Text (1536-dim):** OpenAI `text-embedding-3-small`
- **Images (512-dim):** OpenAI CLIP `clip-vit-base-patch32`

### **Support Channels**

- **Zilliz Cloud Support:** [support.zilliz.com](https://support.zilliz.com)
- **Community Forum:** [discuss.milvus.io](https://discuss.milvus.io)

---

## 🔄 Version History

| Version | Date | Changes |
|---------|------|---------|
| 2.0 | 2025-10-31 | Complete rewrite: API V2, camelCase/snake_case clarification, Python SDK confirmed for serverless |
| 1.0 | 2025-01-15 | Initial documentation (deprecated) |

---

## ✅ Pre-Flight Checklist for AI Assistants

Before making any API calls, verify:

- [ ] **Protocol Identified:** Am I using REST API V2 or Python SDK?
- [ ] **Naming Convention:** Using `camelCase` (REST) or `snake_case` (Python)?
- [ ] **Primary Key Field:** Using `primary_key` (REST) or `primary_key` (Python)?
- [ ] **Vector Dimensions:** 1536 for text, 512 for images?
- [ ] **Filter Syntax:** Using `==` (not `=`), `&&` (not `and`), quotes around strings?
- [ ] **Authentication:** Token properly formatted in header (REST) or client config (Python)?
- [ ] **API Version:** Using `/v2/` endpoint path?

---

**Document Status:** ✅ Production-Ready  
**Maintained By:** REVREBEL Technical Team  
**Last Verified:** October 31, 2025