import json
import os
from datetime import datetime
import tkinter as tk
from tkinter import messagebox, ttk

# --- CONFIGURATION ---
BASE_DIR = os.path.dirname(__file__)
DATA_FILE = os.path.join(BASE_DIR, "accounting_data.json")
PRODUCT_FILE = os.path.join(BASE_DIR, "product_master.json")

# --- COLOR PALETTE STYLISH ---
COLOR_PRIMARY = "#1e293b"    # Slate Dark (Sidebar & Header)
COLOR_ACCENT = "#0ea5e9"     # Sky Blue (Aksen & Sorot)
COLOR_SUCCESS = "#10b981"    # Emerald Green (Income)
COLOR_DANGER = "#ef4444"     # Crimson Red (Expense)
COLOR_BG_LIGHT = "#f1f5f9"   # Soft Light Grey (Background Utama)
COLOR_CARD_BG = "#ffffff"    # Pure White (Card & Area Kerja)
COLOR_SIDEBAR = "#0f172a"    # Deep Navy Dark (Background Sidebar)


# --- UTILITY FUNCTIONS FOR JSON DATA ---
def load_json_file(filepath, default_value):
    if os.path.exists(filepath):
        with open(filepath, "r") as f:
            return json.load(f)
    return default_value


def save_json_file(filepath, data):
    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)


def load_data():
    return load_json_file(DATA_FILE, {"transactions": []})


def save_data(data):
    save_json_file(DATA_FILE, data)


def load_products():
    return load_json_file(PRODUCT_FILE, {})


def save_products(products):
    save_json_file(PRODUCT_FILE, products)


# --- MAIN APPLICATION CLASS ---
class App(tk.Tk):

    def __init__(self):
        super().__init__()
        self.title("KARYA UTAMA SUKSES - POS & ACCOUNTS")
        self.geometry("1920x1200")
        self.configure(bg=COLOR_BG_LIGHT)
        
        self.setup_custom_styles()
        
        self.sidebar_frame = None
        self.content_container = None
        self.current_frame = None
        
        self.show_landing_page()

    def setup_custom_styles(self):
        style = ttk.Style()
        style.theme_use("clam")
        
        # Konfigurasi Tampilan Frame Global
        style.configure("TFrame", background=COLOR_BG_LIGHT)
        style.configure("Sidebar.TFrame", background=COLOR_SIDEBAR)
        style.configure("Content.TFrame", background=COLOR_BG_LIGHT)
        style.configure("TLabelframe", background=COLOR_CARD_BG, bordercolor="#e2e8f0", borderwidth=1)
        style.configure("TLabelframe.Label", background=COLOR_CARD_BG, foreground=COLOR_PRIMARY, font=("Helvetica", 11, "bold"))
        
        # Konfigurasi Label Standar
        style.configure("TLabel", background=COLOR_BG_LIGHT, foreground=COLOR_PRIMARY, font=("Helvetica", 11))
        style.configure("Card.TLabel", background=COLOR_CARD_BG, foreground=COLOR_PRIMARY, font=("Helvetica", 11))
        style.configure("Header.TLabel", font=("Helvetica", 22, "bold"), foreground=COLOR_PRIMARY)
        style.configure("SidebarBrand.TLabel", font=("Helvetica", 12, "bold"), foreground="white", background=COLOR_SIDEBAR)
        
        # Konfigurasi Tombol Modern Flat
        style.configure("TButton", font=("Helvetica", 10, "bold"), borderwidth=0, padding=10, background=COLOR_PRIMARY, foreground="white")
        style.map("TButton", background=[("active", COLOR_ACCENT)])
        
        # Tombol Khusus Sidebar (Navigasi Kiri)
        style.configure("Nav.TButton", font=("Helvetica", 11, "bold"), borderwidth=0, padding=12, background=COLOR_SIDEBAR, foreground="#94a3b8", anchor="w")
        style.map("Nav.TButton", background=[("active", "#1e293b")], foreground=[("active", "white")])
        style.configure("ActiveNav.TButton", font=("Helvetica", 11, "bold"), borderwidth=0, padding=12, background=COLOR_ACCENT, foreground="white", anchor="w")
        
        style.configure("Accent.TButton", background=COLOR_ACCENT, foreground="white")
        style.map("Accent.TButton", background=[("active", "#0284c7")])
        
        style.configure("Success.TButton", background=COLOR_SUCCESS, foreground="white")
        style.map("Success.TButton", background=[("active", "#059669")])
        
        style.configure("Danger.TButton", background=COLOR_DANGER, foreground="white")
        style.map("Danger.TButton", background=[("active", "#dc2626")])

        # Konfigurasi Tabel Data (Treeview) Stylish
        style.configure("Treeview", background=COLOR_CARD_BG, fieldbackground=COLOR_CARD_BG, foreground=COLOR_PRIMARY, rowheight=32, font=("Helvetica", 10))
        style.configure("Treeview.Heading", background="#f1f5f9", foreground=COLOR_PRIMARY, font=("Helvetica", 10, "bold"), borderwidth=1, padding=8)
        style.map("Treeview", background=[("selected", "#e0f2fe")], foreground=[("selected", COLOR_PRIMARY)])

    def show_landing_page(self):
        if self.sidebar_frame: self.sidebar_frame.destroy()
        if self.content_container: self.content_container.destroy()
        
        self.current_frame = ttk.Frame(self)
        self.current_frame.pack(fill="both", expand=True)

        center_container = ttk.Frame(self.current_frame)
        center_container.place(relx=0.5, rely=0.5, anchor="center")

        label = ttk.Label(center_container, text="SISTEM INTEGRASI POS & AKUNTANSI", style="Header.TLabel", anchor="center")
        label.pack(pady=5)
        
        sub_label = ttk.Label(center_container, text="Karya Utama Sukses Enterprise v2.0", font=("Helvetica", 12), foreground="#64748b")
        sub_label.pack(pady=(0, 40))

        button = ttk.Button(center_container, text="Masuk ke Sistem", style="Accent.TButton", width=28, command=self.build_main_layout)
        button.pack(pady=8)

        exit_button = ttk.Button(center_container, text="Keluar Aplikasi", style="Danger.TButton", width=28, command=self.destroy)
        exit_button.pack(pady=8)

    # ==================== LOGIKA UTAMA: MEMBANGUN SIDEBAR & WORKSPACE ====================
    def build_main_layout(self):
        if self.current_frame: self.current_frame.destroy()
        
        # 1. Bikin Wadah Kiri Permanen (Sidebar)
        self.sidebar_frame = ttk.Frame(self, style="Sidebar.TFrame", width=260)
        self.sidebar_frame.pack(side="left", fill="y")
        self.sidebar_frame.pack_propagate(False) # Mengunci lebar agar tidak menciut
        
        # Brand Header di Atas Sidebar
        brand_label = ttk.Label(self.sidebar_frame, text=" 💼 KARYA UTAMA SUKSES", style="SidebarBrand.TLabel")
        brand_label.pack(pady=30, padx=20, anchor="w")
        
        # 2. Bikin Wadah Kanan Permanen (Workspace Konten)
        self.content_container = ttk.Frame(self, style="Content.TFrame")
        self.content_container.pack(side="right", fill="both", expand=True)
        
        # Tombol-tombol Navigasi Menu
        self.nav_buttons = {}
        menus = [
            ("Dashboard", self.show_dashboard_page),
            ("Pembayaran (POS)", self.show_pos_page),
            ("Input Data Entry", self.show_data_entry_page),
            ("Manajemen Produk", self.show_product_management_page),
            ("Log Buku & Jurnal", self.show_separated_log_page)
        ]
        
        for name, cmd in menus:
            btn = ttk.Button(self.sidebar_frame, text=f"  {name}", style="Nav.TButton", command=cmd)
            btn.pack(fill="x", padx=10, pady=4)
            self.nav_buttons[name] = btn
            
        # Tombol Log Out Paling Bawah Sidebar
        logout_btn = ttk.Button(self.sidebar_frame, text="  Keluar Sistem", style="Danger.TButton", command=self.show_landing_page)
        logout_btn.pack(side="bottom", fill="x", padx=15, pady=20)
        
        # Default halaman pertama langsung mengarah ke Dashboard
        self.show_dashboard_page()

    def set_active_nav_button(self, active_name):
        # Mengubah warna tombol aktif di samping agar user tahu posisi mereka
        for name, btn in self.nav_buttons.items():
            if name == active_name:
                btn.configure(style="ActiveNav.TButton")
            else:
                btn.configure(style="Nav.TButton")

    def clear_content_frame(self):
        # Menghancurkan lembar kerja lama khusus di zona Kanan (Workspace) tanpa menyentuh Sidebar
        if self.current_frame is not None:
            self.current_frame.destroy()
        self.current_frame = ttk.Frame(self.content_container, style="Content.TFrame")
        self.current_frame.pack(fill="both", expand=True, padx=35, pady=25)


    # ==================== 1. MENU PEMBAYARAN (POS) ====================
    def show_pos_page(self):
        self.set_active_nav_button("Pembayaran (POS)")
        product_master = load_products()
        self.clear_content_frame()

        ttk.Label(self.current_frame, text="MENU KASIR (PEMBAYARAN)", style="Header.TLabel").pack(pady=(0, 15), anchor="w")

        form_frame = ttk.LabelFrame(self.current_frame, text=" Input Item Kasir ")
        form_frame.pack(pady=5, fill="x")

        # Row 0
        ttk.Label(form_frame, text="Pilih Produk:", style="Card.TLabel").grid(row=0, column=0, padx=10, pady=10, sticky="w")
        product_options = [f"{k} - {v['name']} (Stok: {v.get('stock', 0)})" for k, v in product_master.items()]
        cb_product = ttk.Combobox(form_frame, values=product_options, state="readonly", width=35)
        cb_product.grid(row=0, column=1, padx=10, pady=10)

        lbl_range_info = ttk.Label(form_frame, text="Rentang Harga: Rp 0 - Rp 0", font=("Helvetica", 10, "italic"), foreground=COLOR_ACCENT)
        lbl_range_info.grid(row=0, column=2, columnspan=2, padx=10, pady=10, sticky="w")

        # Row 1
        ttk.Label(form_frame, text="Harga Jual (Rp):", style="Card.TLabel").grid(row=1, column=0, padx=10, pady=10, sticky="w")
        ent_price_input = ttk.Entry(form_frame, width=15)
        ent_price_input.grid(row=1, column=1, padx=10, pady=10, sticky="w")

        ttk.Label(form_frame, text="Jumlah (Qty):", style="Card.TLabel").grid(row=1, column=2, padx=10, pady=10, sticky="w")
        ent_qty = ttk.Entry(form_frame, width=10)
        ent_qty.insert(0, "1")
        ent_qty.grid(row=1, column=3, padx=10, pady=10, sticky="w")

        ttk.Label(form_frame, text="Diskon / Item (%):", style="Card.TLabel").grid(row=1, column=4, padx=10, pady=10, sticky="w")
        ent_discount = ttk.Entry(form_frame, width=12)
        ent_discount.insert(0, "0")
        ent_discount.grid(row=1, column=5, padx=10, pady=10, sticky="w")

        def on_pos_product_change(event):
            selected = cb_product.get()
            if selected:
                code = selected.split(" - ")[0]
                prod = product_master[code]
                p_min = prod.get("price_min", 0)
                p_max = prod.get("price_max", 0)
                lbl_range_info.config(text=f"Rentang Batas Aturan Harga: Rp {p_min:,} s/d Rp {p_max:,}")
                ent_price_input.delete(0, tk.END)
                ent_price_input.insert(0, str(p_max))

        cb_product.bind("<<ComboboxSelected>>", on_pos_product_change)
        if product_options:
            cb_product.set(product_options[0])
            on_pos_product_change(None)

        cart = []
        columns = ("name", "price_base", "discount", "price_net", "qty", "total")
        tree_cart = ttk.Treeview(self.current_frame, columns=columns, show="headings", height=8)
        tree_cart.heading("name", text="Nama Barang")
        tree_cart.heading("price_base", text="Harga Awal")
        tree_cart.heading("discount", text="Diskon %")
        tree_cart.heading("price_net", text="Harga Bersih")
        tree_cart.heading("qty", text="Jumlah")
        tree_cart.heading("total", text="Total")
        
        tree_cart.column("price_base", anchor="e")
        tree_cart.column("discount", anchor="center")
        tree_cart.column("price_net", anchor="e")
        tree_cart.column("qty", anchor="center")
        tree_cart.column("total", anchor="e")
        tree_cart.pack(fill="both", expand=True, pady=10)

        lbl_total_belanja = tk.Label(self.current_frame, text="TOTAL BELANJA: Rp 0", font=("Helvetica", 18, "bold"), fg=COLOR_SUCCESS, bg=COLOR_BG_LIGHT)
        lbl_total_belanja.pack(anchor="e", pady=5)

        def hitung_grand_total():
            return sum(item["total"] for item in cart)

        def tambah_ke_keranjang():
            if not product_master: return
            prod_selected = cb_product.get()
            if not prod_selected: return
            prod_code = prod_selected.split(" - ")[0]
            prod_info = product_master[prod_code]

            try:
                price_input = int(ent_price_input.get())
                qty = int(ent_qty.get())
                discount = int(ent_discount.get())
                if qty <= 0 or price_input <= 0 or discount < 0: raise ValueError
            except ValueError:
                messagebox.showerror("Error", "Semua kolom angka input harus positif!")
                return

            p_min = prod_info.get("price_min", 0)
            p_max = prod_info.get("price_max", 0)
            if price_input < p_min or price_input > p_max:
                messagebox.showerror("Error", f"Harga Jual melanggar rentang!\nBatas: Rp {p_min:,} - Rp {p_max:,}")
                return

            current_stock = prod_info.get("stock", 0)
            already_in_cart = sum(item["qty"] for item in cart if item["code"] == prod_code)
            if (already_in_cart + qty) > current_stock:
                messagebox.showerror("Error", f"Gagal. Stok tidak mencukupi! Sisa fisik: {current_stock}")
                return

            price_net = price_input - (price_input * discount / 100)
            if price_net < prod_info.get("cost", 0):
                if not messagebox.askyesno("Peringatan Bisnis", "Harga jual bersih berada di bawah harga modal (Potensi Rugi). Lanjutkan?"):
                    return

            total_harga = price_net * qty
            item_keranjang = {
                "code": prod_code, "name": prod_info["name"], "cost": prod_info.get("cost", 0),
                "price_base": price_input, "discount": discount, "price_net": price_net, "qty": qty, "total": total_harga, "category": prod_info["category"]
            }
            cart.append(item_keranjang)
            tree_cart.insert("", tk.END, values=(item_keranjang["name"], f"Rp {price_input:,}", f"{discount}%", f"Rp {price_net:,}", qty, f"Rp {total_harga:,}"))
            lbl_total_belanja.config(text=f"TOTAL BELANJA: Rp {hitung_grand_total():,}")

        btn_add = ttk.Button(form_frame, text="Tambah Item", style="Accent.TButton", command=tambah_ke_keranjang)
        btn_add.grid(row=1, column=6, padx=15, pady=10)

        pay_frame = ttk.LabelFrame(self.current_frame, text=" Validasi Pembayaran ")
        pay_frame.pack(pady=10, fill="x")

        ttk.Label(pay_frame, text="Uang Tunai Bayar (Rp):", style="Card.TLabel").grid(row=0, column=0, padx=10, pady=12)
        ent_bayar = ttk.Entry(pay_frame, font=("Helvetica", 11), width=18)
        ent_bayar.grid(row=0, column=1, padx=10, pady=12)

        lbl_kembalian = tk.Label(pay_frame, text="Kembalian: Rp 0", font=("Helvetica", 13, "bold"), fg=COLOR_ACCENT, bg=COLOR_CARD_BG)
        lbl_kembalian.grid(row=0, column=2, padx=30, pady=12)

        def proses_pembayaran():
            grand_total = hitung_grand_total()
            if grand_total == 0: return
            try:
                uang_bayar = float(ent_bayar.get())
            except ValueError:
                messagebox.showerror("Error", "Nominal tunai tidak valid!")
                return

            if uang_bayar < grand_total:
                messagebox.showerror("Error", "Nominal uang tunai bayar kurang!")
                return

            # Potong Stok Fisik
            products = load_products()
            for item in cart:
                code = item["code"]
                if code in products: products[code]["stock"] = products[code].get("stock", 0) - item["qty"]
            save_products(products)

            # Catat Log Transaksi
            data = load_data()
            next_id = max((t.get("id", 0) for t in data["transactions"]), default=0) + 1
            data["transactions"].append({
                "id": next_id, "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "items": cart, "total_biaya": grand_total, "type": "income", "description": f"Penjualan Kasir POS-{next_id}"
            })
            save_data(data)

            messagebox.showinfo("Sukses", "Transaksi Kasir Sukses Disimpan!")
            self.show_pos_page()

        action_frame = ttk.Frame(self.current_frame)
        action_frame.pack(pady=5)
        ttk.Button(action_frame, text="Selesaikan Pembayaran", style="Success.TButton", command=proses_pembayaran).grid(row=0, column=0, padx=10)

    # ==================== 2. MENU DATA ENTRY MANUAL & RESTOK ====================
    def show_data_entry_page(self):
        self.set_active_nav_button("Input Data Entry")
        self.clear_content_frame()

        ttk.Label(self.current_frame, text="INPUT DATA ENTRY / RESTOK PRODUK", style="Header.TLabel").pack(pady=(0, 15), anchor="w")

        form_box = ttk.LabelFrame(self.current_frame, text=" Formulir Input Log ")
        form_box.pack(fill="both", expand=True)

        ttk.Label(form_box, text="Jenis Arus Keuangan:", style="Card.TLabel").pack(anchor="w", padx=20, pady=(15, 2))
        ent_type = ttk.Combobox(form_box, values=["expense (Pengeluaran/Restok)", "income (Pemasukan Manual)"], state="readonly", width=38)
        ent_type.pack(anchor="w", padx=20, pady=5)
        ent_type.set("expense (Pengeluaran/Restok)")

        stock_frame = ttk.LabelFrame(form_box, text=" Khusus Opsi Pembelian Tambahan Stok Gudang ")
        stock_frame.pack(pady=15, fill="x", padx=20)

        product_master = load_products()
        prod_options = ["Bukan Pembelian Produk / Biaya Lainnya"] + [f"{k} - {v['name']}" for k, v in product_master.items()]
        
        ttk.Label(stock_frame, text="Pilih Produk:", style="Card.TLabel").grid(row=0, column=0, padx=10, pady=10, sticky="w")
        cb_restock_prod = ttk.Combobox(stock_frame, values=prod_options, state="readonly", width=35)
        cb_restock_prod.set(prod_options[0])
        cb_restock_prod.grid(row=0, column=1, padx=10, pady=10)

        ttk.Label(stock_frame, text="Jumlah Qty Beli:", style="Card.TLabel").grid(row=0, column=2, padx=10, pady=10, sticky="w")
        ent_restock_qty = ttk.Entry(stock_frame, width=15)
        ent_restock_qty.insert(0, "0")
        ent_restock_qty.grid(row=0, column=3, padx=10, pady=10)

        ttk.Label(form_box, text="Deskripsi / Keterangan:", style="Card.TLabel").pack(anchor="w", padx=20, pady=(10, 2))
        ent_desc = ttk.Entry(form_box, width=50)
        ent_desc.pack(anchor="w", padx=20, pady=5)

        ttk.Label(form_box, text="Kategori Klasifikasi (cth: Stok, Listrik, Operasional):", style="Card.TLabel").pack(anchor="w", padx=20, pady=(10, 2))
        ent_cat = ttk.Entry(form_box, width=50)
        ent_cat.pack(anchor="w", padx=20, pady=5)

        ttk.Label(form_box, text="Total Nominal (Rp):", style="Card.TLabel").pack(anchor="w", padx=20, pady=(10, 2))
        ent_amount = ttk.Entry(form_box, width=50)
        ent_amount.pack(anchor="w", padx=20, pady=5)

        def on_product_restock_select(event):
            selected = cb_restock_prod.get()
            if selected != "Bukan Pembelian Produk / Biaya Lainnya":
                code = selected.split(" - ")[0]
                prod = product_master[code]
                ent_desc.delete(0, tk.END); ent_desc.insert(0, f"Pembelian Tambahan Stok {prod['name']}")
                ent_cat.delete(0, tk.END); ent_cat.insert(0, "Stok Barang")
                try:
                    qty = int(ent_restock_qty.get())
                    ent_amount.delete(0, tk.END); ent_amount.insert(0, str(prod.get("cost", 0) * qty))
                except ValueError: pass

        cb_restock_prod.bind("<<ComboboxSelected>>", on_product_restock_select)

        def simpan_data_entry():
            selected_flow = ent_type.get()
            flow_type = "expense" if "expense" in selected_flow else "income"
            try: amount = float(ent_amount.get())
            except ValueError:
                messagebox.showerror("Error", "Nominal uang harus angka murni!")
                return
            desc, cat = ent_desc.get(), ent_cat.get()
            if not desc or not cat:
                messagebox.showerror("Error", "Lengkapi seluruh isian form!")
                return

            selected_prod = cb_restock_prod.get()
            if flow_type == "expense" and selected_prod != "Bukan Pembelian Produk / Biaya Lainnya":
                try:
                    qty_buy = int(ent_restock_qty.get())
                    if qty_buy <= 0: raise ValueError
                except ValueError:
                    messagebox.showerror("Error", "Jumlah kuantitas restok harus angka positif!")
                    return
                
                prod_code = selected_prod.split(" - ")[0]
                products = load_products()
                if prod_code in products:
                    products[prod_code]["stock"] = products[prod_code].get("stock", 0) + qty_buy
                    save_products(products)

            data = load_data()
            next_id = max((t.get("id", 0) for t in data["transactions"]), default=0) + 1
            data["transactions"].append({"id": next_id, "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "description": f"{desc} ({cat})", "total_biaya": amount, "type": flow_type})
            save_data(data)
            messagebox.showinfo("Sukses", "Data manual masuk pembukuan!")
            self.show_data_entry_page()

        action_btn_frame = ttk.Frame(form_box, style="TLabelframe")
        action_btn_frame.pack(pady=20)
        ttk.Button(action_btn_frame, text="Simpan Log Pencatatan", style="Success.TButton", command=simpan_data_entry).pack(padx=10, pady=5)

    # ==================== 3. MANAJEMEN PRODUK ====================
    def show_product_management_page(self):
        self.set_active_nav_button("Manajemen Produk")
        self.clear_content_frame()

        ttk.Label(self.current_frame, text="MANAJEMEN MASTER PRODUK & KONTROL HARGA", style="Header.TLabel").pack(pady=(0, 10), anchor="w")

        add_frame = ttk.LabelFrame(self.current_frame, text=" Registrasi Item Produk Dagang Baru ")
        add_frame.pack(fill="x", pady=5)

        ttk.Label(add_frame, text="Kode Item:", style="Card.TLabel").grid(row=0, column=0, padx=10, pady=10, sticky="w")
        ent_pcode = ttk.Entry(add_frame, width=15)
        ent_pcode.grid(row=0, column=1, padx=10, pady=10)

        ttk.Label(add_frame, text="Nama Item:", style="Card.TLabel").grid(row=0, column=2, padx=10, pady=10, sticky="w")
        ent_pname = ttk.Entry(add_frame, width=25)
        ent_pname.grid(row=0, column=3, padx=10, pady=10)

        ttk.Label(add_frame, text="Kategori:", style="Card.TLabel").grid(row=0, column=4, padx=10, pady=10, sticky="w")
        ent_pcat = ttk.Entry(add_frame, width=18)
        ent_pcat.grid(row=0, column=5, padx=10, pady=10)

        ttk.Label(add_frame, text="Modal (HPP):", style="Card.TLabel").grid(row=1, column=0, padx=10, pady=10, sticky="w")
        ent_pcost = ttk.Entry(add_frame, width=15)
        ent_pcost.grid(row=1, column=1, padx=10, pady=10)

        ttk.Label(add_frame, text="Harga Jual Min:", style="Card.TLabel").grid(row=1, column=2, padx=10, pady=10, sticky="w")
        ent_pprice_min = ttk.Entry(add_frame, width=25)
        ent_pprice_min.grid(row=1, column=3, padx=10, pady=10)

        ttk.Label(add_frame, text="Harga Jual Max:", style="Card.TLabel").grid(row=1, column=4, padx=10, pady=10, sticky="w")
        ent_pprice_max = ttk.Entry(add_frame, width=18)
        ent_pprice_max.grid(row=1, column=5, padx=10, pady=10)

        ttk.Label(add_frame, text="Stok Gudang:", style="Card.TLabel").grid(row=2, column=0, padx=10, pady=10, sticky="w")
        ent_pstock = ttk.Entry(add_frame, width=15)
        ent_pstock.insert(0, "0")
        ent_pstock.grid(row=2, column=1, padx=10, pady=10)

        columns = ("code", "name", "cost", "range_price", "stock", "category")
        tree_prod = ttk.Treeview(self.current_frame, columns=columns, show="headings", height=10)
        tree_prod.heading("code", text="Kode")
        tree_prod.heading("name", text="Nama Item")
        tree_prod.heading("cost", text="Modal Dagang (HPP)")
        tree_prod.heading("range_price", text="Rentang Batas Harga Jual")
        tree_prod.heading("stock", text="Stok")
        tree_prod.heading("category", text="Kategori")
        
        tree_prod.column("code", width=90, anchor="center")
        tree_prod.column("cost", anchor="e")
        tree_prod.column("range_price", width=250, anchor="center")
        tree_prod.column("stock", width=90, anchor="center")
        tree_prod.pack(fill="both", expand=True, pady=10)

        def refresh_table_produk():
            for item in tree_prod.get_children(): tree_prod.delete(item)
            products = load_products()
            for k, v in products.items():
                p_min = v.get("price_min", 0)
                p_max = v.get("price_max", 0)
                tree_prod.insert("", tk.END, values=(k, v["name"], f"Rp {v.get('cost', 0):,}", f"Rp {p_min:,} - Rp {p_max:,}", v.get("stock", 0), v["category"]))

        def simpan_produk_baru():
            code = ent_pcode.get().strip().upper()
            name = ent_pname.get().strip()
            cat = ent_pcat.get().strip()
            try:
                cost = int(ent_pcost.get())
                p_min = int(ent_pprice_min.get())
                p_max = int(ent_pprice_max.get())
                stock = int(ent_pstock.get())
                if cost < 0 or p_min < 0 or p_max < 0 or stock < 0 or p_min > p_max: raise ValueError
            except ValueError:
                messagebox.showerror("Error", "Validasi angka keliru! Cek kembali isi nominal.")
                return

            if not code or not name or not cat: return

            products = load_products()
            products[code] = {"name": name, "cost": cost, "price_min": p_min, "price_max": p_max, "stock": stock, "category": cat}
            save_products(products)

            ent_pcode.delete(0, tk.END); ent_pname.delete(0, tk.END); ent_pcost.delete(0, tk.END)
            ent_pprice_min.delete(0, tk.END); ent_pprice_max.delete(0, tk.END); ent_pcat.delete(0, tk.END)
            ent_pstock.delete(0, tk.END); ent_pstock.insert(0, "0")
            refresh_table_produk()

        ttk.Button(add_frame, text="Daftarkan Item", style="Success.TButton", command=simpan_produk_baru).grid(row=2, column=5, padx=15, pady=10, sticky="e")
        refresh_table_produk()

        def hapus_produk():
            selected_item = tree_prod.selection()
            if not selected_item: return
            row_values = tree_prod.item(selected_item, "values")
            prod_code = row_values[0]
            if messagebox.askyesno("Konfirmasi", f"Hapus master {prod_code}?"):
                products = load_products()
                if prod_code in products: del products[prod_code]
                save_products(products)
                refresh_table_produk()

        def popup_menu(event):
            selected_item = tree_prod.identify_row(event.y)
            if selected_item:
                tree_prod.selection_set(selected_item)
                menu = tk.Menu(self, tearoff=0)
                menu.add_command(label="Hapus Master Produk", command=hapus_produk)
                menu.post(event.x_root, event.y_root)
        tree_prod.bind("<Button-3>", popup_menu)

    # ==================== 4. LOG DATA TRANSAKSI & BUKU JURNAL UMUM ====================
    def show_separated_log_page(self):
        self.set_active_nav_button("Log Transaksi (Income/Expense)")
        self.clear_content_frame()

        ttk.Label(self.current_frame, text="LOG DATA TRANSAKSI & BUKU JURNAL UMUM", style="Header.TLabel").pack(pady=(0, 10), anchor="w")

        notebook = ttk.Notebook(self.current_frame)
        notebook.pack(fill="both", expand=True)

        tab_income = ttk.Frame(notebook)
        notebook.add(tab_income, text="   Pemasukan Kas   ")
        tab_expense = ttk.Frame(notebook)
        notebook.add(tab_expense, text="   Pengeluaran Kas   ")
        tab_journal = ttk.Frame(notebook)
        notebook.add(tab_journal, text="   Buku Jurnal Umum   ")

        columns = ("id", "date", "desc", "total")
        columns_journal = ("date", "desc", "account", "debit", "kredit")

        tree_inc = ttk.Treeview(tab_income, columns=columns, show="headings")
        for c in columns: tree_inc.heading(c, text=c.upper())
        tree_inc.pack(fill="both", expand=True, padx=5, pady=5)

        tree_exp = ttk.Treeview(tab_expense, columns=columns, show="headings")
        for c in columns: tree_exp.heading(c, text=c.upper())
        tree_exp.pack(fill="both", expand=True, padx=5, pady=5)

        tree_jor = ttk.Treeview(tab_journal, columns=columns_journal, show="headings")
        for c in columns_journal: tree_jor.heading(c, text=c.upper())
        tree_jor.column("date", width=140, anchor="center")
        tree_jor.column("debit", anchor="e", width=130)
        tree_jor.column("kredit", anchor="e", width=130)
        tree_jor.pack(fill="both", expand=True, padx=5, pady=5)

        data = load_data()
        for t in data["transactions"]:
            t_id, t_date, t_desc, t_amount = t.get("id"), t.get("date"), t.get("description"), t.get("total_biaya", 0)
            fmt_amount = f"Rp {t_amount:,}"
            row_values = (t_id, t_date, t_desc, fmt_amount)
            
            if t.get("type") == "income":
                tree_inc.insert("", tk.END, values=row_values)
                tree_jor.insert("", tk.END, values=(t_date, t_desc, "Kas Utama", fmt_amount, "-"))
                tree_jor.insert("", tk.END, values=("", "", "   Pendapatan Operasional POS", "-", fmt_amount))
                if "items" in t:
                    sub_hpp = sum(item.get("cost", 0) * item.get("qty", 0) for item in t["items"])
                    if sub_hpp > 0:
                        fmt_hpp = f"Rp {sub_hpp:,}"
                        tree_jor.insert("", tk.END, values=("", "", "Harga Pokok Penjualan (HPP)", fmt_hpp, "-"))
                        tree_jor.insert("", tk.END, values=("", "", "   Persediaan Barang Dagang", "-", fmt_hpp))
                tree_jor.insert("", tk.END, values=("", "", "", "", ""))
            else:
                tree_exp.insert("", tk.END, values=row_values)
                akun_debit = "Persediaan Barang Dagang" if "Stok" in t_desc or "stok" in t_desc.lower() else "Beban Operasional Umum"
                tree_jor.insert("", tk.END, values=(t_date, t_desc, akun_debit, fmt_amount, "-"))
                tree_jor.insert("", tk.END, values=("", "", "   Kas Utama", "-", fmt_amount))
                tree_jor.insert("", tk.END, values=("", "", "", "", ""))

        def proses_hapus(target_tree):
            selected_item = target_tree.selection()
            if not selected_item: return
            row_val = target_tree.item(selected_item, "values")
            trans_id = int(row_val[0])
            if messagebox.askyesno("Konfirmasi", "Hapus transaksi permanen?"):
                current_data = load_data()
                current_data["transactions"] = [t for t in current_data["transactions"] if t.get("id") != trans_id]
                save_data(current_data)
                self.show_separated_log_page()

        def do_popup(event, target_tree):
            iid = target_tree.identify_row(event.y)
            if iid:
                target_tree.selection_set(iid)
                menu = tk.Menu(self, tearoff=0)
                menu.add_command(label="Batalkan & Hapus Transaksi", command=lambda: proses_hapus(target_tree))
                menu.post(event.x_root, event.y_root)

        tree_inc.bind("<Button-3>", lambda e: do_popup(e, tree_inc))
        tree_exp.bind("<Button-3>", lambda e: do_popup(e, tree_exp))

    # ==================== 5. DASHBOARD SUMMARY (STYLISH METRIC CARDS) ====================
    def show_dashboard_page(self):
        self.set_active_nav_button("Dashboard")
        self.clear_content_frame()

        ttk.Label(self.current_frame, text="DASHBOARD ANALISIS LABA RUGI & ARUS KAS", style="Header.TLabel").pack(pady=(0, 15), anchor="w")

        data = load_data()
        total_income = sum(t.get("total_biaya", 0) for t in data["transactions"] if t.get("type") == "income")
        total_expense = sum(t.get("total_biaya", 0) for t in data["transactions"] if t.get("type") == "expense")
        
        total_hpp = 0
        total_diskon_diberikan = 0
        for t in data["transactions"]:
            if t.get("type") == "income" and "items" in t:
                for item in t["items"]:
                    total_hpp += item.get("cost", 0) * item.get("qty", 0)
                    total_diskon_diberikan += (item.get("price_base", 0) * item.get("discount", 0) / 100) * item.get("qty", 0)

        laba_kotor = total_income - total_hpp
        laba_bersih_riil = laba_kotor - total_expense
        sisa_saldo_kas = total_income - total_expense

        cards_container = ttk.Frame(self.current_frame)
        cards_container.pack(fill="both", expand=True)

        def buat_kartu_metrik(parent, row, col, title, value, color):
            card = tk.Frame(parent, bg=COLOR_CARD_BG, highlightbackground="#e2e8f0", highlightthickness=1, bd=0)
            card.grid(row=row, column=col, padx=12, pady=12, sticky="news")
            parent.grid_columnconfigure(col, weight=1)
            
            tk.Label(card, text=title, font=("Helvetica", 10, "bold"), fg="#64748b", bg=COLOR_CARD_BG, anchor="w").pack(fill="x", padx=15, pady=(15, 2))
            tk.Label(card, text=value, font=("Helvetica", 18, "bold"), fg=color, bg=COLOR_CARD_BG, anchor="w").pack(fill="x", padx=15, pady=(0, 15))

        buat_kartu_metrik(cards_container, 0, 0, "TOTAL OMSET BRUTO", f"Rp {total_income:,.0f}", COLOR_PRIMARY)
        buat_kartu_metrik(cards_container, 0, 1, "TOTAL POTONGAN DISKON", f"Rp {total_diskon_diberikan:,.0f}", "purple")
        buat_kartu_metrik(cards_container, 1, 0, "TOTAL MODAL TERJUAL (HPP)", f"Rp {total_hpp:,.0f}", "orange")
        buat_kartu_metrik(cards_container, 1, 1, "BIAYA OPERASIONAL / RESTOK", f"Rp {total_expense:,.0f}", COLOR_DANGER)
        buat_kartu_metrik(cards_container, 2, 0, "LABA BERSIH RIIL PERUSAHAAN", f"Rp {laba_bersih_riil:,.0f}", COLOR_SUCCESS if laba_bersih_riil >= 0 else COLOR_DANGER)
        buat_kartu_metrik(cards_container, 2, 1, "SISA SALDO KAS UTAMA", f"Rp {sisa_saldo_kas:,.0f}", COLOR_ACCENT)


if __name__ == "__main__":
    app = App()
    app.mainloop()