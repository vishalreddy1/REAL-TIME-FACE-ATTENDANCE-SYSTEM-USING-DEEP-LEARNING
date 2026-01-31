"""
Article Generator Chatbot using Open-Source LLMs
Main Streamlit Application
"""

import streamlit as st
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
import time
from datetime import datetime
import json
import os
from utils.analytics_tracker import AnalyticsTracker
from utils.model_manager import ModelManager

# Page configuration
st.set_page_config(
    page_title="Article Generator - Multi-LLM",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize analytics tracker
if 'analytics' not in st.session_state:
    st.session_state.analytics = AnalyticsTracker()

# Initialize model manager
if 'model_manager' not in st.session_state:
    st.session_state.model_manager = ModelManager()

# Initialize session state for generated articles
if 'generated_articles' not in st.session_state:
    st.session_state.generated_articles = []

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        padding: 1rem;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .model-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #1f77b4;
        margin: 1rem 0;
    }
    .generated-article {
        background-color: #ffffff;
        padding: 2rem;
        border-radius: 10px;
        border: 1px solid #ddd;
        margin: 1rem 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .metric-card {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 8px;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# Main header
st.markdown('<div class="main-header">📝 Article Generator using Open-Source LLMs</div>', 
            unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("⚙️ Configuration")
    
    # Model selection
    model_choice = st.selectbox(
        "Select Language Model",
        ["GPT-Neo 1.3B", "Bloom-560M", "OPT-1.3B"],
        help="Choose which LLM to use for article generation"
    )
    
    st.markdown("---")
    
    # Generation parameters
    st.subheader("Generation Settings")
    
    max_length = st.slider(
        "Maximum Length",
        min_value=50,
        max_value=500,
        value=200,
        step=50,
        help="Maximum number of tokens to generate"
    )
    
    temperature = st.slider(
        "Temperature",
        min_value=0.1,
        max_value=2.0,
        value=0.7,
        step=0.1,
        help="Higher values make output more random"
    )
    
    top_p = st.slider(
        "Top P (Nucleus Sampling)",
        min_value=0.1,
        max_value=1.0,
        value=0.9,
        step=0.05,
        help="Probability threshold for nucleus sampling"
    )
    
    st.markdown("---")
    
    # User satisfaction rating
    st.subheader("📊 Rate Your Experience")
    satisfaction = st.radio(
        "How satisfied are you?",
        ["😊 Very Satisfied", "🙂 Satisfied", "😐 Neutral", "🙁 Dissatisfied"],
        index=1
    )
    
    st.markdown("---")
    
    # Model information
    st.subheader("ℹ️ Model Information")
    model_info = {
        "GPT-Neo 1.3B": {
            "params": "1.3B",
            "developer": "EleutherAI",
            "best_for": "Creative & diverse content"
        },
        "Bloom-560M": {
            "params": "560M",
            "developer": "BigScience",
            "best_for": "Short-form & multilingual"
        },
        "OPT-1.3B": {
            "params": "1.3B",
            "developer": "Facebook/Meta",
            "best_for": "Structured & formal articles"
        }
    }
    
    info = model_info[model_choice]
    st.markdown(f"""
    <div class="model-card">
        <b>Parameters:</b> {info['params']}<br>
        <b>Developer:</b> {info['developer']}<br>
        <b>Best For:</b> {info['best_for']}
    </div>
    """, unsafe_allow_html=True)

# Main content area
col1, col2 = st.columns([2, 1])

with col1:
    st.header("✍️ Generate Article")
    
    # Topic input
    topic = st.text_input(
        "Enter Article Topic",
        placeholder="e.g., The Future of Artificial Intelligence",
        help="Enter the topic or prompt for article generation"
    )
    
    # Optional prompt customization
    with st.expander("🔧 Advanced Prompt Settings"):
        article_type = st.selectbox(
            "Article Type",
            ["General Article", "News Article", "Blog Post", "Technical Article", "Opinion Piece"]
        )
        
        tone = st.selectbox(
            "Tone",
            ["Professional", "Casual", "Academic", "Creative", "Informative"]
        )
        
        custom_prompt = st.text_area(
            "Custom Prompt (Optional)",
            placeholder="Add any specific instructions for the article...",
            height=100
        )
    
    # Generate button
    generate_btn = st.button("🚀 Generate Article", type="primary", use_container_width=True)
    
    if generate_btn:
        if not topic.strip():
            st.error("⚠️ Please enter a topic for the article!")
        else:
            # Build the prompt
            prompt = f"Write a {tone.lower()} {article_type.lower()} about {topic}."
            if custom_prompt:
                prompt += f" {custom_prompt}"
            
            # Show loading state
            with st.spinner(f"🤖 Generating article using {model_choice}..."):
                start_time = time.time()
                
                try:
                    # Generate article
                    generated_text = st.session_state.model_manager.generate_text(
                        model_name=model_choice,
                        prompt=prompt,
                        max_length=max_length,
                        temperature=temperature,
                        top_p=top_p
                    )
                    
                    generation_time = time.time() - start_time
                    
                    # Track analytics
                    st.session_state.analytics.log_interaction(
                        model=model_choice,
                        topic=topic,
                        prompt=prompt,
                        response=generated_text,
                        satisfaction=satisfaction,
                        generation_time=generation_time
                    )
                    
                    # Store in session state
                    st.session_state.generated_articles.insert(0, {
                        'topic': topic,
                        'model': model_choice,
                        'text': generated_text,
                        'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        'generation_time': generation_time
                    })
                    
                    # Display success message
                    st.success(f"✅ Article generated successfully in {generation_time:.2f} seconds!")
                    
                except Exception as e:
                    st.error(f"❌ Error generating article: {str(e)}")
                    st.info("💡 Try reducing the max length or selecting a different model.")
    
    # Display generated articles
    st.markdown("---")
    st.header("📄 Generated Articles")
    
    if st.session_state.generated_articles:
        for idx, article in enumerate(st.session_state.generated_articles):
            with st.expander(
                f"📝 {article['topic']} - {article['model']} ({article['timestamp']})",
                expanded=(idx == 0)
            ):
                st.markdown(f"""
                <div class="generated-article">
                    <h3>{article['topic']}</h3>
                    <p style="color: #666; font-size: 0.9rem;">
                        <b>Model:</b> {article['model']} | 
                        <b>Generated:</b> {article['timestamp']} | 
                        <b>Time:</b> {article['generation_time']:.2f}s
                    </p>
                    <hr>
                    <div style="line-height: 1.8; text-align: justify;">
                        {article['text']}
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                col_a, col_b, col_c = st.columns(3)
                with col_a:
                    if st.button(f"📋 Copy", key=f"copy_{idx}"):
                        st.code(article['text'], language=None)
                with col_b:
                    if st.button(f"💾 Save as TXT", key=f"save_{idx}"):
                        filename = f"{article['topic'].replace(' ', '_')}_{article['timestamp'].replace(' ', '_').replace(':', '-')}.txt"
                        st.download_button(
                            "Download",
                            article['text'],
                            filename,
                            key=f"download_{idx}"
                        )
                with col_c:
                    if st.button(f"🗑️ Delete", key=f"delete_{idx}"):
                        st.session_state.generated_articles.pop(idx)
                        st.rerun()
    else:
        st.info("📭 No articles generated yet. Enter a topic and click 'Generate Article' to start!")

with col2:
    st.header("📊 Quick Stats")
    
    # Get analytics data
    stats = st.session_state.analytics.get_statistics()
    
    # Display metrics
    st.markdown(f"""
    <div class="metric-card">
        <h2 style="color: #1f77b4; margin: 0;">{stats['total_queries']}</h2>
        <p style="margin: 0.5rem 0 0 0; color: #666;">Total Queries</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown(f"""
    <div class="metric-card">
        <h3 style="color: #2ca02c; margin: 0;">{stats['most_used_model']}</h3>
        <p style="margin: 0.5rem 0 0 0; color: #666;">Most Used Model</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown(f"""
    <div class="metric-card">
        <h3 style="color: #ff7f0e; margin: 0;">{stats['avg_generation_time']:.2f}s</h3>
        <p style="margin: 0.5rem 0 0 0; color: #666;">Avg. Generation Time</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Most common topics
    if stats['common_topics']:
        st.markdown("### 🔥 Popular Topics")
        for topic, count in stats['common_topics'][:5]:
            st.markdown(f"- **{topic}** ({count} times)")
    
    # Action buttons
    st.markdown("---")
    
    if st.button("📊 View Analytics Dashboard", use_container_width=True):
        st.switch_page("pages/analytics.py")
    
    if st.button("🔄 Clear History", use_container_width=True):
        st.session_state.generated_articles = []
        st.rerun()
    
    if st.button("💾 Export Data", use_container_width=True):
        export_data = {
            'articles': st.session_state.generated_articles,
            'analytics': st.session_state.analytics.get_all_interactions()
        }
        st.download_button(
            "Download JSON",
            json.dumps(export_data, indent=2),
            "article_generator_data.json",
            "application/json"
        )

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; padding: 1rem;">
    <p>Article Generator using Open-Source LLMs | Internship Project 2025</p>
    <p style="font-size: 0.9rem;">Models: GPT-Neo 1.3B • Bloom-560M • OPT-1.3B</p>
</div>
""", unsafe_allow_html=True)
