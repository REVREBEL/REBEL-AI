# REVREBEL Zilliz MCP Server Setup Guide

**Version:** 1.0.0  
**Last Updated:** 2025-10-28

This MCP (Model Context Protocol) server enables **Claude Desktop** to interact directly with your Zilliz Cloud vector database - logging discoveries, searching knowledge, and maintaining your semantic memory system.

---

## 🎯 What This Does

With this MCP server, Claude can:

✅ **Log Discoveries** - Save important insights from conversations to vector DB  
✅ **Search Knowledge** - Use semantic search to recall past learnings  
✅ **Query Metadata** - Browse discoveries by date, type, domain  
✅ **Upsert Insights** - Update existing knowledge as understanding evolves  
✅ **Manage Collections** - Check stats, describe schemas, clean up data

**This gives Claude the same "memory" capabilities as your Custom GPT!**

---

## 📋 Prerequisites

- **Claude Desktop App** (Mac/Windows)
- **Python 3.10+** installed
- **Zilliz Cloud account** with API token
- Your Zilliz cluster endpoint

---

## 🚀 Installation

### Step 1: Install Dependencies

```bash
# Install MCP SDK and dependencies
pip install mcp httpx pydantic

# Or create a virtual environment (recommended)
python -m venv zilliz-mcp-env
source zilliz-mcp-env/bin/activate  # On Windows: zilliz-mcp-env\Scripts\activate
pip install mcp httpx pydantic
```

### Step 2: Set Up Server File

1. Download `revrebel_zilliz_mcp_server.py` to a permanent location
2. Recommended location: `~/mcp-servers/revrebel-zilliz/`

```bash
# Create directory
mkdir -p ~/mcp-servers/revrebel-zilliz/

# Move server file
mv revrebel_zilliz_mcp_server.py ~/mcp-servers/revrebel-zilliz/server.py

# Make executable
chmod +x ~/mcp-servers/revrebel-zilliz/server.py
```

### Step 3: Configure Environment Variables

Create a `.env` file in the same directory:

```bash
# ~/mcp-servers/revrebel-zilliz/.env

ZILLIZ_ENDPOINT=in03-YOUR_CLUSTER.api.gcp-us-west1.zillizcloud.com
ZILLIZ_TOKEN=db_YOUR_API_TOKEN_HERE
```

**Finding Your Credentials:**

1. **Zilliz Endpoint:**
   - Log into Zilliz Cloud console
   - Go to your cluster
   - Copy the endpoint (without `https://`)
   - Example: `in03-abc123.api.gcp-us-west1.zillizcloud.com`

2. **Zilliz Token:**
   - In Zilliz console: Settings → API Keys
   - Create new API key
   - Copy token (starts with `db_...`)

---

## ⚙️ Configure Claude Desktop

### Step 4: Update Claude Desktop Config

**On Mac:**
Edit `~/Library/Application Support/Claude/claude_desktop_config.json`

**On Windows:**
Edit `%APPDATA%\Claude\claude_desktop_config.json`

Add this configuration:

```json
{
  "mcpServers": {
    "revrebel-zilliz": {
      "command": "python",
      "args": [
        "/Users/YOUR_USERNAME/mcp-servers/revrebel-zilliz/server.py"
      ],
      "env": {
        "ZILLIZ_ENDPOINT": "in03-YOUR_CLUSTER.api.gcp-us-west1.zillizcloud.com",
        "ZILLIZ_TOKEN": "db_YOUR_API_TOKEN_HERE"
      }
    }
  }
}
```

**Important:** Replace:
- `/Users/YOUR_USERNAME/` with your actual path
- `YOUR_CLUSTER` with your Zilliz cluster ID
- `YOUR_API_TOKEN_HERE` with your actual API token

**Alternative: Using Virtual Environment:**

If you created a virtual environment, update the command:

```json
{
  "mcpServers": {
    "revrebel-zilliz": {
      "command": "/Users/YOUR_USERNAME/mcp-servers/revrebel-zilliz/zilliz-mcp-env/bin/python",
      "args": [
        "/Users/YOUR_USERNAME/mcp-servers/revrebel-zilliz/server.py"
      ],
      "env": {
        "ZILLIZ_ENDPOINT": "in03-YOUR_CLUSTER.api.gcp-us-west1.zillizcloud.com",
        "ZILLIZ_TOKEN": "db_YOUR_API_TOKEN_HERE"
      }
    }
  }
}
```

### Step 5: Restart Claude Desktop

1. Quit Claude Desktop completely
2. Reopen Claude Desktop
3. Look for the 🔨 (hammer) icon indicating MCP tools are available

---

## ✅ Verify Installation

Test that Claude can access your vector database:

**In Claude Desktop, try:**

```
Can you check the stats for the prod_doc_search collection?
```

**Expected Response:**
```
✅ Collection stats retrieved successfully
- Collection: prod_doc_search
- Entity count: X
- Status: Connected
```

If this works, you're all set! 🎉

---

## 🎮 Usage Examples

### Example 1: Log a Discovery

**You say:**
```
Let's log today's conversation about MCP servers. The key insight is that 
MCP servers enable Claude to have persistent memory by connecting to 
external services like vector databases.
```

**Claude will:**
1. Extract the key insight
2. Structure it with appropriate metadata
3. Call `insert_vectors` tool
4. Confirm: "✅ Logged discovery to prod_doc_search"

---

### Example 2: Recall Past Knowledge

**You say:**
```
What have we discussed about authentication in the past?
```

**Claude will:**
1. Embed your question
2. Call `search_vectors` with the embedding
3. Return: "Here's what we've learned about authentication..."
4. Show relevant discoveries with dates and context

---

### Example 3: Browse by Date

**You say:**
```
Show me all discoveries from October 2025
```

**Claude will:**
1. Call `query_vectors` with filter: `created_ym == "2025-10"`
2. List all discoveries with summaries
3. Organize by topic/domain

---

### Example 4: Update Understanding

**You say:**
```
We now know more about that OAuth pattern we discussed yesterday. 
Let's update it with the new information about proxy servers.
```

**Claude will:**
1. Search for the OAuth discovery
2. Extract the primary_key
3. Call `upsert_vectors` with enhanced content
4. Add update history metadata

---

### Example 5: Get Collection Overview

**You say:**
```
How much knowledge have we accumulated so far?
```

**Claude will:**
1. Call `get_collection_stats` for each collection
2. Report:
   - prod_doc_search: 47 discoveries
   - prod_asset_embeddings: 23 assets
   - persona_revrebel: 12 guidelines
   - Total: 82 entities

---

## 🛠️ Available Tools

Claude has access to these 8 MCP tools:

| Tool | Purpose | When to Use |
|------|---------|-------------|
| `insert_vectors` | Log new discoveries | After important conversations |
| `upsert_vectors` | Update existing knowledge | When refining insights |
| `search_vectors` | Semantic similarity search | "Remember when we discussed..." |
| `query_vectors` | Metadata filtering | "Show me all X from Y" |
| `delete_vectors` | Remove outdated data | Clean up deprecated entries |
| `get_collection_stats` | Collection statistics | Check database health |
| `describe_collection` | View schema details | Before first insert |
| `search_vectors` | Find related content | Discover patterns |

---

## 📊 Collection Guide

### prod_doc_search (Text - 1536 dim)
**Use for:** Discoveries, solutions, insights, technical notes

**Required Fields:**
- `primary_key`: Unique ID (e.g., `discovery_2025-10-28_topic`)
- `vector`: 1536-dimensional embedding (OpenAI)
- `domain`: coding | design | strategy
- `created_ym`: YYYY-MM format

**Example:**
```
"Log this discovery: MCP servers enable Claude to have persistent memory"

→ Claude creates:
{
  "primary_key": "discovery_2025-10-28_mcp_memory",
  "vector": [...1536 floats...],
  "domain": "coding",
  "artifact_type": "discovery",
  "created_ym": "2025-10",
  "dynamic_field": {
    "topic": "MCP server memory system",
    "key_insight": "MCP enables persistent memory via vector DB",
    "tags": ["mcp", "memory", "vector-db"]
  }
}
```

---

### prod_asset_embeddings (Visual - 512 dim)
**Use for:** Logos, graphics, images, visual assets

**Required Fields:**
- `primary_key`: Unique ID (e.g., `revrebel_logo_primary_v2`)
- `vector`: 512-dimensional embedding (CLIP)
- `domain`: design
- `asset_type`: logo | graphic | photo | video
- `format`: png | svg | jpg | mp4
- `created_ym`: YYYY-MM format

---

### persona_revrebel (Text - 1536 dim)
**Use for:** Brand voice, tone, personality guidelines

**Required Fields:**
- `primary_key`: Unique ID
- `vector`: 1536-dimensional embedding
- `persona_id`: revrebel_core | revrebel_founder
- `module`: Brand Core | Brand Voice & Style
- `status`: active | deprecated | draft
- `created_ym`: YYYY-MM format

---

### prod_recommendations (Text - 1536 dim)
**Use for:** Best practices, templates, recommendations

**Same schema as persona_revrebel**

---

## 🔍 Filter Expression Guide

When using `query_vectors` or `search_vectors` with filters:

### Basic Operators

```python
# Equality
"domain == 'coding'"
"status == 'active'"

# Inequality  
"approval_status != 'draft'"

# Comparison
"confidence_score > 0.8"
"created_ym >= '2025-10'"

# Array membership
"'oauth' in tags"
"'social' in channel"

# Logical operators
"domain == 'coding' && artifact_type == 'solution'"
"status == 'active' || status == 'draft'"
"not (status == 'deprecated')"

# Complex
"(domain == 'coding' || domain == 'strategy') && created_ym >= '2025-09'"
```

---

## 🐛 Troubleshooting

### Issue: MCP Server Not Appearing

**Symptoms:** No 🔨 icon in Claude Desktop

**Solutions:**
1. Check config file path is correct for your OS
2. Verify JSON syntax is valid (use JSONLint)
3. Restart Claude Desktop completely (Cmd+Q on Mac)
4. Check Console.app (Mac) or Event Viewer (Windows) for errors

---

### Issue: "Connection Failed" Error

**Symptoms:** Claude says it can't connect to Zilliz

**Solutions:**
1. Verify `ZILLIZ_ENDPOINT` doesn't include `https://`
2. Check `ZILLIZ_TOKEN` is correct and starts with `db_`
3. Test endpoint manually:
   ```bash
   curl -H "Authorization: Bearer YOUR_TOKEN" \
        https://YOUR_ENDPOINT/v1/vector/collections/stats?collectionName=prod_doc_search
   ```
4. Ensure your Zilliz cluster is running and accessible

---

### Issue: "Dimension Mismatch" Error

**Symptoms:** Insert fails with dimension error

**Solutions:**
- Text collections need 1536-dim vectors (OpenAI text-embedding-3-small)
- prod_asset_embeddings needs 512-dim vectors (CLIP)
- Verify you're using the correct embedding model

---

### Issue: Python Module Not Found

**Symptoms:** `ModuleNotFoundError: No module named 'mcp'`

**Solutions:**
1. Verify pip install succeeded: `pip list | grep mcp`
2. If using venv, ensure config points to venv Python
3. Try: `pip install --upgrade mcp httpx pydantic`

---

## 🔐 Security Best Practices

1. **Never commit credentials to git**
   - Add `.env` to `.gitignore`
   - Keep `claude_desktop_config.json` private

2. **Use environment-specific tokens**
   - Development token for testing
   - Production token for real data

3. **Limit token permissions**
   - Create read-only tokens for querying
   - Use write tokens only when needed

4. **Monitor usage**
   - Check Zilliz console for API usage
   - Review inserted data periodically

---

## 📚 Additional Resources

- **MCP Protocol Docs:** https://modelcontextprotocol.io
- **Zilliz Cloud Docs:** https://docs.zilliz.com
- **FastMCP Python SDK:** https://github.com/modelcontextprotocol/python-sdk
- **REVREBEL Vector Schema:** See `REVREBEL_VectorSchema_Updated.md`

---

## 🎉 You're All Set!

Claude now has persistent memory through your vector database. Every important conversation, discovery, and insight can be logged and recalled semantically.

**Next Steps:**

1. ✅ Test with: "Check collection stats"
2. ✅ Log something: "Remember this conversation about X"
3. ✅ Recall it later: "What did we discuss about X?"
4. ✅ Watch your knowledge base grow! 📈

**Together, we're building a smarter Claude with perfect memory. 🧠✨**

---

**Questions or Issues?**  
Refer to the knowledge base documents or check MCP protocol documentation.

**Last Updated:** 2025-10-28  
**Version:** 1.0.0
