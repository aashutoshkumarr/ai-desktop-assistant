import tkinter as tk
from tkinter import messagebox

import action
import speech_to_text


class AssistantGUI:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("AI Desktop Assistant")
        self.root.geometry("560x660")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e1e")

        title = tk.Label(
            root,
            text="AI Desktop Assistant",
            font=("Segoe UI", 22, "bold"),
            bg="#1e1e1e",
            fg="white",
        )
        title.pack(pady=(25, 12))

        subtitle = tk.Label(
            root,
            text="Type a command or use your microphone",
            font=("Segoe UI", 10),
            bg="#1e1e1e",
            fg="#bdbdbd",
        )
        subtitle.pack(pady=(0, 15))

        self.output = tk.Text(
            root,
            font=("Consolas", 10),
            bg="#121212",
            fg="white",
            insertbackground="white",
            wrap="word",
            height=16,
            width=58,
        )
        self.output.pack(padx=25, pady=10)

        self.entry = tk.Entry(
            root,
            font=("Segoe UI", 12),
            justify="center",
            bg="white",
            fg="black",
        )
        self.entry.pack(padx=40, pady=10, fill="x")
        self.entry.bind("<Return>", lambda _event: self.send())

        buttons = tk.Frame(root, bg="#1e1e1e")
        buttons.pack(pady=12)

        tk.Button(buttons, text="ASK", width=10, command=self.ask).grid(row=0, column=0, padx=8)
        tk.Button(buttons, text="SEND", width=10, command=self.send).grid(row=0, column=1, padx=8)
        tk.Button(buttons, text="CLEAR", width=10, command=self.clear).grid(row=0, column=2, padx=8)

        self.status = tk.Label(
            root,
            text="Ready",
            font=("Segoe UI", 9),
            bg="#1e1e1e",
            fg="#9e9e9e",
        )
        self.status.pack(pady=8)

    def append(self, speaker: str, value: str) -> None:
        self.output.insert(tk.END, f"{speaker}: {value}\n")
        self.output.see(tk.END)

    def handle(self, user_text: str) -> None:
        if not user_text:
            self.status.config(text="No command received")
            return

        self.append("You", user_text)
        try:
            response = action.perform_action(user_text)
        except Exception as exc:
            response = f"Error: {exc}"
        if response:
            self.append("Assistant", response)
        self.status.config(text="Ready")

    def ask(self) -> None:
        self.status.config(text="Listening...")
        self.root.update_idletasks()
        try:
            user_text = speech_to_text.speech_to_text()
        except Exception as exc:
            messagebox.showerror("Microphone Error", str(exc))
            self.status.config(text="Microphone error")
            return
        self.handle(user_text or "")

    def send(self) -> None:
        user_text = self.entry.get().strip()
        self.entry.delete(0, tk.END)
        self.handle(user_text)

    def clear(self) -> None:
        self.output.delete("1.0", tk.END)
        self.status.config(text="Cleared")


def main() -> None:
    root = tk.Tk()
    AssistantGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
