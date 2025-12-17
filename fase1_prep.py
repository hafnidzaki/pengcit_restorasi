import cv2
import os

# --- KONFIGURASI ---
folder_input = "."              # gunakan folder saat ini
folder_output = "1_Grayscale"   # folder output

# Buat folder output jika belum ada
if not os.path.exists(folder_output):
    os.makedirs(folder_output)
    print(f"[Info] Membuat folder: {folder_output}")

# --- FUNGSI KONVERSI GRAYSCALE ---
def proses_grayscale(nama_file, nama_output):
    path_asli = os.path.join(folder_input, nama_file)

    # Baca gambar
    img = cv2.imread(path_asli)

    if img is None:
        print(f"[Error] Tidak dapat membaca file: {nama_file}")
        return

    # Konversi ke grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Simpan hasil
    path_simpan = os.path.join(folder_output, nama_output)
    cv2.imwrite(path_simpan, gray)

    print(f"[Sukses] {nama_file} → {path_simpan}")


# --- EKSEKUSI ---
print("=== MULAI FASE 1: KONVERSI GRAYSCALE ===")

# Gunakan nama file yang sesuai dengan folder kamu
proses_grayscale("pemandangan.JPG", "gray_landscape.jpg")
proses_grayscale("melet.JPG", "gray_portrait.jpg")

print("=== SELESAI FASE 1 ===")
