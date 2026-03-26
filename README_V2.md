# Relife Agent - V2: Playwright + LangGraph Approach

A minimal-API-key AI agent that automates browser interactions (emails, notes, etc.) using Playwright and LangGraph.

## 🎯 Key Features

- **Minimal Dependencies**: Only OpenAI API key needed (no Google OAuth, Spotify OAuth, etc.)
- **Browser Automation**: Uses Playwright to automate Gmail, Spotify, and web tasks
- **LangGraph Workflow**: State machine-based decision making and tool routing
- **Simple & Extensible**: Easy to add new Playwright-based tools

## 📋 Architecture

```
User Input
    ↓
Simple Parser / LLM Agent (LangGraph)
    ↓
Tool Router
    ├─ Playwright Email Tool
    ├─ Playwright Spotify Tool  
    ├─ Local Notes Tool
    └─ Other Local Tools
    ↓
Response Generator
```

## 🚀 Quick Start

### 1. Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Setup environment
cp .env.example .env

# Update .env with your credentials (Gmail/Spotify credentials, not API keys)
GMAIL_EMAIL=your_email@gmail.com
GMAIL_PASSWORD=your_password
SPOTIFY_EMAIL=your_spotify@email.com
SPOTIFY_PASSWORD=your_spotify_password
OPENAI_API_KEY=sk-your-key  # Only external API key needed
```

### 2. Run Demo

```bash
# Simple demo (no LLM API call)
python demo_simple.py

# Full agent with LangGraph (requires valid OpenAI key)
python main_v2.py
```

## 📁 Project Structure

```
relife-agent/
├── agent/
│   ├── simple_agent.py          # Simple regex-based agent (demo)
│   ├── langgraph_workflow.py    # Full LangGraph implementation
│   ├── core.py                  # Core agent class
│   └── [other components]
├── tools/
│   ├── gmail_playwright.py      # Gmail automation
│   ├── spotify_playwright.py    # Spotify automation (TODO)
│   ├── notes.py                 # Local notes storage
│   └── base.py                  # Base tool class
├── prompts/
│   └── planner_prompts.py       # LLM prompts
├── config/
│   └── settings.py              # Configuration management
├── .env                         # Environment variables
├── HLD_V2.txt                   # Architecture documentation
├── demo_simple.py               # Simple demo
└── main_v2.py                   # Full LangGraph demo
```

## 🔧 Supported Actions

### Email (Playwright)
- `send_email(to, subject, body)` - Send email via Gmail
- `search_emails(query)` - Search emails

### Notes (Local Storage)
- `create_note(title, content)` - Create local note
- `search_notes(query)` - Search notes

### Spotify (Playwright - TODO)
- `play_song(query)` - Search and play song
- `pause()` - Pause playback

## 💡 Why Playwright Instead of APIs?

| Aspect | API Keys | Playwright |
|--------|----------|-----------|
| Setup | OAuth flows, multiple keys | Simple credentials |
| Rate Limits | Yes, quotas | No limits |
| Updates | Break often | Robust |
| Cost | Variable | Free |
| Complexity | High | Medium |
| Scalability | Good for servers | Better for personal use |

## 🛠️ Implementation Guide

### Simple Agent (Current)
- Uses regex parsing to detect actions
- No LLM calls
- Perfect for MVP and testing
- Run: `python demo_simple.py`

### Full Agent (LangGraph)
- Uses LLM to understand user requests
- Dynamic tool selection
- State machine workflow
- Requires valid OpenAI API key
- Run: `python main_v2.py`

## 📝 Adding a New Playwright Tool

```python
# tools/my_tool.py
from tools.base import BaseTool

class MyTool(BaseTool):
    def __init__(self):
        self.settings = Settings()
    
    def my_action(self, param1: str) -> Dict[str, Any]:
        # TODO: Implement Playwright automation
        return {"status": "success", "message": "Done"}
    
    def execute(self, action: str, args: Dict[str, Any]):
        if action == "my_action":
            return self.my_action(**args)
    
    def get_available_actions(self):
        return ["my_action"]
```

## 🔐 Security Notes

- **Credentials**: Store in `.env`, never commit
- **Playwright Sessions**: Cache browser cookies for reuse
- **Passwords**: Consider using OAuth tokens instead if possible
- **.env File**: Add to `.gitignore`

## 📊 Next Steps

1. ✅ Email functionality (basic)
2. ⏳ Spotify Playwright tool
3. ⏳ Calendar Playwright tool
4. ⏳ Web search with Playwright
5. ⏳ Advanced LLM prompting
6. ⏳ MCP server integration
7. ⏳ Production deployment

## 🚨 Troubleshooting

### OpenAI Quota Error
- Check your OpenAI billing at platform.openai.com
- Use `demo_simple.py` instead (no API call needed)

### Playwright Issues
- Run: `playwright install` to download browsers
- Check Playwright docs: https://playwright.dev/python/

### Gmail Login Issues
- 2FA must be disabled or use app passwords
- Check credentials in `.env`

## 📖 References

- [LangGraph Docs](https://langgraph.com)
- [Playwright Docs](https://playwright.dev/python/)
- [HLD Architecture](./HLD_V2.txt)

## 📄 License

MIT