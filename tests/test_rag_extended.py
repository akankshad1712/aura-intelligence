from types import SimpleNamespace

import pytest

from app.rag import retrieval, answer


def test_load_documents_reads_txt_and_md(tmp_path, monkeypatch):
    monkeypatch.setattr(retrieval.settings, "knowledge_dir", str(tmp_path))

    (tmp_path / "policy.txt").write_text(
        "Inventory must be reviewed weekly.", encoding="utf-8"
    )
    (tmp_path / "guide.md").write_text(
        "Supplier lead time is five days.", encoding="utf-8"
    )
    (tmp_path / "ignored.pdf").write_bytes(b"not a text document")
    (tmp_path / "invalid.txt").write_bytes(b"\xff\xfe\xfa")

    docs = retrieval.load_documents()

    assert len(docs) == 2
    assert {doc["source"] for doc in docs} == {"policy.txt", "guide.md"}
    assert all(doc["text"] for doc in docs)


def test_load_documents_creates_missing_directory(tmp_path, monkeypatch):
    knowledge_dir = tmp_path / "new_knowledge"
    monkeypatch.setattr(
        retrieval.settings, "knowledge_dir", str(knowledge_dir)
    )

    docs = retrieval.load_documents()

    assert docs == []
    assert knowledge_dir.exists()


def test_retrieve_returns_empty_when_no_documents(tmp_path, monkeypatch):
    monkeypatch.setattr(retrieval.settings, "knowledge_dir", str(tmp_path))

    assert retrieval.retrieve("inventory policy") == []


def test_retrieve_returns_relevant_documents(tmp_path, monkeypatch):
    monkeypatch.setattr(retrieval.settings, "knowledge_dir", str(tmp_path))

    (tmp_path / "inventory.txt").write_text(
        "Inventory replenishment requires manager approval. "
        "Stock levels should be reviewed regularly.",
        encoding="utf-8",
    )
    (tmp_path / "unrelated.txt").write_text(
        "The history of ancient architecture and paintings.",
        encoding="utf-8",
    )

    results = retrieval.retrieve("inventory replenishment approval")

    assert len(results) >= 1
    assert results[0]["source"] == "inventory.txt"
    assert results[0]["score"] > 0.01


def test_retrieve_excludes_irrelevant_documents(tmp_path, monkeypatch):
    monkeypatch.setattr(retrieval.settings, "knowledge_dir", str(tmp_path))

    (tmp_path / "unrelated.txt").write_text(
        "Architecture paintings and ancient monuments.",
        encoding="utf-8",
    )

    results = retrieval.retrieve("inventory replenishment")

    assert results == []


def test_answer_returns_no_context(monkeypatch):
    monkeypatch.setattr(answer, "retrieve", lambda question: [])

    result = answer.answer_question("What is the inventory policy?")

    assert result["mode"] == "no_context"
    assert result["sources"] == []
    assert "could not find relevant information" in result["answer"]


def test_answer_uses_extractive_rag_without_api_key(monkeypatch):
    hits = [{
        "source": "policy.txt",
        "chunk": 0,
        "text": "Manager approval is required.",
        "score": 0.8,
    }]
    monkeypatch.setattr(answer, "retrieve", lambda question: hits)
    monkeypatch.setattr(answer.settings, "openai_api_key", "")

    result = answer.answer_question("Who approves replenishment?")

    assert result["mode"] == "extractive_rag"
    assert result["sources"][0]["source"] == "policy.txt"
    assert "Manager approval is required." in result["answer"]


def test_answer_handles_incomplete_llm_configuration(monkeypatch):
    hits = [{
        "source": "policy.txt",
        "chunk": 0,
        "text": "Manager approval is required.",
        "score": 0.8,
    }]
    monkeypatch.setattr(answer, "retrieve", lambda question: hits)
    monkeypatch.setattr(answer.settings, "openai_api_key", "test-key")
    monkeypatch.setattr(answer.settings, "openai_base_url", "")
    monkeypatch.setattr(answer.settings, "openai_model", "test-model")

    result = answer.answer_question("Who approves replenishment?")

    assert result["mode"] == "retrieval_fallback"
    assert result["error"] == (
        "Missing OpenAI-compatible base URL or model."
    )


def test_answer_returns_llm_response(monkeypatch):
    hits = [{
        "source": "policy.txt",
        "chunk": 1,
        "text": "Manager approval is required.",
        "score": 0.9,
    }]

    class FakeCompletions:
        def create(self, **kwargs):
            return SimpleNamespace(
                choices=[
                    SimpleNamespace(
                        message=SimpleNamespace(
                            content="A manager must approve replenishment."
                        )
                    )
                ]
            )

    class FakeClient:
        def __init__(self, **kwargs):
            self.chat = SimpleNamespace(
                completions=FakeCompletions()
            )

    monkeypatch.setattr(answer, "retrieve", lambda question: hits)
    monkeypatch.setattr(answer, "OpenAI", FakeClient)
    monkeypatch.setattr(answer.settings, "openai_api_key", "test-key")
    monkeypatch.setattr(
        answer.settings, "openai_base_url", "https://example.com/v1"
    )
    monkeypatch.setattr(answer.settings, "openai_model", "test-model")

    result = answer.answer_question("Who approves replenishment?")

    assert result["mode"] == "llm_rag"
    assert result["answer"] == (
        "A manager must approve replenishment."
    )
    assert result["sources"][0]["chunk"] == 1


def test_answer_handles_empty_llm_response(monkeypatch):
    hits = [{
        "source": "policy.txt",
        "chunk": 0,
        "text": "Approval is required.",
        "score": 0.7,
    }]

    class FakeCompletions:
        def create(self, **kwargs):
            return SimpleNamespace(
                choices=[
                    SimpleNamespace(
                        message=SimpleNamespace(content=None)
                    )
                ]
            )

    class FakeClient:
        def __init__(self, **kwargs):
            self.chat = SimpleNamespace(
                completions=FakeCompletions()
            )

    monkeypatch.setattr(answer, "retrieve", lambda question: hits)
    monkeypatch.setattr(answer, "OpenAI", FakeClient)
    monkeypatch.setattr(answer.settings, "openai_api_key", "test-key")
    monkeypatch.setattr(
        answer.settings, "openai_base_url", "https://example.com/v1"
    )
    monkeypatch.setattr(answer.settings, "openai_model", "test-model")

    result = answer.answer_question("What is required?")

    assert result["mode"] == "llm_rag"
    assert result["answer"] == "No answer returned by the language model."


def test_answer_handles_llm_provider_exception(monkeypatch):
    hits = [{
        "source": "policy.txt",
        "chunk": 0,
        "text": "Approval is required.",
        "score": 0.7,
    }]

    def failing_client(**kwargs):
        raise RuntimeError("Provider unavailable")

    monkeypatch.setattr(answer, "retrieve", lambda question: hits)
    monkeypatch.setattr(answer, "OpenAI", failing_client)
    monkeypatch.setattr(answer.settings, "openai_api_key", "test-key")
    monkeypatch.setattr(
        answer.settings, "openai_base_url", "https://example.com/v1"
    )
    monkeypatch.setattr(answer.settings, "openai_model", "test-model")

    result = answer.answer_question("What is required?")

    assert result["mode"] == "retrieval_fallback"
    assert result["error"] == "Provider unavailable"
    assert "Approval is required." in result["answer"]
