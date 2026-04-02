import os, csv
from app.pipelines.embedding_pipeline import build_index_from_csv
from app.routes.chat import ask_question
from starlette.testclient import TestClient
from app.main import app

def create_dummy_data(path='data/raw/faqs.csv', n=1000):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['question', 'answer'])
        writer.writeheader()
        for i in range(n):
            writer.writerow({'question': f'What is interest rate on loan {i}?', 'answer': f'Loan {i} has interest 5.% base.'})

if __name__ == '__main__':
    print('Preparing dummy FAQs...')
    create_dummy_data(n=1500)
    print('Indexing...')
    build_index_from_csv()

    client = TestClient(app)
    rsp = client.post('/chat/ask', json={'session_id':'s1','question':'What is interest rate on loan 500?'})
    print('Response:', rsp.json())
