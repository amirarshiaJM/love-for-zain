import streamlit as st
st.markdown("""
<style>
/* متن همه چیز وسط */
h1, h2, h3, h4, h5, h6, p {
    text-align: center;
}

/* متن داخل Expander */
details summary {
    text-align: center;
}
</style>
""", unsafe_allow_html=True)
st.title("❤️برای زید خوبم❤️")
st.caption("یه چیز کوچیک با پایتون و استریم لیت")
st.divider()
st.header("!سلام زین")
st.write(
    "میخواستم اولین برنامم با این کتابخونه ی لعنتی برای یه فرد خاصی مثل نازم باشه"
)
with st.expander("💌 اینو باز کن"):
    st.write(
        "ممنون که هستی و همه چیو بهتر میکنی\n"
        "فکر کنم خیلی حرفه ای نشده باشه اولین پروژم"
    )
    st.write("❤️امیدوارم خوشت اومده باشه ")
with st.expander("🌹 یه چیز دیگه"):
    st.write("امیدوارم با هر پروژه جدیدی که میسازم باعث افتخارت بشم")
with st.expander(":و این تقدیم به تو"):
    st.header("🌷🌻🌷🌻🌷🌻🌷🌻🌷🌻")
st.divider()
st.info("ساخته شده با عشق")
st.info("دوستدار شما : اقا عرشیا")
