import streamlit as st
import streamlit.components.v1 as components
import base64
import os

# ==========================================
# 1. 頁面與資源設定
# ==========================================
st.set_page_config(
    page_title="馬年新春邀約",
    page_icon="🐴",
    layout="centered",
    initial_sidebar_state="collapsed"
)

def get_base64_file(file_path):
    if os.path.exists(file_path):
        with open(file_path, 'rb') as f:
            data = f.read()
        return base64.b64encode(data).decode()
    return None

bg_b64 = get_base64_file("bg.jpg")
music_b64 = get_base64_file("music.mp3")

# ==========================================
# 2. CSS 鎖定排版 (關鍵修正：容器限制)
# ==========================================
bg_css = f"""
    .stApp {{
        background-image: linear-gradient(rgba(0,0,0,0.3), rgba(0,0,0,0.3)), url("data:image/jpeg;base64,{bg_b64}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}
""" if bg_b64 else ".stApp { background-color: #0e0e0e; }"

st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Ma+Shan+Zheng&family=Noto+Serif+TC:wght@400;700&display=swap');
    {bg_css}
    :root {{ --gold: #ffcc33; --text: #fffdf0; }}
    
    html, body, [class*="css"] {{ font-family: 'Noto Serif TC', serif; color: var(--text); }}
    h1, h2, h3 {{ font-family: 'Ma Shan Zheng', cursive !important; color: var(--gold) !important; text-shadow: 3px 3px 5px #000; text-align: center; }}
    
    /* --- 核心修正：鎖定按鈕容器寬度 --- */
    
    /* 1. 鎖定水平區塊寬度 */
    div[data-testid="stHorizontalBlock"] {{
        max-width: 350px !important; /* 關鍵：無論螢幕多大，按鈕區最寬就是 350px */
        margin: 0 auto !important;   /* 關鍵：強制居中 */
        width: 100% !important;
        display: flex !important;
        flex-direction: row !important;
        justify-content: center !important;
        gap: 8px !important;
        padding: 0 !important;
    }}
    
    /* 2. 每個按鈕欄位設定 */
    div[data-testid="column"] {{
        flex: 1 !important; /* 三個按鈕平分這 350px */
        width: auto !important;
        min-width: 0 !important;
        padding: 0 !important;
    }}

    /* 3. 按鈕本體 */
    .stButton > button {{
        width: 100% !important;
        padding: 8px 0 !important;
        font-family: 'Ma Shan Zheng', cursive !important;
        font-size: 15px !important; /* 字體大小適中 */
        line-height: 1.2 !important;
        background: rgba(0,0,0,0.6) !important;
        border: 2px solid var(--gold) !important;
        color: var(--gold) !important;
        white-space: nowrap !important;
        border-radius: 8px !important;
    }}
    
    .stButton > button:active {{
        background: var(--gold) !important;
        color: #800000 !important;
    }}

    /* 內文與框框 */
    p {{ font-size: 1.1rem; line-height: 1.6; text-align: center; text-shadow: 2px 2px 4px #000; font-weight: bold; }}
    .reminder-box {{ border-top: 2px solid var(--gold); border-bottom: 2px solid var(--gold); padding: 15px 0; margin: 20px auto; max-width: 350px; background: rgba(0,0,0,0.4); text-align: center; backdrop-filter: blur(2px); }}
    .result-box {{ margin: 20px auto; padding: 15px; border: 2px solid var(--gold); background: rgba(0,0,0,0.85); border-radius: 12px; text-align: center; max-width: 350px; animation: fadeIn 0.5s ease; }}
    
    @keyframes fadeIn {{ from {{ opacity:0; transform:translateY(20px); }} to {{ opacity:1; transform:translateY(0); }} }}
</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. JavaScript (音樂與特效)
# ==========================================
music_html = f"""
<audio id="bg-music" autoplay loop>
    <source src="data:audio/mp3;base64,{music_b64}" type="audio/mp3">
</audio>
<script>
    var audio = document.getElementById("bg-music");
    audio.volume = 0.5;
    function playAudio() {{
        audio.play().catch(e => console.log("Blocked"));
        document.removeEventListener('click', playAudio);
        document.removeEventListener('touchstart', playAudio);
    }}
    document.addEventListener('click', playAudio);
    document.addEventListener('touchstart', playAudio);
</script>
""" if music_b64 else ""

rain_js = """
<script>
    const parentBody = window.parent.document.body;
    if (!window.parent.document.getElementById('rain-style')) {
        const styleSheet = document.createElement("style");
        styleSheet.id = 'rain-style';
        styleSheet.innerText = `
            @keyframes fall {
                0% { top: -5%; opacity: 1; transform: rotate(0deg); }
                100% { top: 50vh; opacity: 0; transform: rotate(180deg); }
            }
            .hongbao-element { position: fixed; z-index: 50; pointer-events: none; animation: fall linear forwards; }
        `;
        parentBody.appendChild(styleSheet);
    }
    function createRain() {
        const hb = document.createElement('div');
        hb.innerText = '🧧';
        hb.classList.add('hongbao-element');
        hb.style.left = Math.random() * 90 + 'vw'; 
        hb.style.fontSize = (Math.random() * 10 + 22) + 'px';
        hb.style.animationDuration = (Math.random() * 2 + 3) + 's';
        parentBody.appendChild(hb);
        setTimeout(() => { if (hb.parentNode) hb.parentNode.removeChild(hb); }, 4000);
    }
    setInterval(createRain, 400);
</script>
"""
components.html(music_html + rain_js, height=0)

# ==========================================
# 4. 內容區
# ==========================================
if 'status' not in st.session_state:
    st.session_state.status = None

st.markdown("<br><h1>🐴 金馬奔騰 🐴<br>迎新春</h1>", unsafe_allow_html=True)
st.markdown("<p>願您的步伐如駿馬般穩健<br>跨越舊歲的柵欄<br>奔向繁花似錦的草原</p>", unsafe_allow_html=True)

# 提醒框也鎖定寬度
st.markdown("""
<div class="reminder-box">
    <h3 style="margin:0; font-size:1.3rem;">🌸 溫馨提醒 🌸</h3>
    <p style="margin:10px 0 0 0; color:#ffcc33;">記得 2 月 28 號<br>要去九族文化村賞櫻</p>
</div>
""", unsafe_allow_html=True)

if music_b64:
    st.markdown("<div style='text-align:center; font-size:0.75rem; color:#ccc; margin-bottom:10px;'>🎵 若無聲音，請點擊螢幕</div>", unsafe_allow_html=True)

# 按鈕區 (Columns)
col1, col2, col3 = st.columns(3)
with col1:
    if st.button("已安排"): st.session_state.status = "arranged"
with col2:
    if st.button("準備中"): st.session_state.status = "preparing"
with col3:
    if st.button("公共娘"): st.session_state.status = "disappointed"

if st.session_state.status == "arranged":
    st.markdown("<div class='result-box'><h3>太棒了！🎉</h3><p>感謝您的精心安排！<br>能與您共賞美景，<br>是新春最美的開端</p></div>", unsafe_allow_html=True)
elif st.session_state.status == "preparing":
    st.markdown("<div class='result-box'><h3>靜候佳音 ⏳</h3><p>我知道您正在準備中<br>期待與您在九族相見！</p></div>", unsafe_allow_html=True)
elif st.session_state.status == "disappointed":
    st.markdown("<div class='result-box'><h3 style='color:#bbb !important;'>...💔</h3><p>哎呀... 有點小失落呢<br>但還是祝您新年快樂...</p></div>", unsafe_allow_html=True)