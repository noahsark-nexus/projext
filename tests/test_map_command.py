
from pathlib import Path
from click.testing import CliRunner
from projext.cli import main

def test_map_cli_mode_options():
    runner = CliRunner()
    with runner.isolated_filesystem() as _:
        Path("src").mkdir()
        Path("src/a.py").touch()
        result = runner.invoke(main, ["map", "src", "--mode", "ast"])
        assert result.exit_code == 0
        assert "Project map saved" in result.output

def test_map_cli_exception_options():
    runner = CliRunner()
    with runner.isolated_filesystem() as _:
        Path("src").mkdir()
        Path("src/a.py").touch()
        Path("src/b.py").touch()
        result = runner.invoke(main, ["map", "src", "--mode", "full", "--ast", "src/a.py"])
        assert result.exit_code == 0