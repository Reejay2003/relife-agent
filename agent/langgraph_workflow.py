"""
LangGraph Workflow for Relife Agent
State machine for processing user requests using LLM + Playwright tools
"""

from typing import Dict, Any, Annotated, TypedDict, List, Literal
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from config.settings import Settings
import json
import re


class AgentState(TypedDict):
    """State definition for the agent"""
    messages: Annotated[list, add_messages]
    user_input: str
    detected_action: str | None
    tool_calls: list[Dict[str, Any]]
    results: list[Dict[str, Any]]
    final_response: str


class RelifeAgentGraph:
    def __init__(self):
        self.settings = Settings()
        self.llm = ChatGroq(
            model=self.settings.LLM_MODEL,
            groq_api_key=self.settings.GROQ_API_KEY,
            temperature=0.7
        )
        self.graph = self._build_graph()
    
    def _build_graph(self):
        """Build the LangGraph workflow"""
        graph_builder = StateGraph(AgentState)
        
        # Add nodes
        graph_builder.add_node("parse_input", self._parse_input)
        graph_builder.add_node("llm_agent", self._llm_agent)
        graph_builder.add_node("tool_router", self._tool_router)
        graph_builder.add_node("playwright_email", self._playwright_email)
        graph_builder.add_node("local_notes", self._local_notes)
        graph_builder.add_node("response_generator", self._response_generator)
        
        # Add edges
        graph_builder.add_edge("parse_input", "llm_agent")
        graph_builder.add_edge("llm_agent", "tool_router")
        
        # Conditional routing based on tool type
        graph_builder.add_conditional_edges(
            "tool_router",
            self._route_tool,
            {
                "playwright_email": "playwright_email",
                "local_notes": "local_notes",
                "response": "response_generator",
            }
        )
        
        graph_builder.add_edge("playwright_email", "response_generator")
        graph_builder.add_edge("local_notes", "response_generator")
        graph_builder.add_edge("response_generator", END)
        
        # Set entry point
        graph_builder.set_entry_point("parse_input")
        
        return graph_builder.compile()
    
    def _parse_input(self, state: AgentState) -> AgentState:
        """Parse user input"""
        state["messages"].append(HumanMessage(content=state["user_input"]))
        return state
    
    def _llm_agent(self, state: AgentState) -> AgentState:
        """Use LLM to decide what action to take"""
        system_prompt = """You are a helpful AI assistant that can perform actions:
1. Send emails (action: send_email) - needs: to, subject, body
2. Search emails (action: search_email) - needs: query
3. Create notes (action: create_note) - needs: title, content
4. Search notes (action: search_note) - needs: query

Analyze the user's request and determine the action.
Return a JSON response like:
{"action": "send_email", "to": "...", "subject": "...", "body": "..."}
or
{"action": "create_note", "title": "...", "content": "..."}

Extract relevant information from the user's message."""
        
        messages = [
            HumanMessage(content=system_prompt),
            HumanMessage(content=state["user_input"])
        ]
        
        response = self.llm.invoke(messages)
        response_text = response.content
        
        try:
            # Try to extract JSON from response
            json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
            if json_match:
                json_str = json_match.group()
                parsed = json.loads(json_str)
                state["detected_action"] = parsed.get("action")
                state["tool_calls"] = [parsed]
            else:
                state["detected_action"] = None
        except:
            state["detected_action"] = None
        
        state["messages"].append(AIMessage(content=response_text))
        return state
    
    def _tool_router(self, state: AgentState) -> AgentState:
        """Route to appropriate tool"""
        return state
    
    def _route_tool(self, state: AgentState) -> Literal["playwright_email", "local_notes", "response"]:
        """Determine which tool to execute"""
        if not state.get("tool_calls"):
            return "response"
        
        action = state.get("detected_action", "")
        
        if "email" in action:
            return "playwright_email"
        elif "note" in action:
            return "local_notes"
        else:
            return "response"
    
    def _playwright_email(self, state: AgentState) -> AgentState:
        """Execute email action with Playwright"""
        from tools.gmail_playwright import GmailTool
        
        try:
            tool_call = state["tool_calls"][0] if state["tool_calls"] else {}
            action = tool_call.get("action", "")
            
            gmail = GmailTool()
            
            if action == "send_email":
                result = gmail.execute(
                    "send_email",
                    {
                        "to": tool_call.get("to", ""),
                        "subject": tool_call.get("subject", ""),
                        "body": tool_call.get("body", "")
                    }
                )
            elif action == "search_email":
                result = gmail.execute(
                    "search_emails",
                    {"query": tool_call.get("query", "")}
                )
            else:
                result = {"status": "error", "message": "Unknown action"}
            
            state["results"].append(result)
            
        except Exception as e:
            state["results"].append({
                "status": "error",
                "message": f"Email error: {str(e)}"
            })
        
        return state
    
    def _local_notes(self, state: AgentState) -> AgentState:
        """Execute notes action locally"""
        from tools.notes import NotesTool
        
        try:
            tool_call = state["tool_calls"][0] if state["tool_calls"] else {}
            action = tool_call.get("action", "")
            
            notes = NotesTool()
            
            if action == "create_note":
                result = notes.create_note(
                    title=tool_call.get("title", ""),
                    content=tool_call.get("content", "")
                )
            elif action == "search_note":
                result = notes.search_notes(query=tool_call.get("query", ""))
            else:
                result = {"status": "error", "message": "Unknown action"}
            
            state["results"].append(result)
            
        except Exception as e:
            state["results"].append({
                "status": "error",
                "message": f"Notes error: {str(e)}"
            })
        
        return state
    
    def _response_generator(self, state: AgentState) -> AgentState:
        """Generate final response"""
        if state.get("results"):
            results = state["results"][0]
            if results.get("status") == "success":
                state["final_response"] = results.get("message", "Action completed successfully")
            else:
                state["final_response"] = results.get("message", "Action failed")
        else:
            state["final_response"] = "Unable to process your request"
        
        return state
    
    def run(self, user_input: str) -> Dict[str, Any]:
        """Run the agent workflow"""
        initial_state: AgentState = {
            "messages": [],
            "user_input": user_input,
            "detected_action": None,
            "tool_calls": [],
            "results": [],
            "final_response": ""
        }
        
        final_state = self.graph.invoke(initial_state)
        
        return {
            "user_input": user_input,
            "action": final_state.get("detected_action"),
            "results": final_state.get("results", []),
            "response": final_state.get("final_response", "")
        }