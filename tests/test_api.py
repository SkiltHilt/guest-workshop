from main import Message, health, index


def test_health_endpoint():
    assert health() == {"status": "ok"}


def test_index_uses_configured_greeting():
    result = index()
    assert "message" in result
    assert isinstance(result["message"], str)
    assert result["message"]


def test_message_model_accepts_valid_payload():
    message = Message(author="Ada", text="Hello!")
    assert message.author == "Ada"
    assert message.text == "Hello!"


def test_message_model_rejects_empty_author():
    from pydantic import ValidationError
    import pytest

    with pytest.raises(ValidationError):
        Message(author="", text="Hello!")
