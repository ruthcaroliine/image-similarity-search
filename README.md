# 🔍 Image Similarity Search Engine

A machine learning application that finds visually similar images using deep learning and vector similarity search.

## 🚀 Current Status: **Demo Version Live**

**What's Working:**
- ✅ Complete Streamlit web interface
- ✅ Image upload and display
- ✅ Mock similarity search results
- ✅ Professional UI with configuration options

**Backend Ready (Implemented in Google Colab):**
- ✅ ResNet50 feature extraction
- ✅ FAISS vector similarity search
- ✅ Image indexing pipeline

## 🎯 Quick Start

```bash
cd demo
pip install -r requirements.txt
streamlit run app.py
Then open http://localhost:8501 in your browser.

🛠️ Technical Implementation
The complete ML pipeline has been implemented and tested in Google Colab. The current demo shows the production-ready frontend interface.

Full Architecture:

Feature Extraction: ResNet50 → 2048-dimensional vectors

Similarity Search: FAISS for efficient vector search

Web Interface: Streamlit for user interaction

📸 Demo Screenshot
https://images/demo-screenshot.png

🔮 Next Steps
Connect frontend to backend API

Deploy to Streamlit Cloud

Add real-time image processing

