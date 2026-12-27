
import os
import time
import streamlit as st

from mesin import Mesin, PDF


# ==================================================
# 1. KONFIGURASI HALAMAN
# ==================================================

st.set_page_config(
    page_title="KTI Assistant · UINAM",
    page_icon="📗",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# 2. DESAIN ANTARMUKA
# ==================================================

st.markdown("""
<style>

.block-container {
    max-width: 1000px;
    padding-top: 3rem;
    padding-bottom: 3rem;
}

h1 {
    letter-spacing: -1.5px;
}

[data-testid="stSidebar"] h2 {
    letter-spacing: -1px;
}

.stButton button {
    border-radius: 12px;
    min-height: 44px;
}

[data-testid="stChatMessage"] {
    padding: 18px;
    border-radius: 15px;
    margin-bottom: 12px;
}

[data-testid="stChatInput"] {
    border-radius: 15px;
}

.response-info {
    border-left: 4px solid #07836B;
    background: rgba(7, 131, 107, 0.08);
    padding: 12px 16px;
    border-radius: 8px;
    margin-top: 12px;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 3. INISIALISASI MESIN RAG
# ==================================================

@st.cache_resource
def build():
    return Mesin()


try:
    m = build()

except Exception:
    st.error(
        "Sistem gagal memuat basis pengetahuan KTI. "
        "Silakan muat ulang aplikasi."
    )
    st.stop()


# ==================================================
# 4. SESSION STATE
# ==================================================

if "history" not in st.session_state:
    st.session_state.history = []

history = st.session_state.history


# ==================================================
# 5. SIDEBAR
# ==================================================

with st.sidebar:

    st.header("📗 KTI Assistant")

    st.caption(
        "UIN Alauddin Makassar | MK55 | V2.0"
    )

    if st.button(
        "＋ Percakapan Baru",
        type="primary",
        use_container_width=True
    ):
        history.clear()
        st.rerun()

    st.divider()

    # Riwayat percakapan

    st.subheader("💬 Riwayat Obrolan")

    if history:

        for i, item in enumerate(reversed(history), 1):

            question = item[0]

            short_question = (
                question[:45] + "..."
                if len(question) > 45
                else question
            )

            st.caption(f"{i}. {short_question}")

    else:
        st.caption("Belum ada percakapan.")

    st.divider()

    # Basis pengetahuan

    st.subheader("📚 Basis Pengetahuan")

    st.markdown("**Pedoman KTI 2023**")

    st.caption(
        "Bab I–VI | Halaman cetak 1–58\n\n"
        "Lampiran tidak diindeks."
    )

    st.download_button(
        "⬇ Unduh Pedoman Lengkap",
        PDF.read_bytes(),
        "Pedoman-KTI.pdf",
        "application/pdf",
        use_container_width=True
    )

    st.divider()

    # Pengaturan AI

    st.subheader("⚙️ Pengaturan AI")

    ready = bool(
        os.getenv("GEMINI_API_KEY")
        and os.getenv("GEMINI_MODEL")
    )

    online = st.toggle(
        "Gunakan Gemini AI",
        value=ready,
        disabled=not ready
    )

    if ready:
        st.success("Konfigurasi Gemini tersedia")
    else:
        st.warning("Konfigurasi Gemini belum tersedia")

    if online:
        st.caption("Mode AI generatif aktif.")
    else:
        st.caption("Mode pencarian lokal aktif.")

    st.divider()

    # Statistik

    st.subheader("📊 Statistik Sesi")

    st.metric(
        "Jumlah Pertanyaan",
        len(history)
    )

    st.divider()

    # Etika dan privasi

    st.subheader("🛡️ Batasan Etika AI")

    st.caption(
        "KTI Assistant memberikan informasi akademik "
        "berdasarkan basis pengetahuan Pedoman KTI. "
        "Pengguna tetap perlu memeriksa sumber asli."
    )

    if online:
        st.caption(
            "Pertanyaan dan teks rujukan dikirim ke "
            "Google Gemini. Hindari memasukkan data pribadi."
        )

    st.caption(
        "Riwayat tersimpan selama sesi berlangsung. "
        "Setiap pertanyaan diproses secara terpisah."
    )


# ==================================================
# 6. HALAMAN UTAMA
# ==================================================

st.caption(
    "ASISTEN AKADEMIK AI / PEDOMAN KTI 2023"
)

st.title("KTI Assistant")

st.markdown(
    "Asisten akademik berbasis kecerdasan buatan "
    "untuk membantu memahami Pedoman Penulisan "
    "Karya Tulis Ilmiah UIN Alauddin Makassar."
)

st.caption(
    "Retrieval-Augmented Generation (RAG) "
    "· Google Gemini · Referensi Dokumen"
)

st.divider()


# ==================================================
# 7. CONTOH PERTANYAAN
# ==================================================

q = None

if not history:

    st.subheader("👋 Selamat Datang")

    st.write(
        "Silakan ajukan pertanyaan mengenai skripsi, "
        "sistematika penulisan, kutipan, daftar pustaka, "
        "dan ketentuan karya tulis ilmiah."
    )

    st.markdown("**Contoh pertanyaan:**")

    samples = [
        "Jelaskan sistematika penulisan skripsi.",
        "Apa ketentuan margin untuk teks Latin?",
        "Jelaskan isi Bab I skripsi secara lengkap.",
        "Bagaimana aturan penulisan kutipan langsung?"
    ]

    col1, col2 = st.columns(2)

    for i, sample in enumerate(samples):

        with col1 if i % 2 == 0 else col2:

            if st.button(
                sample,
                key=f"sample_{i}",
                use_container_width=True
            ):
                q = sample


# ==================================================
# 8. INPUT PENGGUNA
# ==================================================

typed = st.chat_input(
    "Tanyakan sesuatu tentang skripsi atau KTI...",
    max_chars=1000
)

question = q or typed


# ==================================================
# 9. PEMROSESAN AI DAN ERROR HANDLING
# ==================================================

if question:

    start_time = time.perf_counter()

    try:

        with st.spinner(
            "AI sedang mencari referensi dan "
            "menganalisis pertanyaan..."
        ):

            result = m.ask(question, online)

            elapsed = (
                time.perf_counter() - start_time
            )

            history.append(
                (question, *result, elapsed)
            )

    except Exception:

        elapsed = (
            time.perf_counter() - start_time
        )

        history.append((
            question,
            "Layanan mengalami gangguan sementara. "
            "Silakan coba kembali atau gunakan mode lokal.",
            None,
            "",
            "Error Handling",
            elapsed
        ))

    # Batasi riwayat maksimal 20 pertanyaan

    del history[:-20]

    st.rerun()


# ==================================================
# 10. TAMPILKAN HASIL PERCAKAPAN
# ==================================================

for item in history:

    # Mendukung riwayat dari versi sebelumnya

    if len(item) == 6:

        question, msg, p, source, mode, elapsed = item

    else:

        question, msg, p, source, mode = item
        elapsed = None

    # Pesan pengguna

    with st.chat_message("user"):

        st.text(question)

    # Jawaban AI

    with st.chat_message("assistant", avatar="📗"):

        st.caption(f"KTI Assistant | {mode}")

        if mode == "Error Handling":
            st.warning(msg)
        else:
            st.markdown(msg)

        # Sumber referensi

        if p:

            with st.expander(
                f"📚 Lihat sumber | "
                f"Halaman cetak {p - 11} / PDF {p}"
            ):

                st.text(source)

        # Informasi waktu respons

        if elapsed is not None:

            st.caption(
                f"⏱ Waktu pemrosesan: {elapsed:.2f} detik"
            )

        st.divider()
