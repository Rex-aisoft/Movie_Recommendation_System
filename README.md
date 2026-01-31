# 🎬 Movie Recommendation System

## Problem Statement
Streaming platforms and digital marketplaces struggle to retain users due to content overload. Users often abandon platforms when they cannot quickly find relevant content.

This project aims at building a content-based movie recommendation system that suggests similar movies based on textual metadata such as overview/description, improving content discovery and user engagement.

A real-world scenario includes but is not limited to:
- Streaming platforms such as Netflix
- Online movie stores
- Learning platforms
- News/article recommendation engines

## Architecture
- Offline training pipeline
- Model persistence
- FastAPI inference service
- Streamlit UI

## How to Run
```bash
python scripts/train_model.py
uvicorn app.api.main:app --reload
streamlit run streamlit_app/ui.py
