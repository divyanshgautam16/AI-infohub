"""
AI InfoHub - Streamlit Client Application
Main entry point for the MCP client interface
"""

import streamlit as st
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from config import PAGE_CONFIG, APP_TITLE, APP_ICON, MCP_SERVER_URL
from utils.mcp_client import MCPClient
from components.model_selector import render_model_selector, render_model_parameters
from components.query_input import render_query_input, render_action_buttons
from components.response_display import (
    render_response, 
    render_comparison_results,
    render_response_actions,
    render_empty_state
)


# Configure page
st.set_page_config(**PAGE_CONFIG)

# Global CSS for cleaner UI
st.markdown("""
<style>
/* Reduce excessive spacing and lines */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Cleaner dividers */
hr {
    margin: 1.5rem 0;
    border: none;
    border-top: 1px solid #e0e0e0;
    opacity: 0.5;
}

/* Section headers */
h2 {
    font-weight: 600;
    color: #333;
    margin-bottom: 1rem;
}

h3 {
    font-weight: 600;
    color: #444;
    margin-top: 0.5rem;
    margin-bottom: 1rem;
}

/* Clean expander styling */
.streamlit-expanderHeader {
    background-color: #f8f9fa;
    border-radius: 8px;
    border: 1px solid #e0e0e0;
}

/* Better spacing for columns */
.css-1544g2n {
    padding: 0 0.5rem;
}
</style>
""", unsafe_allow_html=True)


def initialize_session_state():
    """Initialize session state variables"""
    if 'mcp_client' not in st.session_state:
        st.session_state.mcp_client = MCPClient(MCP_SERVER_URL)
    
    if 'available_models' not in st.session_state:
        st.session_state.available_models = None
    
    if 'current_response' not in st.session_state:
        st.session_state.current_response = None
    
    if 'comparison_results' not in st.session_state:
        st.session_state.comparison_results = None
    
    if 'query_input' not in st.session_state:
        st.session_state.query_input = ""


def check_server_connection():
    """Check if MCP server is available"""
    health = st.session_state.mcp_client.check_health()
    
    if health["success"]:
        st.sidebar.success("✅ Server Connected")
        health_data = health["data"]
        
        with st.sidebar.expander("🔍 Server Info"):
            st.json(health_data)
        
        # Get available models
        models_result = st.session_state.mcp_client.get_available_models()
        if models_result["success"]:
            st.session_state.available_models = models_result["data"].get("models", {})
        
        return True
    else:
        st.sidebar.error(f"❌ Server Offline")
        st.sidebar.caption(f"Error: {health['error']}")
        st.error(f"""
        ### 🔌 Cannot Connect to MCP Server
        
        **Error:** {health['error']}
        
        **Troubleshooting:**
        1. Make sure the MCP server is running
        2. Check server URL: `{MCP_SERVER_URL}`
        3. Verify server is accessible from this machine
        
        **Start Server:**
        ```bash
        cd server
        python src/server.py
        ```
        """)
        return False


def render_header():
    """Render application header - Centered and Fancy"""
    # Custom CSS for centered fancy header
    st.markdown("""
    <style>
    .fancy-header {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 15px;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
    }
    .fancy-title {
        font-size: 3.5rem;
        font-weight: 800;
        color: white;
        margin: 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
    }
    .fancy-subtitle {
        font-size: 1.2rem;
        color: #f0f0f0;
        margin-top: 0.5rem;
        font-weight: 400;
    }
    .fancy-description {
        font-size: 1rem;
        color: #e0e0e0;
        margin-top: 1rem;
        max-width: 800px;
        margin-left: auto;
        margin-right: auto;
    }
    </style>
    
    <div class="fancy-header">
        <div class="fancy-title">🚀 AI InfoHub</div>
        <div class="fancy-subtitle">Model Context Protocol Interface</div>
        <div class="fancy-description">
            A unified interface for querying multiple AI models<br>
            Select a model, enter your query, and get intelligent responses from OpenAI, Gemini, or Claude!
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_sidebar():
    """Render sidebar with app info and settings"""
    with st.sidebar:
        st.header(f"{APP_ICON} {APP_TITLE}")
        st.caption("Model Context Protocol Client")
        
        st.divider()
        
        # Server connection status
        st.subheader("🔌 Connection")
        server_connected = check_server_connection()
        
        st.divider()
        
        # Settings
        st.subheader("⚙️ Settings")
        
        # Server URL
        new_server_url = st.text_input(
            "Server URL",
            value=MCP_SERVER_URL,
            help="MCP Server base URL"
        )
        
        if new_server_url != MCP_SERVER_URL:
            if st.button("Update Server URL"):
                st.session_state.mcp_client = MCPClient(new_server_url)
                st.rerun()
        
        st.divider()
        
        # About
        st.subheader("ℹ️ About")
        st.markdown("""
        **AI InfoHub** is a training project demonstrating the Model Context Protocol (MCP).
        
        **Features:**
        - Multi-model support (OpenAI, Gemini, Claude)
        - Context-aware queries
        - Model comparison
        - Response export
        
        **Tech Stack:**
        - FastAPI (Server)
        - Streamlit (Client)
        - MCP Protocol
        """)
        
        st.divider()
        
        # Quick actions
        if st.button("🔄 Refresh Models", use_container_width=True):
            st.session_state.available_models = None
            st.rerun()
        
        if st.button("🗑️ Clear Session", use_container_width=True):
            st.session_state.current_response = None
            st.session_state.comparison_results = None
            st.session_state.query_input = ""
            st.rerun()
        
        return server_connected


def main():
    """Main application logic"""
    
    # Initialize
    initialize_session_state()
    
    # Render header
    render_header()
    
    # Small visual break
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Render sidebar and check connection
    server_connected = render_sidebar()
    
    if not server_connected:
        st.stop()
    
    # QUERY INPUT AT TOP (Full Width) - Now includes buttons
    query, context = render_query_input()
    
    # Get button states from session
    submit_clicked = st.session_state.get('submit_clicked', False)
    compare_clicked = st.session_state.get('compare_clicked', False)
    
    # Clean spacing instead of heavy divider
    st.markdown("<div style='margin: 2rem 0;'></div>", unsafe_allow_html=True)
    
    # Main content area - Two columns
    col_left, col_right = st.columns([1, 1])
    
    with col_left:
        st.markdown("## 🎮 Control Panel")
        
        # Model selection
        selected_model = render_model_selector(st.session_state.available_models)
        
        # Model parameters
        parameters = render_model_parameters()
    
    with col_right:
        st.markdown("## 📊 Results")
        
        # Handle submit query
        if submit_clicked:
            if not query:
                st.warning("⚠️ Please enter a query")
            elif not selected_model:
                st.warning("⚠️ Please select a model")
            else:
                with st.spinner(f"🤔 {selected_model.upper()} is thinking..."):
                    result = st.session_state.mcp_client.send_query(
                        model=selected_model,
                        query=query,
                        context=context,
                        parameters=parameters
                    )
                    
                    if result["success"]:
                        st.session_state.current_response = result["data"]
                        st.session_state.comparison_results = None
                    else:
                        st.error(f"❌ Error: {result['error']}")
        
        # Handle compare all models
        if compare_clicked:
            if not query:
                st.warning("⚠️ Please enter a query")
            else:
                with st.spinner("🔄 Querying all models..."):
                    result = st.session_state.mcp_client.batch_query(
                        query=query,
                        context=context
                    )
                    
                    if result["success"]:
                        st.session_state.comparison_results = result["data"]
                        st.session_state.current_response = None
                    else:
                        st.error(f"❌ Error: {result['error']}")
        
        # Display results
        if st.session_state.current_response:
            model_name = st.session_state.current_response.get("model", "Unknown")
            st.success(f"✅ Response from **{model_name.upper()}**")
            render_response(st.session_state.current_response, model_name)
            render_response_actions(st.session_state.current_response)
        
        elif st.session_state.comparison_results:
            render_comparison_results(st.session_state.comparison_results)
        
        else:
            render_empty_state()
    
    # Footer
    st.divider()
    st.caption("Built with ❤️ using FastAPI + Streamlit | MCP Training Project © 2026")


if __name__ == "__main__":
    main()
