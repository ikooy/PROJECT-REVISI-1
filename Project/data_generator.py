import random

def generate_employee_data(count):
    """Generate data karyawan dengan distribusi nama yang lebih merata"""
    first_names = ['Linda', 'Amir', 'Dimas', 'Raina', 'Dewi', 'Rita', 'Yusi',
                  'Mira', 'Shinta', 'Budi', 'Sari', 'Ahmad', 'Putri', 'Rizki',
                  'Santi', 'Tono', 'Umi', 'Wati', 'Yudi', 'Zahra', 'Fajar',
                  'Gita', 'Hadi', 'Indra', 'Joko', 'Kartika', 'Lina', 'Maya', 'Nina']
    
    last_names = ['Santoso', 'Wati', 'Hidayat', 'Puspita', 'Kurniawan', 'Sari',
                 'Pratama', 'Wijaya', 'Nasution', 'Halim', 'Lesmana', 'Siregar',
                 'Gunawan', 'Permata', 'Saputra', 'Kusuma', 'Setiawan', 'Tanaka']
    
    employees = []
    
    # Nama-nama yang akan disebar merata untuk testing
    common_names = ['Linda', 'Amir', 'Dimas', 'Raina', 'Dewi', 'Rita']
    
    for i in range(count):
        # NIP format: 5 digit unique
        nip = 10000 + i
        
        # PERBAIKAN: Sebar nama common secara merata di seluruh data
        # Setiap 200 data, gunakan nama common untuk distribusi merata
        if i % 200 == 0:
            nama = random.choice(common_names)
        else:
            # Random name untuk lainnya
            first_name = random.choice(first_names)
            last_name = random.choice(last_names)
            nama = f"{first_name} {last_name}"  # PERBAIKAN: tambahkan spasi
        
        employees.append({
            'nip': nip,
            'nama': nama
        })
        
    return employees

def get_name_variations():
    """Return list of name variations for the search dropdown"""
    return ['Linda', 'Amir', 'Dimas', 'Raina', 'Dewi', 'Rita', 'Budi Santoso', 'Sari Wati']

# Test the generator
if __name__ == "__main__":
    data = generate_employee_data(100)
    for emp in data[:10]:
        print(f"NIP: {emp['nip']}, Nama: {emp['nama']}")