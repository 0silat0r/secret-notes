import tkinter
from tkinter import messagebox
from cryptography.fernet import Fernet, InvalidToken


def encrypt():
    baslik = entry1.get().strip()
    metin = entry2.get("1.0", "end-1c")
    anahtar = entry3.get().strip()

    if not baslik or not metin.strip() or not anahtar:
        messagebox.showwarning("Missing information", "Please fill in all fields.")
        return

    try:
        fernet = Fernet(anahtar.encode("utf-8"))
        sifreli_metin = fernet.encrypt(metin.encode("utf-8"))

        with open("secret_notes.txt", "a", encoding="utf-8") as f:
            f.write("Title: " + baslik + "\n")
            f.write("Encrypted Note: " + sifreli_metin.decode("utf-8") + "\n\n")

    except (ValueError, TypeError):
        messagebox.showerror("Invalid key", "Please enter a valid Fernet key.")
        return
    except OSError as hata:
        messagebox.showerror("File error", str(hata))
        return

    entry2.delete("1.0", "end")
    entry1.delete(0, "end")
    entry3.delete(0, "end")
    messagebox.showinfo("Success", "Your note has been encrypted and saved.")


def decrypt():
    sifreli_metin = entry2.get("1.0", "end-1c").strip()
    anahtar = entry3.get().strip()

    if not sifreli_metin or not anahtar:
        messagebox.showwarning(
            "Missing information",
            "Please enter the encrypted note and master key."
        )
        return

    try:
        fernet = Fernet(anahtar.encode("utf-8"))
        acik_metin = fernet.decrypt(
            sifreli_metin.encode("utf-8")
        ).decode("utf-8")

    except (ValueError, TypeError):
        messagebox.showerror("Invalid key", "Please enter a valid Fernet key.")
        return
    except InvalidToken:
        messagebox.showerror(
            "Decryption failed",
            "The key is incorrect or the encrypted text is damaged."
        )
        return

    entry2.delete("1.0", "end")
    entry2.insert("1.0", acik_metin)
    messagebox.showinfo("Success", "Your note has been decrypted.")


ekran = tkinter.Tk()
ekran.title("Secret Notes")
ekran.geometry("350x700")

label1 = tkinter.Label(ekran, text="Enter your title", font=("Arial", 12))
label1.pack()

entry1 = tkinter.Entry(ekran, width=30)
entry1.pack()

label2 = tkinter.Label(ekran, text="Enter your secret", font=("Arial", 12))
label2.pack()

entry2 = tkinter.Text(ekran, width=30, height=25)
entry2.pack()

label3 = tkinter.Label(ekran, text="Enter master key", font=("Arial", 12))
label3.pack()

entry3 = tkinter.Entry(ekran, width=30)
entry3.pack()

buton1 = tkinter.Button(
    ekran, text="Save & Encrypt", font=("Arial", 12), command=encrypt
)
buton1.pack()

buton2 = tkinter.Button(
    ekran, text="Decrypt", font=("Arial", 12), command=decrypt
)
buton2.pack()

ekran.mainloop()

