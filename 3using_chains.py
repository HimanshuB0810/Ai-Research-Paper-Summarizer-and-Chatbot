import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import load_prompt

st.set_page_config(page_title="AI Research Navigator", page_icon="🔬", layout="wide")

st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #FF4B4B;
        color: white;
        font-weight: bold;
    }
    .stSelectbox {
        color: #1E1E1E;
    }
    .reportview-container .main .block-container {
        padding-top: 2rem;
    }
    </style>
    """, unsafe_allow_html=True)

load_dotenv()

st.title("🔬 AI Research Paper Navigator")
st.markdown("---")

with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/artificial-intelligence.png", width=80)
    st.header("Configuration")
    
    paper_input = st.selectbox("📄 Select Research Paper", [
        "Attention Is All You Need", "BERT: Pre-training of Deep Bidirectional Transformers", 
        "Language Models are Unsupervised Multitask Learners", "Generative Adversarial Networks",
        "Deep Residual Learning for Image Recognition", "Adam: A Method for Stochastic Optimization"
    ]) 

    style_input = st.selectbox("🎨 Explanation Style", ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"])
    
    length_input = st.select_slider("📏 Explanation Length", options=["Short (1-2 paragraphs)", "Medium (3-5 paragraphs)", "Long (detailed explaination)"])

    generate_btn = st.button("Generate Summary")

if generate_btn:
    with st.spinner('Analyzing the architecture...'):
        try:
            template = load_prompt('template.json')
            model = ChatGoogleGenerativeAI(model="gemini-2.5-flash") 
            
            chain = template | model
            result = chain.invoke({
                "paper_input": paper_input,
                "style_input": style_input,
                "length_input": length_input
            })

            st.subheader(f"Summary: {paper_input}")
            st.info(f"Style: {style_input} | Length: {length_input}")
            st.markdown(result.content)
            
        except Exception as e:
            st.error(f"Error: {e}")
else:
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Welcome to the AI Lab")
        st.write("""
            Select a classic AI paper from the sidebar to get started. 
            This tool uses Google's Gemini models to break down complex 
            architectures into digestible formats tailored to your expertise level.
        """)
    with col2:
        st.info("💡 **Tip:** Try the 'Mathematical' style for a deep dive into loss functions and derivations!")