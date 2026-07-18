import streamlit as st
from orchestrator import run_agent_task
from storage_manager import save_to_drive

st.set_page_config(page_title="CeliaOS Agent", layout="wide")
st.title("🤖 CeliaOS: وكيل التصفح المؤسسي")

# قراءة المفتاح من إعدادات السحابة (Secrets)
api_key = st.secrets.get("GOOGLE_API_KEY")

if not api_key:
    st.warning("⚠️ يرجى ضبط GOOGLE_API_KEY في إعدادات Secrets على Streamlit Cloud.")
    api_key = st.sidebar.text_input("أو أدخل Google API Key هنا يدوياً:", type="password")

user_task = st.text_area("ما هي مهمتك اليوم؟")

if st.sidebar.button("تنفيذ المهمة"):
    if api_key:
        with st.spinner("جاري المعالجة..."):
            try:
                res = run_agent_task(user_task, api_key)
                path = save_to_drive(user_task, res)
                st.success(f"تم الحفظ في: {path}")
                st.write(res)
            except Exception as e:
                st.error(f"حدث خطأ: {e}")
    else:
        st.error("يرجى توفير مفتاح API للمتابعة.")
