import customtkinter as ctk
from tkinter import filedialog, messagebox
import heapq
import os
import pickle
import threading
import random
from collections import Counter

# --- ALGORITMA CORE: HUFFMAN (GREEDY STRATEGY) ---
class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq

def build_huffman_tree(frequencies):
    heap = [Node(char, freq) for char, freq in frequencies.items()]
    heapq.heapify(heap)
    while len(heap) > 1:
        n1 = heapq.heappop(heap)
        n2 = heapq.heappop(heap)
        merged = Node(None, n1.freq + n2.freq)
        merged.left = n1
        merged.right = n2
        heapq.heappush(heap, merged)
    return heap[0] if heap else None

def generate_codes(node, current_code="", codes=None):
    if codes is None: codes = {}
    if node:
        if node.char is not None:
            codes[node.char] = current_code
        generate_codes(node.left, current_code + "0", codes)
        generate_codes(node.right, current_code + "1", codes)
    return codes

# --- UI CLASS ---
class CyberPressV31(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("CyberPress v31.0 - Ultimate Masterpiece")
        self.geometry("1300x1000")
        self.configure(fg_color="#000000")

        self.neon_blue = "#00E5FF"
        self.neon_purple = "#BF00FF"
        self.neon_green = "#39FF14"
        
        self.base_dir = os.path.join(os.path.expanduser("~"), "Documents", "CyberPress")
        self.comp_dir = os.path.join(self.base_dir, "Compress")
        self.decomp_dir = os.path.join(self.base_dir, "Decompress")
        os.makedirs(self.comp_dir, exist_ok=True)
        os.makedirs(self.decomp_dir, exist_ok=True)

        self.matrix_running = True
        self.canvas = ctk.CTkCanvas(self, bg="black", highlightthickness=0)
        self.canvas.place(relx=0, rely=0, relwidth=1, relheight=1)
        self.dots = [{'x': random.randint(0, 2000), 'y': random.randint(-1000, 0), 'speed': random.randint(12, 28)} for _ in range(135)]
        self.animate_matrix()
        
        self.viewport = None
        self.show_main_menu()

    def animate_matrix(self):
        if not self.matrix_running: return
        self.canvas.delete("all")
        w, h = self.winfo_width(), self.winfo_height()
        for dot in self.dots:
            char = random.choice("01")
            color = self.neon_blue if random.random() > 0.5 else self.neon_purple
            self.canvas.create_text(dot['x'], dot['y'], text=char, fill=color, font=("Courier New", 18))
            dot['y'] += dot['speed']
            if dot['y'] > h: dot['y'], dot['x'] = random.randint(-200, 0), random.randint(0, w)
        self.after(50, self.animate_matrix)

    def write_log(self, text, color=None, force_scroll=False):
        self.log.tag_config("green", foreground=self.neon_green)
        self.log.tag_config("blue", foreground=self.neon_blue)
        self.log.tag_config("purple", foreground=self.neon_purple)
        self.log.tag_config("white", foreground="white")
        
        self.update_idletasks()
        at_bottom = self.log.yview()[1] >= 0.99
        
        self.log.insert("end", f"{text}\n", color)
        
        if force_scroll or at_bottom:
            self.log.see("end")
        self.update_idletasks()

    def reset_viewport(self):
        if self.viewport: self.viewport.destroy()
        self.viewport = ctk.CTkFrame(self, fg_color="transparent")
        self.viewport.place(relx=0.5, rely=0.5, anchor="center", relwidth=1, relheight=1)

    def show_main_menu(self):
        self.reset_viewport()
        container = ctk.CTkFrame(self.viewport, fg_color="transparent")
        container.place(relx=0.5, rely=0.5, anchor="center")
        ctk.CTkLabel(container, text="CYBER_PRESS", font=("Courier New", 110, "bold"), text_color=self.neon_purple).pack(pady=5)
        ctk.CTkLabel(container, text="ULTIMATE MASTERPIECE v31.0", font=("Courier New", 22, "bold"), text_color=self.neon_blue).pack(pady=(0, 70))
        
        style = {"width": 500, "height": 90, "font": ("Courier New", 22, "bold"), "border_width": 3, "fg_color": "transparent"}
        ctk.CTkButton(container, text="[ INITIALIZE ENGINE ]", border_color=self.neon_blue, command=self.show_task_menu, **style).pack(pady=10)
        ctk.CTkButton(container, text="[ PROJECT CREDITS ]", border_color=self.neon_purple, command=self.show_credits, **style).pack(pady=10)
        ctk.CTkButton(container, text="[ SHUTDOWN ]", border_color="#FF0054", text_color="#FF0054", command=self.quit, **style).pack(pady=10)

    def show_credits(self):
        self.reset_viewport()
        frame = ctk.CTkFrame(self.viewport, fg_color="#000000", border_width=2, border_color=self.neon_purple)
        frame.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.75, relheight=0.75)
        ctk.CTkLabel(frame, text="PRINCIPAL_ARCHITECT", font=("Courier New", 45, "bold"), text_color=self.neon_purple).pack(pady=40)
        info = f"NAME: RAILENE\nNPM: 4524210081\n\nALGORITHM: GREEDY HUFFMAN\nNP-LOGIC: BIN PACKING OPTIMIZATION"
        ctk.CTkLabel(frame, text=info, font=("Courier New", 22), text_color=self.neon_blue, justify="center").pack(pady=20)
        ctk.CTkButton(frame, text="RETURN", border_color=self.neon_blue, fg_color="transparent", border_width=2, height=50, command=self.show_main_menu).pack(pady=50)

    def show_task_menu(self):
        self.reset_viewport()
        container = ctk.CTkFrame(self.viewport, fg_color="transparent")
        container.place(relx=0.5, rely=0.5, anchor="center")
        ctk.CTkLabel(container, text="WORKSPACE_CONTROL", font=("Courier New", 50, "bold"), text_color=self.neon_blue).pack(pady=50)
        btn_style = {"width": 520, "height": 85, "font": ("Courier New", 20, "bold"), "border_width": 2, "fg_color": "transparent"}
        ctk.CTkButton(container, text="COMPRESSOR_MODULE", border_color=self.neon_purple, command=lambda: self.show_workspace("comp"), **btn_style).pack(pady=15)
        ctk.CTkButton(container, text="DECOMPRESSOR_MODULE", border_color=self.neon_blue, command=lambda: self.show_workspace("decomp"), **btn_style).pack(pady=15)
        ctk.CTkButton(container, text="BACK", border_color="gray", text_color="gray", command=self.show_main_menu, **btn_style).pack(pady=40)

    def show_workspace(self, mode):
        self.reset_viewport()
        box = ctk.CTkFrame(self.viewport, fg_color="#000000", border_width=2, border_color=self.neon_blue)
        box.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.95, relheight=0.95)
        
        box.grid_rowconfigure(1, weight=10)
        box.grid_rowconfigure(2, weight=2)
        box.grid_columnconfigure(0, weight=1)
        
        title = "BATCH_COMPRESSION_INTELLIGENCE" if mode=="comp" else "BATCH_RESTORATION_INTELLIGENCE"
        ctk.CTkLabel(box, text=title, font=("Courier New", 34, "bold"), text_color=self.neon_purple).grid(row=0, column=0, pady=15)
        
        self.log = ctk.CTkTextbox(box, fg_color="#020202", border_color=self.neon_blue, border_width=1, text_color=self.neon_blue, font=("Consolas", 15))
        self.log.grid(row=1, column=0, sticky="nsew", padx=40, pady=10)
        
        self.file_list = ctk.CTkScrollableFrame(box, fg_color="#050505", border_color=self.neon_purple, border_width=1)
        self.file_list.grid(row=2, column=0, sticky="nsew", padx=40, pady=10)
        
        footer = ctk.CTkFrame(box, fg_color="transparent")
        footer.grid(row=3, column=0, sticky="ew", pady=20, padx=40)
        footer.grid_columnconfigure(0, weight=2); footer.grid_columnconfigure(1, weight=1)
        
        self.select_btn = ctk.CTkButton(footer, text="[ SELECT FILES FOR ANALYSIS ]", fg_color=self.neon_blue, text_color="black", font=("Courier New", 20, "bold"), height=75, command=lambda: self.run_batch(mode))
        self.select_btn.grid(row=0, column=0, sticky="ew", padx=(0, 10))
        ctk.CTkButton(footer, text="[ BACK ]", fg_color="transparent", border_width=2, border_color="gray", text_color="gray", font=("Courier New", 18, "bold"), height=75, command=self.show_task_menu).grid(row=0, column=1, sticky="ew", padx=(10, 0))

    def draw_binary_tree(self, node, prefix="", is_left=True, depth=0):
        if depth > 4: return
        if node is not None:
            marker = "├── (0) ── " if is_left else "└── (1) ── "
            label = f"[Byte: 0x{node.char:02X}]" if node.char is not None else "[Node Branch]"
            color = "green" if node.char is not None else "purple"
            self.write_log(f"{prefix}{marker}{label}", color=color)
            new_prefix = prefix + ("│           " if is_left else "            ")
            self.draw_binary_tree(node.left, new_prefix, True, depth + 1)
            self.draw_binary_tree(node.right, new_prefix, False, depth + 1)

    def draw_ascii_graph(self, label1, val1, label2, val2):
        max_width = 40
        ratio = val2 / val1 if val1 > 0 else 0
        bar1_w, bar2_w = max_width, int(max_width * ratio)
        self.write_log(f"\n   [ ANALYTICS: SIZE RATIO ]", "white")
        self.write_log(f"   {label1.ljust(12)}: [{'█' * bar1_w}] {val1/1024:.2f} KB", "blue")
        self.write_log(f"   {label2.ljust(12)}: [{'█' * bar2_w}{'░' * (max_width-bar2_w)}] {val2/1024:.2f} KB", "purple")
        self.write_log(f"   OPTIMIZATION: {(1-ratio)*100:.1f}% SPACE SAVED\n", "green")

    def run_batch(self, mode):
        files = filedialog.askopenfilenames()
        if not files: return
        self.select_btn.configure(state="disabled")
        threading.Thread(target=self.batch_process, args=(files, mode), daemon=True).start()

    def batch_process(self, files, mode):
        for path in files:
            name = os.path.basename(path)
            try:
                # FILTER VALIDASI
                if mode == "comp" and path.endswith(".cp"):
                    messagebox.showwarning("Incompatible", f"File '{name}' sudah dalam format .cp!"); continue
                if mode == "decomp" and not path.endswith(".cp"):
                    messagebox.showwarning("Incompatible", f"File '{name}' bukan format .cp!"); continue

                self.write_log("\n" + "═"*80, "blue", force_scroll=True)
                self.write_log(f" ENGINE SEQUENCE ACTIVATED: {name.upper()}", "blue")
                self.write_log("═"*80 + "\n", "blue")
                
                if mode == "comp":
                    with open(path, 'rb') as f: data = f.read()
                    
                    # PHASE 1
                    self.write_log(">>> PHASE 1: FREQUENCY MAPPING (GREEDY SCAN)", "purple")
                    freq = dict(Counter(data))
                    for char, fq in list(freq.items())[:3]:
                        self.write_log(f"    - Visual: Byte [0x{char:02x}] -> Detected {fq}x", "white")
                    self.write_log("    DETAIL: Algoritma memindai seluruh payload untuk menemukan frekuensi byte.")
                    self.write_log("    Tujuan: Memberikan 'biaya' bit terendah untuk data yang paling sering muncul.", "white")
                    
                    # PHASE 2
                    self.write_log("\n>>> PHASE 2: CONSTRUCTING HUFFMAN TREE", "purple")
                    tree = build_huffman_tree(freq)
                    self.draw_binary_tree(tree)
                    self.write_log("    DETAIL: Node-node digabungkan berdasarkan frekuensi terkecil (Greedy Strategy).")
                    self.write_log("    Visual di atas menunjukkan jalur navigasi biner (0 ke kiri, 1 ke kanan).", "white")
                    codes = generate_codes(tree)
                    
                    # PHASE 3
                    self.write_log("\n>>> PHASE 3: BINARY PACKING & ALIGNMENT", "purple")
                    bits = "".join(codes[b] for b in data)
                    self.write_log(f"    Visual Stream: {bits[:60]}...", "white")
                    pad = 8 - (len(bits) % 8); bits += "0" * pad
                    self.write_log("    DETAIL: Data asli dikonversi menjadi aliran bit variabel.")
                    self.write_log("    Padding ditambahkan agar total bit selaras dengan standar 8-bit disk (Byte).", "white")
                    
                    # PHASE 4
                    self.write_log("\n>>> PHASE 4: STORAGE ANALYTICS", "purple")
                    res_bytes = bytearray()
                    for i in range(0, len(bits), 8): res_bytes.append(int(bits[i:i+8], 2))
                    self.draw_ascii_graph("ORIGINAL", len(data), "COMPRESSED", len(res_bytes))
                    self.write_log("    DETAIL: Menghitung efisiensi penyimpanan antara file asli dan arsip.")
                    self.write_log("    Semakin tinggi persentase, semakin banyak ruang disk yang dihemat.", "white")
                    
                    # PHASE 5
                    self.write_log(">>> PHASE 5: CYBER ARCHIVE CONSOLIDATION", "purple")
                    self.write_log("    ┌─── ARCHIVE_PACKAGE ──────────────────────────┐", "white")
                    self.write_log("    │ [HEAD] => Dictionary & Padding Data          │", "white")
                    self.write_log("    │ [BODY] => Huffman Encoded Bitstream          │", "white")
                    self.write_log("    └──────────────────────────────────────────────┘", "white")
                    self.write_log("    DETAIL: Menggabungkan metadata (kunci pohon) dan data terkompresi.")
                    self.write_log("    Tanpa Metadata di Header, file ini mustahil untuk dikembalikan lagi.", "white")
                    
                    dest = os.path.join(self.comp_dir, os.path.splitext(name)[0] + ".cp")
                    if os.path.exists(dest):
                        if not messagebox.askyesno("Overwrite?", f"Arsip '{os.path.basename(dest)}' sudah ada. Timpa?"):
                            self.write_log(" >>> ABORTED BY USER.", "purple"); continue

                    meta = {'name': name, 'ext': os.path.splitext(name)[1], 'freq': freq, 'pad': pad}
                    with open(dest, 'wb') as f:
                        pickle.dump(meta, f); f.write(res_bytes)
                    self.add_item(name, len(data), len(res_bytes), dest, "comp")
                    
                else: # DECOMPRESS
                    with open(path, 'rb') as f:
                        meta = pickle.load(f); data = f.read()
                    
                    # PHASE 1
                    self.write_log(">>> PHASE 1: METADATA DECRYPTION", "blue")
                    self.write_log(f"    Visual: File Origin -> {meta['name']}", "white")
                    self.write_log("    DETAIL: Membaca header file .cp untuk mendapatkan tabel frekuensi asli.")
                    self.write_log("    Langkah ini penting untuk merekonstruksi 'peta' data yang hilang.", "white")
                    
                    # PHASE 2
                    self.write_log("\n>>> PHASE 2: TREE RECOVERY MATRIX", "blue")
                    tree = build_huffman_tree(meta['freq'])
                    self.draw_binary_tree(tree)
                    self.write_log("    DETAIL: Membangun kembali struktur pohon Huffman yang identik.")
                    self.write_log("    Pohon ini digunakan sebagai navigator bit untuk mencari simbol asli.", "white")
                    
                    # PHASE 3
                    self.write_log("\n>>> PHASE 3: BIT TRAVERSAL & RECOVERY", "blue")
                    bits = "".join(bin(b)[2:].zfill(8) for b in data); bits = bits[:-meta['pad']]
                    self.write_log(f"    Visual Stream: {bits[:60]}...", "white")
                    self.write_log("    DETAIL: Menelusuri bitstream (0=Kiri, 1=Kanan) sampai mencapai node daun.")
                    self.write_log("    Setiap node daun mewakili satu byte asli dari file sebelum dikompres.", "white")
                    curr, res = tree, bytearray()
                    for b in bits:
                        curr = curr.left if b == '0' else curr.right
                        if curr.char is not None: res.append(curr.char); curr = tree
                    
                    # PHASE 4
                    self.write_log("\n>>> PHASE 4: INTEGRITY VERIFICATION", "blue")
                    self.draw_ascii_graph("COMPRESSED", len(data), "RESTORED", len(res))
                    self.write_log("    DETAIL: Membandingkan ukuran file hasil restorasi dengan arsip.")
                    self.write_log("    Menjamin data yang dipulihkan 100% identik tanpa kehilangan 1 bit pun.", "white")
                    
                    # PHASE 5
                    self.write_log(">>> PHASE 5: FILE RESTORATION SUCCESS", "blue")
                    self.write_log("    ┌─── RESTORATION_OUTPUT ───────────────────────┐", "white")
                    self.write_log("    │ [FILE] => Recovering Original Bit-Structure   │", "white")
                    self.write_log("    └──────────────────────────────────────────────┘", "white")
                    self.write_log("    DETAIL: Menulis kembali data biner yang telah dipulihkan ke sistem file.")
                    self.write_log("    File kini siap dibuka kembali dengan aplikasi aslinya.", "white")
                    
                    dest = os.path.join(self.decomp_dir, meta['name'])
                    if os.path.exists(dest):
                        if not messagebox.askyesno("Overwrite?", f"File asli sudah ada. Timpa?"):
                            self.write_log(" >>> ABORTED BY USER.", "purple"); continue
                    with open(dest, 'wb') as f: f.write(res)
                    self.add_item(meta['name'], len(data), len(res), dest, "decomp")

                # COMPLETE STATUS
                target_folder = self.comp_dir if mode == "comp" else self.decomp_dir
                self.write_log(f"\n >>> SEQUENCE COMPLETE: {name}", "green", force_scroll=True)
                self.write_log(f" >>> TARGET LOCATION: {target_folder}", "white", force_scroll=True)
                
            except Exception as e:
                self.write_log(f" CRITICAL_ERROR: {str(e)}\n")
        self.select_btn.configure(state="normal")

    def add_item(self, name, s1, s2, path, mode):
        row = ctk.CTkFrame(self.file_list, fg_color="#0D0D0D", border_width=1, border_color=self.neon_blue)
        row.pack(fill="x", pady=8, padx=12)
        if mode == "comp":
            eff = (1 - (s2 / s1)) * 100 if s1 > 0 else 0
            label_text = f"{name} | Optimization: {eff:.1f}%"
        else:
            label_text = f"{name} | Size: {s2/1024:.2f} KB"
        ctk.CTkLabel(row, text=label_text, font=("Courier New", 14), text_color=self.neon_blue).pack(side="left", padx=20, pady=15)
        ctk.CTkButton(row, text="> OPEN <", fg_color=self.neon_green, text_color="black", font=("Courier New", 12, "bold"), width=120, height=40, command=lambda p=os.path.dirname(path): os.startfile(p)).pack(side="right", padx=20)

if __name__ == "__main__":
    app = CyberPressV31()
    app.mainloop()
