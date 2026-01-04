def solve_knapsack():
    print("=== IMPLEMENTASI 0/1 KNAPSACK DP ===")
    
    # --- 1. DATA INPUT (Sesuai Soal) ---
    items = ["Tenda", "Sleeping Bag", "Logistik Makanan", "Kompor Portabel", 
             "Air Galon Mini", "Jaket Tebal", "Panci Nesting", "Set Penerangan", 
             "Power Station", "Sepatu Cadangan"]
    weights = [4, 2, 5, 1, 3, 2, 1, 2, 4, 3] 
    profits = [90, 50, 80, 25, 40, 60, 20, 70, 45, 30]
    capacity = 25
    n = len(items)

    # --- 2. ALGORITMA DYNAMIC PROGRAMMING ---
    K = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

    for i in range(n + 1):
        for w in range(capacity + 1):
            if i == 0 or w == 0:
                K[i][w] = 0
            elif weights[i-1] <= w:
                K[i][w] = max(profits[i-1] + K[i-1][w-weights[i-1]], K[i-1][w])
            else:
                K[i][w] = K[i-1][w]

    # --- 3. BACKTRACKING (Cari Barang Terpilih) ---
    w = capacity
    selected_items = []
    total_weight = 0
    
    for i in range(n, 0, -1):
        if K[i][w] != K[i-1][w]:
            item_idx = i - 1
            selected_items.append(items[item_idx])
            total_weight += weights[item_idx]
            w -= weights[item_idx]

    # --- 4. OUTPUT (Wajib Tampil di Screenshot) ---
    max_profit = K[n][capacity]
    
    print("\n--- HASIL AKHIR ---")
    print(f"1. Nilai Maksimum (Profit) : {max_profit}")      # Item Wajib 1
    print(f"2. Total Berat             : {total_weight} kg") # Item Wajib 2
    print("3. Daftar Item Terpilih    :")                   # Item Wajib 3
    for item in reversed(selected_items):
        print(f"   - {item}")

if __name__ == "__main__":
    solve_knapsack()