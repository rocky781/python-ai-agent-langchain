"""
Environment setup script
"""
import os
import sys

def setup_environment():
    print("Setting up AI Agent environment...")
    
    print("\n1. Creating .env file...")
    if not os.path.exists(".env"):
        with open(".env", "w") as f:
            f.write("ANTHROPIC_API_KEY=your_anthropic_api_key_here\n")
            f.write("OPENAI_API_KEY=your_openai_api_key_here\n")
        print("   Created .env file")
    else:
        print("   .env already exists")
    
    print("\n2. Checking Python version...")
    print(f"   Python version: {sys.version}")
    
    print("\n3. Required packages:")
    with open("requirements.txt", "r") as f:
        for line in f:
            print(f"   - {line.strip()}")
    
    print("\n4. Installation:")
    print("   pip install -r requirements.txt")
    
    print("\n5. Running tests:")
    print("   pytest test_agent.py")
    
    print("\n6. Running the agent:")
    print("   python run_agent.py")
    
    print("\nSetup complete!")

if __name__ == "__main__":
    setup_environment()
