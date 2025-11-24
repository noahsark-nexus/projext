
import pytest
from pathlib import Path
from projext.modes.python_parser import extract_ast_info

@pytest.fixture
def create_test_py_file(tmp_path: Path) -> Path:
    content = '''
import os
from typing import List, Union

class MyClass:
    def method(self, a: int, b: str) -> bool:
        """A method docstring."""
        return True

def my_function(items: List[str]) -> None:
    """A function docstring."""
    for item in items:
        print(item)
'''
    file_path = tmp_path / "test_file.py"
    file_path.write_text(content)
    return file_path

def test_extract_ast_info(create_test_py_file):
    ast_info = extract_ast_info(create_test_py_file)

    assert "error" not in ast_info
    assert "os" in ast_info["imports"]
    assert "typing.List" in ast_info["imports"]

    # Class info
    assert len(ast_info["classes"]) == 1
    my_class = ast_info["classes"][0]
    assert my_class["name"] == "MyClass"
    assert len(my_class["methods"]) == 1
    method = my_class["methods"][0]
    assert method["name"] == "method"
    assert method["returns"] == "bool"
    assert len(method["args"]) == 3 # self, a, b
    assert method["args"][1]["name"] == "a"
    assert method["args"][1]["annotation"] == "int"

    # Function info
    assert len(ast_info["functions"]) == 1
    my_function = ast_info["functions"][0]
    assert my_function["name"] == "my_function"
    assert my_function["returns"] == "None"
    assert my_function["docstring"] == "A function docstring."
    assert len(my_function["args"]) == 1
    assert my_function["args"][0]["name"] == "items"
    assert my_function["args"][0]["annotation"] == "List[str]"
