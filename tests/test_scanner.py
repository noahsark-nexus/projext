
import pytest
from pathlib import Path

from projext.scanner import scan_directory
from projext.config import Config

@pytest.fixture
def create_test_files(tmp_path: Path):
    (tmp_path / "text.py").write_text("print('hello')")
    (tmp_path / "data.json").write_text('{"key": "value"}')
    (tmp_path / "image.jpg").write_bytes(b'\xff\xd8\xff\xe0')
    (tmp_p_dir := tmp_path / "subdir").mkdir()
    (tmp_p_dir / "notes.md").write_text("# Notes")
    return tmp_path

def test_scan_directory_ext_filter(create_test_files):
    path = create_test_files
    config = Config(ext=[".py", ".md"])
    
    docs = list(scan_directory(path, config))
    
    paths = {str(d["path"].relative_to(path)) for d in docs}
    assert "text.py" in paths
    assert "subdir/notes.md" in paths
    assert "data.json" not in paths

def test_scan_directory_skips_binary(create_test_files):
    path = create_test_files
    config = Config(ext=[".py", ".jpg"])
    
    docs = list(scan_directory(path, config))
    
    paths = {str(d["path"].relative_to(path)) for d in docs}
    assert "text.py" in paths
    assert "image.jpg" not in paths
