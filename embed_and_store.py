from sentence_transformers import SentenceTransformer
from transformers import BlipProcessor, BlipForConditionalGeneration
from PIL import Image
import chromadb
import whisper
import os

# Load models
print("Loading models...")
embedder = SentenceTransformer("all-MiniLM-L6-v2")
processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
blip_model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")
whisper_model = whisper.load_model("base")

# Setup ChromaDB
client = chromadb.PersistentClient(path="./chroma_db")
collection = client.get_or_create_collection("video_rag")

# Transcribe audio
print("Transcribing audio...")
result = whisper_model.transcribe("audio/audio.wav")
segments = result["segments"]
for seg in segments:
    text = seg["text"]
    timestamp = seg["start"]
    embedding = embedder.encode(text).tolist()
    collection.add(
        documents=[text],
        embeddings=[embedding],
        ids=[f"audio_{timestamp}"],
        metadatas=[{"type": "audio", "timestamp": timestamp}]
    )

# Caption frames
print("Captioning frames...")
for file in sorted(os.listdir("frames")):
    if file.endswith(".jpg"):
        frame_num = int(file.replace("frame_", "").replace(".jpg", ""))
        timestamp = frame_num * 2
        path = os.path.join("frames", file)
        image = Image.open(path).convert("RGB")
        inputs = processor(image, return_tensors="pt")
        output = blip_model.generate(**inputs)
        caption = processor.decode(output[0], skip_special_tokens=True)
        embedding = embedder.encode(caption).tolist()
        collection.add(
            documents=[caption],
            embeddings=[embedding],
            ids=[f"frame_{frame_num}"],
            metadatas=[{"type": "frame", "timestamp": timestamp, "file": file}]
        )
        print(f"Stored: {file} -> {caption}")

print("All done! Database ready.")