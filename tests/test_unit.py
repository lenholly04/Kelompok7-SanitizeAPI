from app.main import replace_chars

def test_character_replacement_basic():
    rules = {
        "a": "4",
        "e": "3",
        "i": "1",
        "o": "0",
        "s": "5"
    }

    result = replace_chars("Kotor itu jorok", rules)
    assert result == "K0t0r 1t0 j0r0k"


def test_character_replacement_keeps_other_chars():
    rules = {"a": "4"}

    result = replace_chars("makan nasi", rules)
    assert result == "m4k4n n4si"