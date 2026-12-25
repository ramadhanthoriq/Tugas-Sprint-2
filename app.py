import streamlit as st
import core

# Tetap menggunakan kontrak fungsi dari core.py (Separation of Concerns)
FUNGSI_UTAMA = getattr(core, "rekap_laporan", None)

st.set_page_config(
    page_title="Rekap Laporan Organisasi / UKM",
    page_icon="📋",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS untuk tampilan modern, dark-mode friendly, & rapi
st.markdown(
    """
    <style>
        /* Latar & tipografi halus */
        .block-container {
            padding-top: 2rem;
            padding-bottom: 3rem;
            max-width: 1050px;
        }
        /* Header card dengan aksen gradien */
        .hero-card {
            background: linear-gradient(135deg, rgba(59, 130, 246, 0.16), rgba(139, 92, 246, 0.14));
            border: 1px solid rgba(148, 163, 184, 0.25);
            border-radius: 16px;
            padding: 1.5rem 1.8rem;
            margin-bottom: 1.5rem;
        }
        .hero-title {
            font-size: 1.9rem;
            font-weight: 700;
            margin: 0 0 0.4rem 0;
            letter-spacing: -0.02em;
        }
        .hero-subtitle {
            font-size: 0.96rem;
            opacity: 0.85;
            margin: 0;
            line-height: 1.5;
        }
        /* Card ringkasan hasil */
        .result-card {
            background: rgba(30, 41, 59, 0.55);
            border: 1px solid rgba(148, 163, 184, 0.22);
            border-radius: 14px;
            padding: 1.15rem 1.35rem;
            height: 100%;
            margin-bottom: 0.8rem;
            transition: transform 0.15s ease, border-color 0.15s ease;
        }
        .result-card:hover {
            border-color: rgba(96, 165, 250, 0.55);
            transform: translateY(-2px);
        }
        .card-label {
            font-size: 0.78rem;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            opacity: 0.7;
            margin-bottom: 0.45rem;
            font-weight: 600;
        }
        .card-value {
            font-size: 1.15rem;
            font-weight: 600;
            line-height: 1.45;
            margin: 0;
        }
        /* Badge status kendala */
        .badge-warning {
            display: inline-block;
            padding: 0.28rem 0.75rem;
            border-radius: 999px;
            background: rgba(245, 158, 11, 0.18);
            color: #fbbf24;
            border: 1px solid rgba(245, 158, 11, 0.45);
            font-weight: 600;
            font-size: 0.92rem;
        }
        .badge-ok {
            display: inline-block;
            padding: 0.28rem 0.75rem;
            border-radius: 999px;
            background: rgba(16, 185, 129, 0.18);
            color: #34d399;
            border: 1px solid rgba(16, 185, 129, 0.45);
            font-weight: 600;
            font-size: 0.92rem;
        }
        /* Tombol utama */
        .stButton > button[kind="primary"] {
            border-radius: 10px;
            padding: 0.55rem 1.4rem;
            font-weight: 600;
            border: none;
            background: linear-gradient(90deg, #3b82f6, #6366f1);
            transition: opacity 0.2s ease, transform 0.15s ease;
        }
        .stButton > button[kind="primary"]:hover {
            opacity: 0.92;
            transform: translateY(-1px);
        }
        /* Text area */
        .stTextArea textarea {
            border-radius: 12px;
            border: 1px solid rgba(148, 163, 184, 0.28);
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# Callback untuk membersihkan form & mengisi contoh kasus uji sebelum widget dirender ulang
def bersihkan_form():
    st.session_state.pop("hasil_terakhir", None)
    st.session_state["input_laporan"] = ""

def isi_kasus_normal():
    st.session_state["input_laporan"] = (
        "Laporan Divisi Acara Seminar Nasional: Pendaftaran peserta sudah "
        "mencapai 180 dari target 200 orang dan ruangan aula sudah dikonfirmasi. "
        "Kendala saat ini vendor konsumsi belum mengirim konfirmasi menu final. "
        "Mohon pengurus inti segera menindaklanjuti negosiasi dengan pihak "
        "katering sebelum hari Jumat."
    )

def isi_kasus_parsial():
    st.session_state["input_laporan"] = (
        "Update dari Divisi Publikasi dan Dokumentasi untuk kegiatan Malam "
        "Keakraban: Desain poster utama dan pamflet media sosial sudah selesai "
        "100% dan mulai dipublikasikan hari ini."
    )

def isi_kasus_ekstrem():
    st.session_state["input_laporan"] = "Halo min, rapat nanti jadi?"

# Sidebar petunjuk & tombol contoh cepat
with st.sidebar:
    st.markdown("### 🧭 Petunjuk Penggunaan")
    st.markdown(
        """
        - Masukkan **satu laporan kegiatan** per analisis.
        - Hindari menempelkan data pribadi sensitif atau kredensial.
        - Jika status kendala bernilai **Ada**, wajib verifikasi pengurus inti.
        """
    )
    st.divider()
    st.markdown("### ⚡ Uji Cepat (Sprint 1)")
    st.button(
        "📌 Kasus Normal (Lengkap)",
        use_container_width=True,
        on_click=isi_kasus_normal,
    )
    st.button(
        "📝 Kasus Parsial (Tanpa Kendala)",
        use_container_width=True,
        on_click=isi_kasus_parsial,
    )
    st.button(
        "❓ Kasus Ekstrem (Singkat/Ambigu)",
        use_container_width=True,
        on_click=isi_kasus_ekstrem,
    )

# Hero Header
st.markdown(
    """
    <div class="hero-card">
        <p class="hero-title">📋 Rekap Laporan Organisasi / UKM</p>
        <p class="hero-subtitle">
            Tempelkan teks laporan kegiatan divisi atau UKM. Sistem otomatis merangkum
            <strong>kegiatan/divisi</strong>, <strong>progres utama</strong>, <strong>status kendala</strong>,
            dan <strong>tindak lanjut</strong> dalam format yang mudah dibaca pengurus.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Input Area
laporan = st.text_area(
    "Teks Laporan Kegiatan",
    height=155,
    placeholder="Contoh: Divisi Humas telah mempublikasikan poster acara, progres 90%, tidak ada kendala...",
    key="input_laporan",
)

col_btn, col_clear, col_space = st.columns([1.4, 1, 3.6])
with col_btn:
    submit = st.button("✨ Rekap Laporan", type="primary", use_container_width=True)
with col_clear:
    st.button(
        "🗑️ Bersihkan",
        use_container_width=True,
        on_click=bersihkan_form,
    )

if submit:
    if not laporan.strip():
        st.warning("Teks laporan tidak boleh kosong. Silakan isi laporan terlebih dahulu.")
    elif FUNGSI_UTAMA is None:
        st.error(
            "Fungsi 'rekap_laporan' belum ditemukan di core.py. "
            "Silakan periksa kembali definisi fungsi di core.py."
        )
    else:
        with st.spinner("Sedang menganalisis laporan dengan AI... mohon tunggu."):
            try:
                hasil = FUNGSI_UTAMA(laporan)
                st.session_state["hasil_terakhir"] = hasil
            except Exception:
                st.error("Koneksi ke AI gagal atau respons tidak valid. Silakan coba lagi.")
                st.stop()

# Rendering Output Ramah Awam dengan Kartu & Badge
if "hasil_terakhir" in st.session_state:
    hasil = st.session_state["hasil_terakhir"]
    st.markdown("---")
    st.markdown("### 📊 Ringkasan Eksekutif")

    if isinstance(hasil, dict):
        kegiatan = hasil.get("kegiatan_divisi") or "Tidak Diketahui"
        progres = hasil.get("progres_utama") or "Tidak Diketahui"
        kendala = hasil.get("status_kendala") or "Tidak Diketahui"
        tindak_lanjut = hasil.get("tindak_lanjut") or "Tidak Diketahui"

        is_kendala = "ada" in str(kendala).lower() and "tidak" not in str(kendala).lower()
        badge_html = (
            f'<span class="badge-warning">⚠️ {kendala}</span>'
            if is_kendala
            else f'<span class="badge-ok">✅ {kendala}</span>'
        )

        # Baris 1: Kegiatan/Divisi & Status Kendala
        c1, c2 = st.columns([1.4, 1])
        with c1:
            st.markdown(
                f"""
                <div class="result-card">
                    <div class="card-label">Kegiatan / Divisi</div>
                    <p class="card-value">{kegiatan}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with c2:
            st.markdown(
                f"""
                <div class="result-card">
                    <div class="card-label">Status Kendala</div>
                    <div style="margin-top: 0.25rem;">{badge_html}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        # Baris 2: Progres Utama & Tindak Lanjut
        c3, c4 = st.columns(2)
        with c3:
            st.markdown(
                f"""
                <div class="result-card">
                    <div class="card-label">Progres Utama</div>
                    <p class="card-value">{progres}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with c4:
            st.markdown(
                f"""
                <div class="result-card">
                    <div class="card-label">Tindak Lanjut</div>
                    <p class="card-value">{tindak_lanjut}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

        # Pengingat Human-in-the-Loop (HITL)
        if is_kendala:
            st.info(
                "**Perhatian Pengurus Inti:** Status kendala terdeteksi **Ada**. "
                "Harap lakukan verifikasi dan koordinasi sebelum mengambil keputusan."
            )

        with st.expander("🔍 Lihat data teknis (JSON)"):
            st.json(hasil)
    else:
        st.write(hasil)
