from blog_agent.output import save_markdown, slugify


def test_slugify_removes_punctuation_and_joins_words():
    assert slugify("Self-Attention: A Deep Dive!") == "self-attention_a_deep_dive"


def test_save_markdown_writes_file_to_out_dir(tmp_path):
    path = save_markdown("# Hi\n", "Hello World", tmp_path / "out")

    assert path.name == "hello_world.md"
    assert path.read_text(encoding="utf-8") == "# Hi\n"
