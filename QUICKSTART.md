# Quick Start Guide - Relife Agent V2

## ⚡ 5-Minute Setup

### 1. Install Dependencies
```bash
cd /Users/reejay/PycharmProjects/relife-agent
pip install -r requirements.txt
```

### 2. Configure Environment
```bash
# Edit .env file
GROQ_API_KEY=gsk-your-key  # (Required for full LangGraph demo)
LLM_MODEL=llama-3.3-70b-versatile
GMAIL_EMAIL=your@gmail.com
GMAIL_PASSWORD=your_password
SPOTIFY_EMAIL=your@spotify.com
SPOTIFY_PASSWORD=your_password
```

### 3. Run Demo
```bash
# No API keys needed for this!
python demo_simple.py
```

Expected output:
```
✅ Detected action: send_email
💬 Response: Email sent to john@example.com

✅ Detected action: create_note  
💬 Response: Action completed
```

---

## 🎮 Usage Examples

### Example 1: Send Email
```python
from agent.simple_agent import SimpleReliefAgent

agent = SimpleReliefAgent()
result = agent.run("Send email to alice@example.com with subject 'Project Update' and body 'Here is the update'")

print(result['response'])  # "Email sent to alice@example.com"
print(result['action'])    # "send_email"
```

### Example 2: Create Note
```python
result = agent.run("Create a note titled 'Shopping List' with content 'Milk, eggs, bread'")

print(result['response'])  # "Action completed"
print(result['action'])    # "create_note"
```

### Example 3: Search Notes
```python
result = agent.run("Search for notes about meeting")

print(result['response'])  # "Search completed"
print(result['action'])    # "search_note"
```

---

## 📊 Architecture at a Glance

### Simple Agent (Regex-based)
```
User: "Send email to john@example.com with subject 'Hi' and body 'Hello'"
  ↓
Regex Parser
  - Detects "email" → action = "send_email"
  - Extracts "john@example.com" → to
  - Extracts "'Hi'" → subject
  - Extracts "'Hello'" → body
  ↓
Tool Executor
  - Calls GmailTool.send_email(...)
  ↓
Response: "Email sent to john@example.com"
```

### Full Agent (LangGraph + LLM)
```
User: "Email john about the meeting tomorrow"
  ↓
Parse Input (add to messages)
  ↓
LLM Agent
  - Understands natural language
  - Generates email subject/body
  - Extracts recipient
  ↓
Tool Router
  - Detects action type
  ↓
Execute Tool
  - Calls appropriate Playwright tool
  ↓
Response Generator
  - Formats final response
```

---

## 🛠️ How to Add a New Tool

### Step 1: Create Tool Class
```python
# tools/my_new_tool.py
from tools.base import BaseTool

class MyNewTool(BaseTool):
    def my_action(self, param: str) -> Dict[str, Any]:
        # TODO: Implement logic
        return {"status": "success", "message": "Done"}
    
    def execute(self, action: str, args: Dict[str, Any]) -> Dict[str, Any]:
        if action == "my_action":
            return self.my_action(**args)
        return {"status": "error"}
    
    def get_available_actions(self) -> list[str]:
        return ["my_action"]
```

### Step 2: Update Simple Agent Parser
```python
# In agent/simple_agent.py, add to _parse_user_input()
if any(word in user_lower for word in ["my_keyword"]):
    return {
        "action": "my_action",
        "param": extracted_param
    }
```

### Step 3: Add Executor Node (Optional)
```python
# In langgraph_workflow.py
graph_builder.add_node("my_tool_executor", self._execute_my_tool)

def _execute_my_tool(self, state: AgentState) -> AgentState:
    from tools.my_new_tool import MyNewTool
    tool = MyNewTool()
    result = tool.execute(action, args)
    state["results"].append(result)
    return state
```

---

## 🐛 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'playwright'"
**Solution:**
```bash
pip install playwright
playwright install  # Download browser binaries
```

### Issue: "OPENAI_API_KEY not found"
**Solution:**
```bash
# Use simple demo instead
python demo_simple.py  # No API key needed!

# Or set key in .env
OPENAI_API_KEY=sk-your-actual-key
```

### Issue: Gmail login fails
**Solutions:**
1. Check email/password in `.env`
2. If 2FA enabled: Use app password instead
3. Allow "Less secure apps" (if available)
4. Check Gmail account status

### Issue: "Browser executable not found"
**Solution:**
```bash
playwright install chromium  # Install specific browser
```

---

## 🔍 Debugging

### Enable Debug Mode
```python
# In .env
DEBUG=true

# Then run
python demo_simple.py
```

### Print Agent State
```python
from agent.simple_agent import SimpleReliefAgent

agent = SimpleReliefAgent()
result = agent.run("Your request")

print("Full result:")
print(result)

# Shows all details:
# - user_input
# - action (detected)
# - action_data (parsed parameters)
# - response (final message)
# - results (tool execution results)
```

### Test Individual Tool
```python
from tools.gmail_playwright import GmailTool

gmail = GmailTool()
result = gmail.send_email(
    to="test@example.com",
    subject="Test",
    body="Test body"
)
print(result)
```

---

## 📝 Key Files Reference

| File | Purpose |
|------|---------|
| `demo_simple.py` | Quick demo, no API keys |
| `main_v2.py` | Full LangGraph demo |
| `agent/simple_agent.py` | Regex-based agent |
| `agent/langgraph_workflow.py` | Full LLM-powered agent |
| `tools/gmail_playwright.py` | Gmail automation |
| `tools/notes.py` | Local note storage |
| `config/settings.py` | Configuration loader |
| `.env` | Environment variables |
| `HLD_V2.txt` | Architecture details |

---

## 🚀 Next Steps

1. **Test Email Functionality**
   ```bash
   python demo_simple.py
   # Should show "✅ Detected action: send_email"
   ```

2. **Test Note Functionality**
   ```bash
   python demo_simple.py
   # Should show "✅ Detected action: create_note"
   ```

3. **Add Spotify Tool**
   - Follow "How to Add a New Tool" section
   - Implement Playwright automation for Spotify

4. **Implement Real Playwright Automation**
   - Replace mock implementations with actual browser automation
   - Use Playwright docs: https://playwright.dev/python/

5. **Deploy and Scale**
   - Test with real Gmail/Spotify accounts
   - Add error handling
   - Consider MCP server setup

---

## 💡 Pro Tips

### Tip 1: Regex Pattern Matching
```python
# The simple agent uses regex to extract:
to_match = re.search(r'to\s+(?:email\s+)?(\S+@\S+\.\S+)', user_input)
# Captures email addresses in pattern: "to email@example.com"
```

### Tip 2: Extending Simple Agent
```python
# Add custom patterns to detect new actions
if any(word in user_lower for word in ["play", "spotify", "song"]):
    return {"action": "play_song"}
```

### Tip 3: Testing LLM Prompts
```python
# Use OpenAI directly to test prompts
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(api_key=settings.OPENAI_API_KEY)
response = llm.invoke([HumanMessage(content="Your prompt")])
print(response.content)
```

---

## 📞 Support

- 📖 Read: `HLD_V2.txt` for architecture
- 💭 Read: `README_V2.md` for overview
- 📋 Read: `RESTRUCTURING_SUMMARY.md` for changes
- 🧪 Run: `demo_simple.py` to test
- 📝 Check: Individual tool files for details

---

## ✨ You're Ready!

Your Relife Agent V2 is set up and ready to go!

```bash
# Start here
python demo_simple.py

# Then explore other modes
python main_v2.py  # (with valid OpenAI key)
```

Happy automating! 🚀