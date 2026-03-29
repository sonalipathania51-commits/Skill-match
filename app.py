import streamlit as st
import google.generativeai as genai
from PIL import Image
import datetime as dt
import os

# 🔐 Page Config
st.set_page_config(page_title="Structural Defect AI", page_icon="🏗️", layout="wide")

# 🎨 Custom CSS Styling
st.markdown("""
    <style>
    .main {
        background-color: #f5f7fa;
    }
    .title {
        font-size: 40px;
        font-weight: bold;
        color: #ff4b4b;
        text-align: center;
    }
    .subtitle {
        font-size: 18px;
        text-align: center;
        color: #555;
    }
    .box {
        background-color: white;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# 🔐 API Config
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# 🤖 Model
model = genai.GenerativeModel('gemini-1.5-flash')

# 🧾 Title Section
st.markdown('<div class="title">🏗️ Structural Defect AI</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">AI-Powered Construction Defect Detection & Report Generator</div>', unsafe_allow_html=True)

# 📂 Sidebar
st.sidebar.header("📤 Upload Image")
uploaded_img = st.sidebar.file_uploader("Choose Image", type=['jpg','png','jpeg'])

image = None
if uploaded_img:
    image = Image.open(uploaded_img)
    st.sidebar.image(image, caption="Uploaded Image", use_column_width=True)
    st.sidebar.success("✅ Uploaded successfully")

# 🧩 Layout Columns
col1, col2 = st.columns([1, 1])

with col1:
    st.markdown('<div class="box">', unsafe_allow_html=True)
    st.subheader("📄 Report Details")
    title = st.text_input('Report Title')
    name = st.text_input('Prepared By')
    desig = st.text_input('Designation')
    orgz = st.text_input('Organization')
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="box">', unsafe_allow_html=True)
    st.subheader("📸 Preview")
    if image:
        st.image(image, width='stretch')
    else:
        st.info("Upload an image to preview")
    st.markdown('</div>', unsafe_allow_html=True)

# 🚀 Generate Button
st.markdown("###")
if st.button('🚀 Generate Report', use_container_width=True):

    if not image:
        st.error("❌ Please upload an image first")
    
    elif not title or not name or not desig or not orgz:
        st.warning("⚠️ Please fill all fields")
    
    else:
        with st.spinner("🔍 AI is analyzing... Please wait..."):

            prompt = f"""
            Generate a professional structural defect report.

            Title: {title}
            Name: {name}
            Designation: {desig}
            Organization: {orgz}
            Date: {dt.datetime.now().date()}

            Include:
            - Defect type
            - Severity (Low/Medium/High)
            - Impact
            - Solutions (short + long term)
            - Estimated cost in INR
            - Prevention methods
            """

            response = model.generate_content([prompt, image])

            # 📄 Output Section
            st.markdown('<div class="box">', unsafe_allow_html=True)
            st.subheader("📑 Generated Report")
            st.write(response.text)
            st.markdown('</div>', unsafe_allow_html=True)

            # 📥 Download Button
            st.download_button(
                "📥 Download Report",
                response.text,
                file_name="structural_defect_report.txt"
            )