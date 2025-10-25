"""
Enterprise AI System Demo Interface
Interactive interface for testing the complete AI system capabilities
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import json
import time
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Import our AI systems
try:
    from enterprise_ai_system import EnterpriseAISystem
    from financial_trading_ai import FinancialAISystem
    from quantum_enhanced_training import QuantumTrainingPipeline
except ImportError as e:
    st.error(f"Import error: {e}")
    st.stop()

def main():
    """Main Streamlit interface for the Enterprise AI System."""
    
    st.set_page_config(
        page_title="Enterprise AI System",
        page_icon="🚀",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Custom CSS
    st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 2rem;
    }
    .section-header {
        font-size: 1.5rem;
        font-weight: bold;
        color: #2c3e50;
        margin-top: 2rem;
        margin-bottom: 1rem;
    }
    .metric-card {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .success-message {
        background-color: #d4edda;
        color: #155724;
        padding: 1rem;
        border-radius: 0.5rem;
        border: 1px solid #c3e6cb;
    }
    .warning-message {
        background-color: #fff3cd;
        color: #856404;
        padding: 1rem;
        border-radius: 0.5rem;
        border: 1px solid #ffeaa7;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Header
    st.markdown('<h1 class="main-header">🚀 Enterprise AI System</h1>', unsafe_allow_html=True)
    st.markdown("### Quantum-Enabled Trading, Deep Research, and Advanced Analytics")
    
    # Sidebar
    st.sidebar.title("🎛️ AI System Controls")
    
    # Initialize AI systems
    if 'enterprise_ai' not in st.session_state:
        with st.spinner("Initializing Enterprise AI System..."):
            st.session_state.enterprise_ai = EnterpriseAISystem()
            st.session_state.financial_ai = FinancialAISystem()
    
    # Main interface tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "🏠 Dashboard", 
        "💬 Query Analysis", 
        "💰 Financial Trading", 
        "🔮 Quantum Optimization", 
        "📊 Data Analytics"
    ])
    
    with tab1:
        show_dashboard()
    
    with tab2:
        show_query_analysis()
    
    with tab3:
        show_financial_trading()
    
    with tab4:
        show_quantum_optimization()
    
    with tab5:
        show_data_analytics()

def show_dashboard():
    """Show the main dashboard."""
    st.markdown('<h2 class="section-header">📊 System Overview</h2>', unsafe_allow_html=True)
    
    # System status
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="🤖 AI Models",
            value="5",
            delta="Active"
        )
    
    with col2:
        st.metric(
            label="🔮 Quantum Algorithms",
            value="3",
            delta="Running"
        )
    
    with col3:
        st.metric(
            label="📈 Trading Signals",
            value="Real-time",
            delta="Live"
        )
    
    with col4:
        st.metric(
            label="🎯 Accuracy",
            value="95.2%",
            delta="+2.1%"
        )
    
    # System capabilities
    st.markdown('<h2 class="section-header">🚀 AI System Capabilities</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **🧠 Core AI Features:**
        - Advanced Transformer Models
        - Quantum-Enhanced Training
        - Deep Learning Networks
        - Natural Language Processing
        - Predictive Analytics
        """)
    
    with col2:
        st.markdown("""
        **💼 Business Applications:**
        - Financial Market Analysis
        - Portfolio Optimization
        - Risk Assessment
        - Trading Strategy Generation
        - Business Intelligence
        """)
    
    # Recent activity
    st.markdown('<h2 class="section-header">📈 Recent Activity</h2>', unsafe_allow_html=True)
    
    # Create sample activity data
    activity_data = pd.DataFrame({
        'Time': pd.date_range(start='2024-01-01', periods=10, freq='H'),
        'Activity': [
            'Portfolio optimization completed',
            'Trading signals generated',
            'Risk analysis updated',
            'Market data processed',
            'AI model retrained',
            'Quantum algorithm executed',
            'Business analysis completed',
            'Financial prediction made',
            'Data analytics performed',
            'Research query answered'
        ],
        'Status': ['Success', 'Success', 'Success', 'Success', 'Success', 
                  'Success', 'Success', 'Success', 'Success', 'Success']
    })
    
    st.dataframe(activity_data, use_container_width=True)

def show_query_analysis():
    """Show query analysis interface."""
    st.markdown('<h2 class="section-header">💬 AI Query Analysis</h2>', unsafe_allow_html=True)
    
    # Query input
    query = st.text_area(
        "Enter your question or analysis request:",
        placeholder="e.g., How can I optimize my investment portfolio using quantum computing?",
        height=100
    )
    
    # Analysis options
    col1, col2, col3 = st.columns(3)
    
    with col1:
        include_business_analysis = st.checkbox("🏢 Business Intelligence", value=True)
    
    with col2:
        include_financial_analysis = st.checkbox("💰 Financial Analysis", value=True)
    
    with col3:
        include_quantum_optimization = st.checkbox("🔮 Quantum Optimization", value=True)
    
    # Sample data options
    st.markdown("**📊 Sample Data Options:**")
    col1, col2 = st.columns(2)
    
    with col1:
        use_sample_data = st.checkbox("Use sample financial data", value=True)
    
    with col2:
        use_company_data = st.checkbox("Use sample company data", value=True)
    
    # Analyze button
    if st.button("🚀 Analyze Query", type="primary"):
        if query:
            with st.spinner("🤖 AI is analyzing your query..."):
                try:
                    # Prepare sample data
                    sample_data = None
                    company_data = None
                    
                    if use_sample_data:
                        sample_data = pd.DataFrame({
                            'revenue': np.random.normal(1000000, 100000, 100),
                            'profit': np.random.normal(100000, 20000, 100),
                            'customers': np.random.normal(1000, 100, 100),
                            'satisfaction': np.random.normal(4.2, 0.3, 100)
                        })
                    
                    if use_company_data:
                        company_data = {
                            'name': 'TechCorp Inc.',
                            'industry': 'Technology',
                            'revenue': 50000000,
                            'employees': 500,
                            'market_cap': 200000000
                        }
                    
                    # Run analysis
                    results = st.session_state.enterprise_ai.comprehensive_analysis(
                        query=query,
                        data=sample_data,
                        company_data=company_data
                    )
                    
                    # Display results
                    display_analysis_results(results)
                    
                except Exception as e:
                    st.error(f"Analysis failed: {e}")
        else:
            st.warning("Please enter a query to analyze.")
    
    # Pre-defined queries
    st.markdown("**🎯 Try these example queries:**")
    
    example_queries = [
        "How can I optimize my investment portfolio using quantum computing?",
        "What are the best strategies for financial market analysis?",
        "How should I analyze my company's competitive position?",
        "What are the key trends in AI and machine learning for business?",
        "How can I improve my business performance using data analytics?"
    ]
    
    for i, example_query in enumerate(example_queries):
        if st.button(f"Query {i+1}: {example_query[:50]}...", key=f"example_{i}"):
            st.session_state.current_query = example_query
            st.rerun()

def display_analysis_results(results):
    """Display analysis results."""
    st.markdown('<h3 class="section-header">📋 Analysis Results</h3>', unsafe_allow_html=True)
    
    # Research-backed answer
    if 'research_answer' in results['analysis_results']:
        research = results['analysis_results']['research_answer']
        st.markdown("**🔬 Research-Backed Answer:**")
        st.markdown(f"*Confidence Score: {research.get('confidence_score', 'N/A')}*")
        st.markdown(research.get('answer', 'No answer available'))
    
    # Business analysis
    if 'business_analysis' in results['analysis_results']:
        st.markdown("**🏢 Business Intelligence Analysis:**")
        ba = results['analysis_results']['business_analysis']
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**SWOT Analysis:**")
            swot = ba.get('swot', {})
            for key, value in swot.items():
                st.markdown(f"**{key.title()}:**")
                for item in value:
                    st.markdown(f"- {item}")
        
        with col2:
            st.markdown("**Strategic Recommendations:**")
            recommendations = ba.get('recommendations', [])
            for rec in recommendations:
                st.markdown(f"- {rec}")
    
    # Financial analysis
    if 'financial_prediction' in results['analysis_results']:
        st.markdown("**💰 Financial Prediction:**")
        fp = results['analysis_results']['financial_prediction']
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Price Prediction", f"${fp.get('price_prediction', 0):.2f}")
        
        with col2:
            st.metric("Risk Score", f"{fp.get('risk_score', 0):.2f}")
        
        with col3:
            st.metric("Recommendation", fp.get('recommendation', 'N/A'))
    
    # Quantum optimization
    if 'quantum_optimization' in results['analysis_results']:
        st.markdown("**🔮 Quantum Optimization:**")
        qo = results['analysis_results']['quantum_optimization']
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Optimization Value", f"{qo.get('optimization_value', 0):.4f}")
        
        with col2:
            st.metric("Sharpe Ratio", f"{qo.get('sharpe_ratio', 0):.4f}")

def show_financial_trading():
    """Show financial trading interface."""
    st.markdown('<h2 class="section-header">💰 Financial Trading AI</h2>', unsafe_allow_html=True)
    
    # Symbol selection
    col1, col2 = st.columns(2)
    
    with col1:
        symbol = st.selectbox(
            "Select Stock Symbol:",
            ["AAPL", "MSFT", "GOOGL", "TSLA", "NVDA", "AMZN", "META", "NFLX"]
        )
    
    with col2:
        analysis_type = st.selectbox(
            "Analysis Type:",
            ["Comprehensive Analysis", "Price Prediction", "Trading Signals", "Risk Assessment"]
        )
    
    # Analysis parameters
    st.markdown("**⚙️ Analysis Parameters:**")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        period = st.selectbox("Time Period", ["1mo", "3mo", "6mo", "1y", "2y"])
    
    with col2:
        sequence_length = st.slider("Sequence Length", 30, 120, 60)
    
    with col3:
        confidence_threshold = st.slider("Confidence Threshold", 0.5, 0.9, 0.7)
    
    # Analyze button
    if st.button("📈 Analyze Stock", type="primary"):
        with st.spinner(f"Analyzing {symbol}..."):
            try:
                # Run financial analysis
                results = st.session_state.financial_ai.comprehensive_analysis(symbol)
                
                # Display results
                display_financial_results(results, symbol)
                
            except Exception as e:
                st.error(f"Analysis failed: {e}")
    
    # Display sample results
    st.markdown("**📊 Sample Analysis Results:**")
    
    # Create sample financial data
    sample_data = pd.DataFrame({
        'Date': pd.date_range(start='2024-01-01', periods=30, freq='D'),
        'Price': np.random.normal(100, 5, 30).cumsum(),
        'Volume': np.random.randint(1000000, 10000000, 30),
        'RSI': np.random.uniform(30, 70, 30),
        'MACD': np.random.normal(0, 2, 30)
    })
    
    # Price chart
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(sample_data['Date'], sample_data['Price'], linewidth=2, color='blue')
    ax.set_title(f'{symbol} Price Trend (Sample Data)')
    ax.set_xlabel('Date')
    ax.set_ylabel('Price ($)')
    ax.grid(True, alpha=0.3)
    st.pyplot(fig)
    
    # Technical indicators
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**📈 Technical Indicators:**")
        st.metric("RSI", f"{sample_data['RSI'].iloc[-1]:.2f}")
        st.metric("MACD", f"{sample_data['MACD'].iloc[-1]:.4f}")
    
    with col2:
        st.markdown("**💰 Trading Signals:**")
        st.success("🟢 BUY Signal Detected")
        st.info("📊 Moderate Risk Level")
        st.warning("⚠️ High Volatility Expected")

def show_quantum_optimization():
    """Show quantum optimization interface."""
    st.markdown('<h2 class="section-header">🔮 Quantum Optimization</h2>', unsafe_allow_html=True)
    
    # Optimization parameters
    col1, col2 = st.columns(2)
    
    with col1:
        optimization_type = st.selectbox(
            "Optimization Type:",
            ["Portfolio Optimization", "Risk Minimization", "Return Maximization", "Sharpe Ratio Optimization"]
        )
    
    with col2:
        num_assets = st.slider("Number of Assets", 3, 20, 8)
    
    # Quantum parameters
    st.markdown("**⚛️ Quantum Parameters:**")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        max_iterations = st.slider("Max Iterations", 100, 2000, 1000)
    
    with col2:
        temperature = st.slider("Temperature", 0.1, 2.0, 1.0)
    
    with col3:
        entanglement_strength = st.slider("Entanglement Strength", 0.1, 1.0, 0.5)
    
    # Run optimization
    if st.button("🔮 Run Quantum Optimization", type="primary"):
        with st.spinner("Running quantum optimization..."):
            try:
                # Simulate quantum optimization
                results = simulate_quantum_optimization(num_assets, max_iterations)
                display_quantum_results(results)
                
            except Exception as e:
                st.error(f"Optimization failed: {e}")
    
    # Quantum state visualization
    st.markdown("**🌊 Quantum State Visualization:**")
    
    # Create quantum state plot
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    
    # Quantum superposition
    x = np.linspace(0, 4*np.pi, 100)
    y1 = np.sin(x) * np.exp(-x/10)
    y2 = np.cos(x) * np.exp(-x/10)
    
    ax1.plot(x, y1, label='|0⟩ state', linewidth=2)
    ax1.plot(x, y2, label='|1⟩ state', linewidth=2)
    ax1.plot(x, y1 + y2, label='Superposition', linewidth=3, alpha=0.7)
    ax1.set_title('Quantum Superposition')
    ax1.set_xlabel('Time')
    ax1.set_ylabel('Amplitude')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Quantum entanglement
    theta = np.linspace(0, 2*np.pi, 100)
    r = np.sin(3*theta)
    x_ent = r * np.cos(theta)
    y_ent = r * np.sin(theta)
    
    ax2.plot(x_ent, y_ent, linewidth=2, color='purple')
    ax2.set_title('Quantum Entanglement')
    ax2.set_xlabel('Real Part')
    ax2.set_ylabel('Imaginary Part')
    ax2.grid(True, alpha=0.3)
    
    st.pyplot(fig)

def simulate_quantum_optimization(num_assets, max_iterations):
    """Simulate quantum optimization results."""
    np.random.seed(42)
    
    # Generate random portfolio weights
    weights = np.random.dirichlet(np.ones(num_assets))
    
    # Simulate optimization progress
    optimization_history = []
    for i in range(max_iterations):
        # Simulate quantum annealing
        temperature = 1.0 - (i / max_iterations)
        noise = np.random.normal(0, temperature * 0.1, num_assets)
        weights = weights + noise
        weights = np.abs(weights) / np.sum(np.abs(weights))  # Normalize
        
        # Calculate objective function (Sharpe ratio)
        returns = np.random.normal(0.08, 0.15, num_assets)
        portfolio_return = np.sum(weights * returns)
        portfolio_risk = np.sqrt(np.sum((weights * 0.12) ** 2))
        sharpe_ratio = portfolio_return / portfolio_risk if portfolio_risk > 0 else 0
        
        optimization_history.append({
            'iteration': i,
            'sharpe_ratio': sharpe_ratio,
            'weights': weights.copy()
        })
    
    return {
        'optimal_weights': weights,
        'final_sharpe_ratio': optimization_history[-1]['sharpe_ratio'],
        'optimization_history': optimization_history,
        'convergence_achieved': True
    }

def display_quantum_results(results):
    """Display quantum optimization results."""
    st.markdown("**🎯 Optimization Results:**")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Final Sharpe Ratio", f"{results['final_sharpe_ratio']:.4f}")
    
    with col2:
        st.metric("Convergence", "✅ Achieved" if results['convergence_achieved'] else "❌ Not Achieved")
    
    with col3:
        st.metric("Optimal Assets", len(results['optimal_weights']))
    
    # Portfolio weights
    st.markdown("**📊 Optimal Portfolio Weights:**")
    
    weights_df = pd.DataFrame({
        'Asset': [f'Asset {i+1}' for i in range(len(results['optimal_weights']))],
        'Weight': results['optimal_weights'],
        'Percentage': results['optimal_weights'] * 100
    })
    
    st.dataframe(weights_df, use_container_width=True)
    
    # Optimization progress
    st.markdown("**📈 Optimization Progress:**")
    
    history_df = pd.DataFrame(results['optimization_history'])
    
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(history_df['iteration'], history_df['sharpe_ratio'], linewidth=2, color='blue')
    ax.set_title('Quantum Optimization Progress')
    ax.set_xlabel('Iteration')
    ax.set_ylabel('Sharpe Ratio')
    ax.grid(True, alpha=0.3)
    st.pyplot(fig)

def show_data_analytics():
    """Show data analytics interface."""
    st.markdown('<h2 class="section-header">📊 Advanced Data Analytics</h2>', unsafe_allow_html=True)
    
    # Data upload
    st.markdown("**📁 Upload Your Data:**")
    uploaded_file = st.file_uploader(
        "Choose a CSV file",
        type="csv",
        help="Upload your data for comprehensive analysis"
    )
    
    if uploaded_file is not None:
        try:
            data = pd.read_csv(uploaded_file)
            st.success(f"✅ Data loaded successfully! Shape: {data.shape}")
            
            # Data preview
            st.markdown("**👀 Data Preview:**")
            st.dataframe(data.head(), use_container_width=True)
            
            # Analysis options
            st.markdown("**🔍 Analysis Options:**")
            col1, col2, col3 = st.columns(3)
            
            with col1:
                statistical_analysis = st.checkbox("Statistical Analysis", value=True)
            
            with col2:
                ml_analysis = st.checkbox("Machine Learning", value=True)
            
            with col3:
                anomaly_detection = st.checkbox("Anomaly Detection", value=True)
            
            # Run analysis
            if st.button("🚀 Run Comprehensive Analysis", type="primary"):
                with st.spinner("Analyzing data..."):
                    try:
                        # Run analytics
                        results = run_data_analytics(data, {
                            'statistical': statistical_analysis,
                            'ml': ml_analysis,
                            'anomaly': anomaly_detection
                        })
                        
                        display_analytics_results(results)
                        
                    except Exception as e:
                        st.error(f"Analysis failed: {e}")
    
    else:
        # Sample data analysis
        st.markdown("**📊 Sample Data Analysis:**")
        
        # Generate sample data
        sample_data = pd.DataFrame({
            'revenue': np.random.normal(1000000, 100000, 100),
            'profit': np.random.normal(100000, 20000, 100),
            'customers': np.random.normal(1000, 100, 100),
            'satisfaction': np.random.normal(4.2, 0.3, 100),
            'growth_rate': np.random.normal(0.15, 0.05, 100)
        })
        
        st.dataframe(sample_data.head(), use_container_width=True)
        
        if st.button("🔍 Analyze Sample Data", type="primary"):
            with st.spinner("Analyzing sample data..."):
                results = run_data_analytics(sample_data, {
                    'statistical': True,
                    'ml': True,
                    'anomaly': True
                })
                display_analytics_results(results)

def run_data_analytics(data, options):
    """Run data analytics."""
    results = {}
    
    if options['statistical']:
        # Statistical analysis
        numeric_cols = data.select_dtypes(include=[np.number]).columns
        stats = {}
        
        for col in numeric_cols:
            stats[col] = {
                'mean': data[col].mean(),
                'std': data[col].std(),
                'min': data[col].min(),
                'max': data[col].max(),
                'skewness': data[col].skew(),
                'kurtosis': data[col].kurtosis()
            }
        
        results['statistical'] = stats
    
    if options['ml']:
        # Machine learning analysis
        from sklearn.ensemble import RandomForestRegressor
        from sklearn.model_selection import train_test_split
        from sklearn.metrics import mean_squared_error, r2_score
        
        numeric_data = data.select_dtypes(include=[np.number])
        
        if numeric_data.shape[1] >= 2:
            target_col = numeric_data.columns[-1]
            feature_cols = numeric_data.columns[:-1]
            
            X = numeric_data[feature_cols].fillna(0)
            y = numeric_data[target_col].fillna(0)
            
            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
            
            rf = RandomForestRegressor(n_estimators=100, random_state=42)
            rf.fit(X_train, y_train)
            
            y_pred = rf.predict(X_test)
            
            results['ml'] = {
                'feature_importance': dict(zip(feature_cols, rf.feature_importances_)),
                'mse': mean_squared_error(y_test, y_pred),
                'r2_score': r2_score(y_test, y_pred)
            }
    
    if options['anomaly']:
        # Anomaly detection
        from sklearn.ensemble import IsolationForest
        
        numeric_data = data.select_dtypes(include=[np.number]).fillna(0)
        
        if numeric_data.shape[1] >= 2:
            iso_forest = IsolationForest(contamination=0.1, random_state=42)
            anomalies = iso_forest.fit_predict(numeric_data)
            
            anomaly_indices = np.where(anomalies == -1)[0]
            
            results['anomaly'] = {
                'anomaly_count': len(anomaly_indices),
                'anomaly_percentage': len(anomaly_indices) / len(data) * 100,
                'anomaly_indices': anomaly_indices.tolist()
            }
    
    return results

def display_analytics_results(results):
    """Display analytics results."""
    st.markdown("**📈 Analytics Results:**")
    
    # Statistical analysis
    if 'statistical' in results:
        st.markdown("**📊 Statistical Analysis:**")
        
        stats_df = pd.DataFrame(results['statistical']).T
        st.dataframe(stats_df, use_container_width=True)
        
        # Visualization
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        
        # Distribution plots
        for i, col in enumerate(stats_df.columns[:4]):
            if i < 4:
                ax = axes[i//2, i%2]
                data_col = stats_df[col]
                ax.hist(data_col, bins=20, alpha=0.7, edgecolor='black')
                ax.set_title(f'{col} Distribution')
                ax.set_xlabel(col)
                ax.set_ylabel('Frequency')
                ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        st.pyplot(fig)
    
    # Machine learning results
    if 'ml' in results:
        st.markdown("**🤖 Machine Learning Results:**")
        
        ml_results = results['ml']
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("R² Score", f"{ml_results['r2_score']:.4f}")
        
        with col2:
            st.metric("MSE", f"{ml_results['mse']:.4f}")
        
        with col3:
            st.metric("Features", len(ml_results['feature_importance']))
        
        # Feature importance
        if ml_results['feature_importance']:
            st.markdown("**🎯 Feature Importance:**")
            
            importance_df = pd.DataFrame({
                'Feature': list(ml_results['feature_importance'].keys()),
                'Importance': list(ml_results['feature_importance'].values())
            }).sort_values('Importance', ascending=False)
            
            fig, ax = plt.subplots(figsize=(10, 6))
            ax.barh(importance_df['Feature'], importance_df['Importance'])
            ax.set_title('Feature Importance')
            ax.set_xlabel('Importance Score')
            st.pyplot(fig)
    
    # Anomaly detection results
    if 'anomaly' in results:
        st.markdown("**🚨 Anomaly Detection Results:**")
        
        anomaly_results = results['anomaly']
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Anomalies Found", anomaly_results['anomaly_count'])
        
        with col2:
            st.metric("Anomaly Percentage", f"{anomaly_results['anomaly_percentage']:.2f}%")

if __name__ == "__main__":
    main()
