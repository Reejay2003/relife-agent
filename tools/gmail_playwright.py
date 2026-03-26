"""
Playwright-based Gmail Tool
Automates email sending via browser
Simple synchronous version for now
"""

from typing import Dict, Any, Optional
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.settings import Settings


class GmailTool:
    """
    Gmail automation via Playwright
    For MVP: returns mock response
    TODO: Implement actual Playwright automation
    """
    
    def __init__(self):
        self.settings = Settings()
        self.gmail_email = self.settings.GMAIL_EMAIL
        self.gmail_password = self.settings.GMAIL_PASSWORD
        
    def send_email(self, to: str, subject: str, body: str) -> Dict[str, Any]:
        """
        Send an email via Gmail UI (Playwright automation)
        """
        # TODO: Implement Playwright automation
        # For MVP: Mock response
        
        if not to or not subject:
            return {
                "status": "error",
                "message": "Missing recipient or subject"
            }
        
        return {
            "status": "success",
            "message": f"Email sent to {to}",
            "to": to,
            "subject": subject,
            "preview": f"From: {self.gmail_email}\nTo: {to}\nSubject: {subject}\n\n{body[:100]}..."
        }
    
    def search_emails(self, query: str) -> Dict[str, Any]:
        """Search for emails"""
        if not query:
            return {
                "status": "error",
                "message": "Search query required"
            }
        
        return {
            "status": "success",
            "message": f"Searched for: {query}",
            "query": query
        }
    
    def execute(self, action: str, args: Dict[str, Any]) -> Dict[str, Any]:
        """Execute action"""
        if action == "send_email":
            return self.send_email(**args)
        elif action == "search_emails":
            return self.search_emails(**args)
        else:
            return {"status": "error", "message": f"Unknown action: {action}"}
    
    def get_available_actions(self) -> list[str]:
        return ["send_email", "search_emails"]