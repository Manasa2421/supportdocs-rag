import streamlit as st
from rag import CONFIGS, load_index, retrieve, answer

st.set_page_config(page_title='SupportDocs RAG', page_icon='📚')
st.title('SupportDocs RAG Assistant')
st.caption('Ask about Python. Answers use downloaded documentation; check the supporting excerpts.')
variant = st.selectbox('Search configuration', list(CONFIGS))
with st.form('question'):
    question = st.text_input('Your question', placeholder='How do I create a virtual environment?')
    submitted = st.form_submit_button('Find an answer')
if submitted and question.strip():
    try:
        with st.spinner('Searching documents and writing an answer…'):
            hits = retrieve(load_index(variant), question)
            response = answer(question, hits)
        st.markdown(response)
        st.subheader('Retrieved sources')
        for i, hit in enumerate(hits, 1):
            with st.expander(f'[{i}] {hit["title"]} — chunk {hit["chunk_id"]}'):
                st.markdown(f'[Open documentation]({hit["url"]})')
                st.write(hit['text'])
    except Exception as exc:
        st.error(str(exc))
