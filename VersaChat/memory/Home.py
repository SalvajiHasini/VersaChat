import streamlit as st


st.set_page_config(layout="wide", page_icon="💬", page_title="Memory Chat-Bot 🤖")

with st.sidebar.expander("📬 Contact"):

    st.write("**Created by team**")

st.markdown(
    """
    <h2 style='text-align: center;'>Memory Bot using ChatGPT 🤖</h1>
    """,
    unsafe_allow_html=True,
)
st.markdown("---")

st.markdown(
    """ 
    <h5 style='text-align:center;'> MemoryBot is an intelligent chatbot created by combining 
    the strengths of Langchain and Streamlit. It uses large language models to provide
    context-sensitive natural language interactions. 🧠</h5>
    """,
    unsafe_allow_html=True)
st.markdown("---")

# st.subheader("🚀  Pages")
# # st.write("""
# # - **Robby-Chat**: General Chat on data (PDF, TXT,CSV) with a [vectorstore](https://github.com/facebookresearch/faiss) (can't process the whole file just index useful parts(max 4) for respond to the user ) | works with [ConversationalRetrievalChain](https://python.langchain.com/en/latest/modules/chains/index_examples/chat_vector_db.html) + (soon) Summarize data
# # - **Robby-Sheet** (beta): Chat on tabular data (CSV) | for precise information | can process the whole file (with python code) | works with [CSV_Agent](https://python.langchain.com/en/latest/modules/agents/toolkits/examples/csv.html) + [PandasAI](https://github.com/gventuri/pandas-ai) for data manipulation and graph creation (experimental)
# # """)
# st.markdown("---")

# st.markdown("### 🎯 Contributing")
# st.markdown("""
# **Robby is under regular development. Feel free to contribute and help me make it even more data-aware!**
# """, unsafe_allow_html=True)




