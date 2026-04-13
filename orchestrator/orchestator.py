from ingestion.ingest import load_data
from processing.process import process_data
from ai_engine.insights import generate_insights
from chatbot.chatbot import chatbot

def run_system(query=None):
    df = load_data()
    df = process_data(df)

    if query:
        return chatbot(query, df)
    else:
        return generate_insights(df)