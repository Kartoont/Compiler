import os
import subprocess
import pytest

# Pad naar de root directory van het project (waar 'src/' en 'test_files/' staan)
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

# Pad naar test_files.txt (zorg dat dit bestand in dezelfde directory staat als dit pytest-bestand)
TEST_FILES_PATH = os.path.join(os.path.dirname(__file__), "test_files.txt")

def get_test_files():
    """Lees test_files.txt en converteer relatieve paden naar absolute paden."""
    with open(TEST_FILES_PATH, "r") as f:
        test_files = [line.strip() for line in f if line.strip()]
    # Maak van elk pad een absoluut pad (zodat we weten waar het bestand echt staat)
    return [
        os.path.normpath(os.path.join(os.path.dirname(TEST_FILES_PATH), path))
        for path in test_files
    ]

@pytest.mark.parametrize("c_file", get_test_files())
def test_compiler_detects_errors(c_file):
    """Controleert of de compiler geen Python-fouten (tracebacks) geeft en een correcte exitcode heeft."""
    if not os.path.exists(c_file):
        pytest.fail(f"Testbestand niet gevonden: {c_file}")

    # Maak een pad dat relatief is ten opzichte van de rootdir
    # (zodat het commando overeenkomt met "python3 -m src.main --input test_files/...")
    c_file_relative = os.path.relpath(c_file, ROOT_DIR)

    try:
        result = subprocess.run(
            ["python", "-m", "src.main", "--input", c_file_relative],
            cwd=ROOT_DIR,          # Voer uit in de rootdir
            capture_output=True,
            text=True,
            check=False
        )

        stderr_output = result.stderr.strip()
        stdout_output = result.stdout.strip()
        combined_output = stderr_output + "\n" + stdout_output

        # Check op Python-traceback
        if "Traceback (most recent call last):" in combined_output:
            pytest.fail(f"Compiler gaf een Python fout in {c_file}:\n{combined_output}")

        # Als de exitcode niet 0 is, maar er geen traceback is, faal met de output
        if result.returncode != 0:
            pytest.fail(f"Compiler eindigde met returncode {result.returncode} voor {c_file}:\n{combined_output}")

    except Exception as e:
        pytest.fail(f"Compiler raised an exception bij {c_file}: {e}")