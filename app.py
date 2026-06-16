from flask import Flask, render_template, Request

app = Flask(__name__)

from flask import Flask, render_template, request

app = Flask(__name__)


from flask import Flask, render_template, request

app = Flask(__name__)

# --- TEMPATKAN FUNGSI HITUNG_BMI, HITUNG_HIDRASI, & HITUNG_KALORI KAMU DI SINI ---

# 1. Halaman Utama (Menu 3 Tombol)
@app.route('/')
def halaman_utama():
    return render_template('index.html')


# 2. Halaman Kalkulator BMI
@app.route('/bmi', methods=['GET', 'POST'])
def proses_bmi():
    if request.method == 'POST':
        # Mengambil angka yang diketik pengguna di web
        berat = float(request.form['berat'])
        tinggi = float(request.form['tinggi'])
        
        # Menghitung menggunakan fungsi BMI
        hasil_bmi, status_bmi = hitung_bmi(berat, tinggi)
        
        # KODE BARU (Lempar hasil ke halaman khusus)
        return render_template('bmi_hasil.html', bmi=hasil_bmi, status=status_bmi)
    
    # Jika baru pertama kali buka halaman (GET)
    return render_template('bmi_input.html')


# 3. Halaman Pengukur Hidrasi
@app.route('/hidrasi', methods=['GET', 'POST'])
def proses_hidrasi():
    if request.method == 'POST':
        # Mengambil data berat badan dari form hidrasi
        berat = float(request.form['berat_hidrasi'])
        
        # Menghitung kebutuhan air
        hasil_liter = hitung_hidrasi(berat)
        
        # UBAH DI SINI: Kirim hasil ke hidrasi.html
        return render_template('hidrasi_hasil.html', hidrasi=hasil_liter)
    
    # Jika baru pertama kali buka halaman (GET)
    return render_template('hidrasi_input.html')


# 4. Halaman Pengukur Kalori
@app.route('/kalori', methods=['GET', 'POST'])
def proses_kalori():
    if request.method == 'POST':
        # Mengambil semua data yang diperlukan untuk kalori
        berat = float(request.form['berat_kalori'])
        tinggi = float(request.form['tinggi_kalori'])
        usia = int(request.form['usia'])
        jenis_kelamin = request.form['jenis_kelamin']
        
        # Menghitung kebutuhan kalori harian
        hasil_kalori = hitung_kalori(berat, tinggi, usia, jenis_kelamin)
        
        # UBAH DI SINI: Kirim hasil ke kalori.html
        return render_template('kalori_hasil.html', kalori=hasil_kalori)
    
    # Jika baru pertama kali buka halaman (GET)
    return render_template('kalori_input.html')


def hitung_bmi(berat, tinggi_cm):
    tinggi_meter = tinggi_cm / 100
    bmi = berat / (tinggi_meter ** 2)
    
    # Menentukan kategori berdasarkan hasil BMI
    if bmi < 18.5:
        status = "Kurus (Kurang berat badan)"
    elif 18.5 <= bmi < 25:
        status = "Normal (Ideal)"
    elif 25 <= bmi < 30:
        status = "Kelebihan berat badan"
    else:
        status = "Obesitas"
        
    return round(bmi, 1), status

def hitung_hidrasi(berat):
    # Kebutuhan air dalam mililiter (ml)
    kebutuhan_ml = berat * 30 
    # Mengubah ke Liter agar lebih mudah dibaca
    kebutuhan_liter = kebutuhan_ml / 1000 
    return kebutuhan_liter

def hitung_kalori(berat, tinggi, usia, jenis_kelamin):
    if jenis_kelamin == 'pria':
        bmr = (10 * berat) + (6.25 * tinggi) - (5 * usia) + 5
    else:
        bmr = (10 * berat) + (6.25 * tinggi) - (5 * usia) - 161
    return round(bmr)

if __name__ == '__main__':
    app.run(debug=True)