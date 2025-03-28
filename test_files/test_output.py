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
    "test_file_25.c",  # zelf toegevoegd
    "test_file_26.c",  # zelf toegevoegd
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
    print(f"Gevonden test bestanden: {len(test_files)}")
    return [
        os.path.normpath(os.path.join(os.path.dirname(TEST_FILES_PATH), path))
        for path in test_files
    ]


@pytest.mark.parametrize("c_file", get_test_files())
def test_compiler_and_execution(c_file):
    print(f"\n{'=' * 60}")
    print(f"TEST BESTAND: {c_file}")
    print(f"{'=' * 60}")

    if not os.path.exists(c_file):
        print(f"FOUT: Test bestand bestaat niet: {c_file}")
        pytest.fail(f"Testbestand niet gevonden: {c_file}")

    basename = os.path.basename(c_file)
    is_expected_failure = basename in EXPECTED_FAILURE_FILES
    print(f"Bestand: {basename}, Verwachte fout?: {is_expected_failure}")

    # Maak een pad dat relatief is ten opzichte van de rootdir
    c_file_relative = os.path.relpath(c_file, ROOT_DIR)
    print(f"Relatief pad: {c_file_relative}")

    try:
        print("\n[STAP 1] Genereren van LLVM IR (.ll) bestand met onze compiler...")
        # Run de compiler die het .ll-bestand genereert.
        command = ["python", "-m", "src.main", "--input", c_file_relative, "--target_llvm", "LLVM_files/output.ll"]
        print(f"Uitvoeren: {' '.join(command)}")

        result = subprocess.run(
            command,
            cwd=ROOT_DIR,
            capture_output=True,
            text=True,
            check=False
        )

        print(f"Compiler returncode: {result.returncode}")
        if result.stdout.strip():
            print(f"Compiler stdout:\n{result.stdout.strip()}")
        if result.stderr.strip():
            print(f"Compiler stderr:\n{result.stderr.strip()}")

        combined_output = result.stderr.strip() + "\n" + result.stdout.strip()

        if "Traceback (most recent call last):" in combined_output:
            if is_expected_failure:
                print("Python fout gedetecteerd, maar dit was verwacht voor dit bestand.")
                return
            else:
                print("FOUT: Onverwachte Python fout in compiler.")
                pytest.fail(f"Compiler gaf een Python fout in {c_file}:\n{combined_output}")

        if ("Warning: No visit method for" in combined_output or "Error during optimization" in combined_output):
            if is_expected_failure:
                print("Compiler warning gedetecteerd, maar dit was verwacht voor dit bestand.")
                return
            else:
                print("FOUT: Onverwachte warning in compiler.")
                pytest.fail(f"Compiler gaf een Warning in {c_file}:\n{combined_output}")

        if result.returncode != 0:
            if is_expected_failure:
                print(f"Compiler faalde met code {result.returncode}, maar dit was verwacht.")
                return
            else:
                print(f"FOUT: Compiler faalde onverwacht met code {result.returncode}.")
                pytest.fail(f"Compiler eindigde met returncode {result.returncode} voor {c_file}:\n{combined_output}")

        if is_expected_failure:
            print("FOUT: Compiler was verwacht te falen, maar compileerde zonder fouten.")
            pytest.fail(f"Testbestand {c_file} was verwacht te falen, maar compileerde zonder fouten.")

        # Check of output.ll daadwerkelijk bestaat
        ll_path = os.path.join(ROOT_DIR, "output_files/LLVM_files/output.ll")
        if not os.path.exists(ll_path):
            print(f"FOUT: output.ll bestand is niet aangemaakt: {ll_path}")
            pytest.fail(f"output.ll bestand niet gevonden op {ll_path}")
        else:
            print(f"output.ll succesvol aangemaakt: {ll_path}")
            # Toon een paar regels van het .ll bestand
            try:
                with open(ll_path, 'r') as f:
                    first_lines = ''.join(f.readlines()[:5])
                    print(f"Eerste regels van output.ll:\n{first_lines}...")
            except Exception as e:
                print(f"Kon output.ll niet lezen: {e}")

        print("\n[STAP 2] Compileren van het .ll bestand met clang...")
        # Als we hier komen is de compilatie geslaagd en is er een output.ll bestand.
        # Voer clang uit om het .ll-bestand te compileren en uit te voeren.
        clang_command = ["clang", "output_files/LLVM_files/output.ll", "-o", "output"]
        print(f"Uitvoeren: {' '.join(clang_command)}")

        clang_compile = subprocess.run(
            clang_command,
            cwd=ROOT_DIR,
            capture_output=True,
            text=True,
            check=False
        )

        if clang_compile.stdout.strip():
            print(f"Clang stdout:\n{clang_compile.stdout}")
        if clang_compile.stderr.strip():
            print(f"Clang stderr:\n{clang_compile.stderr}")

        if clang_compile.returncode != 0:
            print(f"FOUT: Clang compilatie mislukt met code {clang_compile.returncode}")
            pytest.fail(f"Clang compile fout voor {c_file}:\n{clang_compile.stderr}")

        print("\n[STAP 3] Uitvoeren van de clang executable...")
        clang_run_command = ["./output"]
        print(f"Uitvoeren: {' '.join(clang_run_command)}")

        clang_run = subprocess.run(
            clang_run_command,
            cwd=ROOT_DIR,
            capture_output=True,
            text=True,
            check=False
        )
        clang_output = clang_run.stdout.strip()

        print(f"Clang executable returncode: {clang_run.returncode}")
        print(f"Clang executable output:\n{clang_output}")
        if clang_run.stderr.strip():
            print(f"Clang executable stderr:\n{clang_run.stderr.strip()}")

        print("\n[STAP 4] Compileren van origineel .c bestand met GCC...")
        # Compileer en voer het originele C-bestand uit met gcc.
        gcc_command = ["gcc", "-ansi", "-pedantic", c_file_relative, "-o", "gcc_output"]
        print(f"Uitvoeren: {' '.join(gcc_command)}")

        gcc_compile = subprocess.run(
            gcc_command,
            cwd=ROOT_DIR,
            capture_output=True,
            text=True,
            check=False
        )

        if gcc_compile.stdout.strip():
            print(f"GCC stdout:\n{gcc_compile.stdout}")
        if gcc_compile.stderr.strip():
            print(f"GCC stderr:\n{gcc_compile.stderr}")

        if gcc_compile.returncode != 0:
            print(f"FOUT: GCC compilatie mislukt met code {gcc_compile.returncode}")
            pytest.fail(f"GCC compile fout voor {c_file}:\n{gcc_compile.stderr}")

        print("\n[STAP 5] Uitvoeren van de GCC executable...")
        gcc_run_command = ["./gcc_output"]
        print(f"Uitvoeren: {' '.join(gcc_run_command)}")

        gcc_run = subprocess.run(
            gcc_run_command,
            cwd=ROOT_DIR,
            capture_output=True,
            text=True,
            check=False
        )
        gcc_output = gcc_run.stdout.strip()

        print(f"GCC executable returncode: {gcc_run.returncode}")
        print(f"GCC executable output:\n{gcc_output}")
        if gcc_run.stderr.strip():
            print(f"GCC executable stderr:\n{gcc_run.stderr.strip()}")

        print("\n[STAP 6] Vergelijken van clang en GCC output...")
        print(f"Clang output: '{clang_output}'")
        print(f"GCC output: '{gcc_output}'")

        # Vergelijk de uitvoer van clang en gcc
        if clang_output != gcc_output:
            print("FOUT: De uitvoer van clang en GCC komt niet overeen!")
            pytest.fail(f"Uitvoer mismatch voor {c_file}:\nClang: {clang_output}\nGCC: {gcc_output}")
        else:
            print("SUCCESS: De uitvoer van clang en GCC komt overeen!")

    except Exception as e:
        if is_expected_failure:
            print(f"Exception opgetreden, maar dit was verwacht voor dit bestand: {str(e)}")
            return
        else:
            print(f"FOUT: Onverwachte exception: {str(e)}")
            import traceback
            print(traceback.format_exc())
            pytest.fail(f"Exception bij verwerking van {c_file}: {e}")

    print(f"\nTest voltooid voor {basename}")
    print(f"{'=' * 60}")

    # Clean up - optioneel
    # for file in ["output.ll", "output", "gcc_output"]:
    #    if os.path.exists(os.path.join(ROOT_DIR, file)):
    #        os.remove(os.path.join(ROOT_DIR, file))
