"""
Alpha System Web UI
Simple web interface for the Ultimate Alpha System
"""

import streamlit as st
import pandas as pd
import numpy as np
import yfinance as yf
import matplotlib.pyplot as plt
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Import the main system
from ultimate_alpha_system import UltimateAlphaSystem

def apply_premium_styling():
    """Apply premium financial platform styling."""
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500;600&display=swap');
    
    :root {
        --primary-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        --secondary-gradient: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        --success-gradient: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        --danger-gradient: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
        --warning-gradient: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);
        --dark-gradient: linear-gradient(135deg, #2c3e50 0%, #34495e 100%);
        --light-gradient: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
        
        --text-primary: #1a1a1a;
        --text-secondary: #6c757d;
        --text-muted: #adb5bd;
        --border-color: #e9ecef;
        --shadow-light: 0 2px 10px rgba(0,0,0,0.08);
        --shadow-medium: 0 8px 30px rgba(0,0,0,0.12);
        --shadow-heavy: 0 20px 60px rgba(0,0,0,0.15);
    }
    
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        color: var(--text-primary);
    }
    
    .main-container {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(20px);
        border-radius: 24px;
        margin: 2rem;
        padding: 0;
        box-shadow: var(--shadow-heavy);
        border: 1px solid rgba(255, 255, 255, 0.2);
        overflow: hidden;
    }
    
    .hero-section {
        background: var(--primary-gradient);
        padding: 4rem 3rem;
        text-align: center;
        position: relative;
        overflow: hidden;
    }
    
    .hero-section::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs><pattern id="grain" width="100" height="100" patternUnits="userSpaceOnUse"><circle cx="25" cy="25" r="1" fill="white" opacity="0.1"/><circle cx="75" cy="75" r="1" fill="white" opacity="0.1"/><circle cx="50" cy="10" r="0.5" fill="white" opacity="0.1"/><circle cx="10" cy="60" r="0.5" fill="white" opacity="0.1"/><circle cx="90" cy="40" r="0.5" fill="white" opacity="0.1"/></pattern></defs><rect width="100" height="100" fill="url(%23grain)"/></svg>');
        pointer-events: none;
    }
    
    .hero-title {
        font-size: 3.5rem;
        font-weight: 800;
        color: white;
        margin: 0 0 1rem 0;
        letter-spacing: -0.02em;
        line-height: 1.1;
    }
    
    .hero-subtitle {
        font-size: 1.25rem;
        color: rgba(255, 255, 255, 0.9);
        font-weight: 400;
        margin: 0;
        max-width: 600px;
        margin: 0 auto;
        line-height: 1.6;
    }
    
    .content-section {
        padding: 3rem;
        background: white;
    }
    
    .sidebar-container {
        background: linear-gradient(180deg, #f8f9fa 0%, #ffffff 100%);
        border-right: 1px solid var(--border-color);
        min-height: 100vh;
        padding: 2rem 1.5rem;
    }
    
    .sidebar-header {
        text-align: center;
        padding: 1.5rem 0 2rem 0;
        border-bottom: 1px solid var(--border-color);
        margin-bottom: 2rem;
    }
    
    .sidebar-title {
        font-size: 1.5rem;
        font-weight: 700;
        color: var(--text-primary);
        margin: 0 0 0.5rem 0;
    }
    
    .sidebar-subtitle {
        font-size: 0.875rem;
        color: var(--text-secondary);
        margin: 0;
    }
    
    .premium-card {
        background: white;
        border-radius: 16px;
        padding: 2rem;
        margin: 1.5rem 0;
        box-shadow: var(--shadow-light);
        border: 1px solid var(--border-color);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        position: relative;
        overflow: hidden;
    }
    
    .premium-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: var(--primary-gradient);
    }
    
    .premium-card:hover {
        transform: translateY(-4px);
        box-shadow: var(--shadow-medium);
    }
    
    .section-title {
        font-size: 2rem;
        font-weight: 700;
        color: var(--text-primary);
        margin: 0 0 2rem 0;
        position: relative;
        padding-bottom: 1rem;
    }
    
    .section-title::after {
        content: '';
        position: absolute;
        bottom: 0;
        left: 0;
        width: 60px;
        height: 3px;
        background: var(--primary-gradient);
        border-radius: 2px;
    }
    
    .metric-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 1.5rem;
        margin: 2rem 0;
    }
    
    .metric-item {
        background: white;
        border-radius: 12px;
        padding: 1.5rem;
        text-align: center;
        box-shadow: var(--shadow-light);
        border: 1px solid var(--border-color);
        transition: all 0.3s ease;
    }
    
    .metric-item:hover {
        transform: translateY(-2px);
        box-shadow: var(--shadow-medium);
    }
    
    .metric-value {
        font-size: 2rem;
        font-weight: 700;
        font-family: 'JetBrains Mono', monospace;
        margin: 0 0 0.5rem 0;
    }
    
    .metric-label {
        font-size: 0.875rem;
        color: var(--text-secondary);
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    .signal-badge {
        display: inline-flex;
        align-items: center;
        padding: 0.5rem 1rem;
        border-radius: 50px;
        font-weight: 600;
        font-size: 0.875rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin: 0.25rem;
    }
    
    .signal-buy {
        background: var(--success-gradient);
        color: white;
    }
    
    .signal-sell {
        background: var(--danger-gradient);
        color: white;
    }
    
    .signal-hold {
        background: var(--warning-gradient);
        color: var(--text-primary);
    }
    
    .data-table {
        background: white;
        border-radius: 12px;
        overflow: hidden;
        box-shadow: var(--shadow-light);
        border: 1px solid var(--border-color);
    }
    
    .opportunity-item {
        background: white;
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: var(--shadow-light);
        border: 1px solid var(--border-color);
        border-left: 4px solid transparent;
        transition: all 0.3s ease;
    }
    
    .opportunity-item:hover {
        transform: translateX(4px);
        box-shadow: var(--shadow-medium);
    }
    
    .opportunity-buy {
        border-left-color: #4facfe;
    }
    
    .opportunity-sell {
        border-left-color: #fa709a;
    }
    
    .btn-primary {
        background: var(--primary-gradient);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        font-size: 0.875rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        cursor: pointer;
        transition: all 0.3s ease;
        box-shadow: var(--shadow-light);
    }
    
    .btn-primary:hover {
        transform: translateY(-2px);
        box-shadow: var(--shadow-medium);
    }
    
    .input-field {
        background: white;
        border: 1px solid var(--border-color);
        border-radius: 8px;
        padding: 0.75rem 1rem;
        font-size: 0.875rem;
        transition: all 0.3s ease;
        width: 100%;
    }
    
    .input-field:focus {
        outline: none;
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }
    
    .stock-item {
        background: rgba(102, 126, 234, 0.05);
        border: 1px solid rgba(102, 126, 234, 0.2);
        border-radius: 8px;
        padding: 0.75rem 1rem;
        margin: 0.5rem 0;
        display: flex;
        justify-content: space-between;
        align-items: center;
        transition: all 0.3s ease;
    }
    
    .stock-item:hover {
        background: rgba(102, 126, 234, 0.1);
        transform: translateX(2px);
    }
    
    .stock-symbol {
        font-weight: 600;
        font-family: 'JetBrains Mono', monospace;
        color: var(--text-primary);
    }
    
    .remove-btn {
        background: var(--danger-gradient);
        color: white;
        border: none;
        border-radius: 50%;
        width: 24px;
        height: 24px;
        display: flex;
        align-items: center;
        justify-content: center;
        cursor: pointer;
        font-size: 0.75rem;
        transition: all 0.3s ease;
    }
    
    .remove-btn:hover {
        transform: scale(1.1);
    }
    
    .footer-section {
        background: var(--dark-gradient);
        color: white;
        text-align: center;
        padding: 3rem;
        margin-top: 4rem;
    }
    
    .footer-title {
        font-size: 1.5rem;
        font-weight: 700;
        margin: 0 0 0.5rem 0;
    }
    
    .footer-subtitle {
        color: rgba(255, 255, 255, 0.8);
        margin: 0 0 1rem 0;
    }
    
    .footer-credit {
        font-size: 0.875rem;
        color: rgba(255, 255, 255, 0.6);
        margin: 0;
    }
    
    /* Hide Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stDeployButton {display: none;}
    
    /* Custom scrollbar */
    ::-webkit-scrollbar {
        width: 6px;
    }
    
    ::-webkit-scrollbar-track {
        background: #f1f1f1;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #667eea, #764ba2);
        border-radius: 3px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(135deg, #764ba2, #667eea);
    }
    </style>
    """, unsafe_allow_html=True)

def main():
    st.set_page_config(
        page_title="Alpha Intelligence Platform",
        page_icon="⚡",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Apply premium styling
    apply_premium_styling()
    
    # Hero section
    st.markdown("""
    <div class="main-container">
        <div class="hero-section">
            <div class="hero-title">Alpha Intelligence Platform</div>
            <div class="hero-subtitle">Advanced quantitative analysis and algorithmic trading signals powered by institutional-grade alpha factors</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Initialize session state
    if 'alpha_system' not in st.session_state:
        st.session_state.alpha_system = UltimateAlphaSystem()
    
    alpha_system = st.session_state.alpha_system
    
    # Premium sidebar
    st.sidebar.markdown("""
    <div class="sidebar-header">
        <div class="sidebar-title">Portfolio Manager</div>
        <div class="sidebar-subtitle">Search and manage your investment universe</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Stock search
    search_query = st.sidebar.text_input("Search Securities", placeholder="Enter company name or ticker symbol", key="search_input")
    
    if search_query:
        matches = alpha_system.search_stocks(search_query)
        if matches:
            st.sidebar.markdown(f"**{len(matches)} securities found:**")
            for symbol, name in matches[:8]:
                if st.sidebar.button(f"ADD {symbol}", key=f"add_{symbol}", help=name):
                    alpha_system.add_stock(symbol)
                    st.success(f"Added {symbol} to portfolio")
                    st.rerun()
    
    # Manual stock input
    manual_symbol = st.sidebar.text_input("Direct Symbol Entry", placeholder="Enter ticker symbol")
    if st.sidebar.button("ADD TO PORTFOLIO", key="add_manual") and manual_symbol:
        if alpha_system.add_stock(manual_symbol.upper()):
            st.success(f"Added {manual_symbol.upper()} to portfolio")
            st.rerun()
    
    # Show selected stocks
    if alpha_system.selected_stocks:
        st.sidebar.markdown("**CURRENT PORTFOLIO**")
        
        for i, symbol in enumerate(alpha_system.selected_stocks):
            col1, col2 = st.sidebar.columns([4, 1])
            col1.markdown(f"""
            <div class="stock-item">
                <span class="stock-symbol">{symbol}</span>
            </div>
            """, unsafe_allow_html=True)
            if col2.button("×", key=f"remove_{symbol}", help="Remove from portfolio"):
                alpha_system.remove_stock(symbol)
                st.rerun()
    
    # Main content area
    if not alpha_system.selected_stocks:
        st.markdown("""
        <div class="content-section">
            <div class="premium-card" style="text-align: center; padding: 4rem 2rem;">
                <h2 style="color: var(--text-secondary); font-weight: 400; margin-bottom: 1rem;">
                    Build Your Investment Universe
                </h2>
                <p style="color: var(--text-muted); font-size: 1.1rem; max-width: 500px; margin: 0 auto;">
                    Search and add securities to your portfolio using the sidebar to begin advanced quantitative analysis
                </p>
            </div>
        </div>
        """, unsafe_allow_html=True)
        return
    
    # Analysis controls
    st.markdown("""
    <div class="content-section">
        <div class="section-title">Analysis Engine</div>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        period = st.selectbox("Data Period", ['1y', '6mo', '3mo', '1mo'], index=0)
        if st.button("FETCH DATA", key="fetch_data"):
            with st.spinner("Retrieving market data..."):
                alpha_system.fetch_data(period)
            st.success("Market data retrieved")
    
    with col2:
        if st.button("CALCULATE ALPHAS", key="calc_alphas"):
            if alpha_system.data:
                with st.spinner("Computing alpha factors..."):
                    alpha_system.calculate_all_alphas()
                st.success("Alpha factors computed")
            else:
                st.error("Market data required")
    
    with col3:
        if st.button("GENERATE SIGNALS", key="gen_signals"):
            if alpha_system.alphas:
                with st.spinner("Generating trading signals..."):
                    alpha_system.generate_signals()
                st.success("Trading signals generated")
            else:
                st.error("Alpha factors required")
    
    with col4:
        if st.button("FULL ANALYSIS", key="full_analysis"):
            with st.spinner("Running comprehensive analysis..."):
                alpha_system.fetch_data(period)
                alpha_system.calculate_all_alphas()
                alpha_system.generate_signals()
            st.success("Analysis complete")
    
    # Display results
    if alpha_system.signals:
        st.markdown("""
        <div class="content-section">
            <div class="section-title">Trading Intelligence</div>
        </div>
        """, unsafe_allow_html=True)
        
        # Create signals dataframe
        signals_data = []
        for symbol, signal_info in alpha_system.signals.items():
            signals_data.append({
                'Symbol': symbol,
                'Signal': signal_info['signal'],
                'Alpha Score': signal_info['alpha_score'],
                'Strength': signal_info['strength'],
                'Confidence': signal_info['confidence']
            })
        
        df_signals = pd.DataFrame(signals_data)
        df_signals = df_signals.sort_values('Strength', ascending=False)
        
        # Premium signal styling
        def style_signals(val):
            if val == 'BUY':
                return 'background: linear-gradient(135deg, #4facfe, #00f2fe); color: white; font-weight: 600; text-align: center; border-radius: 6px;'
            elif val == 'SELL':
                return 'background: linear-gradient(135deg, #fa709a, #fee140); color: white; font-weight: 600; text-align: center; border-radius: 6px;'
            else:
                return 'background: linear-gradient(135deg, #ffecd2, #fcb69f); color: #1a1a1a; font-weight: 600; text-align: center; border-radius: 6px;'
        
        styled_df = df_signals.style.applymap(style_signals, subset=['Signal']).format({
            'Alpha Score': '{:.4f}',
            'Strength': '{:.4f}',
            'Confidence': '{:.1%}'
        }).set_table_styles([
            {'selector': 'th', 'props': [('background-color', '#f8f9fa'), ('color', '#1a1a1a'), ('font-weight', '600')]},
            {'selector': 'td', 'props': [('padding', '12px'), ('border-bottom', '1px solid #e9ecef')]}
        ])
        
        st.markdown('<div class="data-table">', unsafe_allow_html=True)
        st.dataframe(styled_df, use_container_width=True, hide_index=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Top opportunities
        st.markdown("""
        <div class="content-section">
            <div class="section-title">Priority Opportunities</div>
        </div>
        """, unsafe_allow_html=True)
        
        opportunities = alpha_system.get_top_opportunities(5)
        
        if opportunities:
            for i, opp in enumerate(opportunities, 1):
                opportunity_class = "opportunity-buy" if opp['signal'] == 'BUY' else "opportunity-sell"
                
                st.markdown(f"""
                <div class="opportunity-item {opportunity_class}">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <div>
                            <div style="font-size: 1.25rem; font-weight: 700; color: var(--text-primary); margin-bottom: 0.25rem;">
                                {opp['symbol']}
                            </div>
                            <span class="signal-badge signal-{opp['signal'].lower()}">
                                {opp['signal']}
                            </span>
                        </div>
                        <div style="text-align: right;">
                            <div class="metric-grid" style="grid-template-columns: 1fr 1fr; gap: 1rem; margin: 0;">
                                <div class="metric-item" style="margin: 0; padding: 0.75rem;">
                                    <div class="metric-value" style="font-size: 1.25rem;">{opp['strength']:.3f}</div>
                                    <div class="metric-label">Strength</div>
                                </div>
                                <div class="metric-item" style="margin: 0; padding: 0.75rem;">
                                    <div class="metric-value" style="font-size: 1.25rem;">{opp['confidence']:.0%}</div>
                                    <div class="metric-label">Confidence</div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
    
    # Individual stock analysis
    if alpha_system.data:
        st.markdown("""
        <div class="content-section">
            <div class="section-title">Security Analysis</div>
        </div>
        """, unsafe_allow_html=True)
        
        selected_symbol = st.selectbox("Select stock for detailed analysis:", alpha_system.selected_stocks)
        
        if selected_symbol and selected_symbol in alpha_system.data:
            col1, col2 = st.columns(2)
            
            with col1:
                # Price chart
                price_data = alpha_system.data[selected_symbol]
                st.markdown(f"**{selected_symbol} Price Analysis**")
                
                fig, ax = plt.subplots(figsize=(12, 6))
                ax.plot(price_data.index, price_data['Close'], linewidth=2, color='#667eea')
                ax.set_title(f'{selected_symbol} Price Movement', fontsize=16, fontweight='bold', pad=20)
                ax.grid(True, alpha=0.2)
                ax.set_facecolor('#fafafa')
                fig.patch.set_facecolor('white')
                st.pyplot(fig)
            
            with col2:
                # Key metrics
                st.markdown("**Key Performance Metrics**")
                
                if selected_symbol in alpha_system.signals:
                    signal_info = alpha_system.signals[selected_symbol]
                    
                    # Recent performance
                    recent_return = (price_data['Close'].iloc[-1] / price_data['Close'].iloc[-30] - 1) * 100
                    volatility = price_data['Close'].pct_change().std() * np.sqrt(252) * 100
                    
                    st.markdown(f"""
                    <div class="metric-grid">
                        <div class="metric-item">
                            <div class="metric-value signal-{signal_info['signal'].lower()}" style="font-size: 1.5rem; padding: 0.5rem; border-radius: 8px; margin-bottom: 0.5rem;">
                                {signal_info['signal']}
                            </div>
                            <div class="metric-label">Current Signal</div>
                        </div>
                        <div class="metric-item">
                            <div class="metric-value">{signal_info['alpha_score']:.4f}</div>
                            <div class="metric-label">Alpha Score</div>
                        </div>
                        <div class="metric-item">
                            <div class="metric-value">{signal_info['strength']:.4f}</div>
                            <div class="metric-label">Signal Strength</div>
                        </div>
                        <div class="metric-item">
                            <div class="metric-value">{signal_info['confidence']:.0%}</div>
                            <div class="metric-label">Confidence</div>
                        </div>
                        <div class="metric-item">
                            <div class="metric-value" style="color: {'#4facfe' if recent_return > 0 else '#fa709a'};">{recent_return:+.2f}%</div>
                            <div class="metric-label">30-Day Return</div>
                        </div>
                        <div class="metric-item">
                            <div class="metric-value">{volatility:.1f}%</div>
                            <div class="metric-label">Volatility</div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
    
    # Backtesting
    if alpha_system.signals and alpha_system.data:
        st.markdown("""
        <div class="content-section">
            <div class="section-title">Strategy Performance</div>
        </div>
        """, unsafe_allow_html=True)
        
        start_capital = st.number_input("Initial Capital ($)", value=100000, step=10000, format="%d")
        
        if st.button("RUN BACKTEST", key="run_backtest"):
            with st.spinner("Running backtest..."):
                results = alpha_system.backtest_strategy(start_capital)
            
            if results:
                st.markdown("**Performance Analysis**")
                
                backtest_data = []
                for symbol, result in results.items():
                    backtest_data.append({
                        'Security': symbol,
                        'Strategy Return': f"{result['total_return']:.2%}",
                        'Benchmark Return': f"{result['buy_hold_return']:.2%}",
                        'Alpha Generated': f"{result['excess_return']:.2%}",
                        'Sharpe Ratio': f"{result['sharpe_ratio']:.2f}",
                        'Final Value': f"${result['final_value']:,.0f}"
                    })
                
                df_backtest = pd.DataFrame(backtest_data)
                
                # Style the backtest results
                styled_backtest = df_backtest.style.set_table_styles([
                    {'selector': 'th', 'props': [('background-color', '#f8f9fa'), ('color', '#1a1a1a'), ('font-weight', '600')]},
                    {'selector': 'td', 'props': [('padding', '12px'), ('border-bottom', '1px solid #e9ecef')]}
                ])
                
                st.markdown('<div class="data-table">', unsafe_allow_html=True)
                st.dataframe(styled_backtest, use_container_width=True, hide_index=True)
                st.markdown('</div>', unsafe_allow_html=True)
    
    # Premium footer
    st.markdown("""
    <div class="footer-section">
        <div class="footer-title">Alpha Intelligence Platform</div>
        <div class="footer-subtitle">Institutional-grade quantitative analysis and algorithmic trading intelligence</div>
        <div class="footer-credit">Powered by advanced mathematical models and machine learning algorithms</div>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()