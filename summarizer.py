from transformers import pipeline

# Pre-load the model only once
summarizer = pipeline("summarization", model="facebook/bart-large-cnn", device=-1)  # -1 = CPU

def generate_notes(text):
    summary = summarizer(text, max_length=150, min_length=40, do_sample=False)
    return summary[0]['summary_text']
