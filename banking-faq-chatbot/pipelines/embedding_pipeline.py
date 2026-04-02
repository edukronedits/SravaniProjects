import os, csv
from app.services.retrieval_service import RetrievalService
from app.pipelines.preprocess import clean_faq_text

def build_index_from_csv(csv_path='data/raw/faqs.csv'):
    if not os.path.exists(csv_path):
        raise FileNotFoundError(csv_path)

    docs = []
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            q = clean_faq_text(row.get('question',''))
            a = clean_faq_text(row.get('answer',''))
            if q and a:
                docs.append(f'Q: {q} A: {a}')

    retrieval = RetrievalService()
    count = retrieval.index_faq(docs)
    return count
