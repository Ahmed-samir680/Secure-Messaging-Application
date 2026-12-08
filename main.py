
import tkinter as tk
from tkinter import messagebox

import database
from encryption import encrypt_message, decrypt_message


# ==================================================
# COLORS - BLUE, YELLOW & WHITE THEME
# ==================================================

BG = "#102A56"
CARD = "#FFFFFF"
INPUT = "#EDF2FA"

PRIMARY = "#FFC928"
PRIMARY_ACTIVE = "#E8B51B"

TEXT = "#102A56"
MUTED = "#64748B"

SENT_BUBBLE = "#FFF0B3"
RECEIVED_BUBBLE = "#E5EDFA"

WHITE = "#FFFFFF"
ERROR_COLOR = "#B91C1C"


class SecureMessagingApp:

    def __init__(self, root):

        self.root = root

        self.current_user = None
        self.selected_user = None

        self.refresh_job = None
        self.last_messages = None

        database.initialize_database()

        self.root.title("Secure Messaging Application")
        self.root.geometry("1150x750")
        self.root.minsize(950, 620)
        self.root.configure(bg=BG)

        self.root.protocol(
            "WM_DELETE_WINDOW",
            self.close_application
        )

        self.show_login()

    # ==================================================
    # GENERAL FUNCTIONS
    # ==================================================

    def clear_screen(self):

        self.stop_auto_refresh()

        for widget in self.root.winfo_children():
            widget.destroy()

    def create_button(self, parent, text, command):

        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=PRIMARY,
            fg=TEXT,
            activebackground=PRIMARY_ACTIVE,
            activeforeground=TEXT,
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=14,
            pady=9
        )

    def create_input(self, parent, show=None):

        return tk.Entry(
            parent,
            font=("Arial", 12),
            bg=INPUT,
            fg=TEXT,
            insertbackground=TEXT,
            relief="flat",
            show=show
        )

    def stop_auto_refresh(self):

        if self.refresh_job is not None:

            try:
                self.root.after_cancel(self.refresh_job)

            except tk.TclError:
                pass

            self.refresh_job = None

    def close_application(self):

        self.stop_auto_refresh()
        self.root.destroy()

    # ==================================================
    # LOGIN SCREEN
    # ==================================================

    def show_login(self):

        self.clear_screen()

        card = tk.Frame(
            self.root,
            bg=CARD,
            padx=50,
            pady=40
        )

        card.place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

        tk.Label(
            card,
            text="SECURE MESSAGING",
            font=("Arial", 23, "bold"),
            bg=CARD,
            fg=BG
        ).pack(pady=(0, 10))

        tk.Label(
            card,
            text="تطبيق الرسائل الآمنة",
            font=("Arial", 15, "bold"),
            bg=CARD,
            fg=TEXT
        ).pack(pady=(0, 8))

        tk.Label(
            card,
            text="Login to your account",
            font=("Arial", 11),
            bg=CARD,
            fg=MUTED
        ).pack(pady=(0, 25))

        tk.Label(
            card,
            text="Username",
            bg=CARD,
            fg=TEXT,
            font=("Arial", 11, "bold")
        ).pack(anchor="w")

        self.username_entry = self.create_input(card)

        self.username_entry.pack(
            fill="x",
            pady=(6, 15),
            ipady=7
        )

        tk.Label(
            card,
            text="Password",
            bg=CARD,
            fg=TEXT,
            font=("Arial", 11, "bold")
        ).pack(anchor="w")

        self.password_entry = self.create_input(
            card,
            show="*"
        )

        self.password_entry.pack(
            fill="x",
            pady=(6, 20),
            ipady=7
        )

        self.create_button(
            card,
            "LOGIN",
            self.login
        ).pack(fill="x")

        tk.Button(
            card,
            text="Create New Account",
            command=self.show_register,
            bg=CARD,
            fg=BG,
            relief="flat",
            cursor="hand2",
            font=("Arial", 10, "bold")
        ).pack(pady=(15, 0))

        self.username_entry.focus_set()

        self.password_entry.bind(
            "<Return>",
            lambda event: self.login()
        )

    def login(self):

        username = self.username_entry.get().strip()
        password = self.password_entry.get()

        if not username or not password:

            messagebox.showwarning(
                "Warning",
                "Enter username and password."
            )

            return

        if database.verify_login(username, password):

            self.current_user = username
            self.selected_user = None

            self.show_chat()

        else:

            messagebox.showerror(
                "Login Failed",
                "Invalid username or password."
            )

    # ==================================================
    # REGISTER SCREEN
    # ==================================================

    def show_register(self):

        self.clear_screen()

        card = tk.Frame(
            self.root,
            bg=CARD,
            padx=50,
            pady=40
        )

        card.place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

        tk.Label(
            card,
            text="CREATE ACCOUNT",
            font=("Arial", 22, "bold"),
            bg=CARD,
            fg=BG
        ).pack(pady=(0, 25))

        tk.Label(
            card,
            text="Username",
            bg=CARD,
            fg=TEXT
        ).pack(anchor="w")

        self.reg_username = self.create_input(card)

        self.reg_username.pack(
            fill="x",
            pady=(5, 15),
            ipady=7
        )

        tk.Label(
            card,
            text="Password",
            bg=CARD,
            fg=TEXT
        ).pack(anchor="w")

        self.reg_password = self.create_input(
            card,
            show="*"
        )

        self.reg_password.pack(
            fill="x",
            pady=(5, 15),
            ipady=7
        )

        tk.Label(
            card,
            text="Confirm Password",
            bg=CARD,
            fg=TEXT
        ).pack(anchor="w")

        self.reg_confirm = self.create_input(
            card,
            show="*"
        )

        self.reg_confirm.pack(
            fill="x",
            pady=(5, 20),
            ipady=7
        )

        self.create_button(
            card,
            "REGISTER",
            self.register
        ).pack(fill="x")

        tk.Button(
            card,
            text="Back to Login",
            command=self.show_login,
            bg=CARD,
            fg=BG,
            relief="flat",
            cursor="hand2"
        ).pack(pady=(15, 0))

    def register(self):

        username = self.reg_username.get().strip()
        password = self.reg_password.get()
        confirm = self.reg_confirm.get()

        if not username or not password or not confirm:

            messagebox.showwarning(
                "Warning",
                "Complete all fields."
            )

            return

        if len(username) < 3:

            messagebox.showwarning(
                "Warning",
                "Username must contain at least 3 characters."
            )

            return

        if len(password) < 8:

            messagebox.showwarning(
                "Warning",
                "Password must contain at least 8 characters."
            )

            return

        if password != confirm:

            messagebox.showerror(
                "Error",
                "Passwords do not match."
            )

            return

        success, message = database.register_user(
            username,
            password
        )

        if success:

            messagebox.showinfo(
                "Success",
                message
            )

            self.show_login()

        else:

            messagebox.showerror(
                "Error",
                message
            )

    # ==================================================
    # CHAT SCREEN
    # ==================================================

    def show_chat(self):

        self.clear_screen()
        self.last_messages = None

        # ------------------------------
        # HEADER
        # ------------------------------

        header = tk.Frame(
            self.root,
            bg=BG,
            padx=18,
            pady=15
        )

        header.pack(fill="x")

        tk.Label(
            header,
            text="SECURE MESSAGING",
            bg=BG,
            fg=PRIMARY,
            font=("Arial", 18, "bold")
        ).pack(side="left")

        tk.Label(
            header,
            text=f"Logged in as: {self.current_user}",
            bg=BG,
            fg=WHITE,
            font=("Arial", 10)
        ).pack(side="left", padx=18)

        tk.Button(
            header,
            text="Logout",
            command=self.logout,
            bg=WHITE,
            fg=BG,
            relief="flat",
            cursor="hand2",
            font=("Arial", 10, "bold"),
            padx=12,
            pady=8
        ).pack(side="right")

        # ------------------------------
        # MAIN BODY
        # ------------------------------

        body = tk.Frame(
            self.root,
            bg=BG,
            padx=12,
            pady=12
        )

        body.pack(
            fill="both",
            expand=True
        )

        # ------------------------------
        # USERS PANEL - LEFT
        # ------------------------------

        users_panel = tk.Frame(
            body,
            bg=CARD,
            width=185,
            padx=10,
            pady=12
        )

        users_panel.pack(
            side="left",
            fill="y",
            padx=(0, 10)
        )

        users_panel.pack_propagate(False)

        tk.Label(
            users_panel,
            text="USERS",
            bg=CARD,
            fg=BG,
            font=("Arial", 14, "bold")
        ).pack(pady=(5, 15))

        self.users_list = tk.Listbox(
            users_panel,
            bg=INPUT,
            fg=TEXT,
            selectbackground=PRIMARY,
            selectforeground=BG,
            font=("Arial", 11),
            relief="flat",
            activestyle="none"
        )

        self.users_list.pack(
            fill="both",
            expand=True
        )

        self.users_list.bind(
            "<<ListboxSelect>>",
            self.select_user
        )

        # ------------------------------
        # ABOUT PANEL - RIGHT
        # ------------------------------

        about_panel = tk.Frame(
            body,
            bg=CARD,
            width=275,
            padx=12,
            pady=12
        )

        about_panel.pack(
            side="right",
            fill="y",
            padx=(10, 0)
        )

        about_panel.pack_propagate(False)

        tk.Label(
            about_panel,
            text="ABOUT PROJECT",
            bg=BG,
            fg=PRIMARY,
            font=("Arial", 13, "bold"),
            pady=12
        ).pack(fill="x")

        tk.Label(
            about_panel,
            text="تطبيق الرسائل الآمنة",
            bg=CARD,
            fg=BG,
            font=("Arial", 13, "bold")
        ).pack(pady=(12, 5))

        # Scrollable About content

        about_container = tk.Frame(
            about_panel,
            bg=WHITE
        )

        about_container.pack(
            fill="both",
            expand=True,
            pady=(10, 0)
        )

        about_canvas = tk.Canvas(
            about_container,
            bg=WHITE,
            highlightthickness=0
        )

        about_scrollbar = tk.Scrollbar(
            about_container,
            orient="vertical",
            command=about_canvas.yview
        )

        about_canvas.configure(
            yscrollcommand=about_scrollbar.set
        )

        about_scrollbar.pack(
            side="right",
            fill="y"
        )

        about_canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        about_content = tk.Frame(
            about_canvas,
            bg=WHITE,
            padx=10,
            pady=10
        )

        about_window = about_canvas.create_window(
            (0, 0),
            window=about_content,
            anchor="nw"
        )

        about_content.bind(
            "<Configure>",
            lambda event: about_canvas.configure(
                scrollregion=about_canvas.bbox("all")
            )
        )

        about_canvas.bind(
            "<Configure>",
            lambda event: about_canvas.itemconfigure(
                about_window,
                width=event.width
            )
        )

        def add_about_section(title, content):

            tk.Label(
                about_content,
                text=title,
                bg=WHITE,
                fg=BG,
                font=("Arial", 11, "bold"),
                anchor="e",
                justify="right"
            ).pack(
                fill="x",
                pady=(12, 5)
            )

            tk.Label(
                about_content,
                text=content,
                bg=WHITE,
                fg=TEXT,
                font=("Arial", 9),
                anchor="e",
                justify="right",
                wraplength=220
            ).pack(
                fill="x",
                pady=(0, 5)
            )

            tk.Frame(
                about_content,
                bg=INPUT,
                height=1
            ).pack(
                fill="x",
                pady=5
            )

        # Team Members FIRST

        add_about_section(
            "أعضاء الفريق",
            "1. أحمد سمير عبدالجواد محمد\n"
            "2. احمد عبدالخالق عبدالرحمن\n"
            "3. احمد محمد زكريا\n"
            "4. مصطفى محمد"
        )

        # Supervisors SECOND

        add_about_section(
            "الإشراف",
            "الأستاذ الدكتور عبدالله جمال\n"
            "المهندسة هند سعيد"
        )

        # Project Idea THIRD

        add_about_section(
            "فكرة المشروع",
            "تطبيق مراسلة آمن يتيح للمستخدمين تبادل الرسائل "
            "بعد تشفيرها مع تخزينها بصورة مشفرة والتحقق من سلامتها."
        )

        add_about_section(
            "الخوارزميات المستخدمة",
            "AES-256-GCM:\n"
            "لتشفير الرسائل وفك تشفيرها والتحقق من سلامتها.\n\n"
            "PBKDF2-HMAC-SHA256:\n"
            "لحماية كلمات المرور باستخدام Salt عشوائي."
        )

        add_about_section(
            "التقنيات المستخدمة",
            "Python\n"
            "Tkinter - GUI\n"
            "SQLite - Database\n"
            "PyCryptodome"
        )

        tk.Label(
            about_panel,
            text="Local Messaging Application",
            bg=CARD,
            fg=MUTED,
            font=("Arial", 8)
        ).pack(pady=(8, 0))

        # ------------------------------
        # CONVERSATION PANEL - CENTER
        # ------------------------------

        chat_panel = tk.Frame(
            body,
            bg=CARD,
            padx=12,
            pady=12
        )

        chat_panel.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.chat_title = tk.Label(
            chat_panel,
            text="Select a user to start chatting",
            bg=CARD,
            fg=BG,
            font=("Arial", 14, "bold")
        )

        self.chat_title.pack(
            anchor="w",
            pady=(0, 12)
        )

        # ------------------------------
        # SCROLLABLE MESSAGE AREA
        # ------------------------------

        messages_container = tk.Frame(
            chat_panel,
            bg=INPUT
        )

        messages_container.pack(
            fill="both",
            expand=True
        )

        self.messages_canvas = tk.Canvas(
            messages_container,
            bg=INPUT,
            highlightthickness=0
        )

        scrollbar = tk.Scrollbar(
            messages_container,
            orient="vertical",
            command=self.messages_canvas.yview
        )

        self.messages_canvas.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.messages_canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.messages_frame = tk.Frame(
            self.messages_canvas,
            bg=INPUT
        )

        self.messages_window = self.messages_canvas.create_window(
            (0, 0),
            window=self.messages_frame,
            anchor="nw"
        )

        self.messages_frame.bind(
            "<Configure>",
            self.update_scroll_region
        )

        self.messages_canvas.bind(
            "<Configure>",
            self.update_canvas_width
        )

        # ------------------------------
        # MESSAGE INPUT
        # ------------------------------

        input_frame = tk.Frame(
            chat_panel,
            bg=CARD
        )

        input_frame.pack(
            fill="x",
            pady=(12, 8)
        )

        self.message_entry = tk.Entry(
            input_frame,
            font=("Arial", 13),
            bg=WHITE,
            fg=TEXT,
            insertbackground=TEXT,
            relief="solid",
            bd=1,
            highlightthickness=2,
            highlightbackground=PRIMARY,
            highlightcolor=PRIMARY
        )

        self.message_entry.pack(
            fill="x",
            ipady=11
        )

        self.message_entry.bind(
            "<Return>",
            lambda event: self.send_message()
        )

        # ------------------------------
        # BUTTONS
        # ------------------------------

        buttons = tk.Frame(
            chat_panel,
            bg=CARD
        )

        buttons.pack(fill="x")

        self.create_button(
            buttons,
            "SEND MESSAGE",
            self.send_message
        ).pack(side="left")

        self.create_button(
            buttons,
            "VIEW ENCRYPTED DATA",
            self.view_encrypted_data
        ).pack(side="right")

        # ------------------------------
        # INITIALIZE CHAT
        # ------------------------------

        self.refresh_users()

        self.start_auto_refresh()

    # ==================================================
    # USERS MANAGEMENT
    # ==================================================

    def refresh_users(self):

        self.users_list.delete(0, tk.END)

        users = database.get_other_users(
            self.current_user
        )

        for username in users:
            self.users_list.insert(tk.END, username)

    def select_user(self, event=None):

        selection = self.users_list.curselection()

        if not selection:
            return

        self.selected_user = self.users_list.get(
            selection[0]
        )

        self.last_messages = None

        self.chat_title.config(
            text=f"Conversation with {self.selected_user}"
        )

        self.load_messages()

        self.message_entry.focus_set()

    # ==================================================
    # SCROLLING FUNCTIONS
    # ==================================================

    def update_scroll_region(self, event=None):

        self.messages_canvas.configure(
            scrollregion=self.messages_canvas.bbox("all")
        )

    def update_canvas_width(self, event):

        self.messages_canvas.itemconfigure(
            self.messages_window,
            width=event.width
        )

    def scroll_to_bottom(self):

        self.messages_canvas.update_idletasks()

        self.messages_canvas.yview_moveto(1.0)

    # ==================================================
    # CHAT BUBBLES
    # ==================================================

    def display_message(
        self,
        sender,
        plaintext,
        timestamp
    ):

        is_sent = (
            sender.casefold() ==
            self.current_user.casefold()
        )

        row = tk.Frame(
            self.messages_frame,
            bg=INPUT
        )

        row.pack(
            fill="x",
            padx=10,
            pady=6
        )

        if is_sent:

            bubble_color = SENT_BUBBLE
            anchor = "e"
            side = "right"

        else:

            bubble_color = RECEIVED_BUBBLE
            anchor = "w"
            side = "left"

        bubble = tk.Frame(
            row,
            bg=bubble_color,
            padx=12,
            pady=9
        )

        bubble.pack(
            side=side,
            anchor=anchor
        )

        sender_label = tk.Label(
            bubble,
            text="You" if is_sent else sender,
            bg=bubble_color,
            fg=BG,
            font=("Arial", 9, "bold")
        )

        sender_label.pack(
            anchor="e" if is_sent else "w"
        )

        available_width = max(
            180,
            min(
                420,
                self.messages_canvas.winfo_width() - 100
            )
        )

        message_label = tk.Label(
            bubble,
            text=plaintext,
            bg=bubble_color,
            fg=TEXT,
            font=("Arial", 11),
            wraplength=available_width,
            justify="left",
            anchor="w"
        )

        message_label.pack(
            anchor="e" if is_sent else "w",
            pady=(4, 6)
        )

        time_label = tk.Label(
            bubble,
            text=str(timestamp),
            bg=bubble_color,
            fg=MUTED,
            font=("Arial", 8)
        )

        time_label.pack(
            anchor="e"
        )

    # ==================================================
    # LOAD MESSAGES
    # ==================================================

    def load_messages(self):

        if not self.selected_user:
            return

        messages = database.get_messages(
            self.current_user,
            self.selected_user
        )

        if messages == self.last_messages:
            return

        self.last_messages = messages

        for widget in self.messages_frame.winfo_children():
            widget.destroy()

        if not messages:

            tk.Label(
                self.messages_frame,
                text="No messages yet. Start a conversation!",
                bg=INPUT,
                fg=MUTED,
                font=("Arial", 11)
            ).pack(pady=30)

        else:

            for message in messages:

                sender, receiver, nonce, ciphertext, tag, timestamp = message

                try:

                    plaintext = decrypt_message(
                        bytes.fromhex(nonce),
                        bytes.fromhex(ciphertext),
                        bytes.fromhex(tag)
                    )

                    self.display_message(
                        sender,
                        plaintext,
                        timestamp
                    )

                except Exception:

                    self.display_message(
                        sender,
                        "[Message verification failed]",
                        timestamp
                    )

        self.scroll_to_bottom()

    # ==================================================
    # AUTOMATIC REFRESH
    # ==================================================

    def start_auto_refresh(self):

        self.stop_auto_refresh()
        self.auto_refresh()

    def auto_refresh(self):

        if self.current_user is None:
            return

        try:

            if self.selected_user is not None:
                self.load_messages()

        except Exception as error:

            print("Auto refresh error:", error)

        self.refresh_job = self.root.after(
            2500,
            self.auto_refresh
        )

    # ==================================================
    # SEND ENCRYPTED MESSAGE
    # ==================================================

    def send_message(self):

        if not self.selected_user:

            messagebox.showwarning(
                "Warning",
                "Select a user first."
            )

            return

        message = self.message_entry.get().strip()

        if not message:

            messagebox.showwarning(
                "Warning",
                "Please type a message first."
            )

            self.message_entry.focus_set()
            return

        try:

            nonce, ciphertext, tag = encrypt_message(message)

            success = database.save_message(
                self.current_user,
                self.selected_user,
                nonce,
                ciphertext,
                tag
            )

            if success:

                self.message_entry.delete(0, tk.END)

                self.last_messages = None

                self.load_messages()

                self.message_entry.focus_set()

            else:

                messagebox.showerror(
                    "Error",
                    "Could not save the message."
                )

        except Exception as error:

            messagebox.showerror(
                "Encryption Error",
                str(error)
            )

    # ==================================================
    # VIEW ENCRYPTED DATA
    # ==================================================

    def view_encrypted_data(self):

        if not self.selected_user:

            messagebox.showwarning(
                "Warning",
                "Select a conversation first."
            )

            return

        messages = database.get_messages(
            self.current_user,
            self.selected_user
        )

        if not messages:

            messagebox.showinfo(
                "Information",
                "No messages in this conversation."
            )

            return

        details = []

        for index, message in enumerate(messages, start=1):

            sender, receiver, nonce, ciphertext, tag, timestamp = message

            details.append(
                f"Message {index}\n"
                f"Sender: {sender}\n"
                f"Receiver: {receiver}\n"
                f"Ciphertext: {ciphertext}\n"
                f"Nonce: {nonce}\n"
                f"Authentication Tag: {tag}\n"
                f"Timestamp: {timestamp}\n"
                "----------------------------------------"
            )

        window = tk.Toplevel(self.root)

        window.title("Encrypted Message Data")
        window.geometry("750x500")
        window.configure(bg=BG)

        tk.Label(
            window,
            text="ENCRYPTED MESSAGE DATA",
            bg=BG,
            fg=PRIMARY,
            font=("Arial", 15, "bold")
        ).pack(pady=12)

        text_area = tk.Text(
            window,
            bg=WHITE,
            fg=TEXT,
            font=("Consolas", 10),
            wrap="word",
            relief="flat"
        )

        text_area.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=(0, 15)
        )

        text_area.insert(
            "1.0",
            "\n\n".join(details)
        )

        text_area.config(
            state="disabled"
        )

    # ==================================================
    # LOGOUT
    # ==================================================

    def logout(self):

        self.stop_auto_refresh()

        self.current_user = None
        self.selected_user = None
        self.last_messages = None

        self.show_login()


# ==================================================
# RUN APPLICATION
# ==================================================

if __name__ == "__main__":

    root = tk.Tk()

    app = SecureMessagingApp(root)

    root.mainloop()
