"""
Ultimate Alpha System - All-in-One
Complete alpha generation system with stock search and user interface
"""

import pandas as pd
import numpy as np
import yfinance as yf
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
import warnings
import re
warnings.filterwarnings('ignore')

class UltimateAlphaSystem:
    """Complete alpha system with stock search and analysis."""
    
    def __init__(self):
        self.selected_stocks = []
        self.data = {}
        self.alphas = {}
        self.signals = {}
        
        print("🚀 Ultimate Alpha System Initialized")
        print("=" * 50)
        print("Features:")
        print("• Global stock search and selection")
        print("• 20+ alpha factors calculation")
        print("• Real-time trading signals")
        print("• Backtesting and performance analysis")
        print("• Interactive user interface")
        print("=" * 50)
    
    def search_stocks(self, query):
        """Search for stocks by name or symbol."""
        print(f"🔍 Searching for stocks: '{query}'")
        
        # Common stock symbols database (expandable)
        stock_database = {
            # US Stocks
            'AAPL': 'Apple Inc.',
            'GOOGL': 'Alphabet Inc.',
            'MSFT': 'Microsoft Corporation',
            'TSLA': 'Tesla Inc.',
            'AMZN': 'Amazon.com Inc.',
            'NVDA': 'NVIDIA Corporation',
            'META': 'Meta Platforms Inc.',
            'NFLX': 'Netflix Inc.',
            'AMD': 'Advanced Micro Devices',
            'INTC': 'Intel Corporation',
            'CRM': 'Salesforce Inc.',
            'ORCL': 'Oracle Corporation',
            'IBM': 'International Business Machines',
            'UBER': 'Uber Technologies',
            'LYFT': 'Lyft Inc.',
            'SNAP': 'Snap Inc.',
            'TWTR': 'Twitter Inc.',
            'PYPL': 'PayPal Holdings',
            'SQ': 'Block Inc.',
            'SHOP': 'Shopify Inc.',
            
            # Indian Stocks
            'RELIANCE.NS': 'Reliance Industries Limited',
            'TCS.NS': 'Tata Consultancy Services',
            'INFY.NS': 'Infosys Limited',
            'HDFCBANK.NS': 'HDFC Bank Limited',
            'ICICIBANK.NS': 'ICICI Bank Limited',
            'SBIN.NS': 'State Bank of India',
            'BHARTIARTL.NS': 'Bharti Airtel Limited',
            'ITC.NS': 'ITC Limited',
            'HINDUNILVR.NS': 'Hindustan Unilever Limited',
            'LT.NS': 'Larsen & Toubro Limited',
            'WIPRO.NS': 'Wipro Limited',
            'MARUTI.NS': 'Maruti Suzuki India Limited',
            'BAJFINANCE.NS': 'Bajaj Finance Limited',
            'HCLTECH.NS': 'HCL Technologies Limited',
            'ASIANPAINT.NS': 'Asian Paints Limited',
            
            # European Stocks
            'ASML.AS': 'ASML Holding N.V.',
            'SAP': 'SAP SE',
            'NESN.SW': 'Nestlé S.A.',
            'NOVN.SW': 'Novartis AG',
            'ROG.SW': 'Roche Holding AG',
            'MC.PA': 'LVMH Moët Hennessy Louis Vuitton',
            'OR.PA': "L'Oréal S.A.",
            'SAN.PA': 'Sanofi S.A.',
            
            # Asian Stocks
            'TSM': 'Taiwan Semiconductor Manufacturing',
            '2330.TW': 'Taiwan Semiconductor Manufacturing',
            '005930.KS': 'Samsung Electronics Co Ltd',
            'BABA': 'Alibaba Group Holding Limited',
            'TCEHY': 'Tencent Holdings Limited',
            'JD': 'JD.com Inc.',
            'PDD': 'PDD Holdings Inc.',
            'NIO': 'NIO Inc.',
            'XPEV': 'XPeng Inc.',
            'LI': 'Li Auto Inc.',
            
            # Crypto
            'BTC-USD': 'Bitcoin USD',
            'ETH-USD': 'Ethereum USD',
            'BNB-USD': 'Binance Coin USD',
            'ADA-USD': 'Cardano USD',
            'SOL-USD': 'Solana USD',
            'DOT-USD': 'Polkadot USD',
            'MATIC-USD': 'Polygon USD',
            'AVAX-USD': 'Avalanche USD',
            
            # Commodities & ETFs
            'GLD': 'SPDR Gold Trust',
            'SLV': 'iShares Silver Trust',
            'USO': 'United States Oil Fund',
            'SPY': 'SPDR S&P 500 ETF Trust',
            'QQQ': 'Invesco QQQ Trust',
            'IWM': 'iShares Russell 2000 ETF',
            'VTI': 'Vanguard Total Stock Market ETF',
            'ARKK': 'ARK Innovation ETF',
            'TQQQ': 'ProShares UltraPro QQQ'
        }
        
        # Search logic
        query_upper = query.upper()
        matches = []
        
        for symbol, name in stock_database.items():
            if (query_upper in symbol.upper() or 
                query_upper in name.upper() or 
                any(word in name.upper() for word in query_upper.split())):
                matches.append((symbol, name))
        
        # Display results
        if matches:
            print(f"\n📊 Found {len(matches)} matches:")
            print("-" * 60)
            for i, (symbol, name) in enumerate(matches[:20], 1):  # Show top 20
                print(f"{i:2d}. {symbol:<15} - {name}")
            print("-" * 60)
            
            return matches
        else:
            print("❌ No matches found. Try different keywords.")
            return []
    
    def add_stock(self, symbol):
        """Add a stock to analysis list."""
        symbol = symbol.upper()
        
        # Validate stock exists
        try:
            stock = yf.Ticker(symbol)
            info = stock.history(period='5d')
            
            if info.empty:
                print(f"❌ {symbol}: No data available")
                return False
            
            if symbol not in self.selected_stocks:
                self.selected_stocks.append(symbol)
                print(f"✅ Added {symbol} to analysis list")
            else:
                print(f"ℹ️  {symbol} already in analysis list")
            
            return True
            
        except Exception as e:
            print(f"❌ Error adding {symbol}: {e}")
            return False
    
    def remove_stock(self, symbol):
        """Remove a stock from analysis list."""
        symbol = symbol.upper()
        if symbol in self.selected_stocks:
            self.selected_stocks.remove(symbol)
            if symbol in self.data:
                del self.data[symbol]
            if symbol in self.alphas:
                del self.alphas[symbol]
            if symbol in self.signals:
                del self.signals[symbol]
            print(f"✅ Removed {symbol} from analysis")
        else:
            print(f"❌ {symbol} not in analysis list")
    
    def show_selected_stocks(self):
        """Display currently selected stocks."""
        if self.selected_stocks:
            print(f"\n📈 Selected Stocks ({len(self.selected_stocks)}):")
            print("-" * 40)
            for i, symbol in enumerate(self.selected_stocks, 1):
                print(f"{i:2d}. {symbol}")
            print("-" * 40)
        else:
            print("📭 No stocks selected yet")
    
    def fetch_data(self, period='1y'):
        """Fetch data for all selected stocks."""
        if not self.selected_stocks:
            print("❌ No stocks selected. Add stocks first.")
            return
        
        print(f"\n📊 Fetching data for {len(self.selected_stocks)} stocks...")
        
        for symbol in self.selected_stocks:
            try:
                stock = yf.Ticker(symbol)
                data = stock.history(period=period)
                
                if not data.empty:
                    self.data[symbol] = data
                    print(f"✅ {symbol}: {len(data)} days")
                else:
                    print(f"❌ {symbol}: No data")
                    
            except Exception as e:
                print(f"❌ {symbol}: {e}")
        
        print(f"📈 Data loaded for {len(self.data)} symbols")
    
    def calculate_all_alphas(self):
        """Calculate comprehensive alpha factors."""
        if not self.data:
            print("❌ No data available. Fetch data first.")
            return
        
        print(f"\n🔧 Calculating Alpha Factors for {len(self.data)} stocks...")
        
        for symbol, df in self.data.items():
            try:
                alphas = self._calculate_comprehensive_alphas(df)
                self.alphas[symbol] = alphas
                print(f"✅ {symbol}: {len(alphas.columns)} alpha factors")
                
            except Exception as e:
                print(f"❌ {symbol}: {e}")
        
        print("✅ Alpha calculation complete")
    
    def _calculate_comprehensive_alphas(self, df):
        """Calculate all alpha factors for a stock."""
        alphas = {}
        
        # Basic calculations
        returns = df['Close'].pct_change()
        log_returns = np.log(df['Close'] / df['Close'].shift(1))
        
        # 1. Technical Alphas
        sma_5 = df['Close'].rolling(5).mean()
        sma_20 = df['Close'].rolling(20).mean()
        sma_50 = df['Close'].rolling(50).mean()
        
        alphas['mean_reversion_5'] = (df['Close'] - sma_5) / sma_5
        alphas['mean_reversion_20'] = (df['Close'] - sma_20) / sma_20
        alphas['mean_reversion_50'] = (df['Close'] - sma_50) / sma_50
        
        # 2. Momentum Alphas
        alphas['momentum_5'] = df['Close'].pct_change(5)
        alphas['momentum_10'] = df['Close'].pct_change(10)
        alphas['momentum_20'] = df['Close'].pct_change(20)
        
        # 3. RSI Alpha
        rsi = self._calculate_rsi(df['Close'])
        alphas['rsi_signal'] = (rsi - 50) / 50
        alphas['rsi_oversold'] = np.where(rsi < 30, 1, 0)
        alphas['rsi_overbought'] = np.where(rsi > 70, -1, 0)
        
        # 4. MACD Alpha
        exp1 = df['Close'].ewm(span=12).mean()
        exp2 = df['Close'].ewm(span=26).mean()
        macd = exp1 - exp2
        macd_signal = macd.ewm(span=9).mean()
        alphas['macd_signal'] = macd - macd_signal
        alphas['macd_crossover'] = np.where(macd > macd_signal, 1, -1)
        
        # 5. Bollinger Bands Alpha
        bb_mid = df['Close'].rolling(20).mean()
        bb_std = df['Close'].rolling(20).std()
        bb_upper = bb_mid + (bb_std * 2)
        bb_lower = bb_mid - (bb_std * 2)
        alphas['bb_position'] = (df['Close'] - bb_lower) / (bb_upper - bb_lower)
        alphas['bb_squeeze'] = (bb_upper - bb_lower) / bb_mid
        
        # 6. Volume Alphas
        vol_sma = df['Volume'].rolling(20).mean()
        alphas['volume_ratio'] = df['Volume'] / vol_sma
        alphas['volume_price_trend'] = ((df['Close'] - df['Close'].shift(1)) / df['Close'].shift(1) * df['Volume']).cumsum()
        
        # 7. Volatility Alphas
        alphas['volatility'] = returns.rolling(20).std()
        alphas['vol_adjusted_returns'] = returns / returns.rolling(20).std()
        
        # 8. Statistical Alphas
        alphas['skewness'] = returns.rolling(20).skew()
        alphas['kurtosis'] = returns.rolling(20).kurt()
        alphas['sharpe_ratio'] = returns.rolling(20).mean() / returns.rolling(20).std()
        
        # 9. Price Pattern Alphas
        alphas['high_low_ratio'] = df['High'] / df['Low']
        alphas['close_to_high'] = df['Close'] / df['High']
        alphas['close_to_low'] = df['Close'] / df['Low']
        alphas['intraday_return'] = (df['Close'] - df['Open']) / df['Open']
        alphas['overnight_gap'] = (df['Open'] - df['Close'].shift(1)) / df['Close'].shift(1)
        
        # 10. Advanced Alphas
        alphas['price_acceleration'] = df['Close'].diff(2) - df['Close'].diff(1)
        alphas['volume_acceleration'] = df['Volume'].diff(2) - df['Volume'].diff(1)
        
        # Calculate VWAP
        typical_price = (df['High'] + df['Low'] + df['Close']) / 3
        vwap = (typical_price * df['Volume']).rolling(20).sum() / df['Volume'].rolling(20).sum()
        alphas['vwap_divergence'] = (df['Close'] - vwap) / vwap
        
        return pd.DataFrame(alphas)
    
    def generate_signals(self):
        """Generate trading signals from alpha factors."""
        if not self.alphas:
            print("❌ No alpha factors available. Calculate alphas first.")
            return
        
        print(f"\n📊 Generating Trading Signals...")
        
        for symbol in self.selected_stocks:
            if symbol in self.alphas:
                try:
                    df = self.alphas[symbol].copy()
                    
                    # Normalize alpha factors
                    normalized_alphas = df.copy()
                    for col in df.columns:
                        if df[col].dtype in ['float64', 'int64']:
                            mean_val = df[col].rolling(50).mean()
                            std_val = df[col].rolling(50).std()
                            normalized_alphas[f'{col}_norm'] = (df[col] - mean_val) / std_val
                    
                    # Select normalized factors
                    norm_cols = [col for col in normalized_alphas.columns if col.endswith('_norm')]
                    
                    # Create composite alpha score
                    composite_alpha = normalized_alphas[norm_cols].mean(axis=1, skipna=True)
                    
                    # Generate signals
                    signals = []
                    for alpha_val in composite_alpha:
                        if pd.isna(alpha_val):
                            signals.append('HOLD')
                        elif alpha_val > 0.5:
                            signals.append('BUY')
                        elif alpha_val < -0.5:
                            signals.append('SELL')
                        else:
                            signals.append('HOLD')
                    
                    # Calculate signal strength and confidence
                    signal_strength = abs(composite_alpha)
                    
                    # Recent signal consistency
                    recent_signals = pd.Series(signals).tail(5)
                    latest_signal = signals[-1] if signals else 'HOLD'
                    consistency = (recent_signals == latest_signal).sum() / len(recent_signals) if len(recent_signals) > 0 else 0
                    
                    self.signals[symbol] = {
                        'signal': latest_signal,
                        'alpha_score': composite_alpha.iloc[-1] if not composite_alpha.empty else 0,
                        'strength': signal_strength.iloc[-1] if not signal_strength.empty else 0,
                        'confidence': consistency,
                        'all_signals': signals,
                        'composite_alpha': composite_alpha
                    }
                    
                except Exception as e:
                    print(f"❌ Signal generation failed for {symbol}: {e}")
        
        print("✅ Signal generation complete")
    
    def show_current_signals(self):
        """Display current trading signals."""
        if not self.signals:
            print("❌ No signals available. Generate signals first.")
            return
        
        print(f"\n🎯 Current Trading Signals:")
        print("=" * 80)
        print(f"{'Symbol':<12} {'Signal':<8} {'Alpha Score':<12} {'Strength':<10} {'Confidence':<12}")
        print("-" * 80)
        
        # Sort by strength
        sorted_signals = sorted(self.signals.items(), key=lambda x: x[1]['strength'], reverse=True)
        
        for symbol, signal_data in sorted_signals:
            signal = signal_data['signal']
            score = signal_data['alpha_score']
            strength = signal_data['strength']
            confidence = signal_data['confidence']
            
            # Color coding
            if signal == 'BUY':
                signal_display = f"🟢 {signal}"
            elif signal == 'SELL':
                signal_display = f"🔴 {signal}"
            else:
                signal_display = f"🟡 {signal}"
            
            print(f"{symbol:<12} {signal_display:<8} {score:>10.3f} {strength:>9.3f} {confidence:>10.1%}")
        
        print("=" * 80)
    
    def get_top_opportunities(self, top_n=10):
        """Get top trading opportunities."""
        if not self.signals:
            print("❌ No signals available.")
            return []
        
        # Filter actionable signals
        opportunities = []
        for symbol, signal_data in self.signals.items():
            if signal_data['signal'] in ['BUY', 'SELL']:
                opportunities.append({
                    'symbol': symbol,
                    'signal': signal_data['signal'],
                    'alpha_score': signal_data['alpha_score'],
                    'strength': signal_data['strength'],
                    'confidence': signal_data['confidence']
                })
        
        # Sort by strength
        top_opportunities = sorted(opportunities, key=lambda x: x['strength'], reverse=True)[:top_n]
        
        if top_opportunities:
            print(f"\n🚀 Top {len(top_opportunities)} Trading Opportunities:")
            print("=" * 70)
            print(f"{'Rank':<5} {'Symbol':<12} {'Signal':<8} {'Strength':<10} {'Confidence':<12}")
            print("-" * 70)
            
            for i, opp in enumerate(top_opportunities, 1):
                signal_display = f"🟢 {opp['signal']}" if opp['signal'] == 'BUY' else f"🔴 {opp['signal']}"
                print(f"{i:<5} {opp['symbol']:<12} {signal_display:<8} {opp['strength']:>9.3f} {opp['confidence']:>10.1%}")
            
            print("=" * 70)
        else:
            print("📭 No actionable opportunities found")
        
        return top_opportunities
    
    def backtest_strategy(self, start_capital=10000):
        """Backtest the alpha strategy."""
        if not self.signals or not self.data:
            print("❌ Need both signals and data for backtesting.")
            return
        
        print(f"\n🔄 Backtesting Alpha Strategy (Starting Capital: ${start_capital:,})")
        print("=" * 80)
        
        results = {}
        
        for symbol in self.selected_stocks:
            if symbol in self.signals and symbol in self.data:
                try:
                    # Get price data and signals
                    price_data = self.data[symbol].copy()
                    signal_data = self.signals[symbol]
                    
                    if 'all_signals' not in signal_data:
                        continue
                    
                    # Align signals with price data
                    signals = signal_data['all_signals']
                    min_len = min(len(signals), len(price_data))
                    
                    if min_len < 10:  # Need minimum data
                        continue
                    
                    price_subset = price_data.tail(min_len).copy()
                    signals_subset = signals[-min_len:]
                    
                    # Calculate returns
                    price_subset['returns'] = price_subset['Close'].pct_change()
                    
                    # Convert signals to positions
                    positions = []
                    for sig in signals_subset:
                        if sig == 'BUY':
                            positions.append(1)
                        elif sig == 'SELL':
                            positions.append(-1)
                        else:
                            positions.append(0)
                    
                    # Calculate strategy returns
                    price_subset['position'] = positions
                    price_subset['strategy_returns'] = price_subset['position'].shift(1) * price_subset['returns']
                    
                    # Performance metrics
                    total_return = (1 + price_subset['strategy_returns']).prod() - 1
                    buy_hold_return = (1 + price_subset['returns']).prod() - 1
                    
                    volatility = price_subset['strategy_returns'].std() * np.sqrt(252)
                    sharpe = (price_subset['strategy_returns'].mean() / price_subset['strategy_returns'].std() * np.sqrt(252)) if price_subset['strategy_returns'].std() > 0 else 0
                    
                    results[symbol] = {
                        'total_return': total_return,
                        'buy_hold_return': buy_hold_return,
                        'excess_return': total_return - buy_hold_return,
                        'volatility': volatility,
                        'sharpe_ratio': sharpe,
                        'final_value': start_capital * (1 + total_return)
                    }
                    
                except Exception as e:
                    print(f"❌ Backtest failed for {symbol}: {e}")
        
        # Display results
        if results:
            print(f"{'Symbol':<12} {'Strategy':<10} {'Buy&Hold':<10} {'Excess':<8} {'Sharpe':<8} {'Final $':<10}")
            print("-" * 80)
            
            total_final_value = 0
            for symbol, result in results.items():
                print(f"{symbol:<12} {result['total_return']:>8.2%} {result['buy_hold_return']:>9.2%} "
                      f"{result['excess_return']:>6.2%} {result['sharpe_ratio']:>7.2f} "
                      f"${result['final_value']:>8,.0f}")
                total_final_value += result['final_value']
            
            if len(results) > 1:
                print("-" * 80)
                portfolio_return = (total_final_value / (start_capital * len(results))) - 1
                print(f"{'PORTFOLIO':<12} {portfolio_return:>8.2%} {'':>9} {'':>6} {'':>7} ${total_final_value:>8,.0f}")
        
        print("=" * 80)
        return results
    
    def plot_analysis(self, symbol):
        """Plot comprehensive analysis for a symbol."""
        if symbol not in self.data or symbol not in self.signals:
            print(f"❌ No data/signals available for {symbol}")
            return
        
        try:
            price_data = self.data[symbol]
            signal_data = self.signals[symbol]
            
            fig, axes = plt.subplots(2, 2, figsize=(15, 10))
            fig.suptitle(f'Alpha Analysis - {symbol}', fontsize=16)
            
            # Price chart with signals
            axes[0, 0].plot(price_data.index, price_data['Close'], label='Price', color='black', linewidth=1)
            
            # Add signal markers (simplified)
            recent_data = price_data.tail(len(signal_data.get('all_signals', [])))
            if 'all_signals' in signal_data:
                buy_points = []
                sell_points = []
                for i, sig in enumerate(signal_data['all_signals']):
                    if i < len(recent_data):
                        if sig == 'BUY':
                            buy_points.append((recent_data.index[i], recent_data.iloc[i]['Close']))
                        elif sig == 'SELL':
                            sell_points.append((recent_data.index[i], recent_data.iloc[i]['Close']))
                
                if buy_points:
                    buy_dates, buy_prices = zip(*buy_points)
                    axes[0, 0].scatter(buy_dates, buy_prices, color='green', marker='^', s=30, label='Buy Signal')
                
                if sell_points:
                    sell_dates, sell_prices = zip(*sell_points)
                    axes[0, 0].scatter(sell_dates, sell_prices, color='red', marker='v', s=30, label='Sell Signal')
            
            axes[0, 0].set_title('Price with Trading Signals')
            axes[0, 0].legend()
            axes[0, 0].grid(True, alpha=0.3)
            
            # Alpha score over time
            if 'composite_alpha' in signal_data:
                composite_alpha = signal_data['composite_alpha']
                axes[0, 1].plot(composite_alpha.index, composite_alpha, label='Composite Alpha', color='blue')
                axes[0, 1].axhline(y=0.5, color='green', linestyle='--', alpha=0.7, label='Buy Threshold')
                axes[0, 1].axhline(y=-0.5, color='red', linestyle='--', alpha=0.7, label='Sell Threshold')
                axes[0, 1].axhline(y=0, color='gray', linestyle='-', alpha=0.5)
                axes[0, 1].set_title('Composite Alpha Score')
                axes[0, 1].legend()
                axes[0, 1].grid(True, alpha=0.3)
            
            # Volume analysis
            axes[1, 0].bar(price_data.index, price_data['Volume'], alpha=0.7, color='orange')
            vol_ma = price_data['Volume'].rolling(20).mean()
            axes[1, 0].plot(price_data.index, vol_ma, color='red', label='20-day MA')
            axes[1, 0].set_title('Volume Analysis')
            axes[1, 0].legend()
            axes[1, 0].grid(True, alpha=0.3)
            
            # Returns distribution
            returns = price_data['Close'].pct_change().dropna()
            axes[1, 1].hist(returns, bins=50, alpha=0.7, color='purple', edgecolor='black')
            axes[1, 1].axvline(returns.mean(), color='red', linestyle='--', label=f'Mean: {returns.mean():.4f}')
            axes[1, 1].set_title('Returns Distribution')
            axes[1, 1].legend()
            axes[1, 1].grid(True, alpha=0.3)
            
            plt.tight_layout()
            plt.savefig(f'{symbol}_analysis.png', dpi=300, bbox_inches='tight')
            plt.show()
            
            print(f"📊 Analysis chart saved as '{symbol}_analysis.png'")
            
        except Exception as e:
            print(f"❌ Plotting failed for {symbol}: {e}")
    
    def _calculate_rsi(self, prices, window=14):
        """Calculate RSI indicator."""
        delta = prices.diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=window).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=window).mean()
        rs = gain / loss
        return 100 - (100 / (1 + rs))
    
    def interactive_menu(self):
        """Interactive command-line interface."""
        while True:
            print(f"\n🎯 Ultimate Alpha System - Main Menu")
            print("=" * 50)
            print("1. Search and add stocks")
            print("2. Show selected stocks")
            print("3. Remove stock")
            print("4. Fetch data for selected stocks")
            print("5. Calculate alpha factors")
            print("6. Generate trading signals")
            print("7. Show current signals")
            print("8. Get top opportunities")
            print("9. Backtest strategy")
            print("10. Plot analysis for a stock")
            print("11. Quick analysis (all steps)")
            print("0. Exit")
            print("=" * 50)
            
            try:
                choice = input("Enter your choice (0-11): ").strip()
                
                if choice == '0':
                    print("👋 Goodbye!")
                    break
                
                elif choice == '1':
                    query = input("Enter stock name or symbol to search: ").strip()
                    if query:
                        matches = self.search_stocks(query)
                        if matches:
                            symbol_input = input("Enter symbol to add (or press Enter to skip): ").strip()
                            if symbol_input:
                                self.add_stock(symbol_input)
                
                elif choice == '2':
                    self.show_selected_stocks()
                
                elif choice == '3':
                    symbol = input("Enter symbol to remove: ").strip()
                    if symbol:
                        self.remove_stock(symbol)
                
                elif choice == '4':
                    period = input("Enter period (1y, 6mo, 3mo, 1mo) [default: 1y]: ").strip() or '1y'
                    self.fetch_data(period)
                
                elif choice == '5':
                    self.calculate_all_alphas()
                
                elif choice == '6':
                    self.generate_signals()
                
                elif choice == '7':
                    self.show_current_signals()
                
                elif choice == '8':
                    top_n = input("How many top opportunities? [default: 10]: ").strip()
                    top_n = int(top_n) if top_n.isdigit() else 10
                    self.get_top_opportunities(top_n)
                
                elif choice == '9':
                    capital = input("Starting capital [default: $10,000]: ").strip()
                    capital = int(capital.replace('$', '').replace(',', '')) if capital else 10000
                    self.backtest_strategy(capital)
                
                elif choice == '10':
                    symbol = input("Enter symbol to plot: ").strip()
                    if symbol:
                        self.plot_analysis(symbol.upper())
                
                elif choice == '11':
                    print("🚀 Running quick analysis...")
                    if not self.selected_stocks:
                        print("❌ No stocks selected. Please add stocks first.")
                        continue
                    
                    self.fetch_data()
                    self.calculate_all_alphas()
                    self.generate_signals()
                    self.show_current_signals()
                    self.get_top_opportunities()
                
                else:
                    print("❌ Invalid choice. Please try again.")
                
            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"❌ Error: {e}")

def main():
    """Main function to run the ultimate alpha system."""
    print("🌟 Welcome to the Ultimate Alpha System!")
    
    # Initialize system
    alpha_system = UltimateAlphaSystem()
    
    # Start interactive menu
    alpha_system.interactive_menu()
    
    return alpha_system

if __name__ == "__main__":
    system = main()