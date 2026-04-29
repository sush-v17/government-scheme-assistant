import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from rag import ask_rag


def test_rag_response():
    result = ask_rag("pregnant women")

    assert result is not None
    assert "Scheme Name" in result