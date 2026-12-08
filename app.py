from datetime import timedelta

import streamlit as st

from validasi import FIELDS, PROVINCES, validate


st.set_page_config(page_title="Prediksi Karhutla")
st.title("Prediksi Karhutla")
st.caption("Form prototipe • Aktivitas hotspot tujuh hari ke depan")

with st.form("observations"):
    province = st.selectbox("Provinsi", PROVINCES)
    day = st.date_input("Tanggal data terakhir")
    st.markdown("#### Cuaca dan riwayat hotspot")
    st.write("Isi data hingga akhir tanggal yang dipilih. Isi 0 jika nilainya memang nol.")
    values = {}
    for key, label, step in FIELDS:
        values[key] = st.number_input(label, value=None, step=step, key=key)
    submitted = st.form_submit_button("Prediksi", type="primary")

if submitted:
    errors = validate(values)
    if errors:
        for error in errors:
            st.error(error)
    else:
        start = day + timedelta(days=1)
        end = day + timedelta(days=7)
        st.success("Input lolos pengecekan.")
        st.write(f"{province} · {start:%d/%m/%Y} sampai {end:%d/%m/%Y}")
        st.info("Model belum tersedia. Kelas risiko akan muncul setelah model dipasang.")

with st.expander("Cara membaca hasil setelah model dipasang"):
    st.write("Kelas menunjukkan perkiraan aktivitas hotspot relatif terhadap riwayat provinsi.")
    st.markdown(
        "- **Rendah** · Lanjutkan pemantauan rutin.\n"
        "- **Sedang** · Periksa pembaruan cuaca dan hotspot resmi.\n"
        "- **Tinggi** · Prioritaskan verifikasi bersama petugas berwenang."
    )
