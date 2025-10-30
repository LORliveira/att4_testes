import pytest
from src.validador_expressao import validador_expressao

def test_deveRejeitarOperadoresDuplos():
    # Test case 1: Adjacent plus operators
    assert not validador_expressao("1++2"), "Should reject expression with consecutive plus operators"
    
    # Test case 2: Adjacent division and multiplication operators
    assert not validador_expressao("5 / * 3"), "Should reject expression with consecutive division and multiplication operators"