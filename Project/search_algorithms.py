import time

def linear_search(data, target):
    start = time.time()
    results = []
    print(f"🔍 LINEAR SEARCH: Mencari '{target}' dalam {len(data)} data")
    
    for i, item in enumerate(data):
        if item == target:
            results.append(i)
    
    end = time.time()
    search_time = end - start
    print(f"✅ LINEAR SEARCH selesai: {len(results)} hasil ({search_time:.6f}s)")
    return results, search_time

def binary_search(data, target):
    start = time.time()
    results = []
    print(f"🔍 BINARY SEARCH: Mencari '{target}' dalam {len(data)} data")
    
    low, high = 0, len(data) - 1

    while low <= high:
        mid = (low + high) // 2
        if data[mid] == target:
            results.append(mid)
            # Cari duplikat
            left = mid - 1
            while left >= 0 and data[left] == target:
                results.append(left)
                left -= 1
            right = mid + 1
            while right < len(data) and data[right] == target:
                results.append(right)
                right += 1
            break
        elif data[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    end = time.time()
    search_time = end - start
    print(f"✅ BINARY SEARCH selesai: {len(results)} hasil ({search_time:.6f}s)")
    return sorted(results), search_time

def interpolation_search(data, target):
    """
    Interpolation Search - HANYA UNTUK ANGKA!
    """
    start = time.time()
    results = []
    low, high = 0, len(data) - 1
    
    print(f"🔍 INTERPOLATION SEARCH: Mencari '{target}' dalam {len(data)} data")

    # Pastikan data adalah angka
    try:
        target_num = float(target)
    except:
        # Jika target bukan angka, return empty
        end = time.time()
        search_time = end - start
        print(f"❌ INTERPOLATION SEARCH gagal: target bukan angka ({search_time:.6f}s)")
        return [], search_time

    while low <= high and target_num >= float(data[low]) and target_num <= float(data[high]):
        if low == high:
            if float(data[low]) == target_num:
                results.append(low)
            break

        # Rumus interpolation untuk angka
        pos = low + int(((float(high) - float(low)) / (float(data[high]) - float(data[low]))) * (target_num - float(data[low])))
        pos = max(low, min(pos, high)) # Pastikan pos dalam range

        if float(data[pos]) == target_num:
            results.append(pos)
            # Cari duplikat
            left = pos - 1
            while left >= low and float(data[left]) == target_num:
                results.append(left)
                left -= 1
            right = pos + 1
            while right <= high and float(data[right]) == target_num:
                results.append(right)
                right += 1
            break
        elif float(data[pos]) < target_num:
            low = pos + 1
        else:
            high = pos - 1

    end = time.time()
    search_time = end - start
    print(f"✅ INTERPOLATION SEARCH selesai: {len(results)} hasil ({search_time:.6f}s)")
    return sorted(results), search_time

def string_interpolation_search(data, target):
    """ 
    Interpolation Search untuk string - menggunakan nilai ASCII
    """
    start = time.time()
    results = []
    low, high = 0, len(data) - 1
    
    print(f"🔍 STRING INTERPOLATION SEARCH: Mencari '{target}' dalam {len(data)} data")

    # Convert string ke nilai ASCII untuk perbandingan
    try:
        target_ascii = sum(ord(c) for c in target)
        low_ascii = sum(ord(c) for c in data[low]) if data else 0
        high_ascii = sum(ord(c) for c in data[high]) if data else 0
    except:
        end = time.time()
        search_time = end - start
        print(f"❌ STRING INTERPOLATION SEARCH gagal ({search_time:.6f}s)")
        return [], search_time

    while low <= high and target_ascii >= low_ascii and target_ascii <= high_ascii:
        if low == high:
            if data[low] == target:
                results.append(low)
            break

        # Interpolation untuk string berdasarkan ASCII
        if high_ascii == low_ascii:
            pos = low
        else:
            pos = low + int(((high - low) / (high_ascii - low_ascii)) * (target_ascii - low_ascii))

        pos = max(low, min(pos, high))  # Pastikan pos dalam range

        if data[pos] == target:
            results.append(pos)
            # Cari duplikat
            left = pos - 1
            while left >= low and data[left] == target:
                results.append(left)
                left -= 1
            right = pos + 1
            while right <= high and data[right] == target:
                results.append(right)
                right += 1
            break
        elif data[pos] < target:
            low = pos + 1
            if low <= high:
                low_ascii = sum(ord(c) for c in data[low])
        else:
            high = pos - 1
            if high >= low:
                high_ascii = sum(ord(c) for c in data[high])

    end = time.time()
    search_time = end - start
    print(f"✅ STRING INTERPOLATION SEARCH selesai: {len(results)} hasil ({search_time:.6f}s)")
    return sorted(results), search_time