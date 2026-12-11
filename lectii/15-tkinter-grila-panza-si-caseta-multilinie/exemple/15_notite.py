import tkinter


def numara():
    text = caseta.get("1.0", "end-1c")
    total = 0
    for linie in text.splitlines():
        if linie.strip() != "":
            total = total + 1
    rezultat.config(text="Linii: " + str(total))


fereastra = tkinter.Tk()
fereastra.title("Notite de teren")
cadru = tkinter.Frame(fereastra)
cadru.pack()
caseta = tkinter.Text(cadru, width=28, height=5)
caseta.grid(row=0, column=0)
tkinter.Button(cadru, text="Numara", command=numara).grid(row=1, column=0)
rezultat = tkinter.Label(cadru, text="Linii: 0")
rezultat.grid(row=2, column=0)
fereastra.mainloop()
