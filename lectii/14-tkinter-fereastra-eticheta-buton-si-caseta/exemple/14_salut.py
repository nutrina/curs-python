import tkinter


def actualizeaza():
    nume = caseta.get()
    if nume == "":
        rezultat.config(text="Scrie un nume")
    else:
        rezultat.config(text="Salut, " + nume + "!")


fereastra = tkinter.Tk()
fereastra.title("Salut")
tkinter.Label(fereastra, text="Numele tau:").pack()
caseta = tkinter.Entry(fereastra)
caseta.pack()
tkinter.Button(fereastra, text="Afiseaza", command=actualizeaza).pack()
rezultat = tkinter.Label(fereastra, text="Astept numele")
rezultat.pack()
fereastra.mainloop()
