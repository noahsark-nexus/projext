
from pathlib import Path
from projext.modes.full import read_full_content

def test_read_full_content_too_large(tmp_path: Path):
    file = tmp_path / "large_file.txt"
    file.write_text("a" * 2000)
    
    content = read_full_content(file, max_file_size=1000)
    
    assert "File too large" in content

def test_read_full_content_non_utf8(tmp_path: Path):
    file = tmp_path / "non_utf8.txt"
    file.write_bytes("hello".encode("utf-16"))
    
    content = read_full_content(file, max_file_size=1000)
    
    assert "Binary or non-UTF8 file" in content
