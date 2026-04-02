import os
from app.pipelines.ingestion_pipeline import ingest_file
from app.pipelines.preprocessing_pipeline import preprocess_report
from app.pipelines.summarization_pipeline import run_summarization

def generate_reports(folder='data/raw_reports', n=500):
    os.makedirs(folder, exist_ok=True)
    for i in range(n):
        with open(os.path.join(folder, f'report_{i}.txt'), 'w', encoding='utf-8') as f:
            f.write('Patient has symptoms of cough, fever, and fatigue. Medicines include paracetamol and rest. Clinical history indicates previous asthma. Treatment plan is to monitor and follow up.')

def summarize_sample():
    path = 'data/raw_reports/report_0.txt'
    text = ingest_file(path)
    text = preprocess_report(text)
    summary = run_summarization(text)
    print('Original:', text)
    print('Summary:', summary)

if __name__ == '__main__':
    generate_reports()
    summarize_sample()
