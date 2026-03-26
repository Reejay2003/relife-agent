"""
Simple Mock LLM Agent for Demo
Simulates LLM decision-making without API call
"""

from typing import Dict, Any, Literal
from langgraph.graph import StateGraph, END
from config.settings import Settings
import json
import re


class SimpleAgentState(dict):
    """Simple state dictionary"""
    pass


class SimpleReliefAgent:
    """
    Simplified version without LangGraph complexity
    Demonstrates the Playwright + LLM approach
    """
    
    def __init__(self):
        self.settings = Settings()
    
    def _parse_user_input(self, user_input: str) -> Dict[str, Any]:
        """Parse user input to detect action"""
        user_lower = user_input.lower()
        
        # Detect email action
        if any(word in user_lower for word in ["email", "send", "mail"]):
            # Try to extract email details
            to_match = re.search(r'to\s+(?:email\s+)?(\S+@\S+\.\S+)', user_input, re.IGNORECASE)
            subject_match = re.search(r"subject\s+'([^']+)'", user_input, re.IGNORECASE)
            body_match = re.search(r"body\s+'([^']+)'", user_input, re.IGNORECASE)
            
            return {
                "action": "send_email",
                "to": to_match.group(1) if to_match else "",
                "subject": subject_match.group(1) if subject_match else "No Subject",
                "body": body_match.group(1) if body_match else ""
            }
        
        # Detect note action
        elif any(word in user_lower for word in ["note", "create", "save", "remember"]):
            title_match = re.search(r"(?:title|note)\s+'([^']+)'", user_input, re.IGNORECASE)
            content_match = re.search(r"(?:content|about|say)\s+'([^']+)'", user_input, re.IGNORECASE)
            
            return {
                "action": "create_note",
                "title": title_match.group(1) if title_match else "Untitled",
                "content": content_match.group(1) if content_match else ""
            }
        
        return {"action": None}
    
    def _execute_email(self, action_data: Dict) -> Dict[str, Any]:
        """Execute email action"""
        from tools.gmail_playwright import GmailTool
        
        gmail = GmailTool()
        result = gmail.execute(
            "send_email",
            {
                "to": action_data.get("to", ""),
                "subject": action_data.get("subject", ""),
                "body": action_data.get("body", "")
            }
        )
        return result
    
    def _execute_note(self, action_data: Dict) -> Dict[str, Any]:
        """Execute note action"""
        from tools.notes import NotesTool
        
        notes = NotesTool()
        result = notes.create_note(
            title=action_data.get("title", ""),
            content=action_data.get("content", "")
        )
        return result
    
    def run(self, user_input: str) -> Dict[str, Any]:
        """Run the agent"""
        print(f"\n📥 Processing: {user_input}")
        
        # Step 1: Parse input
        action_data = self._parse_user_input(user_input)
        action = action_data.get("action")
        
        if not action:
            return {
                "user_input": user_input,
                "action": None,
                "response": "I couldn't determine what action to take.",
                "results": []
            }
        
        # Step 2: Execute action
        print(f"✅ Detected action: {action}")
        
        if action == "send_email":
            result = self._execute_email(action_data)
        elif action == "create_note":
            result = self._execute_note(action_data)
        else:
            result = {"status": "error", "message": "Unknown action"}
        
        # Step 3: Return response
        return {
            "user_input": user_input,
            "action": action,
            "action_data": action_data,
            "response": result.get("message", "Action completed"),
            "results": [result]
        }


def main():
    """Test the simple agent"""
    agent = SimpleReliefAgent()
    
    test_cases = [
        "Send an email to john@example.com with subject 'Meeting Tomorrow' and body 'Hi John, let's meet tomorrow at 10am'",
        "Create a note titled 'Project Ideas' with content 'Build automation tool, AI assistant, data analytics platform'",
        "Create a note about my weekend plans"
    ]
    
    for test_input in test_cases:
        print(f"\n{'='*70}")
        result = agent.run(test_input)
        print(f"🔧 Action: {result['action']}")
        print(f"💬 Response: {result['response']}")
        if result.get('action_data'):
            print(f"📋 Details: {json.dumps(result['action_data'], indent=2)}")


if __name__ == "__main__":
    main()