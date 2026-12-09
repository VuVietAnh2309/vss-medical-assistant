from response_generator import clean_output_new, process_output, remove_duplicates


def test_keeps_complete_last_sentence():
    assert process_output("Vào mục Cài đặt. Chọn Tài khoản.") == "Vào mục Cài đặt. Chọn Tài khoản."


def test_drops_truncated_last_sentence():
    assert process_output("Câu một. Câu hai bị cắt") == "Câu một."


def test_single_sentence_is_not_emptied():
    assert process_output("Chọn Tài khoản.") == "Chọn Tài khoản."
    assert process_output("Chọn Tài khoản") == "Chọn Tài khoản"


def test_remove_duplicates_keeps_first_and_one_blank():
    assert remove_duplicates("a\na\n\n\nb\n") == "a\n\nb\n"


def test_clean_output_takes_assistant_part():
    raw = "<|im_start|>user: hỏi<|im_end|>\n<|im_start|>assistant: Trả lời ngắn.<|im_end|>"
    assert clean_output_new(raw) == "Trả lời ngắn."


def test_clean_output_without_assistant_tag():
    assert clean_output_new("không có thẻ").startswith("Rất tiếc")
