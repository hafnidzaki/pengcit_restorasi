import cv2
import numpy as np
import os
import random

# --- KONFIGURASI ---
# Kita ambil source dari 2 tempat: Folder root (Warna) & Folder Grayscale
folder_grayscale = "1_Grayscale"
folder_output = "2_Noisy"

if not os.path.exists(folder_output):
    os.makedirs(folder_output)

# --- FUNGSI NOISE (REVISI SUPPORT WARNA) ---

def add_salt_pepper(image, prob):
    output = np.copy(image)
    
    # Cek apakah gambar berwarna (3 channel) atau grayscale (2 channel)
    if len(image.shape) == 2: # Grayscale
        h, w = image.shape
        channels = 1
    else: # Berwarna (RGB)
        h, w, channels = image.shape
    
    num_noise = int(prob * h * w)
    
    for i in range(num_noise):
        y = random.randint(0, h-1)
        x = random.randint(0, w-1)
        
        # Tentukan warna noise (Putih vs Hitam)
        type_noise = random.random()
        
        if channels == 1: # Untuk Grayscale
            output[y, x] = 255 if type_noise > 0.5 else 0
        else: # Untuk Berwarna
            # Putih=[255,255,255], Hitam=[0,0,0]
            output[y, x] = [255, 255, 255] if type_noise > 0.5 else [0, 0, 0]
            
    return output

def add_gaussian(image, mean, sigma):
    output = np.copy(image)
    # Generate noise sesuai ukuran gambar (support color/gray otomatis)
    gauss = np.random.normal(mean, sigma, output.shape)
    noisy = output + gauss
    noisy = np.clip(noisy, 0, 255)
    return noisy.astype(np.uint8)

# --- PROSES ---

def proses_noise_universal(path_file, nama_file, tag_warna):
    # Baca gambar sesuai aslinya (Flags -1 artinya baca alpha/color apa adanya)
    img = cv2.imread(path_file, -1)
    
    if img is None:
        print(f"[Skip] Gagal baca {nama_file}")
        return

    # Resize agar proses filtering nanti TIDAK TERLALU LAMA
    # Kita kecilkan jadi lebar 500px (proporsional)
    scale_percent = 500 / img.shape[1]
    dim = (500, int(img.shape[0] * scale_percent))
    img = cv2.resize(img, dim, interpolation=cv2.INTER_AREA)

    print(f"Merusak ({tag_warna}): {nama_file}...")

    # 1. Salt & Pepper
    cv2.imwrite(os.path.join(folder_output, f"SP_Low_{tag_warna}_{nama_file}"), add_salt_pepper(img, 0.02))
    cv2.imwrite(os.path.join(folder_output, f"SP_High_{tag_warna}_{nama_file}"), add_salt_pepper(img, 0.10))

    # 2. Gaussian
    cv2.imwrite(os.path.join(folder_output, f"Gauss_Low_{tag_warna}_{nama_file}"), add_gaussian(img, 0, 10))
    cv2.imwrite(os.path.join(folder_output, f"Gauss_High_{tag_warna}_{nama_file}"), add_gaussian(img, 0, 40))

# --- EKSEKUSI UTAMA ---
print("=== MULAI FASE 2 (REVISI 16 GAMBAR) ===")

# 1. Ambil Gambar Warna (Asli) dari folder luar
file_warna = ["pemandangan.JPG", "melet.JPG"] 
for f in file_warna:
    if os.path.exists(f):
        proses_noise_universal(f, f, "Color")

# 2. Ambil Gambar Grayscale dari folder 1_Grayscale
if os.path.exists(folder_grayscale):
    file_gray = os.listdir(folder_grayscale)
    for f in file_gray:
        if f.endswith((".jpg", ".png")):
            path = os.path.join(folder_grayscale, f)
            # Nama file di folder gray sudah ada prefix "gray_", jadi tag_warna kita kosongin aja
            proses_noise_universal(path, f, "Gray")

print(f"=== SELESAI. Cek folder '{folder_output}' (Harusnya ada 16 file) ===")