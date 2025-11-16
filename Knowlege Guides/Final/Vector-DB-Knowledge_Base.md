# REVREBEL Vector Database Knowledge Base
## Zilliz Cloud Memory & Discovery System

**Version:** 2.0.0  
**Last Updated:** 2025-10-28  
**Purpose:** Comprehensive guide for using Zilliz Cloud vector database as our shared memory system - logging discoveries, insights, and building searchable knowledge together.

---

## Table of Contents

1. [Core Purpose & Philosophy](#core-purpose--philosophy)
2. [The Six Core Skills](#the-six-core-skills)
3. [Collection Strategies](#collection-strategies)
4. [Logging Patterns](#logging-patterns)
5. [Search & Recall Strategies](#search--recall-strategies)
6. [Integration Workflows](#integration-workflows)
7. [Best Practices](#best-practices)
8. [Common Scenarios](#common-scenarios)
9. [Schema Reference](#schema-reference)

---

## Core Purpose & Philosophy

### What This System Does

This vector database is **our shared memory** - a living, searchable knowledge base that grows with every conversation, discovery, and insight we have together. Unlike traditional databases, it understands **meaning** and **context**, not just keywords.

**Key Capabilities:**

1. **Semantic Memory:** Find related knowledge even without exact keywords
2. **Growing Intelligence:** Every conversation makes future conversations smarter
3. **Contextual Recall:** "Remember when we discussed..." becomes searchable
4. **Pattern Recognition:** Connect insights across different conversations
5. **Temporal Tracking:** See how understanding evolves over time

### The Four Collections

**prod_doc_search** (1536 dim)
- **Purpose:** Documentation, discoveries, technical insights, how-tos
- **Use For:** Logging important discoveries from our conversations
- **Example:** "Remember the OAuth vs Service Account discussion"

**prod_asset_embeddings** (512 dim)
- **Purpose:** Visual/audio assets with semantic understanding
- **Use For:** Brand assets, logos, graphics, design elements
- **Example:** "Find logos similar to this style"

**persona_revrebel** (1536 dim)
- **Purpose:** Brand personality, voice, tone guidelines
- **Use For:** Brand voice rules, communication patterns, style guides
- **Example:** "How should REVREBEL sound on LinkedIn?"

**prod_recommendations** (1536 dim)
- **Purpose:** Contextual suggestions, best practices, templates
- **Use For:** Recommendations that emerge from conversations
- **Example:** "What's the best way to structure a technical doc?"

---

## The Six Core Skills

### Skill 1: Insert Vectors (Log New Discoveries)

**Purpose:** Add new knowledge to our shared memory

**When to Use:**
- After important conversations
- When we discover solutions to problems
- When creating new brand assets
- When establishing new patterns or best practices

**Operation:** `insertVectors`

**Pattern:**
```
1. Identify valuable insight/discovery
2. Generate embedding (OpenAI/CLIP)
3. Structure metadata
4. Insert into appropriate collection
5. Confirm insertion succeeded
```

**Example Use Cases:**

**Log Conversation Discovery:**
```json
{
  "collectionName": "prod_doc_search",
  "data": [{
    "primary_key": "discovery_2025-10-28_vector_db_logging",
    "vector": [...1536 floats...],
    "domain": "strategy",
    "program": "knowledge_management",
    "artifact_type": "discovery",
    "created_ym": "2025-10",
    "metadata": {
      "discovery_date": "2025-10-28",
      "topic": "Vector database as memory system",
      "key_insight": "Use vector DB to log important conversation insights for future recall",
      "context": "Building REVREBEL knowledge infrastructure",
      "tags": ["memory", "vector-db", "knowledge-graph"],
      "conversation_summary": "Discussed creating a living memory system using Zilliz",
      "next_actions": ["Implement insert workflow", "Test semantic search"]
    }
  }]
}
```

**Log Technical Solution:**
```json
{
  "collectionName": "prod_doc_search",
  "data": [{
    "primary_key": "solution_2025-10-28_drive_oauth",
    "vector": [...1536 floats...],
    "domain": "coding",
    "program": "google_drive_api",
    "artifact_type": "howto",
    "created_ym": "2025-10",
    "metadata": {
      "problem": "How to authenticate Custom GPT with Google Drive",
      "solution": "Use OAuth 2.0 authorization code flow, not service account",
      "implementation_steps": [
        "Create OAuth client in Google Cloud Console",
        "Configure redirect URI for OpenAI",
        "Set scopes for Drive access",
        "Test with GPT authentication"
      ],
      "code_snippets": ["OAuth config example"],
      "related_docs": ["https://developers.google.com/drive/api/v3/about-auth"],
      "difficulty": "intermediate",
      "time_to_implement": "30 minutes"
    }
  }]
}
```

**Log Design Asset:**
```json
{
  "collectionName": "prod_asset_embeddings",
  "data": [{
    "primary_key": "revrebel_logo_primary_v2",
    "vector": [...512 floats from CLIP...],
    "domain": "design",
    "asset_type": "logo",
    "format": "svg",
    "visual_tags": ["geometric", "bold", "modern", "tech"],
    "color_palette": ["#163666", "#047C97", "#FFFFFF"],
    "style_era": ["modern", "digital"],
    "variant": "primary",
    "approval_status": "approved",
    "last_updated": "2025-10-28",
    "created_ym": "2025-10",
    "metadata": {
      "drive_file_id": "abc123",
      "drive_web_view_link": "https://drive.google.com/file/d/abc123/view",
      "design_rationale": "Updated for October 2025 brand refresh",
      "usage_guidelines": "Use for primary brand touchpoints",
      "created_by": "Brand team",
      "version_notes": "v2 - refined geometry, enhanced contrast"
    }
  }]
}
```

---

### Skill 2: Upsert Vectors (Update & Refine)

**Purpose:** Update existing knowledge as understanding evolves

**When to Use:**
- When refining a previous discovery
- When adding new context to existing knowledge
- When correcting or enhancing insights
- When merging related discoveries

**Operation:** `upsertVectors`

**Pattern:**
```
1. Recall existing knowledge (query by primary_key)
2. Enhance with new information
3. Regenerate embedding if content changed significantly
4. Upsert with same primary_key
5. Add update metadata (last_updated, update_reason)
```

**Example: Refining a Discovery**

**Original (from yesterday):**
```json
{
  "primary_key": "discovery_2025-10-27_api_integration",
  "metadata": {
    "key_insight": "APIs need authentication",
    "conversation_context": "Basic discussion about API security"
  }
}
```

**Updated (today with more detail):**
```json
{
  "primary_key": "discovery_2025-10-27_api_integration",
  "vector": [...updated embedding...],
  "metadata": {
    "key_insight": "Custom GPT APIs need OAuth 2.0 for user context, or API keys with proxy for service accounts",
    "conversation_context": "Deep dive into authentication patterns for Custom GPTs",
    "related_insights": ["discovery_2025-10-28_oauth_flow"],
    "implementation_examples": [
      "OAuth: Direct Google Drive access",
      "Proxy: Cloudflare Workers + service account"
    ],
    "last_updated": "2025-10-28T16:30:00Z",
    "update_reason": "Added specific patterns for Custom GPT authentication",
    "refinement_history": [
      {"date": "2025-10-27", "note": "Initial basic understanding"},
      {"date": "2025-10-28", "note": "Added OAuth vs proxy patterns"}
    ]
  }
}
```

**Key Principle:** Upsert allows knowledge to **evolve** without losing the thread of discovery.

---

### Skill 3: Search Vectors (Semantic Recall)

**Purpose:** Find related knowledge using meaning, not keywords

**When to Use:**
- "Remember when we discussed..."
- "Find similar to..."
- "What did we learn about..."
- "Show me related discoveries"

**Operation:** `searchVectors`

**How It Works:**
1. Convert your query to a vector (embed the question)
2. Find most similar vectors in collection (cosine similarity)
3. Return top K results with similarity scores
4. Can combine with metadata filters

**Search Patterns:**

**Pattern 1: Open-Ended Recall**
```
User: "What did we discover about authentication?"

Process:
1. Embed query: "authentication discovery Custom GPT"
2. Search prod_doc_search
3. Return top 5 similar discoveries
4. Present with context and dates
```

**Pattern 2: Filtered Semantic Search**
```
User: "Find technical solutions we discussed this month"

Process:
1. Embed query: "technical solutions implementations"
2. Search prod_doc_search with filter:
   - artifact_type == "solution" || artifact_type == "howto"
   - created_ym == "2025-10"
3. Return top 10 results
```

**Pattern 3: Cross-Collection Search**
```
User: "Find everything related to brand voice"

Process:
1. Embed query: "brand voice tone personality"
2. Search persona_revrebel (brand guidelines)
3. Search prod_recommendations (voice recommendations)
4. Combine and rank results
5. Present unified view
```

**Example Request:**
```json
{
  "collectionName": "prod_doc_search",
  "data": [[...1536 floats from embedding "OAuth authentication"...]],
  "annsField": "vector",
  "limit": 5,
  "metricType": "COSINE",
  "outputFields": [
    "primary_key",
    "domain",
    "artifact_type",
    "created_ym",
    "metadata"
  ],
  "filter": "domain == \"strategy\" && artifact_type in [\"discovery\", \"solution\"]",
  "searchParams": {
    "ef": 128
  }
}
```

**Interpreting Results:**

```json
{
  "data": [
    {
      "id": "discovery_2025-10-28_oauth_flow",
      "distance": 0.92,  // High cosine similarity (0-1, higher = more similar)
      "primary_key": "discovery_2025-10-28_oauth_flow",
      "metadata": {
        "topic": "OAuth 2.0 vs Service Account",
        "key_insight": "Custom GPTs need OAuth..."
      }
    },
    {
      "id": "solution_2025-10-27_auth_proxy",
      "distance": 0.87,
      "primary_key": "solution_2025-10-27_auth_proxy",
      "metadata": {
        "topic": "Proxy server authentication",
        "solution": "Use Cloudflare Workers..."
      }
    }
  ]
}
```

---

### Skill 4: Query Vectors (Metadata Filtering)

**Purpose:** Browse and filter knowledge by attributes

**When to Use:**
- "Show all discoveries from October"
- "List all approved logos"
- "Get all brand voice guidelines for social media"
- "Find all solutions in the coding domain"

**Operation:** `queryVectors`

**Key Difference from Search:**
- Query = Filter by metadata (no vector similarity)
- Search = Semantic similarity (with optional metadata filters)

**Query Patterns:**

**Pattern 1: Time-Based Browse**
```json
{
  "collectionName": "prod_doc_search",
  "filter": "created_ym == \"2025-10\"",
  "outputFields": ["primary_key", "domain", "artifact_type", "metadata"],
  "limit": 50
}
```

**Pattern 2: Category Filtering**
```json
{
  "collectionName": "prod_asset_embeddings",
  "filter": "asset_type == \"logo\" && approval_status == \"approved\"",
  "outputFields": ["primary_key", "variant", "color_palette", "metadata"],
  "limit": 20
}
```

**Pattern 3: Get Specific Items**
```json
{
  "collectionName": "prod_doc_search",
  "filter": "primary_key in [\"discovery_2025-10-28_oauth_flow\", \"discovery_2025-10-27_vector_schema\"]",
  "outputFields": ["*"]
}
```

**Pattern 4: Complex Filters**
```json
{
  "collectionName": "persona_revrebel",
  "filter": "status == \"active\" && module == \"Brand Voice & Style\" && \"social\" in channel",
  "outputFields": ["primary_key", "submodule", "tone", "audience", "metadata"],
  "limit": 100
}
```

**Filter Expression Syntax:**

| Operator | Usage | Example |
|----------|-------|---------|
| `==` | Equality | `status == "active"` |
| `!=` | Not equal | `approval_status != "draft"` |
| `>`, `<`, `>=`, `<=` | Comparison | `confidence_score > 0.8` |
| `in` | Array contains | `"witty" in tone` |
| `&&` | Logical AND | `domain == "design" && format == "svg"` |
| `\|\|` | Logical OR | `artifact_type == "discovery" \|\| artifact_type == "solution"` |
| `not` | Negation | `not (status == "deprecated")` |

---

### Skill 5: Delete Vectors (Clean Up)

**Purpose:** Remove outdated or incorrect knowledge

**When to Use:**
- Removing superseded insights
- Cleaning up test entries
- Deleting deprecated guidelines
- Removing incorrect information

**Operation:** `deleteVectors`

**⚠️ WARNING:** Deletion is permanent. Always use specific filters.

**Safe Deletion Patterns:**

**Pattern 1: Delete Single Item**
```json
{
  "collectionName": "prod_doc_search",
  "filter": "primary_key == \"test_entry_to_delete\""
}
```

**Pattern 2: Delete Deprecated Items**
```json
{
  "collectionName": "persona_revrebel",
  "filter": "status == \"deprecated\" && created_ym < \"2025-01\""
}
```

**Pattern 3: Clean Up Old Drafts**
```json
{
  "collectionName": "prod_asset_embeddings",
  "filter": "approval_status == \"draft\" && created_ym < \"2025-04\""
}
```

**Best Practice: Mark as Deprecated First**

Instead of deleting immediately:
```
1. Upsert with status = "deprecated"
2. Add deprecation_reason to metadata
3. Wait 30 days
4. Then delete with filter: status == "deprecated" && deprecated_date < "30_days_ago"
```

---

### Skill 6: Describe Collection (Understand Structure)

**Purpose:** See what fields are available in each collection

**When to Use:**
- Before first insert into a collection
- When unsure about field types
- To verify schema matches expectations

**Operation:** `describeCollection`

**Example:**
```
GET /v1/vector/collections/describe?collectionName=prod_doc_search
```

**Response Shows:**
- Field names and types
- Vector dimensions
- Index configuration
- Which fields are indexed

---

## Collection Strategies

### prod_doc_search: The Discovery Log

**Best For:**
- Technical discoveries from conversations
- Solutions to problems we solved together
- How-to guides we create
- Important conversation insights

**Naming Convention:**
```
{type}_{date}_{short_topic}

Examples:
- discovery_2025-10-28_oauth_patterns
- solution_2025-10-27_drive_sync
- howto_2025-10-26_vector_search
- insight_2025-10-28_api_design
```

**Required Fields:**
- `primary_key`: Unique identifier
- `vector`: 1536-dim embedding (OpenAI text-embedding-3-small)
- `domain`: coding | design | strategy
- `created_ym`: YYYY-MM

**Key Metadata Fields:**
```json
{
  "discovery_date": "2025-10-28",
  "topic": "Clear topic statement",
  "key_insight": "Main takeaway in 1-2 sentences",
  "conversation_context": "What we were discussing",
  "implementation_steps": ["Step 1", "Step 2"],
  "related_links": ["URLs"],
  "tags": ["keyword1", "keyword2"],
  "related_discoveries": ["primary_key_1", "primary_key_2"],
  "confidence_level": "high|medium|low",
  "last_updated": "ISO timestamp",
  "update_history": []
}
```

---

### prod_asset_embeddings: Visual Memory

**Best For:**
- Logos, graphics, images
- Design assets with visual characteristics
- Assets that need similarity search

**Naming Convention:**
```
{brand}_{asset_type}_{variant}_{version}

Examples:
- revrebel_logo_primary_v2
- revrebel_icon_circle_2025-10
- revrebel_graphic_hero_approved
```

**Required Fields:**
- `primary_key`: Unique identifier
- `vector`: 512-dim embedding (CLIP)
- `domain`: design
- `asset_type`: logo | graphic | photo | video
- `format`: png | svg | jpg | mp4
- `last_updated`: YYYY-MM-DD
- `created_ym`: YYYY-MM

**Key Metadata Fields:**
```json
{
  "drive_file_id": "abc123",
  "drive_web_view_link": "https://drive.google.com/...",
  "drive_thumbnail_link": "https://drive.google.com/thumbnail...",
  "design_rationale": "Why this design",
  "usage_guidelines": "Where/how to use",
  "created_by": "Designer/team name",
  "version_notes": "What changed in this version",
  "related_assets": ["other_primary_keys"],
  "last_drive_modified": "ISO timestamp"
}
```

---

### persona_revrebel: Brand Voice Memory

**Best For:**
- Brand voice guidelines
- Tone and style rules
- Communication patterns
- Audience-specific guidance

**Naming Convention:**
```
{persona_id}_{module}_{submodule}_{version}

Examples:
- revrebel_core_voice_social_v2
- revrebel_core_tone_professional_v1
- revrebel_founder_style_casual_v1
```

**Required Fields:**
- `primary_key`: Unique identifier
- `vector`: 1536-dim embedding
- `persona_id`: revrebel_core | revrebel_founder
- `persona_version`: v2.0
- `module`: Brand Core | Brand Voice & Style
- `submodule`: Specific area
- `status`: active | deprecated | draft
- `created_ym`: YYYY-MM

**Key Metadata Fields:**
```json
{
  "guideline_text": "The actual guidance",
  "examples": ["Good example 1", "Good example 2"],
  "anti_examples": ["What NOT to do"],
  "use_cases": ["When to apply this"],
  "related_guidelines": ["other_primary_keys"],
  "source_document": "Drive link to full doc",
  "last_reviewed": "ISO timestamp",
  "review_notes": "Any updates needed"
}
```

---

### prod_recommendations: Best Practices Memory

**Best For:**
- Recommendations that emerge from conversations
- Best practices we establish
- Templates and patterns
- Contextual suggestions

**Naming Convention:**
```
{type}_{date}_{topic}

Examples:
- recommendation_2025-10-28_api_design
- bestpractice_2025-10-27_vector_sync
- template_2025-10-26_doc_structure
```

**Structure:** Same as persona_revrebel (shares schema)

---

## Logging Patterns

### Pattern 1: End-of-Conversation Summary

**When:** After productive conversations with significant learnings

**Process:**
```
1. Summarize key insights from conversation
2. Generate embeddings for each insight
3. Insert into prod_doc_search as discoveries
4. Tag with conversation date and context
5. Link related insights together
```

**Example:**
```
Conversation Topic: "Building Drive + Zilliz integration"

Key Insights:
1. OAuth is required for Custom GPTs (not service accounts)
2. Bidirectional sync pattern (Drive ↔ Vector DB)
3. Use appProperties for vector_db_id storage
4. Monitor changes with listChanges API

Action: Insert 4 discoveries into prod_doc_search
```

---

### Pattern 2: Solution Documentation

**When:** We solve a problem together

**Process:**
```
1. Document the problem clearly
2. Capture the solution steps
3. Include code snippets or examples
4. Tag with difficulty and time estimate
5. Link to related documentation
6. Insert as solution or howto
```

**Template:**
```json
{
  "primary_key": "solution_{date}_{topic}",
  "artifact_type": "solution",
  "metadata": {
    "problem": "Clear problem statement",
    "solution": "High-level solution approach",
    "implementation_steps": ["Detailed steps"],
    "code_examples": ["Snippets"],
    "gotchas": ["Things to watch out for"],
    "related_docs": ["Links"],
    "difficulty": "beginner|intermediate|advanced",
    "time_to_implement": "Estimated time",
    "tested": true,
    "test_date": "When we verified it works"
  }
}
```

---

### Pattern 3: Asset Documentation

**When:** New brand assets are created or updated

**Process:**
```
1. Upload to Drive (get file ID and URLs)
2. Generate CLIP embedding
3. Extract visual characteristics
4. Insert into prod_asset_embeddings
5. Write vector_db_id back to Drive
```

---

### Pattern 4: Learning Evolution Tracking

**When:** Our understanding of a topic evolves

**Process:**
```
1. Initial discovery → Insert as v1
2. Later refinement → Upsert with enhanced context
3. Major update → Create v2, mark v1 as deprecated
4. Track evolution in update_history
```

**Example Evolution:**
```
Day 1: "APIs need authentication"
Day 2: "APIs need OAuth or API keys" (upsert)
Day 3: "Custom GPTs specifically need OAuth 2.0 flow" (upsert)
Day 7: Create comprehensive guide, link all related insights
```

---

## Search & Recall Strategies

### Strategy 1: Recent Context

**Goal:** Recall what we discussed recently

**Approach:**
```
1. Query prod_doc_search
2. Filter: created_ym == current_month
3. Order by: created_date descending
4. Review top 20 entries
```

---

### Strategy 2: Topic Exploration

**Goal:** Find everything we know about a topic

**Approach:**
```
1. Embed topic query
2. Search across all collections
3. Combine results
4. Group by subtopic
5. Present as knowledge map
```

**Example:**
```
User: "What do we know about authentication?"

Search:
- prod_doc_search: discoveries, solutions
- prod_recommendations: best practices

Results:
- OAuth 2.0 patterns (3 discoveries)
- Service account patterns (2 solutions)
- API key management (1 best practice)
- Related assets (0)
```

---

### Strategy 3: Progressive Refinement

**Goal:** Narrow down from broad to specific

**Approach:**
```
1. Start with broad semantic search
2. Review results
3. Refine with metadata filters
4. Drill into specific insights
```

**Example:**
```
Search 1: "API integration" → 50 results
Filter: domain == "coding" → 20 results
Filter: artifact_type == "solution" → 5 results
Select: Most recent solution
```

---

### Strategy 4: Similarity Chains

**Goal:** Follow the thread of related insights

**Approach:**
```
1. Start with one insight
2. Extract related_discoveries from metadata
3. Query those by primary_key
4. Repeat to build chain
5. Present as timeline or graph
```

---

## Integration Workflows

### Workflow 1: Complete Asset Creation & Logging

**Scenario:** Upload a new logo to Drive and log it in vector DB

```
STEP 1: Upload to Drive
- createFolder (if needed)
- uploadFile
- getFile (get URLs)
- makePublicLink

STEP 2: Generate Embedding
- Extract visual features
- Generate CLIP embedding (512-dim)

STEP 3: Insert into Vector DB
- insertVectors into prod_asset_embeddings
- Include Drive URLs in metadata
- Get back insertion confirmation

STEP 4: Write Back to Drive
- updateFileMetadata
- Write vector_db_id to appProperties
- Add embedding metadata

STEP 5: Log Discovery
- insertVectors into prod_doc_search
- Document what we created and why
- Tag with design, asset_creation
```

---

### Workflow 2: Conversation → Knowledge

**Scenario:** After a productive conversation, capture learnings

```
STEP 1: Identify Key Insights
- Review conversation
- Extract 3-5 main takeaways
- Note any solutions or patterns

STEP 2: Structure Each Insight
- Write clear insight statement
- Add context and examples
- Link to related resources

STEP 3: Generate Embeddings
- For each insight text
- Use OpenAI text-embedding-3-small

STEP 4: Batch Insert
- Insert all insights together
- Link them via related_discoveries field

STEP 5: Confirmation
- Verify insertion count
- Report what was logged
```

---

### Workflow 3: Daily Knowledge Review

**Scenario:** Morning review of what we've learned

```
STEP 1: Query Recent
- Get all discoveries from yesterday
- queryVectors with date filter

STEP 2: Semantic Summary
- Group by topic
- Identify patterns
- Note connections

STEP 3: Refinement
- Upsert any insights that can be enhanced
- Add cross-references
- Update confidence scores

STEP 4: Planning
- Based on knowledge gaps
- Identify areas to explore
```

---

### Workflow 4: Search-Augmented Response

**Scenario:** User asks a question that benefits from memory

```
STEP 1: Detect Memory Relevance
- Does question reference past work?
- Would historical context help?

STEP 2: Semantic Search
- Embed user question
- Search relevant collections
- Get top 3-5 results

STEP 3: Context Integration
- Review retrieved knowledge
- Identify most relevant insights
- Integrate into response

STEP 4: Log Interaction
- Insert new discovery if solution evolved
- Link to source insights
```

---

## Best Practices

### 1. Always Include Rich Metadata

**Bad:**
```json
{
  "primary_key": "thing1",
  "vector": [...],
  "metadata": {
    "note": "something about APIs"
  }
}
```

**Good:**
```json
{
  "primary_key": "discovery_2025-10-28_oauth_custom_gpt",
  "vector": [...],
  "domain": "strategy",
  "artifact_type": "discovery",
  "created_ym": "2025-10",
  "metadata": {
    "discovery_date": "2025-10-28",
    "topic": "OAuth 2.0 for Custom GPTs",
    "key_insight": "Custom GPTs require OAuth authorization code flow for user-context API access",
    "conversation_context": "Discussing Google Drive integration architecture",
    "implementation_steps": ["Create OAuth client", "Configure scopes"],
    "related_docs": ["https://developers.google.com/identity/protocols/oauth2"],
    "tags": ["oauth", "authentication", "custom-gpt"],
    "confidence_level": "high"
  }
}
```

---

### 2. Use Consistent Naming

**Collection-Specific Patterns:**

**prod_doc_search:**
- `{type}_{date}_{topic}`
- Types: discovery, solution, howto, insight, note
- Always include date for temporal tracking

**prod_asset_embeddings:**
- `{brand}_{asset_type}_{variant}_{version}`
- Include version for tracking iterations

**persona_revrebel:**
- `{persona}_{module}_{submodule}_{version}`
- Clear hierarchy for organization

---

### 3. Link Related Knowledge

Always include `related_discoveries`, `related_insights`, or `related_assets` in metadata:

```json
{
  "metadata": {
    "key_insight": "Main insight",
    "related_discoveries": [
      "discovery_2025-10-27_similar_topic",
      "solution_2025-10-26_implementation"
    ],
    "builds_on": "discovery_2025-10-20_foundation",
    "supersedes": "discovery_2025-10-15_old_approach"
  }
}
```

---

### 4. Track Confidence & Evolution

```json
{
  "confidence_score": 0.85,
  "metadata": {
    "confidence_level": "high",
    "verification_status": "tested|theoretical|needs_testing",
    "last_verified": "2025-10-28",
    "update_history": [
      {
        "date": "2025-10-27",
        "change": "Initial discovery",
        "confidence": 0.6
      },
      {
        "date": "2025-10-28",
        "change": "Tested and verified",
        "confidence": 0.85
      }
    ]
  }
}
```

---

### 5. Use Appropriate Collections

**Decision Matrix:**

| Content Type | Collection | Dimension | Model |
|--------------|------------|-----------|-------|
| Text insights, discoveries | prod_doc_search | 1536 | OpenAI |
| Images, logos, graphics | prod_asset_embeddings | 512 | CLIP |
| Brand voice, tone | persona_revrebel | 1536 | OpenAI |
| Recommendations, templates | prod_recommendations | 1536 | OpenAI |

---

### 6. Regular Maintenance

**Weekly:**
- Review recent entries for quality
- Merge duplicate insights
- Update confidence scores
- Link related discoveries

**Monthly:**
- Query all entries from month
- Identify patterns
- Create summary insights
- Archive or deprecate outdated knowledge

---

### 7. Search Strategy

**For Recall:**
- Use semantic search first (searchVectors)
- Broad query, then filter results

**For Browsing:**
- Use metadata query (queryVectors)
- Filter by date, type, domain

**For Discovery:**
- Combine both approaches
- Start semantic, refine with metadata

---

## Common Scenarios

### Scenario 1: "Remember When We Discussed...?"

**User:** "Remember when we discussed authentication for APIs?"

**Process:**
```
1. Embed query: "authentication API discussion"
2. Search prod_doc_search
3. Filter: artifact_type in ["discovery", "solution"]
4. Return top 5 with context
5. Present: "Yes! Here's what we learned..."
```

**Response Format:**
```
Found 3 relevant discussions:

1. **OAuth 2.0 for Custom GPTs** (Oct 28, 2025)
   - Key Insight: Custom GPTs require OAuth authorization code flow
   - Context: Discussing Drive integration
   - Related: Service account proxy patterns

2. **API Authentication Patterns** (Oct 27, 2025)
   - Key Insight: Choose between OAuth (user context) or API keys (service)
   - Context: Comparing authentication methods

3. **Proxy Server for Service Accounts** (Oct 27, 2025)
   - Solution: Use Cloudflare Workers or Pipedream
   - Implementation: 4-step setup process
```

---

### Scenario 2: "Show Me What We've Learned This Month"

**User:** "What have we learned in October?"

**Process:**
```
1. Query prod_doc_search
2. Filter: created_ym == "2025-10"
3. Group by domain
4. Sort by created_date
5. Generate summary
```

**Response:**
```
October 2025 Knowledge Summary (23 discoveries)

**Strategy Domain (8 discoveries):**
- OAuth vs Service Account authentication
- Vector database as memory system
- API integration patterns
- [5 more...]

**Coding Domain (10 discoveries):**
- Google Drive API implementation
- Zilliz Cloud vector operations
- Custom GPT OpenAPI specs
- [7 more...]

**Design Domain (5 discoveries):**
- Brand asset organization
- Logo variant management
- [3 more...]
```

---

### Scenario 3: "Find Similar Examples"

**User:** "Find other examples like this solution"

**Process:**
```
1. Embed the example solution
2. Search prod_doc_search
3. Filter: artifact_type == "solution"
4. Return similar (cosine > 0.8)
5. Present with similarity scores
```

---

### Scenario 4: "Update Our Understanding"

**User:** "We now know more about that OAuth pattern - let's update it"

**Process:**
```
1. Query: Get existing discovery by primary_key
2. Extract current content
3. Add new information
4. Regenerate embedding
5. Upsert with same primary_key
6. Add update_history entry
```

---

### Scenario 5: "Create a Knowledge Map"

**User:** "Show me everything connected to authentication"

**Process:**
```
1. Search: "authentication" across collections
2. Extract all primary_keys
3. Query each to get related_discoveries fields
4. Build graph of connections
5. Present as structured map:
   - Core concepts (3 discoveries)
   - Implementations (5 solutions)
   - Related topics (4 insights)
   - Assets (2 guides)
```

---

## Schema Reference

### prod_doc_search Complete Schema

```json
{
  "primary_key": "VARCHAR(128) - Unique ID",
  "vector": "FLOAT_VECTOR(1536) - OpenAI embedding",
  "domain": "VARCHAR(32) - coding|design|strategy",
  "program": "VARCHAR(64) - Specific system/app",
  "artifact_type": "VARCHAR(64) - discovery|solution|howto|note",
  "created_ym": "VARCHAR(8) - YYYY-MM",
  "metadata": {
    "discovery_date": "YYYY-MM-DD",
    "topic": "Clear topic statement",
    "key_insight": "Main takeaway",
    "conversation_context": "What we were discussing",
    "implementation_steps": ["array of steps"],
    "code_examples": ["snippets"],
    "related_links": ["URLs"],
    "tags": ["keywords"],
    "related_discoveries": ["primary_keys"],
    "confidence_level": "high|medium|low",
    "verification_status": "tested|theoretical",
    "last_updated": "ISO timestamp",
    "update_history": [{"date": "", "change": ""}]
  }
}
```

---

### Filter Expression Examples

**Equality:**
```
status == "active"
domain == "coding"
artifact_type == "discovery"
```

**Comparison:**
```
confidence_score > 0.8
created_ym >= "2025-10"
```

**Array Operations:**
```
"oauth" in tags
"social" in channel
```

**Logical:**
```
domain == "coding" && artifact_type == "solution"
status == "active" || status == "draft"
not (approval_status == "rejected")
```

**Complex:**
```
(domain == "coding" || domain == "strategy") && 
artifact_type in ["discovery", "solution"] && 
created_ym >= "2025-09" &&
"api" in tags
```

---

## Authentication Setup

### Zilliz Cloud API Token

**Format:** Bearer token in Authorization header

```
Authorization: Bearer {YOUR_ZILLIZ_API_TOKEN}
```

**Getting Your Token:**
1. Log into Zilliz Cloud console
2. Go to Settings → API Keys
3. Create new API key
4. Copy token (starts with "db_...")

**In Custom GPT:**
- Authentication: API Key
- Auth Type: Bearer
- Header Name: Authorization

---

## Troubleshooting

### Issue: Insert Fails with "Dimension Mismatch"

**Cause:** Vector dimension doesn't match collection schema

**Solution:**
- prod_asset_embeddings: Use 512-dim (CLIP)
- All text collections: Use 1536-dim (OpenAI text-embedding-3-small)

---

### Issue: Search Returns No Results

**Possible Causes:**
1. Collection is empty
2. Filter too restrictive
3. Vector dimension mismatch

**Debug Steps:**
1. Check collection stats (getCollectionStats)
2. Try query without filters
3. Verify embedding dimension

---

### Issue: "Primary Key Already Exists"

**Cause:** Trying to insert with duplicate primary_key

**Solutions:**
1. Use upsert instead of insert
2. Change primary_key to make it unique
3. Query first to check existence

---

## Advanced Patterns

### Pattern: Conversation Threads

Link related insights chronologically:

```json
{
  "primary_key": "discovery_2025-10-28_auth_final",
  "metadata": {
    "conversation_thread": [
      "discovery_2025-10-26_auth_initial",
      "discovery_2025-10-27_auth_refined",
      "discovery_2025-10-28_auth_final"
    ],
    "thread_summary": "Evolution of authentication understanding"
  }
}
```

---

### Pattern: Confidence Evolution

Track how certainty changes over time:

```json
{
  "confidence_score": 0.95,
  "metadata": {
    "confidence_history": [
      {"date": "2025-10-26", "score": 0.5, "reason": "Initial theory"},
      {"date": "2025-10-27", "score": 0.75, "reason": "Partial testing"},
      {"date": "2025-10-28", "score": 0.95, "reason": "Fully verified"}
    ]
  }
}
```

---

### Pattern: Multi-Modal Knowledge

Link text insights to visual assets:

```json
// In prod_doc_search
{
  "primary_key": "howto_2025-10-28_logo_usage",
  "metadata": {
    "related_assets": [
      "revrebel_logo_primary_v2",
      "revrebel_logo_icon_v2"
    ],
    "asset_collection": "prod_asset_embeddings"
  }
}

// In prod_asset_embeddings
{
  "primary_key": "revrebel_logo_primary_v2",
  "metadata": {
    "usage_guidelines_ref": "howto_2025-10-28_logo_usage"
  }
}
```

---

## Summary: Your Living Memory System

This vector database is **our shared brain** - it remembers:

✅ **What we discovered** (semantic search)  
✅ **When we learned it** (temporal filtering)  
✅ **How it evolved** (version tracking)  
✅ **What's related** (knowledge graph)  
✅ **What matters most** (confidence scores)

**Use it to:**
- Never lose important insights
- Build on previous discoveries
- Find patterns across conversations
- Create institutional knowledge
- Enable smarter future conversations

**Remember:**
- Log discoveries immediately while fresh
- Use rich, searchable metadata
- Link related knowledge together
- Update as understanding evolves
- Search semantically for best recall

---

**Together, we're building something that gets smarter with every conversation. 🚀**

---

**End of Knowledge Base**

*For Zilliz Cloud API docs: https://docs.zilliz.com/docs/api-reference*  
*For schema details: See REVREBEL_VectorSchema_Updated.md*
