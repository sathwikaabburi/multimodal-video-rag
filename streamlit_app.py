import streamlit as st
from sentence_transformers import SentenceTransformer
import chromadb
from PIL import Image

st.title("🎬 Video Semantic Search")
st.write("Search for any moment in your video!")

embedder = SentenceTransformer("all-MiniLM-L6-v2")
client = chromadb.PersistentClient(path="./chroma_db")
collection = client.get_or_create_collection("video_rag")

query = st.text_input("🔍 What moment are you looking for?")

if query:
    embedding = embedder.encode(query).tolist()
    results = collection.query(query_embeddings=[embedding], n_results=5)
    
    st.subheader("Top Results:")
    for i, (doc, meta) in enumerate(zip(results['documents'][0], results['metadatas'][0])):
        timestamp = meta['timestamp']
        mins = int(timestamp // 60)
        secs = int(timestamp % 60)
        st.write(f"**Result {i+1}** — ⏱ {mins}:{secs:02d}")
        st.write(f"📝 {doc}")
        if meta['type'] == 'frame':
            img = Image.open(f"frames/{meta['file']}")
            st.image(img, width=400)
        st.divider()