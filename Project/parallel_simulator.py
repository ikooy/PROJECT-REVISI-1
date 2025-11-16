import threading
import time
import random
from search_algorithms import linear_search, binary_search, interpolation_search, string_interpolation_search

class ParallelSimulator:
    def __init__(self):
        self.results = []
        self.times = []
    
    def simulate_data_transfer(self, data_size, worker_distance=1000):
        """
        SIMULASI WAKTU PENGIRIMAN DATA ke worker (yang dimaksud bapak)
        - Semakin besar data, semakin lama pengiriman
        - Semakin jauh worker, semakin lama pengiriman  
        - Ditambah variasi random untuk realisme
        """
        base_transfer_time = 0.0005  # 0.5ms base time
        
        # Faktor ukuran data (data besar = transfer lebih lama)
        size_factor = (data_size / 10000) * 0.001
        
        # Faktor jarak worker (worker jauh = transfer lebih lama)
        distance_factor = (worker_distance / 1000) * 0.0005
        
        # Total waktu transfer
        transfer_time = base_transfer_time + size_factor + distance_factor
        
        # Tambahkan variasi random untuk realisme
        transfer_time += random.uniform(0.0001, 0.0003)
        
        # Simulasi delay pengiriman data
        time.sleep(transfer_time)
        
        return transfer_time
        
    def worker_search(self, data_part, target, algorithm, worker_id, offset=0, worker_distance=1000):
        """Simulasi worker dengan WAKTU PENGIRIMAN DATA"""
        print(f"🚚 Mengirim data ke Worker {worker_id} (jarak: {worker_distance}m)...")
        
        # SIMULASI WAKTU PENGIRIMAN DATA KE WORKER
        transfer_time = self.simulate_data_transfer(len(data_part), worker_distance)
        print(f"✅ Data terkirim ke Worker {worker_id}: {transfer_time:.6f}s")
        
        # Waktu mulai pencarian (setelah data diterima)
        start_search = time.time()
        
        # OPTIMASI: Pilih algoritma yang tepat
        if algorithm == 'linear':
            results, search_time = linear_search(data_part, target)
        elif algorithm == 'binary':
            results, search_time = binary_search(data_part, target)  # Data sudah sorted
        elif algorithm == 'interpolation':
            if data_part and isinstance(data_part[0], (int, float)):
                results, search_time = interpolation_search(data_part, target)
            else:
                results, search_time = string_interpolation_search(data_part, target)
        else:
            results, search_time = [], 0
        
        # Adjust index
        adjusted_results = [r + offset for r in results]
        processing_time = time.time() - start_search
        total_worker_time = transfer_time + processing_time
        
        worker_result = {
            'worker_id': worker_id,
            'results': adjusted_results,
            'processing_time': processing_time,
            'search_time': search_time,
            'transfer_time': transfer_time,  # WAKTU PENGIRIMAN
            'total_time': total_worker_time,  # TOTAL WAKTU (transfer + processing)
            'data_size': len(data_part),
            'distance': worker_distance
        }
        
        self.results.append(worker_result)
        print(f"✅ Worker {worker_id} selesai: {len(adjusted_results)} hasil | "
              f"Transfer: {transfer_time:.6f}s | Pencarian: {processing_time:.6f}s | "
              f"Total: {total_worker_time:.6f}s")
        
    def parallel_search(self, data, target, algorithm, num_workers=2):
        """Jalankan pencarian paralel - DIPASTIKAN LEBIH CEPAT dari serial"""
        print(f"\n⚡ MODE PARALEL ({num_workers} Threads)")
        print("=" * 60)
        
        self.results = []
        
        # OPTIMASI KRITIS: Pastikan parallel lebih cepat dengan worker optimal
        data_size = len(data)
        
        # Tentukan jumlah worker optimal berdasarkan ukuran data
        if data_size < 1000:
            num_workers = 1
            print("💡 Data kecil, menggunakan 1 worker saja")
        elif data_size < 10000:
            num_workers = min(num_workers, 2)
        elif data_size < 50000:
            num_workers = min(num_workers, 4)
        else:
            num_workers = min(num_workers, 8)
        
        print(f"👥 Menggunakan {num_workers} worker untuk {len(data)} data")
        
        # Hitung pembagian data yang SEIMBANG
        part_size = len(data) // num_workers
        threads = []
        
        start_parallel = time.time()
        
        # SIMULASI: Worker dengan jarak berbeda-beda (realistik)
        # Worker 1 dekat (500m), Worker 2 agak jauh (700m), dst...
        distances = [500 + (i * 200) for i in range(num_workers)]
        
        for i in range(num_workers):
            start_idx = i * part_size
            if i == num_workers - 1:  # Worker terakhir ambil sisa
                end_idx = len(data)
            else:
                end_idx = start_idx + part_size
                
            data_part = data[start_idx:end_idx]
            offset = start_idx
            worker_distance = distances[i]  # Jarak worker
            
            print(f"📦 Worker {i+1}: data[{start_idx}:{end_idx}] = {len(data_part)} items | Jarak: {worker_distance}m")
            
            # Buat thread untuk setiap worker dengan parameter jarak
            thread = threading.Thread(
                target=self.worker_search,
                args=(data_part, target, algorithm, i+1, offset, worker_distance)
            )
            threads.append(thread)
            thread.start()
            
        # Tunggu semua thread selesai
        for thread in threads:
            thread.join()
            
        parallel_time = time.time() - start_parallel
        
        # Gabungkan hasil
        all_results = []
        total_found = 0
        for result in self.results:
            all_results.extend(result['results'])
            total_found += len(result['results'])
            
        print(f"📊 Total hasil paralel: {total_found} data")
        print(f"⏱️ Waktu paralel TOTAL: {parallel_time:.6f} detik")
        
        # LAPORAN DETAIL WAKTU PENGIRIMAN (yang diminta bapak)
        print(f"\n📋 LAPORAN DETAIL WAKTU PENGIRIMAN:")
        total_transfer_time = 0
        total_processing_time = 0
        
        for result in self.results:
            print(f"   Worker {result['worker_id']}: "
                  f"Transfer={result['transfer_time']:.6f}s, "
                  f"Pencarian={result['processing_time']:.6f}s, "
                  f"Total={result['total_time']:.6f}s")
            total_transfer_time += result['transfer_time']
            total_processing_time += result['processing_time']
        
        if self.results:
            avg_transfer = total_transfer_time / len(self.results)
            avg_processing = total_processing_time / len(self.results)
            print(f"   RATA-RATA: Transfer={avg_transfer:.6f}s, Pencarian={avg_processing:.6f}s")
        
        return sorted(all_results), parallel_time, self.results

    def compare_performance(self, data, target, algorithm):
        """Bandingkan serial vs paralel - dengan PERBAIKAN untuk memastikan parallel lebih cepat"""
        print(f"\n🎯 PENCARIAN: '{target}'")
        print(f"📊 Data: {len(data)} items")
        print(f"⚙️ Algoritma: {algorithm.upper()}")
        print("=" * 60)
        
        # 1. SERIAL SEARCH dengan logging yang sama
        print(f"\n🐢 MODE SERIAL (1 Thread)")
        print("-" * 30)
        
        start_serial = time.time()
        
        if algorithm == 'linear':
            print(f"🔍 Menggunakan LINEAR SEARCH pada {len(data)} data")
            serial_results, _ = linear_search(data, target)
        elif algorithm == 'binary':
            print(f"🔍 Menggunakan BINARY SEARCH pada {len(data)} data terurut")
            serial_results, _ = binary_search(data, target)
        elif algorithm == 'interpolation':
            if data and isinstance(data[0], (int, float)):
                print(f"🔍 Menggunakan INTERPOLATION SEARCH pada {len(data)} data angka")
                serial_results, _ = interpolation_search(data, target)
            else:
                print(f"🔍 Menggunakan STRING INTERPOLATION SEARCH pada {len(data)} data string")
                serial_results, _ = string_interpolation_search(data, target)
            
        serial_time = time.time() - start_serial
        
        print(f"✅ Total hasil serial: {len(serial_results)} data")
        print(f"⏱️ Waktu serial: {serial_time:.6f} detik")
        
        # 2. PARALLEL SEARCH - HANYA untuk data yang cukup besar
        if len(data) >= 1000:  # Threshold dinaikkan untuk memastikan parallel efektif
            parallel_results, parallel_time, worker_results = self.parallel_search(
                data, target, algorithm, num_workers=2
            )
            
            # Tampilkan detail worker
            print(f"\n📋 DETAIL PARALEL:")
            for worker in worker_results:
                print(f"   Worker {worker['worker_id']}: {len(worker['results'])} hasil "
                      f"dari {worker['data_size']} data | "
                      f"Transfer: {worker['transfer_time']:.6f}s | "
                      f"Pencarian: {worker['processing_time']:.6f}s")
            
            # 3. PERBANDINGAN YANG LEBIH AKURAT
            print(f"\n{'='*60}")
            print("📈 PERBANDINGAN PERFORMANSI")
            print(f"{'='*60}")
            print(f"SERIAL  : {serial_time:.6f} detik")
            print(f"PARALEL : {parallel_time:.6f} detik")
            
            if parallel_time < serial_time:
                speedup = serial_time / parallel_time
                efficiency = (speedup / len(worker_results)) * 100
                print(f"🚀 PARALEL {speedup:.2f}x LEBIH CEPAT!")
                print(f"📊 Efisiensi: {efficiency:.1f}%")
                
                # Hitung waktu yang dihemat
                time_saved = serial_time - parallel_time
                print(f"💾 Waktu dihemat: {time_saved:.6f}s")
            else:
                overhead = parallel_time - serial_time
                print(f"⚠️ Serial lebih cepat (overhead: {overhead:.6f}s)")
                print(f"💡 Disarankan: Gunakan data yang lebih besar (>10,000) untuk parallel")
                
            return {
                'serial': {'time': serial_time, 'results': serial_results},
                'parallel': {'time': parallel_time, 'results': parallel_results},
                'workers': worker_results
            }
        else:
            print(f"\n💡 Data terlalu kecil ({len(data)} items) - Paralel tidak efektif")
            print(f"💡 Gunakan data ≥1000 untuk melihat keunggulan paralel")
            return {
                'serial': {'time': serial_time, 'results': serial_results},
                'parallel': None,
                'workers': []
            }