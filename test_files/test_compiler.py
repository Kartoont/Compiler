import os
import subprocess
import pytest

# Pad naar de root directory van het project (waar 'src/' en 'test_files/' staan)
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

# Pad naar test_files.txt (zorg dat dit bestand in dezelfde directory staat als dit pytest-bestand)
TEST_FILES_PATH = os.path.join(os.path.dirname(__file__), "test_files.txt")

EXPECTED_FAILING_FILES = [  # door undifined behavior bv of extremere gevallen van pointers, unsupported door gcc maar wel door ons, scanf met input etc...
    "test_file_25.c",
    "test_file_26.c",
    "test_file_38.c",
    "test_file_46.c",
    "test_file_54.c",
    "test_file_55.c",
    "additional_test_file_1.c",
    "additional_test_file_2.c",
    "additional_test_file_3.c",
    "loop_variable_scope_test.c"
    "multiple_var_in_init_and_updat_c.c",
]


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
    # Maak een pad dat relatief is ten opzichte van de rootdir
    c_file_relative = os.path.relpath(c_file, ROOT_DIR)
    expected_to_fail = any(c_file_relative.endswith(failing_file) for failing_file in EXPECTED_FAILING_FILES)

    if expected_to_fail:
        print(f"LET OP: Dit bestand staat op de lijst van toegestane falingen: {c_file_relative}")

    print(f"Bestand: {basename}")
    print(f"Relatief pad: {c_file_relative}")

    # Eerst testen we of GCC het bestand kan compileren
    print("\n[STAP 1] Controleren of het bestand door GCC gecompileerd kan worden...")
    # Compileer het originele C-bestand met gcc.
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

    # Bepaal of GCC het bestand succesvol kon compileren
    gcc_success = gcc_compile.returncode == 0
    if not gcc_success:
        print(
            f"GCC compilatie mislukt met code {gcc_compile.returncode}. Dit bestand zou ook door onze compiler moeten falen.")

    try:
        print("\n[STAP 2] Genereren van LLVM IR (.ll) bestand met onze compiler...")
        # Run de compiler die het .ll-bestand genereert.

        #maak outputfiles aan de hand van de input file dus bv input is test_file_1.c dan worden de output files: llvm_test_file_1.ll, mips_test_file_1.s, bin_test_file_1.bin
        basename_no_ext = os.path.splitext(basename)[0]
        llvm_output = f"{basename_no_ext}.ll"
        mips_output = f"{basename_no_ext}.s"
        bin_output = f"{basename_no_ext}"
        ast_output = f"{basename_no_ext}.dot"
        symb_output = f"{basename_no_ext}.dot"

        command = [
            "python", "-m", "src.main",
            "--input", c_file_relative,
            "--target_llvm", llvm_output,
            "--target_mips", mips_output,
            "--target_bin", bin_output,
            "--render_ast", ast_output,
            "--render_symb", symb_output,
        ]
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

        # Als GCC faalde, dan moet onze compiler ook falen of een waarschuwing geven
        if not gcc_success:
            if "Traceback (most recent call last):" in combined_output or result.returncode != 0 or "Warning:" in combined_output or "Error" in combined_output:
                print(
                    "Onze compiler faalde/gaf een waarschuwing, zoals verwacht voor een file die GCC niet kan compileren.")
                return
            else:
                print("FOUT: Onze compiler slaagde, terwijl GCC faalde voor dit bestand!")
                if expected_to_fail:
                    pytest.xfail(f"Dit bestand mag falen: {c_file_relative}")
                else:
                    pytest.fail(f"Onze compiler slaagde, terwijl GCC faalde voor {c_file}")

        # Als de compiler een error geeft terwijl GCC wel succesvol was
        if "Traceback (most recent call last):" in combined_output:
            print("FOUT: Python fout in compiler terwijl GCC het bestand wel kon compileren.")
            if expected_to_fail:
                pytest.xfail(f"Dit bestand mag falen: {c_file_relative}")
            else:
                pytest.fail(f"Compiler gaf een Python fout in {c_file}:\n{combined_output}")

        if "Warning:" in combined_output or "Error" in combined_output:
            print("WAARSCHUWING: Compiler gaf een waarschuwing, maar we gaan door met de test.")

        if result.returncode != 0:
            print(f"FOUT: Compiler faalde met code {result.returncode} terwijl GCC het bestand wel kon compileren.")
            if expected_to_fail:
                pytest.xfail(f"Dit bestand mag falen: {c_file_relative}")
            else:
                pytest.fail(f"Compiler eindigde met returncode {result.returncode} voor {c_file}:\n{combined_output}")

        # Check of output.ll daadwerkelijk bestaat
        ll_path = os.path.join(ROOT_DIR, "output_files/LLVM_files", llvm_output)
        if not os.path.exists(ll_path):
            print(f"FOUT: output.ll bestand is niet aangemaakt: {ll_path}")
            if expected_to_fail:
                pytest.xfail(f"Dit bestand mag falen: {c_file_relative}")
            else:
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
                if expected_to_fail:
                    pytest.xfail(f"Dit bestand mag falen: {c_file_relative}")
                else:
                    pytest.fail(f"Kon output.ll niet lezen: {e}")

        print("\n[STAP 3] Compileren van het .ll bestand met clang...")
        # Als we hier komen is de compilatie geslaagd en is er een output.ll bestand.
        # Voer clang uit om het .ll-bestand te compileren en uit te voeren.
        clang_command = ["clang", f"output_files/LLVM_files/{llvm_output}", "-o", "output"]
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
            if expected_to_fail:
                pytest.xfail(f"Dit bestand mag falen: {c_file_relative}")
            else:
                pytest.fail(f"Clang compile fout voor {c_file}:\n{clang_compile.stderr}")

        print("\n[STAP 4] Uitvoeren van de clang executable...")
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

        # Als GCC succesvol was, dan voeren we de GCC executable uit en vergelijken we de output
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
            if expected_to_fail:
                pytest.xfail(f"Dit bestand mag falen: {c_file_relative}")
            else:
                pytest.fail(f"Uitvoer mismatch voor {c_file}:\nClang: {clang_output}\nGCC: {gcc_output}")
        else:
            print("SUCCESS: De uitvoer van clang en GCC komt overeen!")

    except Exception as e:
        if not gcc_success:
            print(f"Exception opgetreden, maar dit was verwacht voor een bestand dat GCC niet kan compileren: {str(e)}")
            return
        elif expected_to_fail:
            print(f"Exception opgetreden, maar dit bestand mag falen: {str(e)}")
            pytest.xfail(f"Verwachte fout voor {c_file_relative}: {str(e)}")
        else:
            print(f"FOUT: Onverwachte exception: {str(e)}")
            import traceback
            print(traceback.format_exc())
            pytest.fail(f"Exception bij verwerking van {c_file}: {e}")

    print(f"\nTest voltooid voor {basename}")
    print(f"{'=' * 60}")

    # STAP 6 run de binary file
    print("\n[STAP 6] Run de binary file...")
    run_command = [os.path.join(ROOT_DIR, "output_files/bin_files", bin_output)]
    print(f"Uitvoeren: {' '.join(run_command)}")
    run_result = subprocess.run(
        run_command,
        cwd=ROOT_DIR,
        capture_output=True,
        text=True,
        check=False
    )

    # Clean up - optioneel
    # for file in ["output.ll", "output", "gcc_output"]:
    #    if os.path.exists(os.path.join(ROOT_DIR, file)):
    #        os.remove(os.path.join(ROOT_DIR, file))
