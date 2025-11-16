#!/bin/bash
# REVREBEL Zilliz MCP Server Quick Setup Script
# This script sets up the MCP server for Claude Desktop

set -e  # Exit on error

echo "🚀 REVREBEL Zilliz MCP Server Setup"
echo "===================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.10+ first."
    exit 1
fi

echo "✅ Python 3 found: $(python3 --version)"
echo ""

# Get installation directory
read -p "Enter installation directory (default: ~/mcp-servers/revrebel-zilliz): " INSTALL_DIR
INSTALL_DIR=${INSTALL_DIR:-~/mcp-servers/revrebel-zilliz}
INSTALL_DIR="${INSTALL_DIR/#\~/$HOME}"  # Expand ~

echo "📁 Installing to: $INSTALL_DIR"
echo ""

# Create directory
mkdir -p "$INSTALL_DIR"
cd "$INSTALL_DIR"

# Copy server file
if [ -f "revrebel_zilliz_mcp_server.py" ]; then
    echo "✅ Server file found"
else
    echo "❌ revrebel_zilliz_mcp_server.py not found in current directory"
    echo "Please run this script from the directory containing the server file"
    exit 1
fi

# Create virtual environment
echo "🔧 Creating virtual environment..."
python3 -m venv venv
source venv/bin/activate

# Install dependencies
echo "📦 Installing dependencies..."
pip install --upgrade pip
pip install mcp httpx pydantic

echo ""
echo "✅ Dependencies installed"
echo ""

# Get Zilliz credentials
echo "🔐 Zilliz Cloud Configuration"
echo "-----------------------------"
read -p "Enter your Zilliz endpoint (e.g., in03-abc123.api.gcp-us-west1.zillizcloud.com): " ZILLIZ_ENDPOINT
read -p "Enter your Zilliz API token (starts with db_): " ZILLIZ_TOKEN

# Determine config file path
if [[ "$OSTYPE" == "darwin"* ]]; then
    # macOS
    CONFIG_FILE="$HOME/Library/Application Support/Claude/claude_desktop_config.json"
elif [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    # Windows
    CONFIG_FILE="$APPDATA/Claude/claude_desktop_config.json"
else
    echo "⚠️  Unknown OS. Please configure manually."
    CONFIG_FILE=""
fi

# Generate config
if [ -n "$CONFIG_FILE" ]; then
    echo ""
    echo "📝 Configuration for Claude Desktop:"
    echo "File: $CONFIG_FILE"
    echo ""
    
    cat << EOF
{
  "mcpServers": {
    "revrebel-zilliz": {
      "command": "$INSTALL_DIR/venv/bin/python",
      "args": [
        "$INSTALL_DIR/revrebel_zilliz_mcp_server.py"
      ],
      "env": {
        "ZILLIZ_ENDPOINT": "$ZILLIZ_ENDPOINT",
        "ZILLIZ_TOKEN": "$ZILLIZ_TOKEN"
      }
    }
  }
}
EOF
    
    echo ""
    read -p "Would you like to automatically update claude_desktop_config.json? (y/n): " UPDATE_CONFIG
    
    if [[ "$UPDATE_CONFIG" == "y" || "$UPDATE_CONFIG" == "Y" ]]; then
        # Backup existing config
        if [ -f "$CONFIG_FILE" ]; then
            cp "$CONFIG_FILE" "$CONFIG_FILE.backup"
            echo "✅ Backed up existing config to $CONFIG_FILE.backup"
        fi
        
        # Create config directory if it doesn't exist
        mkdir -p "$(dirname "$CONFIG_FILE")"
        
        # Write new config
        cat > "$CONFIG_FILE" << EOF
{
  "mcpServers": {
    "revrebel-zilliz": {
      "command": "$INSTALL_DIR/venv/bin/python",
      "args": [
        "$INSTALL_DIR/revrebel_zilliz_mcp_server.py"
      ],
      "env": {
        "ZILLIZ_ENDPOINT": "$ZILLIZ_ENDPOINT",
        "ZILLIZ_TOKEN": "$ZILLIZ_TOKEN"
      }
    }
  }
}
EOF
        echo "✅ Configuration updated"
    else
        echo "⚠️  Please manually add the configuration shown above to $CONFIG_FILE"
    fi
fi

echo ""
echo "🎉 Setup Complete!"
echo "=================="
echo ""
echo "Next steps:"
echo "1. Restart Claude Desktop (Cmd+Q then reopen)"
echo "2. Look for the 🔨 icon indicating MCP tools are available"
echo "3. Test with: 'Check the stats for prod_doc_search collection'"
echo ""
echo "Installation directory: $INSTALL_DIR"
echo ""
echo "Happy memory building! 🧠✨"
