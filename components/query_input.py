"""
Query Input Component
Handles user input for queries and context
"""

import streamlit as st
from typing import Tuple, Optional
from config import CONTEXT_TEMPLATES, EXAMPLE_QUERIES


def render_query_input() -> Tuple[str, Optional[str]]:
    """
    Render query input interface at the top with buttons on the right
    
    Returns:
        Tuple of (query, context)
    """
    # Custom CSS for cleaner expanders
    st.markdown("""
    <style>
    /* Remove extra borders and lines */
    .streamlit-expanderHeader {
        border-radius: 8px;
        border: 1px solid #e0e0e0 !important;
        background-color: #f8f9fa;
        padding: 0.5rem 1rem;
        font-weight: 500;
    }
    .streamlit-expanderHeader:hover {
        background-color: #e9ecef;
        border-color: #cbd5e0 !important;
    }
    /* Clean up dividers */
    hr {
        margin: 1.5rem 0;
        border: none;
        border-top: 1px solid #e0e0e0;
    }
    /* Button styling */
    .stButton button {
        transition: all 0.3s ease;
    }
    .stButton button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Main query input section - MOVED TO TOP
    st.markdown("### 💭 Ask Your Question")
    
    # Query input with buttons stacked on the right
    col_query, col_buttons = st.columns([4, 1])
    
    with col_query:
        query = st.text_area(
            "Enter your question or prompt:",
            value=st.session_state.get('query_input', ''),
            height=150,
            placeholder="Ask me anything...",
            key="query_textarea",
            help="Enter your question or prompt for the AI model",
            label_visibility="collapsed"
        )
    
    with col_buttons:
        # Buttons stacked vertically
        st.markdown("<div style='margin-top: 0px;'></div>", unsafe_allow_html=True)
        
        submit = st.button(
            "🚀 Send Query",
            type="primary",
            use_container_width=True,
            help="Send query to selected model",
            key="send_btn"
        )
        
        compare = st.button(
            "🔄 Compare All",
            type="secondary",
            use_container_width=True,
            help="Send query to all available models and compare results",
            key="compare_btn"
        )
        
        clear = st.button(
            "🗑️ Clear",
            use_container_width=True,
            help="Clear query and results",
            key="clear_btn"
        )
        
        # Handle clear button
        if clear:
            st.session_state.query_input = ""
            if 'last_response' in st.session_state:
                del st.session_state['last_response']
            if 'current_response' in st.session_state:
                del st.session_state['current_response']
            if 'comparison_results' in st.session_state:
                del st.session_state['comparison_results']
            st.rerun()
        
        # Store button states in session
        st.session_state.submit_clicked = submit
        st.session_state.compare_clicked = compare
    
    # Update session state for query
    if query:
        st.session_state.query_input = query
    
    # Add spacing before expanders
    st.markdown("<div style='margin-top: 1rem;'></div>", unsafe_allow_html=True)
    
    # Quick example buttons - Cleaner design
    with st.expander("💡 Quick Examples", expanded=False):
        st.caption("Click any example to use it:")
        example_cols = st.columns(len(EXAMPLE_QUERIES))
        
        for idx, example in enumerate(EXAMPLE_QUERIES):
            with example_cols[idx]:
                if st.button(
                    example[:30] + "..." if len(example) > 30 else example,
                    key=f"example_{idx}",
                    help=example,
                    use_container_width=True
                ):
                    st.session_state.query_input = example
                    st.rerun()
    
    # Context section - Cleaner design
    context = None
    with st.expander("📝 Add Context (Optional)", expanded=False):
        st.caption("Provide additional context to help the AI understand your needs better:")
        
        # Context templates
        use_template = st.checkbox("Use context template", value=False)
        
        if use_template:
            template_name = st.selectbox(
                "Select template:",
                options=list(CONTEXT_TEMPLATES.keys()),
                help="Choose a predefined context template"
            )
            context = CONTEXT_TEMPLATES[template_name]
            st.info(f"📋 **Active Template:** {context}")
        else:
            context = st.text_area(
                "Custom context:",
                placeholder="e.g., 'Explain this to a beginner' or 'Focus on practical examples'...",
                height=80,
                help="Additional context helps the AI understand your needs better",
                label_visibility="collapsed"
            )
    
    return query, (context if context else None)


def render_action_buttons() -> Tuple[bool, bool]:
    """
    Render action buttons (Submit, Compare) with improved styling
    
    Returns:
        Tuple of (submit_clicked, compare_clicked)
    """
    col1, col2, col3 = st.columns([3, 3, 1.5])
    
    with col1:
        submit = st.button(
            "🚀 Send Query",
            type="primary",
            use_container_width=True,
            help="Send query to selected model"
        )
    
    with col2:
        compare = st.button(
            "🔄 Compare All Models",
            type="secondary",
            use_container_width=True,
            help="Send query to all available models and compare results"
        )
    
    with col3:
        if st.button("🗑️ Clear", use_container_width=True, help="Clear query and results"):
            st.session_state.query_input = ""
            if 'last_response' in st.session_state:
                del st.session_state['last_response']
            st.rerun()
    
    return submit, compare
