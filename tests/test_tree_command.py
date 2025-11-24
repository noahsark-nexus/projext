
import pytest
from pathlib import Path
from click.testing import CliRunner
from projext.cli import main

@pytest.fixture
def create_test_project(tmp_path: Path) -> Path:
    (tmp_path / "src").mkdir()
    (tmp_path / "src/app.py").write_text("print('hello')")
    (tmp_path / "src/utils").mkdir()
    (tmp_path / "src/utils/__init__.py").write_text("")
    (tmp_path / "src/data.json").write_text("{}")
    (tmp_path / ".git").mkdir() # Should be excluded by default
    (tmp_path / ".git/config").write_text("")
    (tmp_path / "node_modules").mkdir() # Should be excluded by default
    (tmp_path / "node_modules/package.json").write_text("")
    (tmp_path / "temp.log").write_text("log data") # Should be excluded by default
    return tmp_path

def test_tree_command_basic(create_test_project: Path):
    runner = CliRunner()
    output_file = create_test_project / "project_tree.txt"
    result = runner.invoke(main, ["tree", str(create_test_project), "--out", str(output_file)])
    assert result.exit_code == 0
    tree_lines = output_file.read_text().splitlines()
    assert any("src/" in line for line in tree_lines)
    assert any("app.py" in line for line in tree_lines)
    assert any("utils/" in line for line in tree_lines)
    assert not any(".git/" in line for line in tree_lines) # Default excluded
    assert not any("node_modules/" in line for line in tree_lines) # Default excluded
    assert not any("temp.log" in line for line in tree_lines) # Default excluded

def test_tree_command_exclude_option(create_test_project: Path):
    runner = CliRunner()
    output_file = create_test_project / "project_tree.txt"
    result = runner.invoke(main, ["tree", str(create_test_project), "--exclude", "*.json", "--out", str(output_file)])
    assert result.exit_code == 0
    tree_lines = output_file.read_text().splitlines()
    assert not any("data.json" in line for line in tree_lines)
    assert not any(".git/" in line for line in tree_lines) # Default excluded

def test_map_command_exclude_option(create_test_project: Path):
    runner = CliRunner()
    output_file = create_test_project / "project_tree.md"
    # Explicitly exclude .py files, and check default excludes are still active
    result = runner.invoke(main, ["map", str(create_test_project / "src"), "--ext", ".py,.json", "--exclude", "*.py", "--out", str(output_file)])
    print(result.output)
    assert result.exit_code == 0
    
    project_map_content = output_file.read_text()
    
    # Verify .py files are excluded by the custom exclude
    assert "app.py" not in project_map_content
    assert "__init__.py" not in project_map_content
    
    # Verify .git/ and node_modules/ are excluded by default
    assert ".git/" not in project_map_content
    assert "node_modules/" not in project_map_content
    
    # Verify data.json is included as it matches --ext and is not excluded
    assert "data.json" in project_map_content
