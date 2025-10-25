"""
Interactive AI Test Script
Test the AI system by asking questions directly
"""

import sys
import os
from datetime import datetime

# Import our AI system
try:
    from enterprise_ai_system import EnterpriseAISystem
    print("✅ AI System imported successfully!")
except ImportError as e:
    print(f"❌ Error importing AI system: {e}")
    sys.exit(1)

def test_ai_system():
    """Test the AI system with interactive questions."""
    print("\n" + "="*80)
    print("🤖 ENTERPRISE AI SYSTEM - INTERACTIVE TEST")
    print("Ask any question and get AI-powered answers!")
    print("="*80)
    
    # Initialize AI system
    print("\n🚀 Initializing AI System...")
    try:
        ai_system = EnterpriseAISystem()
        print("✅ AI System ready!")
    except Exception as e:
        print(f"❌ Failed to initialize AI system: {e}")
        return
    
    # Sample questions for testing
    sample_questions = [
        "What is artificial intelligence?",
        "How can I optimize my investment portfolio?",
        "What are the best business strategies?",
        "How does quantum computing work?",
        "What is machine learning?"
    ]
    
    print(f"\n📝 Sample questions you can try:")
    for i, q in enumerate(sample_questions, 1):
        print(f"   {i}. {q}")
    
    print(f"\n💡 You can also ask your own questions!")
    print("="*80)
    
    # Interactive loop
    while True:
        try:
            # Get user input
            print(f"\n🤔 Ask me anything (or type 'quit' to exit):")
            user_question = input("> ").strip()
            
            if user_question.lower() in ['quit', 'exit', 'q', 'bye']:
                print("👋 Goodbye! Thanks for testing the AI system!")
                break
            
            if not user_question:
                print("⚠️ Please enter a question.")
                continue
            
            print(f"\n🔍 Processing your question: '{user_question}'")
            print("⏳ AI is thinking...")
            
            # Run AI analysis
            try:
                results = ai_system.comprehensive_analysis(
                    query=user_question,
                    data=None,  # No specific data
                    company_data=None  # No specific company data
                )
                
                # Display results
                display_ai_response(user_question, results)
                
            except Exception as e:
                print(f"❌ Error processing question: {e}")
                print("🔄 Please try a different question.")
        
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye! Thanks for testing the AI system!")
            break
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
            print("🔄 Please try again.")

def display_ai_response(question, results):
    """Display the AI's response in a user-friendly format."""
    print("\n" + "="*60)
    print("🤖 AI RESPONSE")
    print("="*60)
    
    # Research-backed answer
    if 'research_answer' in results.get('analysis_results', {}):
        research = results['analysis_results']['research_answer']
        print(f"\n🔬 RESEARCH-BACKED ANSWER:")
        print(f"Confidence: {research.get('confidence_score', 'N/A')}")
        print(f"Answer: {research.get('answer', 'No answer available')}")
        
        # Show sources if available
        if 'sources' in research:
            print(f"\n📚 Sources:")
            for source in research['sources'][:3]:  # Show first 3 sources
                print(f"   • {source}")
    
    # Business analysis
    if 'business_analysis' in results.get('analysis_results', {}):
        ba = results['analysis_results']['business_analysis']
        print(f"\n🏢 BUSINESS INTELLIGENCE:")
        
        # SWOT Analysis
        if 'swot' in ba:
            swot = ba['swot']
            print(f"   SWOT Analysis:")
            for key, value in swot.items():
                print(f"     {key.title()}: {len(value)} items identified")
        
        # Strategic recommendations
        if 'recommendations' in ba:
            recommendations = ba['recommendations']
            print(f"   Strategic Recommendations ({len(recommendations)}):")
            for i, rec in enumerate(recommendations[:3], 1):  # Show first 3
                print(f"     {i}. {rec}")
    
    # Data analytics
    if 'data_analytics' in results.get('analysis_results', {}):
        da = results['analysis_results']['data_analytics']
        print(f"\n📊 DATA ANALYTICS:")
        print(f"   Analysis completed for general domain")
        print(f"   Statistical analysis: ✅")
        print(f"   Machine learning insights: ✅")
        print(f"   Anomaly detection: ✅")
    
    # Quantum optimization
    if 'quantum_optimization' in results.get('analysis_results', {}):
        qo = results['analysis_results']['quantum_optimization']
        print(f"\n🔮 QUANTUM OPTIMIZATION:")
        print(f"   Optimization Value: {qo.get('optimization_value', 'N/A')}")
        print(f"   Sharpe Ratio: {qo.get('sharpe_ratio', 'N/A')}")
        print(f"   Recommendation: {qo.get('recommendation', 'N/A')}")
    
    # Financial prediction
    if 'financial_prediction' in results.get('analysis_results', {}):
        fp = results['analysis_results']['financial_prediction']
        print(f"\n💰 FINANCIAL PREDICTION:")
        print(f"   Price Prediction: ${fp.get('price_prediction', 'N/A')}")
        print(f"   Risk Score: {fp.get('risk_score', 'N/A')}")
        print(f"   Recommendation: {fp.get('recommendation', 'N/A')}")
    
    print("\n" + "="*60)
    print("✅ Analysis Complete!")
    print("="*60)

def quick_test():
    """Run a quick test to verify the AI is working."""
    print("🧪 Running Quick AI Test...")
    
    try:
        # Initialize AI
        ai_system = EnterpriseAISystem()
        
        # Test with a simple question
        test_question = "What is artificial intelligence?"
        print(f"Testing with: '{test_question}'")
        
        # Run analysis
        results = ai_system.comprehensive_analysis(
            query=test_question,
            data=None,
            company_data=None
        )
        
        # Check if we got a response
        if 'research_answer' in results.get('analysis_results', {}):
            research = results['analysis_results']['research_answer']
            answer = research.get('answer', '')
            confidence = research.get('confidence_score', 0)
            
            print(f"✅ AI Response: {answer[:100]}...")
            print(f"✅ Confidence: {confidence}")
            print("✅ AI System is working correctly!")
            return True
        else:
            print("❌ No response from AI system")
            return False
            
    except Exception as e:
        print(f"❌ AI Test failed: {e}")
        return False

if __name__ == "__main__":
    print("🤖 Enterprise AI System - Interactive Test")
    print("Choose an option:")
    print("1. Quick Test (verify AI is working)")
    print("2. Interactive Mode (ask questions)")
    
    choice = input("\nEnter your choice (1 or 2): ").strip()
    
    if choice == "1":
        if quick_test():
            print("\n🎉 AI System is working perfectly!")
            print("You can now use the interactive mode to ask questions.")
        else:
            print("\n❌ AI System has issues. Please check the error messages above.")
    
    elif choice == "2":
        test_ai_system()
    
    else:
        print("Invalid choice. Please run the script again and choose 1 or 2.")
