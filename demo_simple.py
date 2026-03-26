"""
Test the simple email agent
No API keys needed for demo
"""

from agent.simple_agent import SimpleReliefAgent


def main():
    agent = SimpleReliefAgent()
    
    print("\n" + "="*70)
    print("🤖 RELIFE AGENT - Simple Email Demo (No API Keys)")
    print("="*70)
    
    test_cases = [
        "Send an email to john@example.com with subject 'Meeting Tomorrow' and body 'Hi John, let's meet tomorrow at 10am'",
        "Create a note titled 'Project Ideas' with content 'Build automation tool'",
    ]
    
    for user_input in test_cases:
        print(f"\n{'='*70}")
        print(f"📝 User Input:")
        print(f"   {user_input}")
        print(f"{'='*70}")
        
        result = agent.run(user_input)
        
        print(f"\n✨ Agent Response:")
        print(f"   Action: {result['action']}")
        print(f"   Message: {result['response']}")
        
        if result.get('action_data'):
            print(f"\n   📋 Action Details:")
            for key, value in result['action_data'].items():
                if key != "action":
                    print(f"      {key}: {value}")


if __name__ == "__main__":
    main()