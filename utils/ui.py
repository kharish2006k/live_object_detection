import streamlit as st

def set_custom_css():
    st.markdown("""
        <style>
        /* Modern futuristic fonts and UI tweaks */
        @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;500;700&family=Rajdhani:wght@400;500;600;700&display=swap');
        
        h1, h2, h3 {
            font-family: 'Orbitron', sans-serif !important;
            color: #00f0ff !important;
            text-shadow: 0 0 10px rgba(0, 240, 255, 0.5);
        }
        
        p, div, span, label {
            font-family: 'Rajdhani', sans-serif;
        }

        .stButton>button {
            background: linear-gradient(45deg, #00f0ff, #0055ff);
            color: white;
            border: none;
            border-radius: 5px;
            box-shadow: 0 0 15px rgba(0, 240, 255, 0.4);
            transition: all 0.3s ease;
        }
        .stButton>button:hover {
            box-shadow: 0 0 25px rgba(0, 240, 255, 0.8);
            transform: scale(1.02);
            color: white;
            border: 1px solid #00f0ff;
        }

        .card {
            background: rgba(17, 17, 43, 0.8);
            border: 1px solid #00f0ff;
            border-radius: 10px;
            padding: 20px;
            margin: 10px 0;
            box-shadow: 0 0 15px rgba(0, 240, 255, 0.1);
            backdrop-filter: blur(10px);
        }
        
        /* Sidebar styling */
        [data-testid="stSidebar"] {
            background-color: rgba(5, 5, 15, 0.95);
            border-right: 1px solid rgba(0, 240, 255, 0.3);
        }
        </style>
    """, unsafe_allow_html=True)

def render_card(title, value, subtitle=""):
    st.markdown(f"""
        <div class="card">
            <h3 style="margin-top: 0; font-size: 1.2rem;">{title}</h3>
            <h1 style="margin: 10px 0; font-size: 2.5rem; text-shadow: none; color: white !important;">{value}</h1>
            <p style="margin-bottom: 0; color: #a0a0a0;">{subtitle}</p>
        </div>
    """, unsafe_allow_html=True)
