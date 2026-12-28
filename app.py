import hashlib
import os
import traceback
from pathlib import Path
import time
import streamlit as st
from mesin import Mesin, PDF

st.set_page_config(page_title='KTI Assistant · UINAM', page_icon='📗', layout='wide')
st.markdown('''<style>
.block-container {max-width: 1050px; padding-top: 3rem}
[data-testid="stChatMessage"] {padding: 16px; border-radius: 15px}
.stButton button {border-radius: 12px}
</style>''', unsafe_allow_html=True)

def log_error(stage, exc):
    # Record stack locations only. Never log questions, credentials or API payloads.
    frames = traceback.extract_tb(exc.__traceback__)
    locations = ' > '.join(f'{Path(f.filename).name}:{f.lineno} {f.name}' for f in frames)
    print(f'{stage}: {type(exc).__name__} {locations}', flush=True)


@st.cache_resource(max_entries=2)
def build(engine_version):
    # The version is part of Streamlit's cache key even when this factory is unchanged.
    return Mesin()


try:
    root = Path(__file__).resolve().parent
    version = hashlib.sha256((root / 'mesin.py').read_bytes()).hexdigest()
    m = build(version)
    if not isinstance(m, Mesin) or not callable(getattr(m, 'ask_full', None)) or not hasattr(m, 'mat'):
        build.clear(version)
        m = build(version)
except Exception as exc:
    log_error('Init', exc)
    st.error('Basis pengetahuan gagal dimuat. Periksa log aplikasi.')
    st.stop()

history = st.session_state.setdefault('history_v3', [])
with st.sidebar:
    st.header('📗 KTI Assistant')
    st.caption('UIN Alauddin Makassar · MK55 · V3.1.1')
    if st.button('＋ Percakapan baru', type='primary', use_container_width=True):
        history.clear()
        st.rerun()
    st.subheader('Riwayat obrolan')
    for item in reversed(history):
        st.caption(item['question'][:65])
    st.divider()
    st.subheader('Basis pengetahuan')
    st.caption('Pedoman KTI 2023 · Bab I–VI · Halaman cetak 1–58')
    st.download_button('Unduh pedoman lengkap', PDF.read_bytes(), 'Pedoman-KTI.pdf', 'application/pdf')
    st.divider()
    st.subheader('Pengaturan RAG')
    top_k = st.slider('Maksimum halaman konteks (Top-K)', 1, 5, 3)
    ready = bool(os.getenv('GEMINI_API_KEY') and os.getenv('GEMINI_MODEL'))
    online = st.toggle('Gunakan Gemini AI', value=ready, disabled=not ready)
    st.caption('Konfigurasi Gemini tersedia' if ready else 'Konfigurasi Gemini belum tersedia')
    followup = st.toggle('Gunakan konteks pertanyaan sebelumnya', value=True)
    st.metric('Jumlah pertanyaan tersimpan', len(history))
    st.caption('Pertanyaan dan petikan pedoman dikirim ke Google saat mode AI aktif. Hindari data pribadi. Riwayat hanya tersimpan selama sesi.')

st.title('KTI Assistant')
st.write('Asisten akademik untuk memahami Pedoman KTI UIN Alauddin Makassar.')
st.caption('RAG · Google Gemini · Referensi multi-halaman')
q = None
if not history:
    for sample in ['Jelaskan isi Bab I skripsi secara lengkap.', 'Bagaimana aturan kutipan langsung? Berikan tabel perbandingan.', 'Berapa margin teks Latin?']:
        if st.button(sample, use_container_width=True):
            q = sample
q = q or st.chat_input('Tanyakan sesuatu tentang skripsi atau KTI…', max_chars=1000)
if q:
    start = time.perf_counter()
    previous = history[-1]['question'] if history and followup else ''
    with st.spinner('Mencari sumber dan menyusun jawaban…'):
        try:
            msg, p, source, mode, sources = m.ask_full(q, online, top_k, previous)
        except Exception as exc:
            log_error('Processing', exc)
            msg, mode, sources = 'Silakan coba lagi. Jika masih gagal, sertakan kode ' + type(exc).__name__ + ' saat melapor.', 'Error', []
    history.append(dict(question=q, msg=msg, mode=mode, sources=sources, elapsed=time.perf_counter()-start))
    del history[:-20]
    st.rerun()
for item in history:
    with st.chat_message('user'):
        st.text(item['question'])
    with st.chat_message('assistant', avatar='📗'):
        st.caption('KTI Assistant | ' + item['mode'])
        if item['mode'] == 'Error':
            st.warning('Terjadi kesalahan internal saat memproses pertanyaan.')
        elif 'fallback' in item['mode']:
            st.warning('Layanan AI tidak berhasil memberikan jawaban generatif.')
        st.markdown(item['msg'])
        if item['sources']:
            st.caption(f"Halaman konteks ditemukan: {len(item['sources'])}")
            for page, text in item['sources']:
                with st.expander(f'Sumber konteks · Halaman cetak {page-11} / PDF {page}'):
                    st.text(text)
        st.caption(f"Waktu pemrosesan: {item['elapsed']:.2f} detik")
