from pipelines.preprocess import clean_faq_text

def test_preprocess():
    assert clean_faq_text('  hi  ') == 'hi'
