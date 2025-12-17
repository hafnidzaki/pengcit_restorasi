import cv2
import numpy as np
import os

# --- KONFIGURASI ---
folder_input = "2_Noisy"
folder_output = "3_Filtered"

if not os.path.exists(folder_output):
    os.makedirs(folder_output)

# --- FILTER 2D MANUAL ---
def apply_filter_2d(channel, mode='mean', window_size=3):
    h, w = channel.shape
    output = np.zeros((h, w), dtype=np.uint8)
    pad = window_size // 2

    padded = np.pad(channel, pad, mode='reflect')

    for i in range(h):
        for j in range(w):
            window = padded[i:i+window_size, j:j+window_size]
            flat = window.flatten()

            if mode == 'mean':
                val = np.mean(flat)
            elif mode == 'median':
                val = np.median(flat)
            elif mode == 'min':
                val = np.min(flat)
            elif mode == 'max':
                val = np.max(flat)

            output[i, j] = int(val)

    return output

# --- WRAPPER WARNA/GRAY ---
def universal_filter_engine(image, mode):
    if len(image.shape) == 3:
        b, g, r = cv2.split(image)

        b2 = apply_filter_2d(b, mode)
        g2 = apply_filter_2d(g, mode)
        r2 = apply_filter_2d(r, mode)

        return cv2.merge((b2, g2, r2))

    else:
        return apply_filter_2d(image, mode)

# --- EKSEKUSI ---
def run_fase3():
    files = sorted(os.listdir(folder_input))
    files = [f for f in files if f.lower().endswith(('.jpg', '.jpeg', '.png'))]

    print(f"=== FASE 3 START: Memproses {len(files)} Gambar ===\n")

    for idx, nama_file in enumerate(files):
        path_in = os.path.join(folder_input, nama_file)
        img = cv2.imread(path_in, -1)
        if img is None:
            continue

        print(f"[{idx+1}/{len(files)}] Memproses: {nama_file}")

        for mode in ['mean', 'median', 'min', 'max']:
            out_name = f"{mode.capitalize()}_{nama_file}"
            out_path = os.path.join(folder_output, out_name)

            result = universal_filter_engine(img, mode)
            cv2.imwrite(out_path, result)

    print("\n=== FASE 3 SELESAI ===")
    print(f"Semua file tersimpan di folder '{folder_output}'")

if __name__ == "__main__":
    run_fase3()
