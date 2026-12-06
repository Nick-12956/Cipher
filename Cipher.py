# --------------------<<< Cipher >>>--------------------

# ----------< Libraries >----------

from cryptography.fernet import Fernet, InvalidToken
from tkinter import filedialog, messagebox
import os
import customtkinter as ctk
from pathlib import Path
from datetime import datetime

# ----------< Global Variables >----------

display_mode = "main"
key = None
key_count = 1

# ----------< Initializing >----------

window = ctk.CTk()
window.protocol("WM_DELETE_WINDOW", window.destroy)
window.geometry("600x500")
window.resizable(False, False)
window.title("Chipher")
ctk.set_appearance_mode("System")

# ----------< Functions >----------

# -----< File location >-----

def locate_file(file_path: str, type: str) -> str:
    if type == "all":
        file_path = filedialog.askopenfilename(parent=window, title="Select a File", filetypes=[("All Files", "*.*")])
    elif type == "text":
        file_path = filedialog.askopenfilename(parent=window, title="Select a Text File", filetypes=[("Text Files", "*.txt")])
    if file_path:
        return os.path.normpath(file_path)
    return ""

# -----< Key functions >-----

def generate_key():
    key = Fernet.generate_key()
    return key

def valid_key(key_input: bytes) -> bool:
    try:
        Fernet(key_input)
        return True
    except Exception:
        return False

# -----< Crypto >-----

def encrypt_file(file_path: str, new_path: str, key: bytes) -> None:
    f = Fernet(key)
    with open(file_path, 'rb') as file:
        original = file.read()
    encrypted = f.encrypt(original)
    with open(new_path, 'wb') as encrypted_file:
        encrypted_file.write(encrypted)

def decrypt_file(file_path: str, key: bytes) -> None:
    f = Fernet(key)
    with open(file_path, 'rb') as encrypted_file:
        encrypted = encrypted_file.read()
    decrypted = f.decrypt(encrypted)
    with open(file_path, 'wb') as decrypted_file:
        decrypted_file.write(decrypted)  

def show_decrypted_contents(file_path: str, key: bytes) -> None:
    f = Fernet(key)
    with open(file_path, 'rb') as encrypted_file:
        encrypted = encrypted_file.read()
    decrypted = f.decrypt(encrypted)
    app = ctk.CTkToplevel(window)
    app.transient(window)
    app.title("Decrypted File Contents")
    app.geometry("700x600")
    textbox = ctk.CTkTextbox(app, wrap="word", font=("Segoe UI", 14))
    textbox.pack(padx=20, pady=20, fill="both", expand=True)
    textbox.insert("0.0", decrypted.decode("utf-8"))
    textbox.configure(state="disabled")
    app.lift()

# -----< Display >-----

def display():
    global display_mode, key, key_count

    if display_mode == "main":
        in_memory_decrypt_Button.place(relx=0.5, y=150, anchor="center")
        decrypt_Button.place(relx=0.5, y=230, anchor="center")
        encrypt_Button.place(relx=0.5, y=310, anchor="center")
        key_menu_Button.place(relx=0.5, y=390, anchor="center")
        back_Button.place_forget()
    else:
        encrypt_Button.place_forget()
        decrypt_Button.place_forget()
        key_menu_Button.place_forget()
        in_memory_decrypt_Button.place_forget()
        back_Button.place(x=10, y=460)

    if display_mode == "in_memory_decrypt_menu":
        file_path = locate_file("","text")
        if file_path:
            if key:
                try:
                    show_decrypted_contents(file_path, key.encode())
                except InvalidToken:
                    messagebox.showerror("Error", "Decryption failed: Invalid key or corrupted file.")
                except Exception as e:
                    messagebox.showerror("Error", f"Decryption failed: {str(e)}")
            else:
                messagebox.showerror("No Key", "No key is set for decryption.")
        display_mode = "main"
        display()

    if display_mode == "decrypt_menu":
        file_path = locate_file("","all")
        if file_path:
            if key:
                try:
                    decrypt_file(file_path, key.encode())
                    messagebox.showinfo("Success", "File decrypted successfully.\n\nFile Path: " + file_path)
                except InvalidToken:
                    messagebox.showerror("Error", "Decryption failed: Invalid key or corrupted file.")
                except Exception as e:
                    messagebox.showerror("Error", f"Decryption failed: {str(e)}")
            else:
                messagebox.showerror("No Key", "No key is set for decryption.")
        display_mode = "main"
        display()

    if display_mode == "encrypt_menu":
        file_path = locate_file("","all")
        response = messagebox.askyesnocancel(title="Encryption Type", message="Yes:\tEncrypt original file\nNo:\tEncrypt copy of original file\nCancel:\tCancel the operation")
        if file_path and response is not None:
            if key:
                try:
                    if response:
                        encrypt_file(file_path, file_path, key.encode())
                        messagebox.showinfo("Success", "File encrypted successfully.\n\nFile Path: " + file_path)
                    else:
                        p = Path(file_path)
                        new_path = str(p.with_name(f"{p.stem}_e{p.suffix}"))
                        encrypt_file(file_path, new_path, key.encode())
                        messagebox.showinfo("Success", "File Copy encrypted successfully.\n\nFile Path: " + new_path)
                except Exception as e:
                    messagebox.showerror("Error", f"Encryption failed: {str(e)}")
            else:
                messagebox.showerror("No Key", "No key is set for encryption.")
        display_mode = "main"
        display()

    if display_mode == "key_menu":
        new_key_Button.place(relx=0.5, y=150, anchor="center")
        set_key_Button.place(relx=0.5, y=250, anchor="center")
        copy_key_Button.place(relx=0.5, y=350, anchor="center")
    else:
        new_key_Button.place_forget()
        set_key_Button.place_forget()
        copy_key_Button.place_forget()

    if display_mode == "new_key":
        answer = messagebox.askyesno(title="Confirm?", message="Are you sure you want to generate a new key?\n\nNeed to select a text file to store the key.")
        if answer:
            file_path = locate_file("","text")
            if file_path:
                key = generate_key().decode()
                with open(file_path, 'a', encoding='utf-8') as key_file:
                    key_file.write(f"\n{datetime.now().strftime('[%d-%m-%Y | %I:%M:%S %p]')} => Key: {key}\n")
                messagebox.showinfo("Key Added and Selected", "Key has been added to the text file and Selected.")
                key_label.configure(text=f"Key : <{key_count}>")
                key_count += 1
            else:
                messagebox.showerror("Error", "No file selected to store key.")
        display_mode = "main"
        display()

    if display_mode == "set_key":
        key_input = ctk.CTkInputDialog(text="Enter Key:", title="Key Required")
        key_check = key_input.get_input()
        if key_check and valid_key(key_check.encode()):
            key = key_check
            key_label.configure(text=f"Key : <{key_count}>")
            key_count += 1
        else:
            messagebox.showerror("Invalid Key", "Invalid key provided.")
        display_mode = "main"
        display()

    if display_mode == "copy_key":
        if key:
            window.clipboard_clear()
            window.clipboard_append(key)
            messagebox.showinfo("Key Copied", "Key has been copied to clipboard.")
        else:
            messagebox.showerror("No Key", "No key is set to copy.")
        display_mode = "main"
        display()

# ---------------------------------

# ----------< Main Code >----------

if __name__ == "__main__":

    heading_label = ctk.CTkLabel(window, text="Cipher", font=("Arial", 50))
    key_label = ctk.CTkLabel(window, text="Key : None", font=("Georgia", 20))
    encrypt_Button = ctk.CTkButton(window, font=("Arial", 15), text="Encrypt", width=300, height=60, command=lambda: (globals().update(display_mode="encrypt_menu"), display()))
    decrypt_Button = ctk.CTkButton(window, font=("Arial", 15), text="Decrypt", width=300, height=60, command=lambda: (globals().update(display_mode="decrypt_menu"), display()))
    in_memory_decrypt_Button = ctk.CTkButton(window, font=("Arial", 15), text="In - memory Text Decryption", width=300, height=60, command=lambda: (globals().update(display_mode="in_memory_decrypt_menu"), display()))
    key_menu_Button = ctk.CTkButton(window, font=("Arial", 15), text="Key Options", width=300, height=60, command=lambda: (globals().update(display_mode="key_menu"), display()))
    new_key_Button = ctk.CTkButton(window, font=("Arial", 15), text="Generate New Key", width=300, height=60, command=lambda: (globals().update(display_mode="new_key"), display()))
    set_key_Button = ctk.CTkButton(window, font=("Arial", 15), text="Set Key", width=300, height=60, command=lambda: (globals().update(display_mode="set_key"), display()))
    copy_key_Button = ctk.CTkButton(window, font=("Arial", 15), text="Copy Key", width=300, height=60, command=lambda: (globals().update(display_mode="copy_key"), display()))
    back_Button = ctk.CTkButton(window, font=("Arial", 15), text="Back", width=70, height=30, command=lambda: (globals().update(display_mode="main"), display()))
    exit_Button = ctk.CTkButton(window, font=("Arial", 15), text="Exit", width=70, height=30, command=window.destroy)
    
    display()
    
    heading_label.place(relx=0.5, y=50, anchor="center")
    key_label.place(relx=0.5, y=450, anchor="center")
    exit_Button.place(x=590, y=460,anchor="ne")
    
    window.mainloop()
