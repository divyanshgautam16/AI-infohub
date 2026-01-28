"""
Model Selector Component
Displays available models and allows user to select one
"""

import streamlit as st
from typing import Dict, Any, Optional
from config import MODELS


def render_model_selector(available_models: Optional[Dict[str, Any]] = None) -> str:
    """
    Render model selection interface
    
    Args:
        available_models: Dict of available models from server
    
    Returns:
        Selected model type (openai, gemini, claude)
    """
    st.subheader("🎯 Select AI Model")
    
    if not available_models:
        st.warning("⚠️ No models available. Please check server connection.")
        return None
    
    # Create columns for model cards
    cols = st.columns(len(available_models))
    
    # Initialize session state for selected model if not exists
    if 'selected_model' not in st.session_state:
        st.session_state.selected_model = list(available_models.keys())[0]
    
    # Render model cards
    for idx, (model_key, model_info) in enumerate(available_models.items()):
        with cols[idx]:
            # Get config from MODELS dict
            model_config = MODELS.get(model_key, {})
            icon = model_config.get("icon", "🤖")
            color = model_config.get("color", "#333")
            
            # Check if this model is selected
            is_selected = st.session_state.selected_model == model_key
            
            # Create card button
            if st.button(
                f"{icon} {model_info.get('name', model_key)}",
                key=f"model_{model_key}",
                use_container_width=True,
                type="primary" if is_selected else "secondary"
            ):
                st.session_state.selected_model = model_key
                st.rerun()
            
            # Show model description
            if is_selected:
                st.success(f"✓ Selected")
            
            with st.expander("ℹ️ Details"):
                st.caption(f"**Type:** {model_key}")
                st.caption(f"**Description:** {model_info.get('description', 'N/A')}")
                st.caption(f"**Status:** {'✅ Available' if model_info.get('available') else '❌ Unavailable'}")
    
    st.divider()
    
    return st.session_state.selected_model


def render_model_parameters() -> Dict[str, Any]:
    """
    Render parameter controls for model configuration
    
    Returns:
        Dict with model parameters
    """
    st.subheader("⚙️ Model Parameters")
    
    col1, col2 = st.columns(2)
    
    with col1:
        temperature = st.slider(
            "Temperature",
            min_value=0.0,
            max_value=2.0,
            value=0.7,
            step=0.1,
            help="Controls randomness. Lower = more focused, Higher = more creative"
        )
    
    with col2:
        max_tokens = st.slider(
            "Max Tokens",
            min_value=100,
            max_value=4000,
            value=1000,
            step=100,
            help="Maximum length of the response"
        )
    
    return {
        "temperature": temperature,
        "max_tokens": max_tokens
    }
