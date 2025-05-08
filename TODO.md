# TODO-lijst

1. [X] **Inclusies en headers fixen**
   - Zorg ervoor dat `#include`-regels correct en volledig zijn.

2. [X] **Controle op herdefinities van functies**
   - Detecteer dubbele definities van functies, rekening houdend met inbegrepen headers.

3. [] **Array- en pointerondersteuning verbeteren**
   - Ondersteun gevallen waarin `x` een array is en `y` een pointer naar die array, zodat uitdrukkingen zoals `y[0]` correct worden geïnterpreteerd.

4. [X] **Verplichte beperkingen op codegeneratie**
   - Genereer **geen** code na:
     - `return` in een functie.
     - `break` of `continue` in loops of andere blokken.

5. [X] **Fix `print(test)` zodat deze niet de functie `test` zelf print**
   - Zorg ervoor dat `print(test)` de *uitvoer of het resultaat* van `test()` weergeeft, niet de functiedefinitie.

6. [] **Multiline comments**
   - Fix ondersteuning toe voor multiline comments in de codegenerator en AST.

7. [x] **Printen van char arrays**
   - Zorg ervoor dat `print` correct werkt voor char arrays, zodat ze als strings worden weergegeven.

8. [] **Global variables verbeteren**