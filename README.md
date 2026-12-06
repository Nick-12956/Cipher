# Cipher

Cipher is a desktop application for encrypting and decrypting files with a graphical interface. It uses Fernet symmetric encryption from the Python `cryptography` library.

## Features

- Encrypt a file in place or create an encrypted copy.
- Decrypt a selected file.
- Generate a Fernet key and append it to a text file.
- Set an existing key or copy the current key to the clipboard.
- Decrypt a text file and view its contents in the app without saving the decrypted text back to the file.

## Requirements

- Python
- `customtkinter`
- `cryptography`
- Tkinter, which is included with many Python installations

## Setup

Install the required packages:

```bash
pip install customtkinter cryptography
```

Run application:

```bash
python Cipher.py
```

## How to Use

1. Launch the app.
2. Open Key Options to generate a key or set an existing one.
3. Keep a secure backup of the key. Without the matching key, you cannot decrypt files.
4. Choose Encrypt or Decrypt, then select a file.
5. When encrypting, choose whether to overwrite the original file or create an encrypted copy.

The encrypted-copy option adds _e to the filename before its extension. For example, notes.txt becomes notes_e.txt.

In-memory text decryption is for .txt files. It displays the decrypted content in a separate window without writing the plaintext back to the selected file.

## Important Safety Notes

- Encrypting in place replaces the original file. Decrypting also replaces the selected encrypted file with plaintext. Keep backups before using either option.
- Generated keys are appended in plain text to the text file you choose. Protect that file and do not share your key.
- Anyone with the key can decrypt files encrypted with it. Losing the key may make the encrypted data unrecoverable.
- This project is intended for learning and personal use. Review and test it carefully before using it with important or sensitive files.

## Technology

- Python
- CustomTkinter
- cryptography.fernet
