"""
Ask Me - Simple Launcher
Just run this to ask your AI any question!
"""

def main():
    """Simple launcher for Ultimate AI."""
    print("🤖 Welcome to Ultimate AI!")
    print("Ask me ANYTHING in ANY way - I'll understand and give you exactly what you want!")
    print("\n" + "="*60)
    
    try:
        # Import and run the Ultimate AI System
        from ultimate_ai import main as run_ultimate_ai
        run_ultimate_ai()
    except ImportError:
        print("❌ Error: Could not import Ultimate AI System")
        print("Make sure ultimate_ai.py is in the same directory")
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Please try again or check the system files")

if __name__ == "__main__":
    main()
