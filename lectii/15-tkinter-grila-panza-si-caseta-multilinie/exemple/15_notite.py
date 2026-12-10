import sys

def numara(text):
    linii = 0
    for linie in text.splitlines():
        if linie.strip() != "":
            linii = linii + 1
    return linii

def latime(linii):
    return 30 * min(linii, 5)

if "--test" in sys.argv:
    n = numara("apa\n\nsol")
    print("Linii si pixeli:", n, latime(n))
    print("Gol:", numara("  "), latime(0))
    print("Limita:", latime(6))
else:
    import tkinter as tk
    from tkinter import messagebox

    def deseneaza():
        n = numara(caseta.get("1.0", "end-1c"))
        panza.delete("all")
        if n > 0:
            panza.create_rectangle(10, 10, 10 + latime(n), 34, fill="skyblue")
        messagebox.showinfo("Notita", "Linii: " + str(n))

    fereastra = tk.Tk()
    fereastra.title("Notite de teren")
    intrare = tk.Frame(fereastra)
    intrare.pack()
    caseta = tk.Text(intrare, width=28, height=5)
    caseta.grid(row=0, column=0)
    tk.Button(intrare, text="Deseneaza", command=deseneaza).grid(row=1, column=0)
    legenda = tk.Frame(fereastra, width=190, height=30)
    legenda.pack()
    tk.Label(legenda, text="Maximum 5 linii pe bara").place(x=4, y=4)
    panza = tk.Canvas(fereastra, width=190, height=45, bg="white")
    panza.pack()
    fereastra.mainloop()
