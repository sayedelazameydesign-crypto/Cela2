import streamlit as st
from orchestrator import run_agent_task
from storage_manager import save_to_drive

st.set_page_config(page_title="CeliaOS Agent", layout="wide")
st.title("🤖 CeliaOS: وكيل التصفح المؤسسي")

api_key = st.sidebar.text_input("Google API Key", type="password")
user_task = st.text_area("ما هي مهمتك اليوم؟")

if st.sidebar.button("تنفيذ المهمة"):
    if api_key:
        with st.spinner("جاري المعالجة..."):
            res = run_agent_task(user_task, api_key)
            path = save_to_drive(user_task, res)
            st.success(f"تم الحفظ في: {path}")
            st.write(res)
    else:
        st.error("يرجى إدخال مفتاح API الخاص بجوجل في الشريط الجانبي.")
