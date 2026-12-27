import streamlit as st
import os
from mesin import Mesin,PDF

st.set_page_config(page_title='KTI Assistant · UINAM',page_icon='📗')
st.markdown("""<style>
.block-container {padding-top:3.6rem}
h1 {letter-spacing:-1.5px}
[data-testid="stSidebar"] h2 {letter-spacing:-1px}
.stButton button {border-radius:12px; min-height:46px}
[data-testid="stChatMessage"] {padding:16px;border-radius:15px}
</style>""",unsafe_allow_html=True)

@st.cache_resource
def build():
    return Mesin()

try:
    m=build()
except ValueError as err:
    st.error(str(err))
    st.stop()
history=st.session_state.setdefault('history',[])
with st.sidebar:
    st.header('KTI Assistant')
    st.caption('UIN Alauddin Makassar  /  MK55')
    if st.button('＋  Percakapan baru',type='primary',use_container_width=True):
        history.clear()
        st.rerun()
    st.divider()
    st.markdown('**Pedoman KTI 2023**')
    st.caption('Bab I–VI  ·  Halaman cetak 1–58\n\nLampiran tidak diindeks.')
    st.download_button('Unduh pedoman lengkap',PDF.read_bytes(),'Pedoman-KTI.pdf','application/pdf',use_container_width=True)
    st.divider()
    ready=bool(os.getenv('GEMINI_API_KEY') and os.getenv('GEMINI_MODEL'))
    online=st.toggle('Gunakan Gemini',disabled=not ready)
    st.caption('Pertanyaan dan teks rujukan dikirim ke Google. Hindari data pribadi.' if online else 'Mode lokal aktif. Jawaban berasal dari ringkasan dan petikan pedoman.')
    st.caption('Riwayat hanya tersimpan selama sesi ini. Setiap pertanyaan diproses terpisah.')
st.caption('PEDOMAN AKADEMIK    /    EDISI 2023')
st.title('Tanya pedoman KTI')
st.write('Ajukan satu pertanyaan, lalu cocokkan jawabannya dengan halaman sumber.')
q=None
if not history:
    st.divider()
    st.markdown('**Coba pertanyaan berikut**')
    for sample in ['Berapa margin untuk teks Latin?', 'Apa isi bab 1 skripsi?', 'Berapa minimal halaman skripsi?', 'Bagaimana menulis kutipan langsung lebih dari tiga baris?']:
        if st.button(sample,use_container_width=True):
            q=sample
typed=st.chat_input('Ketik pertanyaan tentang skripsi atau KTI…',max_chars=400)
if q or typed:
    with st.spinner('Mencari halaman yang sesuai…'):
        history.append((q or typed,*m.ask(q or typed,online)))
        del history[:-20]
    st.rerun()
for question,msg,p,source,mode in history:
    with st.chat_message('user'):
        st.text(question)
    with st.chat_message('assistant'):
        st.caption(mode)
        st.markdown(msg)
        if p:
            with st.expander(f'Lihat sumber  ·  Halaman cetak {p-11}  /  PDF {p}'):
                st.text(source)
