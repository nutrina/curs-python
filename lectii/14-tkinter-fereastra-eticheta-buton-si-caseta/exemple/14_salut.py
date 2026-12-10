import sys

def mesaj(nume):
    nume = nume.strip()
    if nume == "":
        return "Scrie un nume"
    return "Salut, " + nume + "!"

if "--test" in sys.argv:
    print(mesaj(" Mara "))
    print(mesaj("   "))
else:
    import tkinter as tk

    def actualizeaza():
        rezultat.config(text=mesaj(caseta.get()))

    fereastra = tk.Tk()
    fereastra.title("Salut")
    tk.Label(fereastra, text="Numele tau:").pack()
    caseta = tk.Entry(fereastra)
    caseta.pack()
    tk.Button(fereastra, text="Afiseaza", command=actualizeaza).pack()
    rezultat = tk.Label(fereastra, text="Astept numele")
    rezultat.pack()
    fereastra.mainloop()
