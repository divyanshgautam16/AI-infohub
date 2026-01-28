"""
Response Display Component
Formats and displays AI model responses
"""

import streamlit as st
from typing import Dict, Any, Optional
from datetime import datetime
import json


def render_response(response_data: Dict[str, Any], model_name: str):
    """
    Render a single model response
    
    Args:
        response_data: Response data from MCP server
        model_name: Name of the model
    """
    if not response_data:
        return
    
    # Check if response was successful
    if response_data.get("success"):
        # Display response
        st.markdown("### 💬 Response:")
        
        response_text = response_data.get("response", "No response")
        st.markdown(response_text)
        
        # Display metadata
        metadata = response_data.get("metadata", {})
        if metadata:
            with st.expander("📊 Response Metadata"):
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    st.metric(
                        "Tokens Used",
                        metadata.get("tokens_used", "N/A")
                    )
                
                with col2:
                    st.metric(
                        "Processing Time",
                        f"{metadata.get('processing_time_ms', 0):.0f} ms"
                    )
                
                with col3:
                    st.metric(
                        "Model Version",
                        metadata.get("model_version", "N/A")
                    )
                
                with col4:
                    st.metric(
                        "Finish Reason",
                        metadata.get("finish_reason", "N/A")
                    )
                
                # Show full metadata
                with st.expander("🔍 Full Metadata (JSON)"):
                    st.json(metadata)
    
    else:
        # Display error
        error = response_data.get("error", "Unknown error")
        st.error(f"❌ Error: {error}")


def render_comparison_results(batch_results: Dict[str, Any]):
    """
    Render comparison results from multiple models
    
    Args:
        batch_results: Batch query results from MCP server
    """
    if not batch_results or not batch_results.get("results"):
        st.warning("No results to display")
        return
    
    st.markdown("## 🔄 Model Comparison Results")
    st.caption(f"**Query:** {batch_results.get('query', 'N/A')}")
    
    if batch_results.get('context'):
        st.caption(f"**Context:** {batch_results.get('context')}")
    
    st.divider()
    
    results = batch_results.get("results", {})
    
    # Create tabs for each model
    model_tabs = st.tabs(list(results.keys()))
    
    for idx, (model_name, result) in enumerate(results.items()):
        with model_tabs[idx]:
            if result.get("success"):
                st.markdown(f"### ✅ {model_name.upper()}")
                
                # Display response
                st.markdown("**Response:**")
                st.markdown(result.get("response", "No response"))
                
                # Metadata
                metadata = result.get("metadata", {})
                if metadata:
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        st.metric("Tokens", metadata.get("tokens_used", "N/A"))
                    
                    with col2:
                        st.metric("Time (ms)", f"{metadata.get('processing_time_ms', 0):.0f}")
                    
                    with col3:
                        st.metric("Model", metadata.get("model_version", "N/A"))
            
            else:
                st.error(f"❌ {model_name.upper()} Error: {result.get('error', 'Unknown error')}")
    
    # Summary comparison
    st.divider()
    st.markdown("### 📈 Performance Summary")
    
    # Create comparison table
    comparison_data = []
    for model_name, result in results.items():
        if result.get("success"):
            metadata = result.get("metadata", {})
            comparison_data.append({
                "Model": model_name.upper(),
                "Status": "✅ Success",
                "Tokens": metadata.get("tokens_used", "N/A"),
                "Time (ms)": f"{metadata.get('processing_time_ms', 0):.0f}",
                "Response Length": len(result.get("response", ""))
            })
        else:
            comparison_data.append({
                "Model": model_name.upper(),
                "Status": "❌ Failed",
                "Tokens": "N/A",
                "Time (ms)": "N/A",
                "Response Length": 0
            })
    
    st.table(comparison_data)


def render_response_actions(response_data: Dict[str, Any]):
    """
    Render action buttons for response (copy, download, etc.)
    
    Args:
        response_data: Response data
    """
    if not response_data or not response_data.get("success"):
        return
    
    st.divider()
    
    col1, col2, col3 = st.columns(3)
    
    response_text = response_data.get("response", "")
    
    with col1:
        st.download_button(
            "📥 Download Response",
            data=response_text,
            file_name=f"ai_response_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            mime="text/plain",
            use_container_width=True
        )
    
    with col2:
        # Copy to clipboard (via text area)
        with st.expander("📋 Copy Response"):
            st.text_area(
                "Response text:",
                value=response_text,
                height=100,
                label_visibility="collapsed"
            )
    
    with col3:
        # Export as JSON
        json_data = json.dumps(response_data, indent=2)
        st.download_button(
            "📄 Export JSON",
            data=json_data,
            file_name=f"ai_response_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
            mime="application/json",
            use_container_width=True
        )


def render_empty_state():
    """Render empty state when no results - with collapsible sections"""
    st.info("👋 Enter a query above and click '🚀 Send Query' to get started!")
    
    # Collapsible How to Use section
    with st.expander("🎯 How to Use", expanded=False):
        st.markdown("""
        1. **Select a Model** - Choose from OpenAI, Gemini, or Claude
        2. **Enter Your Query** - Type your question or use an example
        3. **Add Context (Optional)** - Provide additional context if needed
        4. **Adjust Parameters** - Fine-tune temperature and token limits
        5. **Submit** - Click '🚀 Send Query' or '🔄 Compare All Models'
        """)
    
    # Collapsible Tips section
    with st.expander("💡 Tips", expanded=False):
        st.markdown("""
        - Use **temperature** to control creativity (lower = focused, higher = creative)
        - **Max tokens** controls the length of the response
        - Add **context** for more specific responses
        - Try **Compare All Models** to see different perspectives
        - Check the **Details** dropdown for model capabilities
        """)
    
    # Visual separator
    st.divider()
    
    # Highlight features
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        #### 🤖 Multi-Model
        Query OpenAI, Gemini, or Claude in one interface
        """)
    
    with col2:
        st.markdown("""
        #### ⚡ Fast & Simple
        Get AI responses instantly with an intuitive UI
        """)
    
    with col3:
        st.markdown("""
        #### 🔄 Compare
        Test the same query across all models
        """)
