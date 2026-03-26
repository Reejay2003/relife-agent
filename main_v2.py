"""
Main entry point for Relife Agent V2
Uses LangGraph + Playwright approach
"""

from agent.langgraph_workflow import RelifeAgentGraph


def main():
    """Test the agent with email functionality"""
    agent_graph = RelifeAgentGraph()
    
    # Test cases
    test_inputs = [
        "Send an email to john@example.com with subject 'Meeting Tomorrow' and body 'Hi John, let's meet tomorrow at 10am'",
        "Create a note titled 'Project Ideas' with content 'Build automation tool, AI assistant, data analytics platform'"
    ]
    
    for user_input in test_inputs:
        print(f"\n{'='*60}")
        print(f"User: {user_input}")
        print(f"{'='*60}")
        
        result = agent_graph.run(user_input)
        
        print(f"Action: {result['action']}")
        print(f"Response: {result['response']}")
        if result['results']:
            print(f"Details: {result['results'][0]}")


if __name__ == "__main__":
    main()