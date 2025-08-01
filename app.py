import streamlit as st

# --- CÀI ĐẶT GIAO DIỆN TRANG ---
st.set_page_config(
    page_title="Công Cụ Tính Thưởng",
    page_icon="💰",
    layout="centered"
)

# --- HÀM TÍNH TOÁN ---
def calculate_incentive(store_target, current_store_sales, individual_sales):
    if store_target == 0:
        achievement_rate = 0
    else:
        achievement_rate = current_store_sales / store_target

    # Xác định mức thưởng
    if achievement_rate > 1:
        rate_ba_sm, rate_sm_only = 0.048, 0.070
    elif achievement_rate == 1:
        rate_ba_sm, rate_sm_only = 0.043, 0.050
    elif achievement_rate >= 0.8:
        rate_ba_sm, rate_sm_only = 0.026, 0.036
    else:
        rate_ba_sm, rate_sm_only = 0.015, 0.030

    bonus_ba_sm = individual_sales * rate_ba_sm
    bonus_sm_only = individual_sales * rate_sm_only

    return achievement_rate, rate_ba_sm, bonus_ba_sm, rate_sm_only, bonus_sm_only

# --- GIAO DIỆN ỨNG DỤNG ---
st.title("💰 Công Cụ Tính Thưởng Kinh Doanh")
st.image("https://i.imgur.com/uG9A1UQ.png") # Infographic bạn đã có

with st.container(border=True):
    st.subheader("Nhập thông tin tại đây:")
    store_target = st.number_input("🎯 Target tháng của Store (VNĐ)", min_value=0, value=1000000000, step=10000000, format="%d")
    current_store_sales = st.number_input("📈 Doanh số hiện tại của Store (VNĐ)", min_value=0, value=750000000, step=10000000, format="%d")
    individual_sales = st.number_input("🧑‍💼 Doanh số cá nhân của bạn (VNĐ)", min_value=0, value=100000000, step=5000000, format="%d")

if st.button("✨ Tính toán ngay", type="primary"):
    achievement_rate, rate_ba_sm, bonus_ba_sm, rate_sm_only, bonus_sm_only = calculate_incentive(store_target, current_store_sales, individual_sales)

    st.subheader("KẾT QUẢ CỦA BẠN")
    st.metric(label="Tỷ lệ đạt mục tiêu (Store)", value=f"{achievement_rate:.2%}")

    col1, col2 = st.columns(2)
    with col1:
        with st.container(border=True):
            st.markdown("##### Dành cho BA/SM")
            st.metric(label="Mức thưởng", value=f"{rate_ba_sm:.1%}")
            st.metric(label="Tiền thưởng", value=f"{bonus_ba_sm:,.0f} VNĐ")
    with col2:
        with st.container(border=True):
            st.markdown("##### Dành cho SM Only")
            st.metric(label="Mức thưởng", value=f"{rate_sm_only:.1%}")
            st.metric(label="Tiền thưởng", value=f"{bonus_sm_only:,.0f} VNĐ")