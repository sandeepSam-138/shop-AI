import tkinter as tk
from tkinter import messagebox, scrolledtext
from pathlib import Path

from .chatbot import SupermarketChatbot # import the chatbot class

class ChatbotGUI:
    def __init__(self, root: tk.Tk): # type hinting for Tk root
        self.root = root
        self.root.title("Supermarket Assistant Chatbot")
        self.bot = SupermarketChatbot()
        self.last_mapping = {}
        self.last_saved: Path | None = None

        # Input frame
        input_frame = tk.Frame(root)
        input_frame.pack(fill=tk.X, padx=10, pady=10)

        tk.Label(input_frame, text="Enter your shopping list:").pack(anchor=tk.W)
        self.entry = tk.Entry(input_frame)
        self.entry.pack(fill=tk.X)

        # Buttons
        btn_frame = tk.Frame(root)
        btn_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        self.find_btn = tk.Button(btn_frame, text="Find Shelves", command=self.on_find)
        self.find_btn.pack(side=tk.LEFT)
        self.save_btn = tk.Button(btn_frame, text="Save Receipt", command=self.on_save)
        self.save_btn.pack(side=tk.LEFT, padx=5)
        self.print_btn = tk.Button(btn_frame, text="Print Receipt", command=self.on_print)
        self.print_btn.pack(side=tk.LEFT)

        # Output
        self.output = scrolledtext.ScrolledText(root, height=12, width=60, state=tk.DISABLED)
        self.output.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))

        # Help text
        self._set_output("Welcome! Example: I want to buy apples, milk, and detergent.")

    def _set_output(self, text: str): # type hinting for string
        self.output.configure(state=tk.NORMAL)
        self.output.delete("1.0", tk.END)
        self.output.insert(tk.END, text)
        self.output.configure(state=tk.DISABLED)

    def on_find(self): # type hinting for function
        text = self.entry.get().strip()
        mapping = self.bot.handle_query(text) if text else {}
        self.last_mapping = mapping
        self.last_saved = None
        self._set_output(self.bot.format_response(mapping))

    def on_save(self): # type hinting for function
        if not self.last_mapping:
            messagebox.showinfo("Save Receipt", "Nothing to save. Please search for items first.")
            return
        path = self.bot.save_receipt(self.last_mapping)
        self.last_saved = path
        messagebox.showinfo("Save Receipt", f"Saved to {path}")

    def on_print(self): # type hinting for function
        if not self.last_mapping:
            messagebox.showinfo("Print Receipt", "Nothing to print. Please search for items first.")
            return
        # Ensure saved file exists
        if self.last_saved is None:
            self.last_saved = self.bot.save_receipt(self.last_mapping)
        printed = self.bot.print_receipt(self.last_saved)
        if printed:
            messagebox.showinfo("Print Receipt", "Sent to default printer.")
        else:
            messagebox.showwarning("Print Receipt", "Printing not available. Open the saved file and print manually.")


def main(): # type hinting for function
    root = tk.Tk()
    ChatbotGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
