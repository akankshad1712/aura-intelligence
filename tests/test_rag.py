from app.rag.retrieval import chunk_text

def test_chunk_text_overlap_and_content():
    text = "supply chain " * 200
    chunks = chunk_text(text, chunk_size=100, overlap=10)
    assert len(chunks) > 1
    assert all(chunks)
