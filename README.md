# Ultimate Alpha System

## Overview
Complete stock analysis system with alpha factor generation, trading signals, and backtesting capabilities.

## Features
- **Global Stock Search**: Search and analyze any stock from US, Indian, European, Asian, and Crypto markets
- **20+ Alpha Factors**: Technical, statistical, and advanced quantitative factors
- **Real-time Signals**: BUY/SELL/HOLD signals with confidence levels
- **Backtesting**: Strategy performance analysis with risk metrics
- **Interactive UI**: Both command-line and web interfaces
- **Comprehensive Analysis**: Price charts, volume analysis, and performance metrics

## Alpha Factors Included
- **Technical**: Mean reversion, momentum, RSI, MACD, Bollinger Bands
- **Statistical**: Volatility, skewness, kurtosis, Sharpe ratios
- **Volume**: Volume ratios, volume-price trends, acceleration
- **Price Patterns**: High-low ratios, gaps, intraday patterns
- **Advanced**: VWAP divergence, composite scoring
- **Feed-forward Size**: 1024
- **Max Sequence Length**: 128
- **Dropout**: 0.1

## Files
- `advanced_transformer.py`: Main training script
- `test_advanced_model.py`: Model testing script
- `train_model.py`: Simple neural network training
- `test_model.py`: Simple model testing

## Usage

### Training
```python
python advanced_transformer.py
```

### Testing
```python
python test_advanced_model.py
```

## Requirements
- PyTorch 2.8.0+
- NumPy
- Matplotlib
- tqdm
- scikit-learn

## Training Results
- Final Training Loss: ~0.041
- Final Validation Loss: ~0.017
- Training completed successfully on CPU
- Model can generate coherent text from prompts

## Notes
- Model is optimized for CPU training
- CUDA support available if NVIDIA GPU is present
- Character-level tokenization used for simplicity
- Model can be extended with more training data

## Quick Start

### 1. Install Dependencies
```bash
pip install yfinance pandas numpy matplotlib streamlit
```

### 2. Run the System

**Command Line Interface:**
```bash
python ultimate_alpha_system.py
```

**Web Interface:**
```bash
streamlit run alpha_web_ui.py
```

## Usage

### Command Line Interface
1. **Search Stocks**: Search by name or symbol (e.g., "Apple", "AAPL", "Tesla")
2. **Add Stocks**: Add stocks to your analysis portfolio
3. **Fetch Data**: Download historical price data
4. **Calculate Alphas**: Generate 20+ alpha factors
5. **Generate Signals**: Create BUY/SELL/HOLD signals
6. **Backtest**: Test strategy performance
7. **Plot Analysis**: Visualize results

### Web Interface
- User-friendly web interface with Streamlit
- Interactive stock search and selection
- Real-time signal display
- Visual charts and analysis
- One-click backtesting

## Supported Markets
- **US**: AAPL, GOOGL, MSFT, TSLA, AMZN, NVDA, META, etc.
- **India**: RELIANCE.NS, TCS.NS, INFY.NS, HDFCBANK.NS, etc.
- **Europe**: ASML.AS, SAP, NESN.SW, NOVN.SW, etc.
- **Asia**: TSM, BABA, Samsung (005930.KS), etc.
- **Crypto**: BTC-USD, ETH-USD, BNB-USD, etc.
- **ETFs**: SPY, QQQ, GLD, etc.

## Example Output
```
🎯 Current Trading Signals:
================================================================================
Symbol       Signal   Alpha Score  Strength   Confidence
--------------------------------------------------------------------------------
AMZN         🟢 BUY        2.189     2.189       80.0%
AAPL         🔴 SELL      -0.194     0.194       75.0%
GOOGL        🟡 HOLD       0.098     0.098       60.0%
================================================================================
```

## Files Structure
- `ultimate_alpha_system.py` - Main alpha system with CLI
- `alpha_web_ui.py` - Web interface using Streamlit
- `requirements.txt` - Python dependencies
- `README.md` - This documentation

## Alpha System Features
- **Stock Search Database**: 100+ pre-configured stocks
- **Real-time Data**: Live market data via yfinance
- **Risk Management**: Confidence levels and signal strength
- **Performance Analytics**: Sharpe ratio, drawdown, returns
- **Customizable**: Add your own alpha factors and thresholds

## Getting Started
1. Run `python ultimate_alpha_system.py`
2. Choose option 1 to search for stocks
3. Add stocks to your portfolio
4. Run option 11 for quick complete analysis
5. View signals and top opportunities

🚀 **Happy Alpha Trading!**