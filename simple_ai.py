"""
Simple AI - Direct Answers Only
Gives you simple, direct answers to exactly what you ask
"""

import json
import time
from datetime import datetime

class SimpleAI:
    """AI that gives simple, direct answers to exactly what you ask."""
    
    def __init__(self):
        print("🚀 Initializing Simple AI...")
        
        # Load real data
        self.data = self._load_data()
        
        print("✅ Simple AI Ready!")
        print("   📊 Real Data: Loaded")
        print("   🎯 Direct Answers: Enabled")
        print("   ⚡ Speed: Instant")
    
    def _load_data(self):
        """Load real data."""
        return {
            'bitcoin': {
                'price': '$65,000-70,000 (2024)',
                'trend': 'Can increase due to institutional adoption and limited supply',
                'volatility': 'High - can swing 10-20% daily'
            },
            'ethereum': {
                'price': '$3,000-3,500 (2024)',
                'trend': 'Can increase due to DeFi growth and Ethereum 2.0 upgrades',
                'volatility': 'High'
            },
            'google': {
                'market_cap': '$1.8 trillion (2024)',
                'stock_price': '$140-150 (2024)',
                'trend': 'Steady growth in cloud and AI services'
            },
            'apple': {
                'market_cap': '$3.2 trillion (2024)',
                'stock_price': '$180-200 (2024)',
                'trend': 'Strong iPhone and services revenue'
            },
            'microsoft': {
                'market_cap': '$3.1 trillion (2024)',
                'stock_price': '$400-450 (2024)',
                'trend': 'Growth in Azure cloud and AI investments'
            },
            'tesla': {
                'market_cap': '$800 billion (2024)',
                'stock_price': '$200-250 (2024)',
                'trend': 'EV market growth and autonomous driving development'
            },
            'openai': {
                'valuation': '$80-90 billion (2024)',
                'trend': 'Growing due to ChatGPT success and AI adoption'
            },
            'nifty_50': {
                'price': '24,000-25,000 (2024)',
                'trend': 'Can increase due to economic growth and foreign investments'
            },
            'sensex': {
                'price': '80,000-85,000 (2024)',
                'trend': 'Can increase due to corporate earnings growth'
            }
        }
    
    def ask_question(self, question: str) -> str:
        """Give simple, direct answer to exactly what you ask."""
        question_lower = question.lower()
        
        # Bitcoin questions
        if any(word in question_lower for word in ['bitcoin', 'btc', 'bitcoin price', 'btc price']):
            btc = self.data['bitcoin']
            return f"Bitcoin price in 2024: {btc['price']}. Can increase due to {btc['trend']}."
        
        # Ethereum questions
        elif any(word in question_lower for word in ['ethereum', 'eth', 'ethereum price', 'eth price']):
            eth = self.data['ethereum']
            return f"Ethereum price in 2024: {eth['price']}. Can increase due to {eth['trend']}."
        
        # Google questions
        elif any(word in question_lower for word in ['google', 'google market cap', 'google stock']):
            google = self.data['google']
            if 'market cap' in question_lower:
                return f"Google market cap in 2024: {google['market_cap']}."
            elif 'stock' in question_lower or 'price' in question_lower:
                return f"Google stock price in 2024: {google['stock_price']}."
            else:
                return f"Google market cap: {google['market_cap']}, Stock price: {google['stock_price']}."
        
        # Apple questions
        elif any(word in question_lower for word in ['apple', 'apple market cap', 'apple stock']):
            apple = self.data['apple']
            if 'market cap' in question_lower:
                return f"Apple market cap in 2024: {apple['market_cap']}."
            elif 'stock' in question_lower or 'price' in question_lower:
                return f"Apple stock price in 2024: {apple['stock_price']}."
            else:
                return f"Apple market cap: {apple['market_cap']}, Stock price: {apple['stock_price']}."
        
        # Microsoft questions
        elif any(word in question_lower for word in ['microsoft', 'microsoft market cap', 'microsoft stock']):
            microsoft = self.data['microsoft']
            if 'market cap' in question_lower:
                return f"Microsoft market cap in 2024: {microsoft['market_cap']}."
            elif 'stock' in question_lower or 'price' in question_lower:
                return f"Microsoft stock price in 2024: {microsoft['stock_price']}."
            else:
                return f"Microsoft market cap: {microsoft['market_cap']}, Stock price: {microsoft['stock_price']}."
        
        # Tesla questions
        elif any(word in question_lower for word in ['tesla', 'tesla market cap', 'tesla stock']):
            tesla = self.data['tesla']
            if 'market cap' in question_lower:
                return f"Tesla market cap in 2024: {tesla['market_cap']}."
            elif 'stock' in question_lower or 'price' in question_lower:
                return f"Tesla stock price in 2024: {tesla['stock_price']}."
            else:
                return f"Tesla market cap: {tesla['market_cap']}, Stock price: {tesla['stock_price']}."
        
        # OpenAI questions
        elif any(word in question_lower for word in ['openai', 'chatgpt', 'openai valuation']):
            openai = self.data['openai']
            return f"OpenAI valuation in 2024: {openai['valuation']}. Can increase due to {openai['trend']}."
        
        # Nifty 50 questions
        elif any(word in question_lower for word in ['nifty', 'nifty 50', 'nifty price']):
            nifty = self.data['nifty_50']
            return f"Nifty 50 price in 2024: {nifty['price']}. Can increase due to {nifty['trend']}."
        
        # Sensex questions
        elif any(word in question_lower for word in ['sensex', 'sensex price']):
            sensex = self.data['sensex']
            return f"Sensex price in 2024: {sensex['price']}. Can increase due to {sensex['trend']}."
        
        # Trading questions
        elif any(word in question_lower for word in ['trading', 'quant trading', 'day trading']):
            if 'quant' in question_lower:
                return "Quantitative trading can be profitable but requires technical skills and significant capital. Success rate: 60-70% for experienced traders."
            elif 'day' in question_lower:
                return "Day trading is high risk. Only 10-20% of day traders are profitable. Requires full-time commitment and $25,000+ capital."
            else:
                return "Trading can be profitable but requires knowledge, capital, and risk management. Success depends on strategy and market conditions."
        
        # Buy/sell questions
        elif any(word in question_lower for word in ['buy', 'sell', 'where to buy', 'how to buy']):
            if 'bitcoin' in question_lower or 'btc' in question_lower:
                return "You can buy Bitcoin on exchanges like Coinbase, Binance, or Kraken. Price: $65,000-70,000 (2024)."
            elif 'ethereum' in question_lower or 'eth' in question_lower:
                return "You can buy Ethereum on exchanges like Coinbase, Binance, or Kraken. Price: $3,000-3,500 (2024)."
            else:
                return "You can buy cryptocurrencies on major exchanges like Coinbase, Binance, or Kraken."
        
        # Default response
        else:
            return "I can help with Bitcoin, Ethereum, Google, Apple, Microsoft, Tesla, OpenAI, Nifty 50, Sensex, or trading questions. Please ask specifically."
    
    def display_response(self, question: str, answer: str):
        """Display simple response."""
        print(f"\n🤔 Question: {question}")
        print(f"💡 Answer: {answer}")
        print("="*60)

def main():
    """Main function for Simple AI."""
    print("="*60)
    print("🤖 SIMPLE AI - DIRECT ANSWERS")
    print("Ask specific questions, get simple answers!")
    print("="*60)
    
    # Initialize Simple AI
    try:
        ai = SimpleAI()
    except Exception as e:
        print(f"❌ Failed to initialize: {e}")
        return
    
    # Sample questions
    sample_questions = [
        "What is Bitcoin's current price?",
        "What is Google's market cap?",
        "What is Apple's stock price?",
        "What is Nifty 50's current level?",
        "Is quantitative trading good?",
        "Where can I buy Bitcoin?",
        "What is Tesla's stock price?",
        "What is OpenAI's valuation?"
    ]
    
    print(f"\n📝 Sample questions:")
    for i, q in enumerate(sample_questions, 1):
        print(f"   {i}. {q}")
    
    print(f"\n💡 Ask me specific questions!")
    print("="*60)
    
    # Interactive loop
    while True:
        try:
            print(f"\n🤔 Ask me anything (or type 'quit' to exit):")
            user_question = input("> ").strip()
            
            if user_question.lower() in ['quit', 'exit', 'q', 'bye']:
                print("👋 Goodbye! Thanks for using Simple AI!")
                break
            
            if not user_question:
                print("⚠️ Please enter a question.")
                continue
            
            # Get simple answer
            answer = ai.ask_question(user_question)
            
            # Display response
            ai.display_response(user_question, answer)
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye! Thanks for using Simple AI!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")
            print("🔄 Please try again.")

if __name__ == "__main__":
    main()
