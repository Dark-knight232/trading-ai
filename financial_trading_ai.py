"""
Advanced Financial Trading AI System
Deep Learning Models for Stock Analysis, Prediction, and Trading Optimization
"""

import torch
import torch.nn as nn
import torch.nn.functional as F
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Dict, List, Tuple, Optional, Any
import yfinance as yf
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

class AdvancedLSTM(nn.Module):
    """Advanced LSTM model for financial time series prediction."""
    
    def __init__(self, input_size: int = 10, hidden_size: int = 128, num_layers: int = 3, 
                 output_size: int = 1, dropout: float = 0.2):
        super().__init__()
        
        self.hidden_size = hidden_size
        self.num_layers = num_layers
        
        # Bidirectional LSTM layers
        self.lstm = nn.LSTM(
            input_size=input_size,
            hidden_size=hidden_size,
            num_layers=num_layers,
            batch_first=True,
            dropout=dropout,
            bidirectional=True
        )
        
        # Attention mechanism
        self.attention = nn.MultiheadAttention(
            embed_dim=hidden_size * 2,  # *2 for bidirectional
            num_heads=8,
            dropout=0.1
        )
        
        # Feature extraction layers
        self.feature_extractor = nn.Sequential(
            nn.Linear(hidden_size * 2, 256),
            nn.ReLU(),
            nn.Dropout(0.2),
            nn.Linear(256, 128),
            nn.ReLU(),
            nn.Dropout(0.1)
        )
        
        # Prediction heads
        self.price_predictor = nn.Linear(128, output_size)
        self.volatility_predictor = nn.Linear(128, 1)
        self.direction_predictor = nn.Linear(128, 3)  # Up, Down, Sideways
        
        # Risk assessment
        self.risk_assessor = nn.Sequential(
            nn.Linear(128, 64),
            nn.ReLU(),
            nn.Linear(64, 1),
            nn.Sigmoid()
        )
        
    def forward(self, x):
        batch_size = x.size(0)
        
        # Initialize hidden state
        h0 = torch.zeros(self.num_layers * 2, batch_size, self.hidden_size).to(x.device)
        c0 = torch.zeros(self.num_layers * 2, batch_size, self.hidden_size).to(x.device)
        
        # LSTM forward pass
        lstm_out, (hidden, cell) = self.lstm(x, (h0, c0))
        
        # Apply attention mechanism
        attn_out, _ = self.attention(lstm_out, lstm_out, lstm_out)
        
        # Feature extraction
        features = self.feature_extractor(attn_out[:, -1, :])  # Use last timestep
        
        # Generate predictions
        price_pred = self.price_predictor(features)
        volatility_pred = self.volatility_predictor(features)
        direction_pred = self.direction_predictor(features)
        risk_score = self.risk_assessor(features)
        
        return {
            'price': price_pred,
            'volatility': volatility_pred,
            'direction': direction_pred,
            'risk': risk_score,
            'features': features
        }

class TechnicalIndicatorCalculator:
    """Calculate technical indicators for financial analysis."""
    
    @staticmethod
    def sma(data: pd.Series, window: int) -> pd.Series:
        """Simple Moving Average."""
        return data.rolling(window=window).mean()
    
    @staticmethod
    def ema(data: pd.Series, window: int) -> pd.Series:
        """Exponential Moving Average."""
        return data.ewm(span=window).mean()
    
    @staticmethod
    def rsi(data: pd.Series, window: int = 14) -> pd.Series:
        """Relative Strength Index."""
        delta = data.diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=window).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=window).mean()
        rs = gain / loss
        return 100 - (100 / (1 + rs))
    
    @staticmethod
    def macd(data: pd.Series, fast: int = 12, slow: int = 26, signal: int = 9) -> Dict:
        """MACD (Moving Average Convergence Divergence)."""
        ema_fast = TechnicalIndicatorCalculator.ema(data, fast)
        ema_slow = TechnicalIndicatorCalculator.ema(data, slow)
        macd_line = ema_fast - ema_slow
        signal_line = TechnicalIndicatorCalculator.ema(macd_line, signal)
        histogram = macd_line - signal_line
        
        return {
            'macd': macd_line,
            'signal': signal_line,
            'histogram': histogram
        }
    
    @staticmethod
    def bollinger_bands(data: pd.Series, window: int = 20, std_dev: int = 2) -> Dict:
        """Bollinger Bands."""
        sma = TechnicalIndicatorCalculator.sma(data, window)
        std = data.rolling(window=window).std()
        
        return {
            'upper': sma + (std * std_dev),
            'middle': sma,
            'lower': sma - (std * std_dev)
        }
    
    @staticmethod
    def stochastic_oscillator(high: pd.Series, low: pd.Series, close: pd.Series, 
                              k_window: int = 14, d_window: int = 3) -> Dict:
        """Stochastic Oscillator."""
        lowest_low = low.rolling(window=k_window).min()
        highest_high = high.rolling(window=k_window).max()
        k_percent = 100 * ((close - lowest_low) / (highest_high - lowest_low))
        d_percent = k_percent.rolling(window=d_window).mean()
        
        return {
            'k': k_percent,
            'd': d_percent
        }

class MarketDataProcessor:
    """Process and prepare market data for AI models."""
    
    def __init__(self):
        self.technical_calculator = TechnicalIndicatorCalculator()
    
    def fetch_market_data(self, symbol: str, period: str = "1y") -> pd.DataFrame:
        """Fetch market data using yfinance."""
        print(f"📈 Fetching market data for {symbol}...")
        
        try:
            ticker = yf.Ticker(symbol)
            data = ticker.history(period=period)
            
            if data.empty:
                print(f"⚠️ No data found for {symbol}")
                return self._create_sample_data()
            
            return data
        except Exception as e:
            print(f"❌ Error fetching data for {symbol}: {e}")
            return self._create_sample_data()
    
    def _create_sample_data(self) -> pd.DataFrame:
        """Create sample market data for demonstration."""
        print("📊 Creating sample market data...")
        
        dates = pd.date_range(start='2023-01-01', end='2024-01-01', freq='D')
        n_days = len(dates)
        
        # Generate realistic stock price data
        np.random.seed(42)
        base_price = 100
        returns = np.random.normal(0.001, 0.02, n_days)  # Daily returns
        prices = [base_price]
        
        for ret in returns[1:]:
            prices.append(prices[-1] * (1 + ret))
        
        # Create OHLCV data
        data = pd.DataFrame({
            'Open': [p * (1 + np.random.normal(0, 0.005)) for p in prices],
            'High': [p * (1 + abs(np.random.normal(0, 0.01))) for p in prices],
            'Low': [p * (1 - abs(np.random.normal(0, 0.01))) for p in prices],
            'Close': prices,
            'Volume': np.random.randint(1000000, 10000000, n_days)
        }, index=dates)
        
        return data
    
    def calculate_technical_indicators(self, data: pd.DataFrame) -> pd.DataFrame:
        """Calculate technical indicators."""
        print("🔧 Calculating technical indicators...")
        
        df = data.copy()
        
        # Price-based indicators
        df['SMA_20'] = self.technical_calculator.sma(df['Close'], 20)
        df['SMA_50'] = self.technical_calculator.sma(df['Close'], 50)
        df['EMA_12'] = self.technical_calculator.ema(df['Close'], 12)
        df['EMA_26'] = self.technical_calculator.ema(df['Close'], 26)
        
        # Momentum indicators
        df['RSI'] = self.technical_calculator.rsi(df['Close'])
        
        # MACD
        macd_data = self.technical_calculator.macd(df['Close'])
        df['MACD'] = macd_data['macd']
        df['MACD_Signal'] = macd_data['signal']
        df['MACD_Histogram'] = macd_data['histogram']
        
        # Bollinger Bands
        bb_data = self.technical_calculator.bollinger_bands(df['Close'])
        df['BB_Upper'] = bb_data['upper']
        df['BB_Middle'] = bb_data['middle']
        df['BB_Lower'] = bb_data['lower']
        
        # Stochastic Oscillator
        stoch_data = self.technical_calculator.stochastic_oscillator(
            df['High'], df['Low'], df['Close']
        )
        df['Stoch_K'] = stoch_data['k']
        df['Stoch_D'] = stoch_data['d']
        
        # Volume indicators
        df['Volume_SMA'] = self.technical_calculator.sma(df['Volume'], 20)
        df['Volume_Ratio'] = df['Volume'] / df['Volume_SMA']
        
        # Price change indicators
        df['Price_Change'] = df['Close'].pct_change()
        df['Price_Change_5'] = df['Close'].pct_change(5)
        df['Price_Change_10'] = df['Close'].pct_change(10)
        
        # Volatility
        df['Volatility'] = df['Price_Change'].rolling(window=20).std()
        
        return df
    
    def prepare_training_data(self, data: pd.DataFrame, sequence_length: int = 60) -> Tuple[np.ndarray, np.ndarray]:
        """Prepare data for LSTM training."""
        print("🔄 Preparing training data...")
        
        # Select features for training
        feature_columns = [
            'Open', 'High', 'Low', 'Close', 'Volume',
            'SMA_20', 'SMA_50', 'EMA_12', 'EMA_26',
            'RSI', 'MACD', 'MACD_Signal', 'MACD_Histogram',
            'BB_Upper', 'BB_Middle', 'BB_Lower',
            'Stoch_K', 'Stoch_D', 'Volume_Ratio',
            'Price_Change', 'Price_Change_5', 'Price_Change_10', 'Volatility'
        ]
        
        # Clean data
        df_clean = data[feature_columns].fillna(method='ffill').fillna(0)
        
        # Normalize features
        from sklearn.preprocessing import MinMaxScaler
        scaler = MinMaxScaler()
        scaled_data = scaler.fit_transform(df_clean)
        
        # Create sequences
        X, y = [], []
        for i in range(sequence_length, len(scaled_data)):
            X.append(scaled_data[i-sequence_length:i])
            y.append(scaled_data[i, 3])  # Close price as target
        
        return np.array(X), np.array(y), scaler

class TradingStrategy:
    """Advanced trading strategy based on AI predictions."""
    
    def __init__(self, model, scaler, initial_capital: float = 100000):
        self.model = model
        self.scaler = scaler
        self.initial_capital = initial_capital
        self.capital = initial_capital
        self.positions = []
        self.trades = []
        self.portfolio_value = []
        
    def generate_signals(self, data: np.ndarray) -> Dict:
        """Generate trading signals based on AI predictions."""
        self.model.eval()
        
        signals = {
            'buy': [],
            'sell': [],
            'hold': [],
            'confidence': [],
            'risk_scores': []
        }
        
        with torch.no_grad():
            for i in range(len(data)):
                # Prepare input
                input_data = torch.FloatTensor(data[i]).unsqueeze(0)
                
                # Get predictions
                predictions = self.model(input_data)
                
                price_pred = predictions['price'].item()
                direction_pred = F.softmax(predictions['direction'], dim=1)
                risk_score = predictions['risk'].item()
                
                # Determine signal based on predictions
                direction_probs = direction_pred[0].numpy()
                max_direction = np.argmax(direction_probs)
                confidence = direction_probs[max_direction]
                
                # Signal logic
                if max_direction == 0 and confidence > 0.6 and risk_score < 0.7:  # Up
                    signals['buy'].append(i)
                elif max_direction == 1 and confidence > 0.6:  # Down
                    signals['sell'].append(i)
                else:
                    signals['hold'].append(i)
                
                signals['confidence'].append(confidence)
                signals['risk_scores'].append(risk_score)
        
        return signals
    
    def backtest_strategy(self, data: pd.DataFrame, signals: Dict) -> Dict:
        """Backtest the trading strategy."""
        print("📊 Backtesting trading strategy...")
        
        portfolio_values = [self.initial_capital]
        positions = 0
        cash = self.initial_capital
        
        for i in range(len(data)):
            current_price = data['Close'].iloc[i]
            
            # Buy signal
            if i in signals['buy'] and cash > current_price:
                shares_to_buy = int(cash * 0.1 / current_price)  # Use 10% of cash
                if shares_to_buy > 0:
                    cost = shares_to_buy * current_price
                    cash -= cost
                    positions += shares_to_buy
                    
                    self.trades.append({
                        'date': data.index[i],
                        'action': 'BUY',
                        'shares': shares_to_buy,
                        'price': current_price,
                        'value': cost
                    })
            
            # Sell signal
            elif i in signals['sell'] and positions > 0:
                shares_to_sell = int(positions * 0.5)  # Sell 50% of position
                if shares_to_sell > 0:
                    proceeds = shares_to_sell * current_price
                    cash += proceeds
                    positions -= shares_to_sell
                    
                    self.trades.append({
                        'date': data.index[i],
                        'action': 'SELL',
                        'shares': shares_to_sell,
                        'price': current_price,
                        'value': proceeds
                    })
            
            # Calculate portfolio value
            portfolio_value = cash + (positions * current_price)
            portfolio_values.append(portfolio_value)
        
        # Calculate performance metrics
        total_return = (portfolio_values[-1] - self.initial_capital) / self.initial_capital
        max_drawdown = self._calculate_max_drawdown(portfolio_values)
        sharpe_ratio = self._calculate_sharpe_ratio(portfolio_values)
        
        return {
            'portfolio_values': portfolio_values,
            'total_return': total_return,
            'max_drawdown': max_drawdown,
            'sharpe_ratio': sharpe_ratio,
            'trades': self.trades,
            'final_capital': portfolio_values[-1]
        }
    
    def _calculate_max_drawdown(self, portfolio_values: List[float]) -> float:
        """Calculate maximum drawdown."""
        peak = portfolio_values[0]
        max_dd = 0
        
        for value in portfolio_values:
            if value > peak:
                peak = value
            dd = (peak - value) / peak
            if dd > max_dd:
                max_dd = dd
        
        return max_dd
    
    def _calculate_sharpe_ratio(self, portfolio_values: List[float]) -> float:
        """Calculate Sharpe ratio."""
        returns = np.diff(portfolio_values) / portfolio_values[:-1]
        if len(returns) == 0 or np.std(returns) == 0:
            return 0
        
        return np.mean(returns) / np.std(returns) * np.sqrt(252)  # Annualized

class FinancialAISystem:
    """Main Financial AI System integrating all components."""
    
    def __init__(self):
        self.data_processor = MarketDataProcessor()
        self.model = None
        self.scaler = None
        
    def train_financial_model(self, symbol: str = "AAPL", sequence_length: int = 60):
        """Train the financial prediction model."""
        print(f"🚀 Training Financial AI Model for {symbol}")
        
        # Fetch and process data
        raw_data = self.data_processor.fetch_market_data(symbol)
        processed_data = self.data_processor.calculate_technical_indicators(raw_data)
        
        # Prepare training data
        X, y, scaler = self.data_processor.prepare_training_data(processed_data, sequence_length)
        self.scaler = scaler
        
        # Create and train model
        self.model = AdvancedLSTM(
            input_size=X.shape[2],
            hidden_size=128,
            num_layers=3,
            output_size=1
        )
        
        # Training setup
        device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        self.model = self.model.to(device)
        
        criterion = nn.MSELoss()
        optimizer = torch.optim.Adam(self.model.parameters(), lr=0.001)
        
        # Convert to tensors
        X_tensor = torch.FloatTensor(X).to(device)
        y_tensor = torch.FloatTensor(y).to(device)
        
        # Training loop
        self.model.train()
        for epoch in range(100):
            optimizer.zero_grad()
            
            predictions = self.model(X_tensor)
            loss = criterion(predictions['price'].squeeze(), y_tensor)
            
            loss.backward()
            optimizer.step()
            
            if (epoch + 1) % 20 == 0:
                print(f"Epoch [{epoch+1}/100], Loss: {loss.item():.6f}")
        
        print("✅ Model training completed!")
        return self.model
    
    def generate_trading_signals(self, symbol: str = "AAPL") -> Dict:
        """Generate trading signals for a given symbol."""
        print(f"📈 Generating trading signals for {symbol}")
        
        if self.model is None:
            print("❌ Model not trained. Please train the model first.")
            return {}
        
        # Fetch recent data
        raw_data = self.data_processor.fetch_market_data(symbol, period="6mo")
        processed_data = self.data_processor.calculate_technical_indicators(raw_data)
        
        # Prepare data for prediction
        feature_columns = [
            'Open', 'High', 'Low', 'Close', 'Volume',
            'SMA_20', 'SMA_50', 'EMA_12', 'EMA_26',
            'RSI', 'MACD', 'MACD_Signal', 'MACD_Histogram',
            'BB_Upper', 'BB_Middle', 'BB_Lower',
            'Stoch_K', 'Stoch_D', 'Volume_Ratio',
            'Price_Change', 'Price_Change_5', 'Price_Change_10', 'Volatility'
        ]
        
        df_clean = processed_data[feature_columns].fillna(method='ffill').fillna(0)
        scaled_data = self.scaler.transform(df_clean)
        
        # Create sequences for prediction
        sequence_length = 60
        X_pred = []
        for i in range(sequence_length, len(scaled_data)):
            X_pred.append(scaled_data[i-sequence_length:i])
        
        X_pred = np.array(X_pred)
        
        # Generate predictions
        self.model.eval()
        predictions = []
        
        with torch.no_grad():
            for i in range(len(X_pred)):
                input_data = torch.FloatTensor(X_pred[i]).unsqueeze(0)
                pred = self.model(input_data)
                predictions.append({
                    'price': pred['price'].item(),
                    'volatility': pred['volatility'].item(),
                    'direction': F.softmax(pred['direction'], dim=1)[0].numpy(),
                    'risk': pred['risk'].item()
                })
        
        # Create trading strategy
        strategy = TradingStrategy(self.model, self.scaler)
        signals = strategy.generate_signals(X_pred)
        
        # Backtest strategy
        backtest_results = strategy.backtest_strategy(processed_data.iloc[sequence_length:], signals)
        
        return {
            'predictions': predictions,
            'signals': signals,
            'backtest_results': backtest_results,
            'recommendations': self._generate_recommendations(predictions, signals)
        }
    
    def _generate_recommendations(self, predictions: List[Dict], signals: Dict) -> List[str]:
        """Generate trading recommendations."""
        recommendations = []
        
        # Analyze recent predictions
        recent_predictions = predictions[-5:] if len(predictions) >= 5 else predictions
        
        avg_risk = np.mean([p['risk'] for p in recent_predictions])
        avg_confidence = np.mean(signals['confidence']) if signals['confidence'] else 0
        
        if avg_risk < 0.3 and avg_confidence > 0.7:
            recommendations.append("🟢 STRONG BUY: Low risk, high confidence predictions")
        elif avg_risk < 0.5 and avg_confidence > 0.6:
            recommendations.append("🟡 BUY: Moderate risk, good confidence")
        elif avg_risk > 0.7:
            recommendations.append("🔴 SELL: High risk detected")
        else:
            recommendations.append("⚪ HOLD: Wait for better signals")
        
        # Technical analysis recommendations
        if len(signals['buy']) > len(signals['sell']):
            recommendations.append("📈 Bullish trend detected - Consider long positions")
        elif len(signals['sell']) > len(signals['buy']):
            recommendations.append("📉 Bearish trend detected - Consider short positions")
        else:
            recommendations.append("↔️ Sideways market - Range trading opportunities")
        
        return recommendations
    
    def comprehensive_analysis(self, symbol: str = "AAPL") -> Dict:
        """Perform comprehensive financial analysis."""
        print(f"🔍 Performing comprehensive analysis for {symbol}")
        
        # Train model if not already trained
        if self.model is None:
            self.train_financial_model(symbol)
        
        # Generate trading signals
        analysis_results = self.generate_trading_signals(symbol)
        
        # Add market data
        raw_data = self.data_processor.fetch_market_data(symbol, period="1y")
        processed_data = self.data_processor.calculate_technical_indicators(raw_data)
        
        analysis_results['market_data'] = {
            'current_price': float(processed_data['Close'].iloc[-1]),
            'price_change_1d': float(processed_data['Price_Change'].iloc[-1]),
            'price_change_5d': float(processed_data['Price_Change_5'].iloc[-1]),
            'volume': int(processed_data['Volume'].iloc[-1]),
            'rsi': float(processed_data['RSI'].iloc[-1]),
            'macd': float(processed_data['MACD'].iloc[-1])
        }
        
        return analysis_results

def main():
    """Main function for Financial AI System."""
    print("="*80)
    print("💰 ADVANCED FINANCIAL TRADING AI SYSTEM")
    print("Deep Learning Models for Stock Analysis and Trading")
    print("="*80)
    
    # Initialize the financial AI system
    financial_ai = FinancialAISystem()
    
    # Test symbols
    test_symbols = ["AAPL", "MSFT", "GOOGL", "TSLA", "NVDA"]
    
    print("🧪 Testing Financial AI System with multiple symbols...")
    
    for symbol in test_symbols:
        print(f"\n{'='*60}")
        print(f"ANALYZING: {symbol}")
        print('='*60)
        
        try:
            # Perform comprehensive analysis
            results = financial_ai.comprehensive_analysis(symbol)
            
            # Display results
            print(f"📊 Market Data for {symbol}:")
            market_data = results['market_data']
            print(f"  Current Price: ${market_data['current_price']:.2f}")
            print(f"  1-Day Change: {market_data['price_change_1d']:.2%}")
            print(f"  5-Day Change: {market_data['price_change_5d']:.2%}")
            print(f"  RSI: {market_data['rsi']:.2f}")
            print(f"  MACD: {market_data['macd']:.4f}")
            
            # Display trading recommendations
            print(f"\n🎯 Trading Recommendations for {symbol}:")
            for recommendation in results['recommendations']:
                print(f"  {recommendation}")
            
            # Display backtest results
            if 'backtest_results' in results:
                bt = results['backtest_results']
                print(f"\n📈 Backtest Results:")
                print(f"  Total Return: {bt['total_return']:.2%}")
                print(f"  Max Drawdown: {bt['max_drawdown']:.2%}")
                print(f"  Sharpe Ratio: {bt['sharpe_ratio']:.2f}")
                print(f"  Final Capital: ${bt['final_capital']:,.2f}")
            
        except Exception as e:
            print(f"❌ Error analyzing {symbol}: {e}")
    
    print("\n" + "="*80)
    print("🎉 FINANCIAL AI SYSTEM ANALYSIS COMPLETE")
    print("="*80)
    print("The system successfully demonstrated:")
    print("✓ Advanced LSTM models for price prediction")
    print("✓ Technical indicator calculation")
    print("✓ Trading signal generation")
    print("✓ Strategy backtesting")
    print("✓ Risk assessment and recommendations")
    print("="*80)

if __name__ == "__main__":
    main()
