"""
Ask Questions - Simple Launcher
Just run this to ask your AI any question and get real answers!
"""

def main():
    """Simple launcher for Smart AI."""
    print("🤖 Welcome to Smart AI!")
    print("Ask me ANYTHING and get real, accurate answers with actual data!")
    print("\n" + "="*60)
    
    try:
        # Import and run the Smart AI System
        from smart_ai import main as run_smart_ai
        run_smart_ai()
    except ImportError:
        print("❌ Error: Could not import Smart AI System")
        print("Make sure smart_ai.py is in the same directory")
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Please try again or check the system files")

if __name__ == "__main__":
    main()
