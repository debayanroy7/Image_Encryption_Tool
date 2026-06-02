import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from crypto_utils import encrypt_file, decrypt_file


class ImageEncryptionTool:

    def __init__(self, root):

        self.root = root
        self.root.title("Image Encryption Tool")
        self.root.geometry("650x400")
        self.root.resizable(False, False)

        self.file_path = tk.StringVar()

        self.create_widgets()

    def create_widgets(self):

        title = tk.Label(
            self.root,
            text="Image Encryption Tool",
            font=("Arial", 20, "bold")
        )
        title.pack(pady=15)

        frame = tk.Frame(self.root)
        frame.pack(pady=10)

        tk.Entry(
            frame,
            textvariable=self.file_path,
            width=55
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            frame,
            text="Browse",
            command=self.browse_file
        ).grid(row=0, column=1)

        tk.Label(
            self.root,
            text="Password"
        ).pack(pady=(15, 5))

        self.password_entry = tk.Entry(
            self.root,
            show="*",
            width=35
        )
        self.password_entry.pack()

        self.show_var = tk.BooleanVar()

        tk.Checkbutton(
            self.root,
            text="Show Password",
            variable=self.show_var,
            command=self.toggle_password
        ).pack()

        self.progress = ttk.Progressbar(
            self.root,
            mode="indeterminate",
            length=350
        )
        self.progress.pack(pady=20)

        button_frame = tk.Frame(self.root)
        button_frame.pack()

        tk.Button(
            button_frame,
            text="Encrypt",
            width=15,
            command=self.encrypt
        ).grid(row=0, column=0, padx=10)

        tk.Button(
            button_frame,
            text="Decrypt",
            width=15,
            command=self.decrypt
        ).grid(row=0, column=1, padx=10)

        self.status = tk.Label(
            self.root,
            text="Ready",
            fg="green"
        )
        self.status.pack(pady=20)

    def browse_file(self):

        file = filedialog.askopenfilename(
            filetypes=[
                ("Image Files", "*.jpg *.jpeg *.png *.bmp *.gif *.webp"),
                ("Encrypted Files", "*.imgenc"),
                ("All Files", "*.*")
            ]
        )

        if file:
            self.file_path.set(file)

    def toggle_password(self):

        if self.show_var.get():
            self.password_entry.config(show="")
        else:
            self.password_entry.config(show="*")

    def encrypt(self):

        file_path = self.file_path.get()
        password = self.password_entry.get()

        if not file_path or not password:
            messagebox.showerror(
                "Error",
                "Select a file and enter password."
            )
            return

        try:

            self.progress.start()

            output = encrypt_file(
                file_path,
                password
            )

            self.progress.stop()

            self.status.config(
                text="Encryption Successful",
                fg="green"
            )

            messagebox.showinfo(
                "Success",
                f"Encrypted File:\n{output}"
            )

        except Exception as e:

            self.progress.stop()

            messagebox.showerror(
                "Error",
                str(e)
            )

    def decrypt(self):

        file_path = self.file_path.get()
        password = self.password_entry.get()

        if not file_path or not password:
            messagebox.showerror(
                "Error",
                "Select a file and enter password."
            )
            return

        try:

            self.progress.start()

            decrypted = decrypt_file(
                file_path,
                password
            )

            save_path = filedialog.asksaveasfilename(
                title="Save Decrypted Image",
                defaultextension=".jpg"
            )

            if save_path:

                with open(save_path, "wb") as f:
                    f.write(decrypted)

            self.progress.stop()

            self.status.config(
                text="Decryption Successful",
                fg="green"
            )

            messagebox.showinfo(
                "Success",
                f"Saved:\n{save_path}"
            )

        except Exception:

            self.progress.stop()

            messagebox.showerror(
                "Error",
                "Wrong password or corrupted file."
            )


if __name__ == "__main__":

    root = tk.Tk()

    app = ImageEncryptionTool(root)

    root.mainloop()