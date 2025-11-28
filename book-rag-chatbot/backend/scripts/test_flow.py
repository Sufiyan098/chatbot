import requests
import json

BASE_URL = 'http://localhost:8000'

# Ingest sample book file
with open('sample_data/sample_book.txt', 'r', encoding='utf-8') as f:
    text = f.read()

response = requests.post(f'{BASE_URL}/ingest', json={'book_id': 'sample-book', 'text': text, 'chapter': 'sample'})
print('ingest', response.status_code, response.text)

# Query without selection
response = requests.post(f'{BASE_URL}/query', json={'question': 'What is RAG?', 'book_id': 'sample-book'})
print('query', response.status_code)
print(response.json())

# Query with selected text
selected = 'This is a sample chapter for the sample book.'
response = requests.post(f'{BASE_URL}/query', json={'question': 'Summarize this selection', 'selected_text': selected})
print('selected query', response.status_code)
print(response.json())
