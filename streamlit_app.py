import streamlit as st

st.title("☕ أهلاً بيك في كافيه زيزو")

menu = {
    "شاي": 10,
    "قهوه": 15,
    "عصير": 25,
    "سحلب": 30,
    "كاكاو": 30,
    "باتيه": 15
}

if "total" not in st.session_state:
    st.session_state.total = 0

order = st.selectbox("اختار طلبك:", list(menu.keys()))
count = st.number_input("عايز كام؟", min_value=1, step=1)

if st.button("إضافة للطلب"):
    price = menu[order] * count
    st.session_state.total += price
    st.success(f"✔️ ضفنا {count} {order} بـ {price} جنيه")

st.subheader(f"الحساب لحد دلوقتي: {st.session_state.total} جنيه")

if st.button("خلاص (تصفير الحساب)"):
    st.session_state.total = 0
    st.info("تم إنهاء الطلب وتصفير الحساب!")
