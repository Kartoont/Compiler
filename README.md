# Compiler Project – UA\_1001WETCOP\_2425

Een zelfontwikkelde compiler voor het vak Compilers aan de Universiteit Antwerpen. De compiler vertaalt C-code (subset) naar LLVM IR en ondersteunt verschillende incrementele functionaliteiten die per opdracht worden uitgebreid.

* Uitlegvideo (deadline 1):
  1. https://www.youtube.com/watch?v=N8nBDgVONjU   

* Uitlegvideo (Final): MIPS, Binary en Semantic analysis extensions:
  1. https://youtu.be/drPBwz_XZUg

De opgave voor eigen tests uit te voeren dmv het script staat bij de sectie "Testen", voor onze tests kan je gaan naar de sectie "Testen".

## Team

* Mathis De Herdt
* Yarne De Block
* Toon Mennes

---

## Installatie en Uitvoering

### Benodigdheden

* Python 3
* pip (Python package manager)

### Installatie van vereisten

**MacOS / Linux:**

```bash
python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt
```

**Windows:**

```bash
python -m venv venv && venv\Scripts\activate && pip install -r requirements.txt
```

### Gebruik


* AST genereren:

```bash
python -m src.main --input input.c --render_ast ast_output.dot
```

* Symbol table genereren:

```bash
python -m src.main --input input.c --render_symb symb_output.dot
```

* Compileren naar LLVM:

```bash
python -m src.main --input input.c --target_llvm output.ll
```

* Combinatie van bovenstaande commando’s:

```bash
python -m src.main --input input.c --render_ast ast_output.dot --render_symb symb_output.dot --target_llvm output.ll
```

* Constant folding uitvoeren:

```bash
python -m src.main --input input.c --folding
```

### Testen

* Test eigen input files:
	1.	Zet je .c testbestanden in de map test_files/ (zie dat ze los staan van elkaar niet in een folder het is ook mogelijk om het testscript aan te passen zodat je een folder kan gebruiken, maar dit is niet standaard)

    2. Maak het script uitvoerbaar (eenmalig):
    ```bash
    chmod +x run_tests.sh
    ```

    3. Voer het script uit:
    ```bash
    ./run_tests.sh
    ```
    4. De output van de tests komt in de map output_files/ ... terecht (ast_files | LLVM_files| mips_files | bin_files | symb_files)



* Al onze eigen testbestanden in de `test_files` map uitvoeren: 

```bash
python -m src.main --test
```

* AST/symbol table bekijken van een specifieke test:

```bash
python -m src.main --input test.c --render_ast ast_output.dot --render_symb symb_output.dot
```

* Parser-test uitvoeren:

```bash
python -m src.main --input parser_tests/additional_tests/test_file_0.c --render_ast ast_output.dot --render_symb symb_output.dot
```

### LLVM-bestanden uitvoeren

Gebruik `clang` of `lli` om `.ll`-bestanden in `output_files/LLVM_files` uit te voeren.

---

## Structuur en Bestanden

* `CSTtoASTTransformer.py` – Zet de CST om in een AST.
* `AST.py` – Bevat de AST-logica en export naar DOT-formaat.
* `SymbolTable.py` – Bevat symbol table-logica en visualisatie.
* `LLVMCodeGenerator.py` – Genereert LLVM IR vanuit de AST.
* `LLVMToBin.py` – Converteert LLVM IR naar native binaries met `clang`.
* `LLVMToMips.py` – Converteert LLVM IR naar MIPS assembly met `llc`.'
---


## Tooling Documentation

### LLVM Toolchain Keuzes

Voor de conversie van LLVM IR naar native binaries en MIPS assembly hebben we gekozen voor de officiële LLVM toolchain componenten, specifiek `clang` en `llc`. Deze keuze is gemaakt op basis van de volgende documentatie en voordelen:

#### Clang voor LLVM IR naar Native Binary

In onze `LLVMToBin.py` implementatie gebruiken we `clang` om LLVM IR direct naar uitvoerbare binaries te converteren. Volgens de [officiële Clang documentatie](https://clang.llvm.org/docs/UsersManual.html):

* Clang biedt een geoptimaliseerd end-to-end compilatieproces dat LLVM IR direct kan omzetten naar machinecode
* Het ondersteunt cross-platform compilatie met consistente optimalisaties
* Het biedt uitgebreide diagnostische mogelijkheden en duidelijke foutmeldingen
* Het heeft hoge compatibiliteit met bestaande C-code en zorgt voor correcte ABI-naleving

Specifiek gebruiken we de opdracht `clang input.ll -o output` wat volgens de documentatie de aanbevolen methode is voor één-stap compilatie van LLVM IR naar binaries, zonder handmatige tussenstappen te vereisen.

#### LLC voor LLVM IR naar MIPS Assembly

Voor de conversie naar MIPS assembly gebruiken we `llc` in onze `LLVMToMips.py` implementatie. Volgens de [LLVM LLC documentatie](https://llvm.org/docs/CommandGuide/llc.html):

* LLC is de LLVM statische compiler, speciaal ontworpen voor het omzetten van LLVM IR naar assembly voor verschillende architecturen
* Het biedt uitgebreide controle over target-specifieke opties en code generatie strategieën
* Het ondersteunt een breed scala aan architecturen, waaronder MIPS32r2 die wij gebruiken
* Het stelt ons in staat om specifieke optimalisaties en relocatie-modellen toe te passen

Onze specifieke configuratie:
```
llc -march=mips -mattr=+mips32r2 -relocation-model=static -filetype=asm
```

Deze configuratie is direct gebaseerd op de LLC documentatie voor MIPS targets en zorgt voor optimale compatibiliteit met de MARS simulator, zoals vereist in de opdracht.

### Additional Tooling
* Na het genereren van de MIPS-assemblycode hebben we deze verder geoptimaliseerd en aangepast zodat deze correct uitvoerbaar is binnen de MARS simulator. Deze optimalisatie bestond uit meerdere stappen:
* Codeoptimalisatie:
  1. We hebben de gegenereerde MIPS-code geanalyseerd op niet ondersteunde instructies, Door deze te verwijderen of te herschrijven, hebben we de prestaties van de code verbeterd en de leesbaarheid verhoogd.
* structurering en standaardisering:
  2. De instructiestructuur is aangepast aan conventies die doorgaans door MARS worden geaccepteerd. Dit omvatte onder andere het consistent gebruik van pseudo-instructies, juiste labeldefinities, en correcte segmentindeling (zoals .data en .text). We hebben ook comments toegevoegd om de leesbaarheid te verbeteren en de code begrijpelijk te maken voor MARS gebruikers.
* Compatibiliteitscontrole:
  3. Aangezien MARS kleine verschillen kennen in de interpretatie van bepaalde instructies en systeemaanroepen, hebben we de code grondig getest in beide omgevingen. We hebben eventuele simulator-specifieke foutmeldingen geanalyseerd en de code waar nodig aangepast om volledige compatibiliteit te garanderen.

---

## Overzicht van Functionaliteiten per Opdracht

### Assignment 1: Expressions

* **Doel:** Parser voor rekenkundige expressies en AST-visualisatie.

#### Functionaliteiten

* [X] **(mandatory)** Ondersteuning voor binaire operatoren `+`, `-`, `*`, `/` 
* [X] **(mandatory)** Ondersteuning voor restoperator `%` 
* [X] **(mandatory)** Ondersteuning voor verschuivingsoperatoren `<<`, `>>` 
* [X] **(mandatory)** Ondersteuning voor bitwise-operatoren `&`, `|`, `~`, `^` 
* [X] **(mandatory)** Ondersteuning voor vergelijkings-operatoren `>`, `<`, `>=`, `<=`, `==`, `!=` 
* [X] **(mandatory)** Ondersteuning voor logische operatoren `&&`, `||`, `!` 
* [X] **(mandatory)** Ondersteuning voor unaire `+` en `-` 
* [X] **(mandatory)** Haakjes om volgorde te overschrijven 

#### AST en Optimalisatie

* [X] **(mandatory)** Bouw eigen AST-structuur (los van ANTLR)
* [X] **(mandatory)** Constant folding (compile-time evaluatie van literalen)
* [X] **(mandatory)** Visualisatie van AST in Graphviz DOT-formaat

---

### Assignment 2: Types and Variables

* **Doel:** Ondersteuning voor types, variabelen en semantische foutdetectie.

#### Grammar en Types

* [X] **(mandatory)** `int main() { ... }` functie, foutmelding bij ontbreken
* [X] **(mandatory)** Ondersteuning voor gereserveerde keywords: `const`, `char`, `int`, `float`
* [X] **(mandatory)** Literalen: integer, float (fixed point), char
* [X] **(mandatory)** Variabelen: declaratie, definitie, toewijzing, identifier in expressies
* [X] **(mandatory)** Pointers: `*` en `&`, inclusief meerdere dereferences (`int**`)
* [X] **(mandatory)** Constants: `const` pointer types (bijv. `const int*`)
* [X] **(mandatory)** Impliciete conversies met waarschuwing (float→int→char)
* [X] **(mandatory)** Expliciete casts (geen waarschuwing)
* [X] **(mandatory)** Pointer-arithmetic (incl. `p+2`, `p++`, `p - q`)
* [X] **(mandatory)** Pre- en post-increment/decrement `++`, `--`
* [X] **(optional)** Const casting trick (cfr. project documentatie) 

#### AST en Semantiek

* [X] **(mandatory)** AST-structuur uitbreiden voor nieuwe types
* [X] **(mandatory)** Visualisatie AST via DOT
* [X] **(mandatory)** Constant propagation (identifiers → literalen)
* [X] **(mandatory)** Syntax error handling met locatie
* [X] **(mandatory)** Semantische foutanalyse: undeclared vars, redeclaration, type mismatches, assignment to rvalue/const
* [X] **(EXTRA)** Compound assignment operators

---

### Assignment 3: Comments, Arrays, I/O, LLVM IR

* **Doel:** Ondersteuning voor commentaar, arrays, I/O en LLVM IR generatie.

#### Grammar en Commentaar

* [X] **(mandatory)** Ondersteuning voor multiline en inline comments bewaren in AST
* [X] **(mandatory)** Bewaar originele statements als comments in gegenereerde LLVM IR

#### Arrays en Strings

* [X] **(mandatory)** Arrays, inclusief multidimensionale
* [X] **(mandatory)** Array-initialisatie `{...}` met lengtecheck
* [X] **(mandatory)** Strings als C-strings (`char*`)
* [ ] **(optional)** Dynamische arrays via `malloc`/`free`

#### I/O en Includes

* [X] **(mandatory)** `#include <stdio.h>`, fout bij gebruik zonder include
* [X] **(mandatory)** Ondersteuning voor `printf` en `scanf` met codes `%d`, `%x`, `%s`, `%f`, `%c`, `%%`

#### AST, Semantiek, Codegen

* [X] **(mandatory)** AST-structuur uitbreiden voor comments, arrays, I/O
* [X] **(mandatory)** Visualisatie AST via DOT
* [X] **(mandatory)** Semantische checks: array types, index type, initializer length
* [X] **(mandatory)** Code generation visitor → LLVM IR file

---

### Assignment 4: Loops, Conditionals, Scopes

* **Doel:** Ondersteuning voor loops, conditionals en scoping.

#### Grammar

* [X] **(mandatory)** `if` / `else` (curly braces verplicht)
* [X] **(optional)** `else if`
* [X] **(mandatory)** `while`, `for`, `break`, `continue` (for → while transformatie)
* [X] **(mandatory)** Anonieme scopes `{ ... }`
* [X] **(mandatory)** `switch`, `case`, `break`, `default` (optioneel implementeren via `if`-AST)
* [X] **(mandatory)** Enumeraties (`enum` als ints)

#### AST, Semantiek, Codegen

* [X] **(mandatory)** AST uitbreiden voor loops, conditionals, enums
* [X] **(mandatory)** Visualisatie AST via DOT
* [X] **(mandatory)** Semantische analyse: scope-aware symbol table
* [X] **(mandatory)** Codegen uitbreiden voor LLVM IR (loops, condities, switch)

---

### Assignment 5: Functions and Headers

* **Doel:** Ondersteuning voor functies, headers en pre-processing.

#### Grammar en Pre-processor

* [X] **(mandatory)** Function scopes en lokale/globale variabelen
* [X] **(mandatory)** Functies: declaratie, definitie, oproep (incl. recursie)
* [X] **(mandatory)** Parameters pass-by-value en pointers, `void` return
* [ ] **(optional)** Function overloading op aantal/type parameters
* [X] **(mandatory)** `#define` (eenvoudige vervanging)
* [X] **(mandatory)** `#include "file.h"`
* [X] **(optional)** Include guards

#### AST, Semantiek, Optimalisaties, Codegen

* [X] **(mandatory)** AST uitbreiden voor functies en pre-processor
* [X] **(mandatory)** Visualisatie AST via DOT
* [X] **(mandatory)** Semantische checks: return type, forward decl vs def, argument types, call order, redeclarations
* [X] **(mandatory)** Optimalisaties: dead/unreachable code removal na `return`, `break`, `continue`
* [ ] **(optional)** Lint unused vars, onwaar voorwaarden code removal
* [X] **(mandatory)** Code generation naar LLVM IR voor functies

---

### Assignment 6: Advanced Features

* **Doel:** Ondersteuning voor typedefs, structs, unions, file I/O en geavanceerde types.

#### Functionality

* [X] **(mandatory)** `typedef` voor bestaande types (incl. structs/unions)
* [X] **(mandatory)** Structs met primitieve velden, arrays, enums, pointers
* [ ] **(optional)** Nested structs (waarde), struct-arrays
* [ ] **(optional)** Dynamische allocatie van structs via `malloc`/`free`
* [X] **(optional)** Unions
* [ ] **(optional)** Functie-pointers met alle checks 
* [ ] **(optional)** File I/O: `fgets`, `fputs`, (optioneel `FILE*`)
* [ ] **(optional)** Dynamische strings (`malloc`/`free`)

#### AST, Semantiek, Codegen

* [X] **(mandatory)** AST uitbreiden voor typedefs, structs, unions
* [X] **(mandatory)** Visualisatie AST via DOT
* [X] **(mandatory)** Semantische checks: struct/union member access
* [X] **(mandatory)** Code generation naar LLVM IR voor nieuwe types

---

### Assignment 7: Compilation to MIPS and binary

* **Doel:** Ondersteuning voor compilatie naar native binaire code en MIPS-assembly.

#### Functionaliteit

* [X] **(mandatory)** Breid je compiler uit zodat deze native binaire code genereert (bijv. x86, ARM). Je mag bestaande tooling gebruiken. Gebruik geen GUI-tools of online tools. Koppel alle tools automatisch aan elkaar; handmatige configuraties zijn niet toegestaan.
* [X] **(mandatory)** Breid je compiler uit zodat deze MIPS-code genereert. Je **MOET** bestaande tooling gebruiken. Gebruik geen GUI-tools of online tools. Stel de MIPS-code niet handmatig op.
* [X] **(mandatory)** Toon aan dat de MIPS-code werkt in SPIM of MARS.
* [X] **(mandatory)** Verwijs naar de documentatie van de tooling (bijv. LLVM-documentatie) om je ontwerpkeuzes te motiveren. ChatGPT-bronnen worden niet geaccepteerd.
* [X] **(mandatory)** Hergebruik je LLVM IR-uitvoer hiervoor. Schrijf geen x86- of MIPS-backend helemaal zelf.

#### Foutchecks

* Alle foutchecks uit de voorgaande delen moeten nog steeds werken.

---

*Dit project werd gerealiseerd in het kader van het vak Compilers, Bachelor Informatica, Universiteit Antwerpen 2024–2025.*
