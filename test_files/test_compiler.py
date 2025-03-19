import os
import subprocess
import pytest

# Pad naar de root directory van het project (waar 'src/' en 'test_files/' staan)
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

# Pad naar test_files.txt (zorg dat dit bestand in dezelfde directory staat als dit pytest-bestand)
TEST_FILES_PATH = os.path.join(os.path.dirname(__file__), "test_files.txt")

# Lijst met testbestanden waarvoor de compiler juist moet falen
EXPECTED_FAILURE_FILES = {
    "test_file_0.c",
    "test_file_1.c",
    "test_file_2.c",
    "test_file_3.c",
    "test_file_4.c",
    "test_file_5.c",
    "test_file_23.c",
    "test_file_24.c",
    "test_file_25.c", #zelf toegevoegd
    "test_file_26.c", #zelf toegevoegd
    "test_file_27.c",
    "test_file_28.c",
    "test_file_29.c",
    "test_file_30.c",
    "test_file_31.c",
    "test_file_32.c",
    "test_file_33.c",
    "test_file_34.c",
    "test_file_35.c",
    "test_file_37.c",
    "test_file_38.c",
    "test_file_39.c",
    "test_file_40.c",
    "test_file_41.c",
    "test_file_42.c",
    "test_file_43.c",
    "test_file_44.c",
    "test_file_45.c",
    "test_file_46.c",
    "test_file_48.c",
    "test_file_49.c",
    "test_file_54.c",
    "test_file_55.c",
    "test_file_56.c",
    "test_file_57.c",
    "test_file_58.c",
    "test_file_59.c",
    "test_file_60.c",
    "test_file_61.c",
    "test_file_63.c",
    "test_file_64.c",
    "test_file_65.c",
    "test_file_66.c",
    "test_file_67.c",
    "test_file_68.c",
    "test_file_69.c",
    "test_file_70.c",
}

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
    """Controleert of de compiler voor niet-verwachte bestanden geen Python-fouten (tracebacks) geeft en een correcte exitcode heeft, en dat voor bepaalde testfiles juist gefaald wordt."""
    if not os.path.exists(c_file):
        pytest.fail(f"Testbestand niet gevonden: {c_file}")

    basename = os.path.basename(c_file)
    is_expected_failure = basename in EXPECTED_FAILURE_FILES

    # Maak een pad dat relatief is ten opzichte van de rootdir
    # (zodat het commando overeenkomt met "python3 -m src.main --input test_files/...")
    c_file_relative = os.path.relpath(c_file, ROOT_DIR)

    try:
        result = subprocess.run(
            # ["python", "-m", "src.main", "--input", c_file_relative],
            ["python", "-m", "src.main", "--input", c_file_relative, "--target_llvm", "output.ll"],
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
            if is_expected_failure:
                # Fout is verwacht
                return
            else:
                pytest.fail(f"Compiler gaf een Python fout in {c_file}:\n{combined_output}")

        if ("Warning: No visit method for" or "Error during optimization") in combined_output:
            if is_expected_failure:
                # Fout is verwacht
                return
            else:
                pytest.fail(f"Compiler gaf een Warning in {c_file}:\n{combined_output}")

        # Als de exitcode niet 0 is, maar er geen traceback is, behandel dit als een fout
        if result.returncode != 0:
            if is_expected_failure:
                # Fout is verwacht
                return
            else:
                pytest.fail(f"Compiler eindigde met returncode {result.returncode} voor {c_file}:\n{combined_output}")

        # Als de compiler succesvol is (exitcode 0) en geen traceback geeft, maar we wel een fout verwachten:
        if is_expected_failure:
            pytest.fail(f"Testbestand {c_file} was verwacht te falen, maar compileerde zonder fouten.")

    except Exception as e:
        if is_expected_failure:
            # Exception is verwacht voor deze testfiles
            return
        else:
            pytest.fail(f"Compiler raised an exception bij {c_file}: {e}")