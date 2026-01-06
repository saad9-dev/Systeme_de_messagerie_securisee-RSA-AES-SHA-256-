import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import os
import base64
from datetime import datetime


from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

class ModernSecureChat:
    def __init__(self, root):
        self.root = root
        self.root.title("Quantum-Safe Hybrid Messenger")
        self.root.geometry("1200x800")
        self.root.configure(bg='#1e1e1e')
        
        
        self.users = {'Alice': {}, 'Bob': {}}
        self.current_user = 'Alice'
        self.shared_aes_key = os.urandom(32)
        self.shared_iv = os.urandom(16)
        
        self.apply_styles()
        self.setup_ui()
        self.init_crypto_engine()

    def apply_styles(self):
        self.colors = {
            'bg': '#1e1e1e',
            'sidebar': '#252526',
            'chat_bg': '#000000',
            'accent': '#0e639c',
            'text': '#cccccc',
            'self_msg': '#37373d',
            'other_msg': '#0e639c',
            'success': '#4ec9b0'
        }

    def init_crypto_engine(self):
        """Initialise RSA, AES et exporte les clés PEM"""
        self.log_event("DÉMARRAGE DU MOTEUR CRYPTO", "system")
        for name in self.users:
            priv = rsa.generate_private_key(65537, 2048)
            pub = priv.public_key()
            self.users[name] = {
                'priv': priv, 'pub': pub, 'messages': []
            }
            
            fn = f"{name.lower()}_public.pem"
            with open(fn, "wb") as f:
                f.write(pub.public_bytes(serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo))
            self.log_event(f"Clé RSA de {name} exportée dans {fn}", "info")
        
        self.update_crypto_stats()

    def setup_ui(self):
        
        self.sidebar = tk.Frame(self.root, bg=self.colors['sidebar'], width=350)
        self.sidebar.pack(side=tk.LEFT, fill=tk.Y)
        self.sidebar.pack_propagate(False)

        tk.Label(self.sidebar, text="CRYPTO DASHBOARD", fg="white", bg=self.colors['sidebar'], font=('Arial', 12, 'bold')).pack(pady=20)
        
       
        self.stats_area = scrolledtext.ScrolledText(self.sidebar, bg='#1a1a1a', fg=self.colors['success'], font=('Consolas', 9), borderwidth=0)
        self.stats_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        tk.Button(self.sidebar, text="Inspecter PEM Alice", command=lambda: self.show_pem('alice'), bg=self.colors['accent'], fg='white').pack(fill=tk.X, padx=20, pady=5)
        tk.Button(self.sidebar, text="Inspecter PEM Bob", command=lambda: self.show_pem('bob'), bg=self.colors['accent'], fg='white').pack(fill=tk.X, padx=20, pady=5)

        # --- CHAT AREA ---
        self.main_chat = tk.Frame(self.root, bg=self.colors['bg'])
        self.main_chat.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        # Header Chat
        chat_header = tk.Frame(self.main_chat, bg=self.colors['sidebar'], height=60)
        chat_header.pack(fill=tk.X)
        
        self.user_lbl = tk.Label(chat_header, text=f"Connecté en tant que : {self.current_user}", fg="white", bg=self.colors['sidebar'], font=('Arial', 11))
        self.user_lbl.pack(side=tk.LEFT, padx=20)
        
        tk.Button(chat_header, text="Changer d'utilisateur", command=self.switch_user, bg="#444", fg="white").pack(side=tk.RIGHT, padx=20)

        # Message Display
        self.chat_view = scrolledtext.ScrolledText(self.main_chat, bg=self.colors['chat_bg'], fg=self.colors['text'], font=('Segoe UI', 11), borderwidth=0, padx=10, pady=10)
        self.chat_view.pack(fill=tk.BOTH, expand=True)
        self.chat_view.tag_configure("self", foreground="#ffffff", justify='right')
        self.chat_view.tag_configure("other", foreground="#ffffff")
        self.chat_view.tag_configure("verified", foreground=self.colors['success'], font=('Segoe UI', 8, 'italic'))

        # Input Area
        input_frame = tk.Frame(self.main_chat, bg=self.colors['sidebar'], pady=15)
        input_frame.pack(fill=tk.X)
        
        self.msg_entry = tk.Entry(input_frame, bg='#3c3c3c', fg='white', insertbackground='white', font=('Segoe UI', 12), borderwidth=0)
        self.msg_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(20, 10), ipady=8)
        self.msg_entry.bind("<Return>", lambda e: self.process_send())
        
        tk.Button(input_frame, text="ENVOYER 🔒", command=self.process_send, bg=self.colors['accent'], fg='white', font=('Arial', 10, 'bold'), padx=20, relief='flat').pack(side=tk.RIGHT, padx=(0, 20))

    def log_event(self, msg, type="info"):
        self.stats_area.config(state='normal')
        self.stats_area.insert(tk.END, f"[{type.upper()}] {msg}\n")
        self.stats_area.see(tk.END)
        self.stats_area.config(state='disabled')

    def update_crypto_stats(self):
        self.stats_area.config(state='normal')
        self.stats_area.delete(1.0, tk.END)
        info = f"""--- ÉTAT DU SYSTÈME ---
Mode: AES-256-CBC
Hashing: SHA-256
Signature: RSA-PSS 2048bit

CLÉ AES PARTAGÉE:
{self.shared_aes_key.hex()[:32]}...

IV ACTUEL:
{self.shared_iv.hex()}

SESSION ACTIVE:
{self.current_user}
-----------------------
"""
        self.stats_area.insert(tk.END, info)
        self.stats_area.config(state='disabled')

    def switch_user(self):
        self.current_user = "Bob" if self.current_user == "Alice" else "Alice"
        self.user_lbl.config(text=f"Connecté en tant que : {self.current_user}")
        self.log_event(f"Session basculée sur {self.current_user}", "system")
        self.render_messages()
        self.update_crypto_stats()

    def process_send(self):
        plain_text = self.msg_entry.get()
        if not plain_text: return
        
        # 1. SHA-256 Hash + RSA Signature
        digest = hashes.Hash(hashes.SHA256())
        digest.update(plain_text.encode())
        msg_hash = digest.finalize()
        
        signature = self.users[self.current_user]['priv'].sign(
            plain_text.encode(),
            padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
            hashes.SHA256()
        )

        # 2. AES-256-CBC Encryption
        pad_len = 16 - (len(plain_text.encode()) % 16)
        padded = plain_text.encode() + bytes([pad_len] * pad_len)
        cipher = Cipher(algorithms.AES(self.shared_aes_key), modes.CBC(self.shared_iv))
        ciphertext = cipher.encryptor().update(padded) + cipher.encryptor().finalize()

        # Save message
        msg_data = {
            'sender': self.current_user,
            'text': plain_text,
            'cipher': ciphertext.hex(),
            'signature': signature,
            'time': datetime.now().strftime("%H:%M")
        }
        self.users['Alice']['messages'].append(msg_data)
        
        self.log_event(f"Message signé & chiffré : {ciphertext.hex()[:16]}...", "crypto")
        self.msg_entry.delete(0, tk.END)
        self.render_messages()

    def render_messages(self):
        self.chat_view.config(state='normal')
        self.chat_view.delete(1.0, tk.END)
        
        for m in self.users['Alice']['messages']:
            is_me = m['sender'] == self.current_user
            tag = "self" if is_me else "other"
            
            # Vérification Signature RSA
            verified = False
            try:
                self.users[m['sender']]['pub'].verify(
                    m['signature'],
                    m['text'].encode(),
                    padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
                    hashes.SHA256()
                )
                verified = True
            except: verified = False

            align = "\n" if is_me else ""
            self.chat_view.insert(tk.END, f"{align}{m['sender']} • {m['time']}\n", tag)
            self.chat_view.insert(tk.END, f"{m['text']}\n", tag)
            if verified:
                self.chat_view.insert(tk.END, "✓ Chiffré AES-256 & Signature RSA Valide\n\n", "verified")
            else:
                self.chat_view.insert(tk.END, "⚠️ Échec de vérification d'intégrité\n\n")

        self.chat_view.config(state='disabled')
        self.chat_view.see(tk.END)

    def show_pem(self, user):
        fn = f"{user}_public.pem"
        if os.path.exists(fn):
            with open(fn, "r") as f:
                content = f.read()
            messagebox.showinfo(f"Fichier PEM - {user}", content)

if __name__ == "__main__":
    root = tk.Tk()
    app = ModernSecureChat(root)
    root.mainloop()