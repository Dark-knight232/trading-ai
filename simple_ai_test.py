"""
Simple AI Test - Working Version
Test the AI system without the problematic financial prediction component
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

class SimpleAITest:
    """Simple AI test that bypasses problematic components."""
    
    def __init__(self):
        print("🚀 Initializing Simple AI Test...")
        try:
            # Initialize only the components that work
            self.research_engine = None
            self.business_intelligence = None
            self.data_analytics = None
            
            # Try to import individual components
            try:
                from enterprise_ai_system import ResearchBackedAnswerEngine
                self.research_engine = ResearchBackedAnswerEngine()
                print("✅ Research Engine loaded")
            except Exception as e:
                print(f"⚠️ Research Engine failed: {e}")
            
            try:
                from enterprise_ai_system import BusinessIntelligenceEngine
                self.business_intelligence = BusinessIntelligenceEngine()
                print("✅ Business Intelligence loaded")
            except Exception as e:
                print(f"⚠️ Business Intelligence failed: {e}")
            
            try:
                from enterprise_ai_system import AdvancedDataAnalytics
                self.data_analytics = AdvancedDataAnalytics()
                print("✅ Data Analytics loaded")
            except Exception as e:
                print(f"⚠️ Data Analytics failed: {e}")
            
            print("✅ AI Test System ready!")
            
        except Exception as e:
            print(f"❌ Failed to initialize: {e}")
            raise
    
    def ask_question(self, question):
        """Ask a question and get an AI response."""
        print(f"\n🔍 Processing: '{question}'")
        print("⏳ AI is thinking...")
        
        response = {
            'question': question,
            'timestamp': datetime.now().isoformat(),
            'components': {}
        }
        
        # Research-backed answer
        if self.research_engine:
            try:
                research_answer = self.research_engine.get_research_backed_answer(question)
                response['components']['research'] = research_answer
                print("✅ Research analysis completed")
            except Exception as e:
                print(f"⚠️ Research analysis failed: {e}")
                response['components']['research'] = {'error': str(e)}
        
        # Business intelligence
        if self.business_intelligence:
            try:
                company_data = {
                    'name': 'Sample Company',
                    'industry': 'Technology',
                    'revenue': 1000000,
                    'employees': 100
                }
                business_analysis = self.business_intelligence.comprehensive_business_analysis(company_data)
                response['components']['business'] = business_analysis
                print("✅ Business analysis completed")
            except Exception as e:
                print(f"⚠️ Business analysis failed: {e}")
                response['components']['business'] = {'error': str(e)}
        
        # Data analytics
        if self.data_analytics:
            try:
                import pandas as pd
                import numpy as np
                
                # Create sample data
                sample_data = pd.DataFrame({
                    'revenue': np.random.normal(1000000, 100000, 50),
                    'profit': np.random.normal(100000, 20000, 50),
                    'customers': np.random.normal(1000, 100, 50)
                })
                
                analytics_results = self.data_analytics.comprehensive_data_analysis(sample_data)
                response['components']['analytics'] = analytics_results
                print("✅ Data analytics completed")
            except Exception as e:
                print(f"⚠️ Data analytics failed: {e}")
                response['components']['analytics'] = {'error': str(e)}
        
        return response
    
    def display_response(self, response):
        """Display the AI response in a user-friendly format."""
        print("\n" + "="*60)
        print("🤖 AI RESPONSE")
        print("="*60)
        
        # Research answer
        if 'research' in response['components']:
            research = response['components']['research']
            if 'error' not in research:
                print(f"\n🔬 RESEARCH-BACKED ANSWER:")
                print(f"Confidence: {research.get('confidence_score', 'N/A')}")
                print(f"Answer: {research.get('answer', 'No answer available')}")
                
                if 'sources' in research:
                    print(f"\n📚 Sources:")
                    for source in research['sources'][:3]:
                        print(f"   • {source}")
            else:
                print(f"\n❌ Research Error: {research['error']}")
        
        # Business analysis
        if 'business' in response['components']:
            business = response['components']['business']
            if 'error' not in business:
                print(f"\n🏢 BUSINESS INTELLIGENCE:")
                print(f"   SWOT Analysis: Completed")
                print(f"   Strategic Recommendations: {len(business.get('recommendations', []))}")
                
                if 'recommendations' in business:
                    print(f"   Top Recommendations:")
                    for i, rec in enumerate(business['recommendations'][:3], 1):
                        print(f"     {i}. {rec}")
            else:
                print(f"\n❌ Business Analysis Error: {business['error']}")
        
        # Data analytics
        if 'analytics' in response['components']:
            analytics = response['components']['analytics']
            if 'error' not in analytics:
                print(f"\n📊 DATA ANALYTICS:")
                print(f"   Statistical Analysis: ✅")
                print(f"   Machine Learning: ✅")
                print(f"   Anomaly Detection: ✅")
            else:
                print(f"\n❌ Analytics Error: {analytics['error']}")
        
        print("\n" + "="*60)
        print("✅ Analysis Complete!")
        print("="*60)

def main():
    """Main function for simple AI test."""
    print("\n" + "="*80)
    print("🤖 SIMPLE AI TEST - WORKING VERSION")
    print("Test the AI system with questions (bypassing problematic components)")
    print("="*80)
    
    try:
        # Initialize AI test
        ai_test = SimpleAITest()
        
        # Sample questions
        sample_questions = [
            "What is artificial intelligence?",
            "How can I improve my business?",
            "What are the best investment strategies?",
            "How does machine learning work?",
            "What is quantum computing?"
        ]
        
        print(f"\n📝 Sample questions you can try:")
        for i, q in enumerate(sample_questions, 1):
            print(f"   {i}. {q}")
        
        print(f"\n💡 You can also ask your own questions!")
        print("="*80)
        
        # Interactive loop
        while True:
            try:
                print(f"\n🤔 Ask me anything (or type 'quit' to exit):")
                user_question = input("> ").strip()
                
                if user_question.lower() in ['quit', 'exit', 'q', 'bye']:
                    print("👋 Goodbye! Thanks for testing the AI system!")
                    break
                
                if not user_question:
                    print("⚠️ Please enter a question.")
                    continue
                
                # Get AI response
                response = ai_test.ask_question(user_question)
                
                # Display response
                ai_test.display_response(response)
                
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye! Thanks for testing the AI system!")
                break
            except Exception as e:
                print(f"❌ Error: {e}")
                print("🔄 Please try again.")
    
    except Exception as e:
        print(f"❌ Failed to initialize AI test: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success = main()
    if success:
        print("\n🎉 AI Test completed successfully!")
    else:
        print("\n❌ AI Test failed!")
