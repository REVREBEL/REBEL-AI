# REVREBEL Zilliz MCP Server

**Give Claude Perfect Memory with Vector Database Integration**

A Model Context Protocol (MCP) server that enables Claude to interact with Zilliz Cloud vector database - logging discoveries, searching knowledge semantically, and maintaining a persistent memory system.

---

## 🎯 What This Does

This MCP server gives Claude the ability to:

- 💾 **Log Discoveries** - Save important insights from conversations
- 🔍 **Semantic Search** - Find related knowledge by meaning, not keywords
- 📊 **Query Knowledge** - Browse by date, type, or domain
- ♻️ **Update Insights** - Refine understanding as it evolves
- 🧹 **Manage Data** - Check stats, describe schemas, clean up

**Claude gets the same memory system as your Custom GPT!**

---

## 📦 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Claude Desktop

**Mac:** Edit `~/Library/Application Support/Claude/claude_desktop_config.json`

**Windows:** Edit `%APPDATA%\Claude\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "revrebel-zilliz": {
      "command": "python",
      "args": ["/path/to/revrebel_zilliz_mcp_server.py"],
      "env": {
        "ZILLIZ_ENDPOINT": "in03-YOUR_CLUSTER.api.gcp-us-west1.zillizcloud.com",
        "ZILLIZ_TOKEN": "db_YOUR_API_TOKEN"
      }
    }
  }
}
```

### 3. Restart Claude Desktop

Look for the 🔨 icon indicating MCP tools are available.

### 4. Test It!

```
"Check the stats for prod_doc_search collection"
```

---

## 🛠️ Available Tools

| Tool | Purpose |
|------|---------|
| `insert_vectors` | Log new discoveries and insights |
| `upsert_vectors` | Update existing knowledge |
| `search_vectors` | Semantic similarity search |
| `query_vectors` | Metadata-based filtering |
| `delete_vectors` | Remove outdated entries |
| `get_collection_stats` | Check database health |
| `describe_collection` | View collection schema |

---

## 💡 Usage Examples

### Log a Discovery

```
You: "Let's log this conversation about vector databases"

Claude: Uses insert_vectors to save:
- Key insights
- Context and metadata
- Timestamps and tags
- Links to related discoveries

Result: ✅ Logged to prod_doc_search
```

### Recall Knowledge

```
You: "What did we discuss about authentication?"

Claude: Uses search_vectors to find:
- Related conversations
- Similar insights
- Chronological evolution

Result: "Here's what we learned..."
```

### Browse by Date

```
You: "Show me all discoveries from October"

Claude: Uses query_vectors with filter:
filter='created_ym == "2025-10"'

Result: List of all October insights
```

---

## 📊 Collections

### prod_doc_search (Text - 1536 dim)
Discoveries, solutions, insights, technical notes

### prod_asset_embeddings (Visual - 512 dim)
Logos, graphics, images, visual assets

### persona_revrebel (Text - 1536 dim)
Brand voice, tone, personality guidelines

### prod_recommendations (Text - 1536 dim)
Best practices, templates, recommendations

---

## 🔐 Configuration

### Environment Variables

```bash
ZILLIZ_ENDPOINT=in03-YOUR_CLUSTER.api.gcp-us-west1.zillizcloud.com
ZILLIZ_TOKEN=db_YOUR_API_TOKEN_HERE
```

### Getting Credentials

1. **Zilliz Endpoint:**
   - Zilliz Cloud Console → Your Cluster
   - Copy endpoint (without `https://`)

2. **API Token:**
   - Settings → API Keys
   - Create new key
   - Copy token (starts with `db_`)

---

## 📚 Documentation

- **Setup Guide:** [REVREBEL_Zilliz_MCP_Setup_Guide.md](./REVREBEL_Zilliz_MCP_Setup_Guide.md)
- **Vector Schema:** [REVREBEL_VectorSchema_Updated.md](./REVREBEL_VectorSchema_Updated.md)
- **MCP Protocol:** https://modelcontextprotocol.io

---

## 🐛 Troubleshooting

### Server Not Appearing

- Verify config file path
- Check JSON syntax
- Restart Claude Desktop completely

### Connection Failed

- Verify endpoint doesn't include `https://`
- Check token starts with `db_`
- Test endpoint with curl

### Dimension Mismatch

- Text collections: 1536-dim (OpenAI)
- Asset collection: 512-dim (CLIP)

---

## 🚀 Architecture

```
Claude Desktop
     ↓ (MCP Protocol)
FastMCP Server (Python)
     ↓ (HTTPS)
Zilliz Cloud API
     ↓
Vector Database Collections
```

---

## 🎨 Features

✅ **Type-safe** - Pydantic models for all inputs  
✅ **Async** - Non-blocking I/O for performance  
✅ **Error handling** - Clear, actionable error messages  
✅ **Character limits** - Truncates large responses  
✅ **Filter support** - Complex metadata queries  
✅ **Multiple collections** - Organized by content type  
✅ **Comprehensive docs** - Detailed docstrings for every tool

---

## 📋 Requirements

- Python 3.10+
- Claude Desktop App
- Zilliz Cloud account
- Dependencies: `mcp`, `httpx`, `pydantic`

---

## 🤝 Integration with Custom GPT

This MCP server provides **parity** with the Custom GPT implementation:

| Feature | Custom GPT | Claude MCP | Status |
|---------|-----------|------------|--------|
| Insert vectors | ✅ | ✅ | Complete |
| Search semantically | ✅ | ✅ | Complete |
| Query metadata | ✅ | ✅ | Complete |
| Upsert vectors | ✅ | ✅ | Complete |
| Delete vectors | ✅ | ✅ | Complete |
| Collection stats | ✅ | ✅ | Complete |
| Schema description | ✅ | ✅ | Complete |

**Both systems can now log to the same vector database!**

---

## 🌟 Next Steps

1. ✅ Install and configure
2. ✅ Test basic operations
3. ✅ Log your first discovery
4. ✅ Search for knowledge
5. ✅ Watch your memory grow!

---

## 📝 License

See LICENSE.txt for complete terms.

---

## 🙏 Credits

Built for **REVREBEL** knowledge management system.

- **MCP Protocol:** Anthropic
- **Vector Database:** Zilliz Cloud (Managed Milvus)
- **Framework:** FastMCP (Python)

---

**Give Claude the gift of memory. Start logging discoveries today! 🧠✨**
