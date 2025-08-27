import streamlit as st

# Judul Aplikasi
st.title("🔢 Aplikasi Multifungsi dengan Streamlit")
st.subheader("Tugas Trial Pemanfaatan Streamlit")
st.markdown("---")

# Menu Navigasi
menu = st.sidebar.radio(
    "Pilih Fitur:",
    ["Kalkulator", "Konversi Suhu", "Deret Fibonacci"]
)

# ================================
# 1. KALKULATOR SEDERHANA
# ================================
if menu == "Kalkulator":
    st.header("🧮 Kalkulator Sederhana")
    st.write("Masukkan dua angka dan pilih operatornya:")

    # Input angka
    num1 = st.number_input("Masukkan Angka Pertama", value=0.0)
    num2 = st.number_input("Masukkan Angka Kedua", value=0.0)

    # Pilih operator
    operator = st.selectbox("Pilih Operator", ["+", "-", "×", "÷"])

    # Tombol hitung
    if st.button("Hitung"):
        try:
            if operator == "+":
                result = num1 + num2
            elif operator == "-":
                result = num1 - num2
            elif operator == "×":
                result = num1 * num2
            elif operator == "÷":
                if num2 != 0:
                    result = num1 / num2
                else:
                    st.error("❌ Tidak bisa dibagi dengan nol!")
                    result = None

            if result is not None:
                st.success(f"Hasil: {result}")
        except Exception as e:
            st.error(f"Terjadi kesalahan: {e}")

# ================================
# 2. KONVERSI SUHU
# ================================
elif menu == "Konversi Suhu":
    st.header("🌡️ Konversi Suhu")
    st.write("Masukkan nilai suhu dan pilih satuan awal:")

    # Input suhu dan pilih satuan
    nilai = st.number_input("Masukkan Nilai Suhu", value=0.0)
    satuan_awal = st.selectbox("Satuan Awal", ["Celcius", "Reamur", "Fahrenheit"])
    satuan_tujuan = st.selectbox("Konversi ke", ["Celcius", "Reamur", "Fahrenheit"])

    # Tombol konversi
    if st.button("Konversi"):
        hasil = 0.0

        try:
            # Ubah semua ke Celcius dulu
            if satuan_awal == "Celcius":
                celcius = nilai
            elif satuan_awal == "Reamur":
                celcius = nilai * 5/4
            else:  # Fahrenheit
                celcius = (nilai - 32) * 5/9

            # Konversi ke satuan tujuan
            if satuan_tujuan == "Celcius":
                hasil = celcius
            elif satuan_tujuan == "Reamur":
                hasil = celcius * 4/5
            elif satuan_tujuan == "Fahrenheit":
                hasil = celcius * 9/5 + 32

            st.success(f"Hasil Konversi: {hasil:.2f} {satuan_tujuan}")
        except Exception as e:
            st.error(f"Terjadi kesalahan: {e}")

# ================================
# 3. DERET FIBONACCI
# ================================
elif menu == "Deret Fibonacci":
    st.header("🔁 Deret Fibonacci")
    st.write("Masukkan nilai n untuk menampilkan n bilangan Fibonacci:")

    n = st.number_input("Masukkan nilai n", min_value=1, step=1)

    def fibonacci(n):
        fib_series = [0, 1]
        for i in range(2, n):
            fib_series.append(fib_series[i-1] + fib_series[i-2])
        return fib_series[:n]

    # Tombol generate
    if st.button("Tampilkan Fibonacci"):
        deret = fibonacci(int(n))
        st.success(f"Deret Fibonacci ({n} bilangan):")
        st.write(deret)
