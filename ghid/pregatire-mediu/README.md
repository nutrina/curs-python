# Pregătirea mediului de lucru

[Cuprins](../../README.md) · [← De ce Python?](../de-ce-python/README.md) · [Lecția 01 →](../../lectii/01-primul-tau-program-python/README.md)

Pregătește calculatorul înainte de lecția 01. Urmează instrucțiunile pentru sistemul tău: Windows, macOS sau Linux.

## 1. Creează folderul și deschide editorul

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Preg%C4%83tirea%20mediului%20de%20lucru%3A%201.%20Creeaz%C4%83%20folderul%20%C8%99i%20deschide%20editorul&body=%2A%2ALec%C8%9Bia%3A%2A%2A%20Preg%C4%83tirea%20mediului%20de%20lucru%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%201.%20Creeaz%C4%83%20folderul%20%C8%99i%20deschide%20editorul%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Fghid%2Fpregatire-mediu%2FREADME.md%231-creeaz%25C4%2583-folderul-%25C8%2599i-deschide-editorul%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Un **folder** este un loc în care grupezi fișiere. Un **editor de text simplu** seamănă cu un carnețel: salvează ce scrii, fără culori sau fonturi speciale.

### Windows

1. Deschide File Explorer și intră în **Documents / Documente**.
2. Creează un folder nou cu numele `informatica_9`.
3. Caută **Notepad** în meniul Start și deschide-l.

### macOS

1. Deschide Finder și intră în **Documents / Documente**.
2. Alege **File → New Folder** și numește folderul `informatica_9`.
3. Deschide **TextEdit** și creează un document nou.
4. Alege **Format → Make Plain Text**. Dacă vezi **Make Rich Text** în acel meniu, textul este deja simplu.
5. În **Edit → Substitutions**, debifează **Smart Quotes** dacă este bifat. Astfel TextEdit nu înlocuiește ghilimelele drepte cu ghilimele curbate.

### Linux

1. Deschide managerul de fișiere și intră în **Documents / Documente**.
2. Creează folderul `informatica_9`.
3. Deschide editorul de text simplu al sistemului, de exemplu **Text Editor**, **Gedit** sau **Kate**.

## 2. Scrie și salvează fișierul de probă

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Preg%C4%83tirea%20mediului%20de%20lucru%3A%202.%20Scrie%20%C8%99i%20salveaz%C4%83%20fi%C8%99ierul%20de%20prob%C4%83&body=%2A%2ALec%C8%9Bia%3A%2A%2A%20Preg%C4%83tirea%20mediului%20de%20lucru%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%202.%20Scrie%20%C8%99i%20salveaz%C4%83%20fi%C8%99ierul%20de%20prob%C4%83%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Fghid%2Fpregatire-mediu%2FREADME.md%232-scrie-%25C8%2599i-salveaz%25C4%2583-fi%25C8%2599ierul-de-prob%25C4%2583%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Un **fișier** păstrează ce ai scris. **Extensia** este partea de la sfârșitul numelui: `.py` arată că fișierul conține un program Python.

**UTF-8** este un mod de a salva textul care păstrează și litere precum „ă” și „ș”. Alege **UTF-8** dacă editorul îți cere o codare, adică un mod de a salva literele.

Copiază doar linia din chenar în editor. `print()` este o unealtă gata făcută în Python, numită **funcție**. Ea afișează textul dintre ghilimelele drepte.

```python
print("Salut!")
```

### Windows

1. În Notepad alege **File → Save As** și intră în `informatica_9`.
2. Scrie `salut.py` la numele fișierului.
3. Alege **All files / Toate fișierele** la tipul fișierului și **UTF-8** la codare.
4. Apasă **Save / Salvare**.
5. În File Explorer activează **View → Show → File name extensions**. Pe unele versiuni găsești **File name extensions** direct în fila **View**.
6. Verifică numele complet. Dacă vezi `salut.py.txt`, redenumește fișierul în `salut.py` și confirmă schimbarea extensiei.

### macOS

1. În TextEdit alege **File → Save** și selectează folderul `informatica_9`.
2. Scrie `salut.py`. Dacă apare opțiunea de codare, alege **Unicode (UTF-8)**.
3. Dacă TextEdit întreabă ce extensie să folosească, alege **Use .py**, nu `.txt`.

### Linux

1. Alege **Save As / Salvează ca** și intră în `informatica_9`.
2. Salvează fișierul ca `salut.py`. Dacă apare opțiunea de codare, alege **UTF-8**.

## 3. Deschide terminalul în folderul tău

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Preg%C4%83tirea%20mediului%20de%20lucru%3A%203.%20Deschide%20terminalul%20%C3%AEn%20folderul%20t%C4%83u&body=%2A%2ALec%C8%9Bia%3A%2A%2A%20Preg%C4%83tirea%20mediului%20de%20lucru%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%203.%20Deschide%20terminalul%20%C3%AEn%20folderul%20t%C4%83u%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Fghid%2Fpregatire-mediu%2FREADME.md%233-deschide-terminalul-%25C3%25AEn-folderul-t%25C4%2583u%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

**Terminalul** este fereastra în care îi ceri calculatorului să facă ceva prin text. Textul pe care îl tastezi acolo se numește **comandă**. Apeși **Enter** pentru a o trimite.

**Calea** arată unde se află un folder sau fișier. Este ca o adresă. Comanda `cd` mută locul în care lucrează terminalul, fără să mute fișierele.

Scrie `cd`, apoi un spațiu și calea folderului între ghilimele drepte. Ghilimelele păstrează calea întreagă chiar dacă numele unui folder conține spații. Nu copia adresa altcuiva.

### Windows

1. Deschide `informatica_9` în File Explorer.
2. Apasă **Ctrl+L**, apoi **Ctrl+C** ca să copiezi calea din bara de adresă.
3. Deschide **PowerShell** din meniul Start.
4. Tastează `cd "`, lipește calea cu **Ctrl+V** și tastează `"` la final.
5. Comanda arată, de exemplu, ca `cd "C:\Users\Ana\Documents\informatica_9"`. Apasă **Enter**.
6. Tastează `dir` și apasă **Enter**. În listă trebuie să vezi `salut.py`.

### macOS

1. Caută și deschide aplicația **Terminal**.
2. Tastează `cd` și un spațiu, fără să apeși încă **Enter**.
3. Trage folderul `informatica_9` din Finder în fereastra Terminal. Terminalul scrie calea în locul tău.
4. Apasă **Enter**. Dacă tastezi calea de mână, folosește forma `cd "/Users/ana/Documents/informatica_9"`, cu adresa ta.
5. Tastează `ls` și apasă **Enter**. În listă trebuie să vezi `salut.py`.

### Linux

1. În managerul de fișiere, deschide folderul `informatica_9`.
2. Dacă meniul deschis cu clic dreapta oferă **Open in Terminal**, alege această opțiune.
3. Altfel, deschide aplicația **Terminal** și folosește `cd` cu adresa folderului tău. De exemplu: `cd "/home/ana/Documents/informatica_9"`.
4. Tastează `ls` și apasă **Enter**. În listă trebuie să vezi `salut.py`.

## 4. Verifică dacă ai Python 3

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Preg%C4%83tirea%20mediului%20de%20lucru%3A%204.%20Verific%C4%83%20dac%C4%83%20ai%20Python%203&body=%2A%2ALec%C8%9Bia%3A%2A%2A%20Preg%C4%83tirea%20mediului%20de%20lucru%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%204.%20Verific%C4%83%20dac%C4%83%20ai%20Python%203%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Fghid%2Fpregatire-mediu%2FREADME.md%234-verific%25C4%2583-dac%25C4%2583-ai-python-3%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Un **interpretor** este programul care citește și execută instrucțiunile Python. Folosești Python 3 în acest curs. Alege o versiune Python 3 încă întreținută dacă instalezi acum.

### Windows

1. În PowerShell rulează `py -3 --version`.
2. Dacă nu găsește comanda, încearcă `python --version`.
3. Dacă a doua comandă afișează Python 3, folosește `python` în loc de `py -3` în tot cursul.
4. Dacă niciuna nu funcționează, instalează Python 3 de pe [python.org pentru Windows](https://www.python.org/downloads/windows/).
5. Dacă ai instalatorul clasic și vezi **Add python.exe to PATH**, bifează opțiunea. Ea îi permite terminalului să găsească Python.
6. Închide și redeschide PowerShell. Dacă ai instalat **Python install manager**, rulează `py install 3` ca să instalezi Python 3.
7. Repetă verificarea cu `py -3 --version`.

### macOS

1. În Terminal rulează `python3 --version`.
2. Dacă nu funcționează, descarcă și rulează un instalator Python 3 de pe [python.org pentru macOS](https://www.python.org/downloads/macos/).
3. Închide și redeschide Terminal. Repetă verificarea.

### Linux

1. În Terminal rulează `python3 --version`.
2. Dacă lipsește, caută pachetul `python3` în aplicația de instalare a programelor din sistemul tău.
3. Pe Ubuntu sau Debian, poți folosi `sudo apt install python3` dacă ai permisiunea. Pe Fedora, comanda este `sudo dnf install python3`.
4. Redeschide Terminal și repetă verificarea. Pentru Linux, preferă pachetul sistemului în loc să compilezi Python descărcat de pe site.

Rezultatul începe cu `Python 3`, urmat de numărul versiunii. Exemplele cursului cer cel puțin Python 3.7. Dacă nu ai permisiunea să instalezi, folosește un calculator de laborator cu Python 3.

Dacă vezi `>>>`, scrii direct în Python, nu în terminalul obișnuit. Tastează `exit()` și apasă **Enter** înainte să folosești `cd` sau să rulezi un fișier.

## 5. Verifică Tkinter înainte de lecțiile 14–15

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Preg%C4%83tirea%20mediului%20de%20lucru%3A%205.%20Verific%C4%83%20Tkinter%20%C3%AEnainte%20de%20lec%C8%9Biile%2014%E2%80%9315&body=%2A%2ALec%C8%9Bia%3A%2A%2A%20Preg%C4%83tirea%20mediului%20de%20lucru%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%205.%20Verific%C4%83%20Tkinter%20%C3%AEnainte%20de%20lec%C8%9Biile%2014%E2%80%9315%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Fghid%2Fpregatire-mediu%2FREADME.md%235-verific%25C4%2583-tkinter-%25C3%25AEnainte-de-lec%25C8%259Biile-1415%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Poți sări acest pas acum și să revii înainte de lecția 14. Pentru ferestre și butoane vei folosi **Tkinter**, trusa Python care lucrează cu sistemul de ferestre **Tcl/Tk**.

Fă proba pe un calculator pe care ai deschis desktopul, nu într-o conexiune la distanță doar cu text. Lansezi proba din terminal, dar verifici rezultatul în fereastra nouă.

- **Windows:** rulează `py -3 -m tkinter` sau `python -m tkinter` dacă ai ales comanda `python`.
- **macOS și Linux:** rulează `python3 -m tkinter`.

Aici `-m tkinter` îi cere lui Python să pornească proba Tkinter. Dacă se deschide o fereastră care arată versiunea Tcl/Tk, închide-o și revino în terminal.

Dacă vezi `ModuleNotFoundError` pentru `tkinter` sau `_tkinter`, lipsește partea necesară pentru ferestre:

- **Windows:** dacă ai folosit instalatorul clasic de pe python.org, redeschide-l și activează **tcl/tk and IDLE**.
- **macOS:** folosește instalatorul de pe python.org, apoi verifică din nou în Terminal.
- **Linux:** instalează pachetul Tkinter potrivit sistemului tău. Cu permisiune, rulează `sudo apt install python3-tk` pe Ubuntu/Debian sau `sudo dnf install python3-tkinter` pe Fedora.

Dacă vezi `TclError` despre `display`, repetă proba într-un terminal deschis pe desktop. Un terminal fără desktop nu poate arăta fereastra.

## 6. Recunoaște mesajele frecvente

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Preg%C4%83tirea%20mediului%20de%20lucru%3A%206.%20Recunoa%C8%99te%20mesajele%20frecvente&body=%2A%2ALec%C8%9Bia%3A%2A%2A%20Preg%C4%83tirea%20mediului%20de%20lucru%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%206.%20Recunoa%C8%99te%20mesajele%20frecvente%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Fghid%2Fpregatire-mediu%2FREADME.md%236-recunoa%25C8%2599te-mesajele-frecvente%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Dacă un mesaj de eroare are mai multe rânduri, începe cu ultimul. Apoi caută rândul care arată fișierul și numărul liniei.

- **`can't open file`:** Python nu găsește fișierul. Verifică unde ești și caută numele complet cu `dir` sau `ls`.
- **`SyntaxError`:** o instrucțiune nu respectă regulile de scriere. Verifică ghilimelele și parantezele pe linia indicată și pe cea de dinainte.
- **`NameError`:** Python nu recunoaște un nume. Verifică literele mari și mici față de numele pe care l-ai scris mai sus.
- **`command not found` sau `is not recognized`:** terminalul nu găsește comanda. Reia verificarea instalării pentru sistemul tău.

Păstrează comenzile de rulare în terminal. În fișierul `.py` scrii numai programul. Salvează fișierul din nou după fiecare modificare.

## 7. Test final: rulează salut.py

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Preg%C4%83tirea%20mediului%20de%20lucru%3A%207.%20Test%20final%3A%20ruleaz%C4%83%20salut.py&body=%2A%2ALec%C8%9Bia%3A%2A%2A%20Preg%C4%83tirea%20mediului%20de%20lucru%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%207.%20Test%20final%3A%20ruleaz%C4%83%20salut.py%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Fghid%2Fpregatire-mediu%2FREADME.md%237-test-final-ruleaz%25C4%2583-salutpy%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Deschide din nou folderul `informatica_9` în terminal dacă ai ieșit din el. Folosește fișierul `salut.py` pe care l-ai salvat la pasul 2.

1. **Windows:** tastează `py -3 salut.py` sau `python salut.py` dacă ai ales comanda `python`.
2. **macOS și Linux:** tastează `python3 salut.py`.

Apeși **Enter** după comanda pentru sistemul tău. Nu mai tastezi nimic: în terminal trebuie să vezi exact acest rând.

```text
Salut!
```

Dacă vezi salutul, poți trece la [lecția 01](../../lectii/01-primul-tau-program-python/README.md). Dacă apare o eroare, caută mesajul la pasul 6.

## 8. Rulare în browser (rezervă)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Preg%C4%83tirea%20mediului%20de%20lucru%3A%208.%20Rulare%20%C3%AEn%20browser%20%28rezerv%C4%83%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%20Preg%C4%83tirea%20mediului%20de%20lucru%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%208.%20Rulare%20%C3%AEn%20browser%20%28rezerv%C4%83%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Fghid%2Fpregatire-mediu%2FREADME.md%238-rulare-%25C3%25AEn-browser-rezerv%25C4%2583%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Pe site-ul cursului, multe lecții au sub exemplu un editor cu butonul **Run**. Codul rulează direct în browser, prin Pyodide.

**Când folosești rularea în browser:**

- vrei să încerci rapid o mică schimbare;
- nu poți instala Python acum, de exemplu pe un calculator împrumutat sau pe telefon.

**Când lucrezi local, pe calculatorul tău:**

- la exerciții și teme;
- la ferestre cu Tkinter (lecțiile 14–15);
- la fișiere (lecțiile 16–18 și 33);
- la proiecte.

Instalarea și lucrul pe calculatorul tău fac parte din curs. Rularea în browser este doar o rezervă.

**Ce trebuie să știi:**

- La primul **Run** se descarcă aproximativ 6 MB. Durează câteva secunde, apoi browserul îi păstrează.
- Ai nevoie de internet și de un browser recent (Chrome sau Firefox 112+, Safari 16.4+).
- Dacă programul cere date cu `input()`, browserul deschide o fereastră mică. Scrii valoarea acolo și apeși **OK**.
- Codul nu pleacă nicăieri: rulează doar în browserul tău. Nu ai nevoie de cont.
