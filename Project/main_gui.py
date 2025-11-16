import customtkinter as ctk
import tkinter as tk
from tkinter import ttk
import threading
import time
from data_generator import generate_employee_data, get_name_variations
from search_algorithms import linear_search, binary_search
from parallel_simulator import ParallelSimulator

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class SearchingApp:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("Parallel Searching Algorithm")
        self.root.geometry("1400x800")
        
        self.data = []
        self.sorted_data = []
        self.search_results = []
        self.parallel_results = []
        
        self.setup_gui()
        
    def setup_gui(self):
        # Header
        header_frame = ctk.CTkFrame(self.root, fg_color="#2b2b2b")
        header_frame.pack(fill="x", padx=10, pady=5)
        
        ctk.CTkLabel(header_frame, text="PARALLEL SEARCHING ALGORITHM",
                    font=("Arial", 24, "bold"), text_color="white").pack(pady=15)
        
        # Control Panel
        control_frame = ctk.CTkFrame(self.root, fg_color="#333333")
        control_frame.pack(fill="x", padx=10, pady=5)
        
        # Row 1 - Data Configuration
        data_frame = ctk.CTkFrame(control_frame, fg_color="transparent")
        data_frame.pack(fill="x", padx=10, pady=10)
        
        ctk.CTkLabel(data_frame, text="Banyak Data:",
                    font=("Arial", 14, "bold")).grid(row=0, column=0, padx=5, pady=5, sticky="w")
        
        # PERBAIKAN: Input data KOSONG di awal
        self.data_size = ctk.CTkEntry(data_frame, width=120, height=35,
                                     font=("Arial", 12), placeholder_text="")
        self.data_size.grid(row=0, column=1, padx=5, pady=5)
        
        ctk.CTkButton(data_frame, text="Generate Data Acak",
                     font=("Arial", 12, "bold"), height=35,
                     command=self.generate_data).grid(row=0, column=2, padx=10, pady=5)
        
        # TAMBAHAN: Tombol Clear Data
        ctk.CTkButton(data_frame, text="Clear All Data",
                     font=("Arial", 12, "bold"), height=35, fg_color="#e74c3c",
                     command=self.clear_all_data).grid(row=0, column=3, padx=10, pady=5)
        
        # Row 2 - Search Configuration
        search_frame = ctk.CTkFrame(control_frame, fg_color="transparent")
        search_frame.pack(fill="x", padx=10, pady=10)
        
        ctk.CTkLabel(search_frame, text="Pilih Searching:",
                    font=("Arial", 14, "bold")).grid(row=0, column=0, padx=5, pady=5, sticky="w")
        
        # PERBAIKAN: Dropdown KOSONG di awal, tidak ada value terpilih
        self.search_var = ctk.StringVar(value="")  # KOSONG
        search_combo = ctk.CTkComboBox(search_frame,
                                     values=["Linear Search", "Binary Search"],
                                     variable=self.search_var,
                                     width=200, height=35,
                                     font=("Arial", 12),
                                     dropdown_font=("Arial", 12),
                                     state="readonly")
        search_combo.set("")  # KOSONG
        search_combo.grid(row=0, column=1, padx=10, pady=5)
        
        ctk.CTkLabel(search_frame, text="Cari:",
                    font=("Arial", 14, "bold")).grid(row=0, column=2, padx=5, pady=5, sticky="w")
        
        # PERBAIKAN: GANTI MENJADI CTkEntry (bisa diketik)
        self.search_entry = ctk.CTkEntry(search_frame,
                                        width=150, height=35,
                                        font=("Arial", 12),
                                        placeholder_text="Masukkan nama")
        self.search_entry.grid(row=0, column=3, padx=10, pady=5)
        
        ctk.CTkButton(search_frame, text="Urutkan Data",
                     font=("Arial", 12, "bold"), height=35,
                     command=self.sort_data).grid(row=0, column=4, padx=10, pady=5)
        
        # Pilihan Mode dan Jumlah Worker
        ctk.CTkLabel(search_frame, text="Mode:",
                    font=("Arial", 14, "bold")).grid(row=0, column=5, padx=5, pady=5, sticky="w")
        
        # PERBAIKAN: Dropdown mode KOSONG di awal
        self.mode_var = ctk.StringVar(value="")  # KOSONG
        mode_combo = ctk.CTkComboBox(search_frame,
                                   values=["Serial", "Paralel"],
                                   variable=self.mode_var,
                                   width=120, height=35,
                                   font=("Arial", 12),
                                   state="readonly")
        mode_combo.set("")  # KOSONG
        mode_combo.grid(row=0, column=6, padx=5, pady=5)
        
        ctk.CTkLabel(search_frame, text="Jumlah Worker:",
                    font=("Arial", 14, "bold")).grid(row=0, column=7, padx=5, pady=5, sticky="w")
        
        # PERBAIKAN: Input worker KOSONG di awal
        self.worker_count = ctk.CTkEntry(search_frame, width=80, height=35,
                                       font=("Arial", 12), placeholder_text="")
        self.worker_count.grid(row=0, column=8, padx=5, pady=5)
        
        ctk.CTkButton(search_frame, text="Jalankan Pencarian",
                     font=("Arial", 12, "bold"), height=35, fg_color="#00b894",
                     command=self.run_search).grid(row=0, column=9, padx=10, pady=5)
        
        # Main Content Area
        content_frame = ctk.CTkFrame(self.root)
        content_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Left Panel - Data Tables
        left_frame = ctk.CTkFrame(content_frame)
        left_frame.pack(side="left", fill="both", expand=True, padx=5, pady=5)
        
        # Data Sebelum Terurut
        ctk.CTkLabel(left_frame, text="Data Sebelum Terurut",
                    font=("Arial", 16, "bold")).pack(pady=10)
        
        table_frame1 = ctk.CTkFrame(left_frame)
        table_frame1.pack(fill="both", expand=True, padx=5, pady=5)
        
        self.before_tree = ttk.Treeview(table_frame1, columns=("No", "NIP", "NAMA"),
                                      show="headings", height=12)
        self.before_tree.heading("No", text="NOMOR")
        self.before_tree.heading("NIP", text="NIP")
        self.before_tree.heading("NAMA", text="NAMA")
        self.before_tree.column("No", width=80, anchor="center")
        self.before_tree.column("NIP", width=120, anchor="center")
        self.before_tree.column("NAMA", width=200, anchor="center")
        
        tree_scroll1 = ttk.Scrollbar(table_frame1, orient="vertical", command=self.before_tree.yview)
        self.before_tree.configure(yscrollcommand=tree_scroll1.set)
        
        self.before_tree.pack(side="left", fill="both", expand=True)
        tree_scroll1.pack(side="right", fill="y")
        
        # Data Sesudah Terurut
        ctk.CTkLabel(left_frame, text="Data Sesudah Terurut",
                    font=("Arial", 16, "bold")).pack(pady=10)
        
        table_frame2 = ctk.CTkFrame(left_frame)
        table_frame2.pack(fill="both", expand=True, padx=5, pady=5)
        
        self.after_tree = ttk.Treeview(table_frame2, columns=("No", "NIP", "NAMA"),
                                     show="headings", height=12)
        self.after_tree.heading("No", text="NOMOR")
        self.after_tree.heading("NIP", text="NIP")
        self.after_tree.heading("NAMA", text="NAMA")
        self.after_tree.column("No", width=80, anchor="center")
        self.after_tree.column("NIP", width=120, anchor="center")
        self.after_tree.column("NAMA", width=200, anchor="center")
        
        tree_scroll2 = ttk.Scrollbar(table_frame2, orient="vertical", command=self.after_tree.yview)
        self.after_tree.configure(yscrollcommand=tree_scroll2.set)
        
        self.after_tree.pack(side="left", fill="both", expand=True)
        tree_scroll2.pack(side="right", fill="y")
        
        # Right Panel - Results
        right_frame = ctk.CTkFrame(content_frame)
        right_frame.pack(side="right", fill="both", expand=True, padx=5, pady=5)
        
        # Search Results
        self.results_label = ctk.CTkLabel(right_frame, text="Hasil Pencarian",
                                        font=("Arial", 16, "bold"))
        self.results_label.pack(pady=10)
        
        results_frame = ctk.CTkFrame(right_frame)
        results_frame.pack(fill="both", expand=True, padx=5, pady=5)
        
        table_frame3 = ctk.CTkFrame(results_frame)
        table_frame3.pack(fill="both", expand=True, padx=5, pady=5)
        
        self.results_tree = ttk.Treeview(table_frame3,
                                       columns=("No", "NIP", "NAMA", "Mode"),
                                       show="headings", height=8)
        self.results_tree.heading("No", text="NOMOR")
        self.results_tree.heading("NIP", text="NIP")
        self.results_tree.heading("NAMA", text="NAMA")
        self.results_tree.heading("Mode", text="Mode Pencarian")
        self.results_tree.column("No", width=60, anchor="center")
        self.results_tree.column("NIP", width=100, anchor="center")
        self.results_tree.column("NAMA", width=150, anchor="center")
        self.results_tree.column("Mode", width=120, anchor="center")
        
        tree_scroll3 = ttk.Scrollbar(table_frame3, orient="vertical", command=self.results_tree.yview)
        self.results_tree.configure(yscrollcommand=tree_scroll3.set)
        
        self.results_tree.pack(side="left", fill="both", expand=True)
        tree_scroll3.pack(side="right", fill="y")
        
        # Bottom Section untuk Timing dan Distribution
        bottom_section = ctk.CTkFrame(right_frame)
        bottom_section.pack(fill="x", padx=5, pady=10)
        
        # Timing Results
        timing_frame = ctk.CTkFrame(bottom_section)
        timing_frame.pack(fill="x", padx=10, pady=5)
        
        ctk.CTkLabel(timing_frame, text="Waktu Proses",
                    font=("Arial", 16, "bold")).pack(pady=5)
        
        time_inner_frame = ctk.CTkFrame(timing_frame, fg_color="transparent")
        time_inner_frame.pack(fill="x", padx=20, pady=10)
        
        # PERBAIKAN: Tampilkan "Belum ada data" di awal
        self.time_label = ctk.CTkLabel(time_inner_frame, text="Belum ada data",
                                      font=("Arial", 14, "bold"), text_color="#95a5a6")
        self.time_label.pack(pady=5)
        
        # Info Worker (hanya tampil jika Paralel) - DIPERBAIKI
        self.worker_frame = ctk.CTkFrame(bottom_section)
        
        # PERBAIKAN: Label worker info yang lebih informatif
        self.dist_label = ctk.CTkLabel(self.worker_frame,
                                      text="Worker 1: 0 data (0.0000s) | Worker 2: 0 data (0.0000s)",
                                      font=("Arial", 11))  # Font lebih kecil untuk muat lebih banyak info
        self.dist_label.pack(pady=5)
        
        # Progress bar
        self.progress = ctk.CTkProgressBar(self.root, height=20,
                                          progress_color="#00b894")
        self.progress.pack(fill="x", padx=10, pady=10)
        self.progress.set(0)
        
        # Status label
        self.status_label = ctk.CTkLabel(self.root, text="Silahkan generate data terlebih dahulu",
                                        font=("Arial", 12), text_color="#dfe6e9")
        self.status_label.pack(pady=5)

    # TAMBAHAN: Method Clear All Data
    def clear_all_data(self):
        """Clear semua data dan reset tampilan ke kondisi awal"""
        self.data = []
        self.sorted_data = []
        self.search_results = []
        self.parallel_results = []
        
        # Clear input fields
        self.data_size.delete(0, 'end')
        self.search_entry.delete(0, 'end')  # PERBAIKAN: untuk Entry pakai delete
        self.search_var.set("")    # KOSONGKAN dropdown searching
        self.mode_var.set("")      # KOSONGKAN dropdown mode
        self.worker_count.delete(0, 'end')  # KOSONGKAN worker count
        
        # Clear tables
        self.update_before_table()
        self.update_after_table()
        self.update_results_table("")
        
        # Reset status dan timing
        self.time_label.configure(text="Belum ada data", text_color="#95a5a6")
        self.status_label.configure(text="Semua data telah direset", text_color="#dfe6e9")
        self.progress.set(0)
        
        # Sembunyikan worker info
        self.worker_frame.pack_forget()
        
        # Reset results label
        self.results_label.configure(text="Hasil Pencarian")
        
        print("✅ Semua data dan tampilan telah direset")

    def generate_data(self):
        try:
            size_str = self.data_size.get().strip()
            if not size_str:
                self.show_error("Masukkan jumlah data terlebih dahulu")
                return
                
            size = int(size_str)
            if size <= 0:
                self.show_error("Jumlah data harus lebih dari 0")
                return
                
            self.status_label.configure(text="Generating data...")
            self.progress.set(0.1)
            
            # Generate employee data
            self.data = generate_employee_data(size)
            self.sorted_data = []
            
            self.progress.set(0.5)
            
            # Update before sort table
            self.update_before_table()
            
            self.progress.set(1.0)
            self.status_label.configure(text=f"Data berhasil digenerate: {size} records")
            self.root.after(100, lambda: self.progress.set(0))
            
        except ValueError:
            self.show_error("Masukkan jumlah data yang valid (angka)")
            
    def sort_data(self):
        if not self.data:
            self.show_error("Generate data terlebih dahulu")
            return
            
        self.status_label.configure(text="Sorting data...")
        self.progress.set(0.3)
        
        # Sort data by name
        self.sorted_data = sorted(self.data, key=lambda x: x['nama'])
        
        self.progress.set(0.8)
        self.update_after_table()
        self.progress.set(1.0)
        self.status_label.configure(text="Data berhasil diurutkan")
        self.root.after(100, lambda: self.progress.set(0))
        
    def run_search(self):
        # Validasi: semua field harus terisi
        if not self.data:
            self.show_error("Generate data terlebih dahulu")
            return
            
        if not self.search_var.get():
            self.show_error("Pilih metode searching terlebih dahulu")
            return
            
        if not self.mode_var.get():
            self.show_error("Pilih mode pencarian terlebih dahulu")
            return
            
        target = self.search_entry.get().strip()
        if not target:
            self.show_error("Masukkan nama yang ingin dicari")
            return
        
        # Validasi worker count untuk mode paralel
        if self.mode_var.get() == "Paralel":
            worker_str = self.worker_count.get().strip()
            if not worker_str:
                self.show_error("Masukkan jumlah worker untuk mode paralel")
                return
            try:
                if int(worker_str) < 1:
                    self.show_error("Jumlah worker harus lebih dari 0")
                    return
            except ValueError:
                self.show_error("Jumlah worker harus angka")
                return
        
        # Update results title
        self.results_label.configure(text=f"Hasil Pencarian - {target}")
        
        # Run in separate thread to avoid GUI freeze
        thread = threading.Thread(target=self._perform_search, args=(target,))
        thread.daemon = True
        thread.start()
        
    def _perform_search(self, target):
        self.status_label.configure(text="Running search...")
        self.progress.set(0.2)
        
        mode = self.mode_var.get()
        
        if mode == "Serial":
            # SERIAL SEARCH dengan logging
            print(f"\n🐢 MODE SERIAL (1 Thread)")
            print("=" * 50)
            
            start_time = time.time()

            if self.search_var.get() == "Binary Search" and self.sorted_data:
                print(f"🔍 Menggunakan BINARY SEARCH pada {len(self.sorted_data)} data terurut")
                names = [emp['nama'] for emp in self.sorted_data]
                serial_results, _ = binary_search(names, target)
                self.search_results = [self.sorted_data[i] for i in serial_results]
            else:
                print(f"🔍 Menggunakan LINEAR SEARCH pada {len(self.data)} data")
                names = [emp['nama'] for emp in self.data]
                serial_results, _ = linear_search(names, target)
                self.search_results = [self.data[i] for i in serial_results]

            search_time = time.time() - start_time
            worker_results = None
            
            print(f"✅ Total hasil serial: {len(self.search_results)} data")
            print(f"⏱️ Waktu serial: {search_time:.6f} detik")

        else:
            # PARALLEL SEARCH
            try:
                num_workers = int(self.worker_count.get())
                if num_workers < 1:
                    num_workers = 1
                elif num_workers > 8:
                    num_workers = 8
            except:
                num_workers = 2
            
            start_time = time.time()
            simulator = ParallelSimulator()
            
            if self.sorted_data and self.search_var.get() == "Binary Search":
                names = [emp['nama'] for emp in self.sorted_data]
                parallel_indices, search_time, worker_results = simulator.parallel_search(
                    names, target, 'binary', num_workers
                )
                self.search_results = [self.sorted_data[i] for i in parallel_indices]
            else:
                names = [emp['nama'] for emp in self.data]
                parallel_indices, search_time, worker_results = simulator.parallel_search(
                    names, target, 'linear', num_workers
                )
                self.search_results = [self.data[i] for i in parallel_indices]
        
        self.progress.set(0.9)
        
        # Update GUI in main thread
        self.root.after(0, lambda: self._update_results(search_time, worker_results, mode))
        
    def _update_results(self, search_time, worker_results, mode):
        # Update results table
        self.update_results_table(mode)
        
        # PERBAIKAN: Tampilkan waktu dengan format yang lebih informatif
        if mode == "Paralel" and worker_results:
            # Hitung total waktu transfer untuk semua worker
            total_transfer_time = sum(worker['transfer_time'] for worker in worker_results)
            avg_transfer_time = total_transfer_time / len(worker_results)
            
            # Tampilkan waktu total + info transfer
            timing_text = f"{search_time:.6f} detik\n(Rata-rata transfer: {avg_transfer_time:.6f}s/worker)"
            self.time_label.configure(text=timing_text, text_color="#00b894")
        else:
            # Untuk serial, tampilkan waktu biasa
            self.time_label.configure(text=f"{search_time:.6f} detik", text_color="#3498db")
        
        # PERBAIKAN: Update worker info dengan waktu transfer
        if mode == "Paralel" and worker_results:
            # Tampilkan frame worker
            self.worker_frame.pack(fill="x", padx=10, pady=5)
            
            # Buat string info worker yang LEBIH DETAIL (termasuk waktu transfer)
            worker_info = ""
            for worker in worker_results:
                worker_info += f"W{worker['worker_id']}: {worker['data_size']} data ({worker['transfer_time']:.4f}s) | "
            
            # Hapus separator terakhir
            if worker_info.endswith(" | "):
                worker_info = worker_info[:-3]
                
            self.dist_label.configure(text=worker_info)
        else:
            # Sembunyikan frame worker jika serial
            self.worker_frame.pack_forget()
        
        self.status_label.configure(text=f"Pencarian {mode} selesai - {len(self.search_results)} data ditemukan")
        self.progress.set(0)

    def update_before_table(self):
        for item in self.before_tree.get_children():
            self.before_tree.delete(item)
            
        # Tampilkan pesan jika tidak ada data
        if not self.data:
            self.before_tree.insert("", "end", values=(
                "-", "Tidak ada data", "Generate data terlebih dahulu"
            ))
        else:
            for i, emp in enumerate(self.data[:100]):
                self.before_tree.insert("", "end", values=(i+1, emp['nip'], emp['nama']))
            
            if len(self.data) > 100:
                self.before_tree.insert("", "end", values=(
                    "...", f"Total: {len(self.data)}", f"Menampilkan 100 sample"
                ))
            
    def update_after_table(self):
        for item in self.after_tree.get_children():
            self.after_tree.delete(item)
            
        # Tampilkan pesan jika tidak ada data
        if not self.sorted_data:
            self.after_tree.insert("", "end", values=(
                "-", "Tidak ada data", "Urutkan data terlebih dahulu"
            ))
        else:
            for i, emp in enumerate(self.sorted_data[:100]):
                self.after_tree.insert("", "end", values=(i+1, emp['nip'], emp['nama']))
            
            if len(self.sorted_data) > 100:
                self.after_tree.insert("", "end", values=(
                    "...", f"Total: {len(self.sorted_data)}", f"Menampilkan 100 sample"
                ))
            
    def update_results_table(self, mode):
        for item in self.results_tree.get_children():
            self.results_tree.delete(item)
            
        # Tampilkan pesan jika tidak ada hasil
        if not self.search_results:
            self.results_tree.insert("", "end", values=(
                "-", "Tidak ada hasil", "Data tidak ditemukan", ""
            ))
        else:
            for i, emp in enumerate(self.search_results):
                self.results_tree.insert("", "end", values=(i+1, emp['nip'], emp['nama'], mode))
   
            if self.search_results:
                self.results_tree.insert("", "end", values=(
                    "=== TOTAL ===", f"{len(self.search_results)}", "data ditemukan", ""
                ))
            
    def show_error(self, message):
        tk.messagebox.showerror("Error", message)
        
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = SearchingApp()
    app.run()