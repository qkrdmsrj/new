from app.greeting import greet


def test_greeting_not_empty():
    assert greet() != ""

def test_greeting_contains_name():
    assert "Alice" in greet("Alice")
