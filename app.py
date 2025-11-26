import streamlit as st
from index import index

st.title("My RAG Resume Project")
st.write("Ask anything about the Transformer paper, GPT-3, or Paul Graham essays")

query_engine = index.as_query_engine(similarity_top_k=3)

if prompt := st.chat_input("Ask a question..."):
    with st.chat_message("user"):
        st.write(prompt)
    
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = query_engine.query(prompt)
            st.write(response.response)
            
            with st.expander("Sources"):
                for node in response.source_nodes:
                    st.write(f"**{node.node.metadata['file_name']}** (relevance: {node.score:.3f})")
                    st.write(node.get_text()[:500] + "...")

# run: streamlit run app.py
