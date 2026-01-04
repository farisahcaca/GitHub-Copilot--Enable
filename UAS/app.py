import streamlit as st
import cv2
import numpy as np
import matplotlib.pyplot as plt
import io
import zipfile

# --- KONFIGURASI HALAMAN ---
st.set_page_config(
    page_title="YAPP - Edge Detection",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CSS CUSTOM: TEMA BLACK & PINK (IMPROVED) ---
st.markdown("""
    <style>
    /* Background Utama dengan Gradient Halus */
    .stApp {
        background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 50%, #0a0a0a 100%);
        color: #ffffff;
    }
    
    /* Sidebar Modern */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0d0d0d 0%, #1a1a1a 100%);
        border-right: 2px solid #ff149333;
    }
    
    [data-testid="stSidebar"] > div:first-child {
        padding-top: 1rem;
    }

    /* --- TYPOGRAPHY (YAPP STYLE) --- */
    .yapp-title {
        font-family: 'Segoe UI', sans-serif;
        font-weight: 900;
        font-size: 3rem;
        text-align: center;
        background: linear-gradient(135deg, #ff00cc, #ff69b4, #ff1493);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0px;
        animation: glow 2s ease-in-out infinite alternate;
    }
    
    @keyframes glow {
        from { filter: drop-shadow(0 0 5px #ff149355); }
        to { filter: drop-shadow(0 0 15px #ff1493aa); }
    }
    
    .subtitle {
        text-align: center;
        color: #ff69b4;
        font-size: 1em;
        letter-spacing: 3px;
        margin-bottom: 20px;
        font-family: 'Segoe UI', sans-serif;
        text-transform: uppercase;
    }

    /* Override Header Streamlit */
    h1, h2, h3, [data-testid="stMarkdownContainer"] h1, [data-testid="stMarkdownContainer"] h2, [data-testid="stMarkdownContainer"] h3 {
        color: #ff1493 !important;
    }
    
    /* Text Paragraph */
    p, label, .stMarkdown {
        color: #e0e0e0 !important;
    }

    /* Styling Tombol (Neon Pink) */
    .stButton>button {
        width: 100%;
        border-radius: 8px;
        font-weight: 600;
        background: linear-gradient(135deg, #1a1a1a 0%, #2a2a2a 100%);
        color: #ff69b4;
        border: 1px solid #ff149366;
        transition: all 0.3s ease;
        text-transform: uppercase;
        letter-spacing: 1px;
        padding: 0.5rem 1rem;
    }
    .stButton>button:hover {
        background: linear-gradient(135deg, #ff1493 0%, #ff69b4 100%);
        color: #000;
        box-shadow: 0 0 20px #ff149366;
        transform: translateY(-2px);
    }

    /* Card Container */
    .result-card {
        background: linear-gradient(145deg, #1a1a1a 0%, #252525 100%);
        padding: 15px;
        border-radius: 15px;
        border: 1px solid #ff149333;
        box-shadow: 0 4px 20px rgba(255, 20, 147, 0.1);
        margin-bottom: 15px;
        transition: all 0.3s ease;
    }
    .result-card:hover {
        border-color: #ff1493;
        box-shadow: 0 6px 25px rgba(255, 20, 147, 0.2);
    }

    /* Styling Card Penjelasan (Dark Mode) */
    .explain-card {
        background: linear-gradient(145deg, #1a1a1a 0%, #222222 100%);
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #ff149344;
        box-shadow: 0 4px 15px rgba(255, 20, 147, 0.15);
        height: 100%;
        margin-bottom: 10px;
        transition: all 0.3s ease;
    }
    .explain-card:hover {
        transform: translateY(-3px);
        border-color: #ff69b4;
        box-shadow: 0 8px 25px rgba(255, 20, 147, 0.25);
    }
    .explain-title {
        font-weight: bold;
        color: #ff69b4;
        font-size: 1em;
        margin-bottom: 8px;
        border-bottom: 1px solid #ff149333;
        padding-bottom: 5px;
        display: inline-block;
    }
    .explain-text {
        color: #bbbbbb;
        font-size: 0.85em;
        line-height: 1.5;
    }
    
    /* Info Box Styling */
    .stAlert {
        background-color: #1a1a1a;
        color: #ff69b4;
        border: 1px solid #ff69b4;
        border-radius: 8px;
    }
    
    /* Upload Box Styling */
    [data-testid="stFileUploader"] {
        border: 2px dashed #ff149366;
        border-radius: 12px;
        padding: 10px;
        background: #0d0d0d;
        transition: all 0.3s ease;
    }
    [data-testid="stFileUploader"]:hover {
        border-color: #ff1493;
        background: #151515;
    }
    
    /* Tabs Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: #0d0d0d;
        border-radius: 10px;
        padding: 5px;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: transparent;
        border-radius: 8px;
        color: #ff69b4;
        padding: 8px 16px;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #ff1493 0%, #ff69b4 100%);
        color: #000 !important;
    }
    
    /* Slider Styling */
    .stSlider > div > div {
        background-color: #ff149333;
    }
    .stSlider > div > div > div {
        background-color: #ff1493;
    }
    
    /* Metric Cards */
    .metric-card {
        background: linear-gradient(145deg, #1a1a1a, #222);
        padding: 12px 15px;
        border-radius: 10px;
        border-left: 3px solid #ff1493;
        margin: 5px 0;
    }
    .metric-label {
        color: #888;
        font-size: 0.75em;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    .metric-value {
        color: #ff69b4;
        font-size: 1.1em;
        font-weight: bold;
    }
    
    /* Section Headers */
    .section-header {
        color: #ff69b4;
        font-size: 1.1em;
        font-weight: 600;
        margin: 15px 0 10px 0;
        padding-bottom: 5px;
        border-bottom: 1px solid #ff149333;
    }
    
    /* Hide Streamlit Branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    </style>
    """, unsafe_allow_html=True)

# --- FUNGSI PROSES CITRA ---

def canny_edge_detection(image, low_threshold, high_threshold):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (3,3), 0)
    edges = cv2.Canny(blur, low_threshold, high_threshold)
    return edges

def sobel_edge_detection(image):
    if len(image.shape) == 3:
        image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    edges_x = cv2.Sobel(image, cv2.CV_32F, 1, 0)
    edges_y = cv2.Sobel(image, cv2.CV_32F, 0, 1)
    magnitude = np.sqrt(np.power(edges_x, 2) + np.power(edges_y, 2))
    magnitude = cv2.normalize(magnitude, None, 0, 255, cv2.NORM_MINMAX, dtype=cv2.CV_8U)
    return magnitude

def prewitt_edge_detection(image):
    if len(image.shape) == 3:
        image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    kernel_x = np.array([[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]], dtype=np.float32)
    kernel_y = np.array([[-1, -1, -1], [0, 0, 0], [1, 1, 1]], dtype=np.float32)
    image = np.float32(image)
    grad_x = cv2.filter2D(image, -1, kernel_x)
    grad_y = cv2.filter2D(image, -1, kernel_y)
    magnitude = np.sqrt(np.power(grad_x, 2) + np.power(grad_y, 2))
    magnitude = cv2.normalize(magnitude, None, 0, 255, cv2.NORM_MINMAX, dtype=cv2.CV_8U)
    return magnitude

def roberts_edge_detection(image):
    if len(image.shape) == 3:
        image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    kernel_x = np.array([[1, 0], [0, -1]], dtype=np.float32)
    kernel_y = np.array([[0, 1], [-1, 0]], dtype=np.float32)
    image = np.float32(image)
    grad_x = cv2.filter2D(image, -1, kernel_x)
    grad_y = cv2.filter2D(image, -1, kernel_y)
    magnitude = np.sqrt(np.power(grad_x, 2) + np.power(grad_y, 2))
    magnitude = cv2.normalize(magnitude, None, 0, 255, cv2.NORM_MINMAX, dtype=cv2.CV_8U)
    return magnitude

def log_edge_detection(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5,5), 0)
    
    # Laplacian menghasilkan nilai negatif dan positif
    edges_raw = cv2.Laplacian(blur, cv2.CV_64F)
    
    # Untuk visualisasi dengan efek emboss/relief (seperti gambar)
    # Normalize dari -255 sampai 255 menjadi 0-255
    edges_vis = cv2.normalize(edges_raw, None, 0, 255, cv2.NORM_MINMAX, dtype=cv2.CV_8U)
    
    # Untuk save file (absolute value)
    edges_save = cv2.convertScaleAbs(edges_raw) 
    
    return edges_vis, edges_save 

# --- FUNGSI DOWNLOAD ZIP ---
def create_zip(images_dict):
    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zip_file:
        for name, img in images_dict.items():
            is_success, buffer = cv2.imencode(".png", img)
            if is_success:
                zip_file.writestr(f"{name}.png", buffer.tobytes())
    return zip_buffer.getvalue()

# --- HEADER APLIKASI ---
col_header1, col_header2, col_header3 = st.columns([1, 2, 1])
with col_header2:
    st.markdown('<h1 class="yapp-title">⚡ YAPP</h1>', unsafe_allow_html=True)
    st.markdown("<div class='subtitle'>Your Aesthetic Picture Processor</div>", unsafe_allow_html=True)

# --- SIDEBAR ---
with st.sidebar:
    st.markdown("""
    <div style='text-align: center; padding: 10px 0 20px 0;'>
        <span style='font-size: 2em;'>🎨</span>
        <h2 style='color: #ff1493; margin: 5px 0;'>Control Panel</h2>
    </div>
    """, unsafe_allow_html=True)
    
    # Upload Section
    st.markdown("<div class='section-header'>📤 Upload Image</div>", unsafe_allow_html=True)
    uploaded_file = st.file_uploader("", type=['jpg', 'jpeg', 'png', 'tif'], label_visibility="collapsed")
    
    # Edge Detection Method Selection
    st.markdown("<div class='section-header'>🔍 Edge Detection Method</div>", unsafe_allow_html=True)
    
    edge_methods = {
        "⚡ Canny": "canny",
        "🔲 Roberts": "roberts", 
        "📐 Prewitt": "prewitt",
        "🔳 Sobel": "sobel",
        "🔍 LoG (Laplacian of Gaussian)": "log"
    }
    
    selected_method = st.selectbox(
        "Pilih Metode",
        options=list(edge_methods.keys()),
        index=0,
        label_visibility="collapsed"
    )
    
    method_key = edge_methods[selected_method]
    
    # Parameter Section (hanya tampil untuk Canny)
    if method_key == "canny":
        st.markdown("<div class='section-header'>🎛️ Canny Parameters</div>", unsafe_allow_html=True)
        canny_min = st.slider("Low Threshold", 0, 255, 50, help="Minimum threshold untuk edge detection")
        canny_max = st.slider("High Threshold", 0, 255, 150, help="Maximum threshold untuk edge detection")
    else:
        canny_min = 50
        canny_max = 150
    
    # Info
    if uploaded_file:
        st.markdown("<div class='section-header'>📊 Image Info</div>", unsafe_allow_html=True)
        file_size = len(uploaded_file.getvalue()) / 1024
        st.markdown(f"""
        <div class='metric-card'>
            <div class='metric-label'>File Name</div>
            <div class='metric-value'>{uploaded_file.name[:20]}...</div>
        </div>
        <div class='metric-card'>
            <div class='metric-label'>File Size</div>
            <div class='metric-value'>{file_size:.1f} KB</div>
        </div>
        <div class='metric-card'>
            <div class='metric-label'>Method</div>
            <div class='metric-value'>{selected_method}</div>
        </div>
        """, unsafe_allow_html=True)

# --- MAIN LOGIC ---
if uploaded_file is not None:
    # 1. Baca File
    file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
    image = cv2.imdecode(file_bytes, 1)
    
    height, width = image.shape[:2]
    if width > 800:
        scale = 800 / width
        image = cv2.resize(image, None, fx=scale, fy=scale)
    
    # 2. Proses Citra
    with st.spinner("⚡ Processing your image..."):
        e_canny = canny_edge_detection(image, canny_min, canny_max)
        e_roberts = roberts_edge_detection(image)
        e_prewitt = prewitt_edge_detection(image)
        e_sobel = sobel_edge_detection(image)
        e_log_vis, e_log_save = log_edge_detection(image)

    # --- SECTION: ORIGINAL vs PROCESSED ---
    st.markdown("---")
    
    # Tabs untuk tampilan berbeda
    tab1, tab2, tab3 = st.tabs(["📸 Overview", "📊 Comparison Grid", "📥 Download"])
    
    # Tentukan gambar hasil berdasarkan metode yang dipilih
    method_names = {
        "canny": ("⚡ Canny Edge Detection", e_canny),
        "roberts": ("🔲 Roberts Edge Detection", e_roberts),
        "prewitt": ("📐 Prewitt Edge Detection", e_prewitt),
        "sobel": ("🔳 Sobel Edge Detection", e_sobel),
        "log": ("🔍 LoG Edge Detection", e_log_vis)
    }
    
    # Penjelasan singkat untuk setiap metode
    method_descriptions = {
        "canny": {
            "title": "Canny Edge Detection",
            "desc": "Algoritma multi-tahap yang menggunakan noise reduction, gradient finding, non-maximum suppression, dan hysteresis thresholding untuk mendeteksi tepi dengan akurasi tinggi.",
            "pros": "Akurasi tinggi, edge tipis dan bersih",
            "cons": "Memerlukan tuning threshold"
        },
        "roberts": {
            "title": "Roberts Cross Operator",
            "desc": "Operator diferensial diskrit yang menghitung gradien menggunakan kernel 2x2. Salah satu operator edge detection tertua dan paling sederhana.",
            "pros": "Cepat, sederhana",
            "cons": "Sensitif terhadap noise"
        },
        "prewitt": {
            "title": "Prewitt Operator", 
            "desc": "Menghitung aproksimasi gradien intensitas gambar menggunakan kernel 3x3. Efektif untuk mendeteksi tepi horizontal dan vertikal.",
            "pros": "Baik untuk tepi H/V",
            "cons": "Kurang akurat untuk tepi diagonal"
        },
        "sobel": {
            "title": "Sobel Operator",
            "desc": "Kombinasi Gaussian smoothing dan diferensiasi. Memberikan bobot lebih pada piksel yang lebih dekat dengan pusat kernel.",
            "pros": "Lebih robust terhadap noise",
            "cons": "Edge lebih tebal dari Canny"
        },
        "log": {
            "title": "Laplacian of Gaussian (LoG)",
            "desc": "Mendeteksi area perubahan cepat dengan mencari zero-crossing dari turunan kedua setelah smoothing dengan Gaussian.",
            "pros": "Deteksi tepi di semua arah",
            "cons": "Sensitif terhadap noise, double edge"
        }
    }
    
    selected_name, selected_edge = method_names[method_key]
    selected_desc = method_descriptions[method_key]
    
    with tab1:
        # Baris 1: Original, Edge Detection, Histogram
        col_orig, col_edge, col_hist = st.columns([1, 1, 1])
        
        with col_orig:
            st.markdown("""
            <div class='result-card'>
                <div class='section-header' style='margin-top:0;'>🖼️ Original Image</div>
            </div>
            """, unsafe_allow_html=True)
            st.image(cv2.cvtColor(image, cv2.COLOR_BGR2RGB), use_container_width=True)
        
        with col_edge:
            st.markdown(f"""
            <div class='result-card'>
                <div class='section-header' style='margin-top:0;'>{selected_name}</div>
            </div>
            """, unsafe_allow_html=True)
            st.image(selected_edge, use_container_width=True)
        
        with col_hist:
            st.markdown("""
            <div class='result-card'>
                <div class='section-header' style='margin-top:0;'>📊 Histogram</div>
            </div>
            """, unsafe_allow_html=True)
            
            # Buat histogram
            fig_hist, ax_hist = plt.subplots(figsize=(6, 4))
            fig_hist.patch.set_facecolor('#1a1a1a')
            ax_hist.set_facecolor('#1a1a1a')
            
            # Histogram untuk semua metode dengan format yang sama
            hist_edge = cv2.calcHist([selected_edge], [0], None, [256], [0, 256])
            ax_hist.fill_between(range(256), hist_edge.flatten(), alpha=0.7, color='#ff1493')
            ax_hist.plot(hist_edge, color='#ff69b4', linewidth=1.5)
            
            ax_hist.set_xlim([0, 256])
            ax_hist.set_xlabel('Intensity', color='#ff69b4', fontsize=9)
            ax_hist.set_ylabel('Frequency', color='#ff69b4', fontsize=9)
            
            # Tambahkan statistik mean untuk semua metode
            mean_val = np.mean(selected_edge)
            ax_hist.axvline(x=mean_val, color='#4ade80', linestyle='--', linewidth=1.5, 
                           label=f'Mean: {mean_val:.1f}')
            ax_hist.legend(loc='upper right', fontsize=8, facecolor='#1a1a1a', 
                          edgecolor='#ff149366', labelcolor='#aaa')
            
            ax_hist.tick_params(colors='#888888', labelsize=8)
            ax_hist.spines['bottom'].set_color('#333')
            ax_hist.spines['left'].set_color('#333')
            ax_hist.spines['top'].set_visible(False)
            ax_hist.spines['right'].set_visible(False)
            ax_hist.grid(True, alpha=0.2, color='#444', linestyle='--')
            
            plt.tight_layout()
            st.pyplot(fig_hist)
            plt.close(fig_hist)
            
            # Penjelasan Metode yang Dipilih (di bawah histogram)
            st.markdown(f"""
            <div class='explain-card' style='margin-top: 15px;'>
                <div class='explain-title'>📖 {selected_desc['title']}</div>
                <div class='explain-text' style='margin-bottom: 12px;'>{selected_desc['desc']}</div>
                <div style='display: flex; flex-direction: column; gap: 8px;'>
                    <div>
                        <span style='color: #4ade80; font-weight: 600; font-size: 0.85em;'>✅ Kelebihan:</span>
                        <span style='color: #aaa; font-size: 0.85em;'> {selected_desc['pros']}</span>
                    </div>
                    <div>
                        <span style='color: #f87171; font-weight: 600; font-size: 0.85em;'>⚠️ Kekurangan:</span>
                        <span style='color: #aaa; font-size: 0.85em;'> {selected_desc['cons']}</span>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

    with tab2:
        # --- VISUALISASI GRID ---
        fig = plt.figure(figsize=(16, 10))
        fig.patch.set_facecolor('#0a0a0a') 

        title_style = {'fontsize': 13, 'fontweight': 'bold', 'color': '#ff69b4', 'family': 'sans-serif'}

        # Original
        ax0 = plt.subplot(231)
        ax0.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
        ax0.set_title('Original', **title_style)
        ax0.axis('off')

        # Canny
        ax1 = plt.subplot(232)
        ax1.imshow(e_canny, cmap='magma')
        ax1.set_title(f'Canny (T: {canny_min}-{canny_max})', **title_style)
        ax1.axis('off')

        # Roberts
        ax2 = plt.subplot(233)
        ax2.imshow(e_roberts, cmap='gray')
        ax2.set_title('Roberts', **title_style)
        ax2.axis('off')

        # Prewitt
        ax3 = plt.subplot(234)
        ax3.imshow(e_prewitt, cmap='gray')
        ax3.set_title('Prewitt', **title_style)
        ax3.axis('off')

        # Sobel
        ax4 = plt.subplot(235)
        ax4.imshow(e_sobel, cmap='gray')
        ax4.set_title('Sobel', **title_style)
        ax4.axis('off')

        # LoG
        ax5 = plt.subplot(236)
        ax5.imshow(e_log_vis, cmap='gray')
        ax5.set_title('LoG', **title_style)
        ax5.axis('off')
        
        plt.tight_layout(pad=2.0)
        st.pyplot(fig)

    with tab3:
        # --- DOWNLOAD ---
        st.markdown("<br>", unsafe_allow_html=True)
        
        col_dl1, col_dl2, col_dl3 = st.columns([1, 2, 1])
        
        with col_dl2:
            st.markdown("""
            <div class='result-card' style='text-align: center;'>
                <div class='section-header' style='margin-top:0;'>📦 Download Options</div>
                <p style='color: #888; font-size: 0.9em;'>Choose your preferred download format</p>
            </div>
            """, unsafe_allow_html=True)
            
            buf = io.BytesIO()
            fig.savefig(buf, format="png", bbox_inches='tight', facecolor='#0a0a0a', dpi=150)
            buf.seek(0)
            
            col_btn1, col_btn2 = st.columns(2)
            
            with col_btn1:
                st.download_button(
                    label="🖼️ Download Plot (PNG)",
                    data=buf,
                    file_name="yapp_result.png",
                    mime="image/png",
                    use_container_width=True
                )

            images_to_zip = {
                "1_Original": image,
                "2_Canny": e_canny,
                "3_Roberts": e_roberts,
                "4_Prewitt": e_prewitt,
                "5_Sobel": e_sobel,
                "6_LoG": e_log_save
            }
            zip_data = create_zip(images_to_zip)
            
            with col_btn2:
                st.download_button(
                    label="📦 Download All (ZIP)",
                    data=zip_data,
                    file_name="yapp_files.zip",
                    mime="application/zip",
                    use_container_width=True
                )

    # --- PENJELASAN ---
    st.markdown("---")
    
    with st.expander("📝 **Methodology & Explanation**", expanded=False):
        row1_c1, row1_c2, row1_c3 = st.columns(3)
        
        with row1_c1:
            st.markdown("""
            <div class="explain-card">
                <div class="explain-title">⚡ Canny</div>
                <div class="explain-text">
                    Multi-stage algorithm: noise reduction, gradient finding, non-maximum suppression, and hysteresis thresholding.
                </div>
            </div>
            """, unsafe_allow_html=True)

        with row1_c2:
            st.markdown("""
            <div class="explain-card">
                <div class="explain-title">🔲 Roberts</div>
                <div class="explain-text">
                    Approximates gradient using discrete differentiation operators. Fast but noise-sensitive.
                </div>
            </div>
            """, unsafe_allow_html=True)
            
        with row1_c3:
            st.markdown("""
            <div class="explain-card">
                <div class="explain-title">📐 Prewitt</div>
                <div class="explain-text">
                    Computes gradient approximation of image intensity. Good for vertical/horizontal edges.
                </div>
            </div>
            """, unsafe_allow_html=True)

        row2_c1, row2_c2, row2_c3 = st.columns(3)
        
        with row2_c1:
            st.markdown("""
            <div class="explain-card">
                <div class="explain-title">🔳 Sobel</div>
                <div class="explain-text">
                    Combines Gaussian smoothing and differentiation. More robust to noise than Prewitt or Roberts.
                </div>
            </div>
            """, unsafe_allow_html=True)

        with row2_c2:
            st.markdown("""
            <div class="explain-card">
                <div class="explain-title">🔍 LoG</div>
                <div class="explain-text">
                    Laplacian of Gaussian. Detects rapid changes by finding zero crossings of second derivative.
                </div>
            </div>
            """, unsafe_allow_html=True)

        with row2_c3:
            st.empty() 

else:
    # Tampilan Awal (Welcome Screen)
    st.markdown("<br>", unsafe_allow_html=True)
    
    col_welcome1, col_welcome2, col_welcome3 = st.columns([1, 2, 1])
    
    with col_welcome2:
        st.markdown("""
        <div style='background: linear-gradient(145deg, #121212 0%, #1a1a2e 100%); 
                    padding: 50px 30px; 
                    border-radius: 20px; 
                    text-align: center; 
                    border: 2px solid #ff149344;
                    box-shadow: 0 10px 40px rgba(255, 20, 147, 0.15);'>
            <div style='font-size: 4em; margin-bottom: 15px;'>🎨</div>
            <h2 style='color: #ff69b4; margin-bottom: 15px; font-size: 1.8em;'>Ready to Process?</h2>
            <p style='color: #aaa; font-size: 1em; margin-bottom: 25px;'>
                Upload your image from the sidebar to start edge detection analysis
            </p>
            <div style='display: flex; justify-content: center; gap: 15px; flex-wrap: wrap;'>
                <span style='background: #ff149322; color: #ff69b4; padding: 8px 15px; border-radius: 20px; font-size: 0.85em;'>⚡ Canny</span>
                <span style='background: #ff149322; color: #ff69b4; padding: 8px 15px; border-radius: 20px; font-size: 0.85em;'>🔲 Roberts</span>
                <span style='background: #ff149322; color: #ff69b4; padding: 8px 15px; border-radius: 20px; font-size: 0.85em;'>📐 Prewitt</span>
                <span style='background: #ff149322; color: #ff69b4; padding: 8px 15px; border-radius: 20px; font-size: 0.85em;'>🔳 Sobel</span>
                <span style='background: #ff149322; color: #ff69b4; padding: 8px 15px; border-radius: 20px; font-size: 0.85em;'>🔍 LoG</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Quick Guide
        col_g1, col_g2, col_g3 = st.columns(3)
        
        with col_g1:
            st.markdown("""
            <div class='explain-card' style='text-align: center;'>
                <div style='font-size: 2em; margin-bottom: 10px;'>1️⃣</div>
                <div class='explain-title'>Upload</div>
                <div class='explain-text'>Upload gambar via sidebar (JPG, PNG, TIF)</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col_g2:
            st.markdown("""
            <div class='explain-card' style='text-align: center;'>
                <div style='font-size: 2em; margin-bottom: 10px;'>2️⃣</div>
                <div class='explain-title'>Adjust</div>
                <div class='explain-text'>Atur parameter Canny threshold</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col_g3:
            st.markdown("""
            <div class='explain-card' style='text-align: center;'>
                <div style='font-size: 2em; margin-bottom: 10px;'>3️⃣</div>
                <div class='explain-title'>Download</div>
                <div class='explain-text'>Download hasil dalam format PNG/ZIP</div>
            </div>
            """, unsafe_allow_html=True)