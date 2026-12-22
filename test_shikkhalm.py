from shikkhalm import load_default


def test_photosynthesis_question():
    result = load_default().answer("সালোকসংশ্লেষণ কী?")
    assert result["source"] == "সালোকসংশ্লেষণ"
    assert result["score"] > 0


def test_ohm_question():
    result = load_default().answer("ওহমের সূত্র V = IR মানে কী?")
    assert result["source"] == "তড়িৎ প্রবাহ"
