import streamlit as st

st.set_page_config(page_title="Tính Lãi Tiết Kiệm", page_icon="💰", layout="centered")
st.title("💰 Ứng Dụng Tính Lãi Tiết Kiệm Ngân Hàng")
st.write("Nhập các thông tin dưới đây để tính toán số tiền lãi cuối kỳ.")
st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    so_tien_goc = st.number_input("Số tiền gửi ban đầu (VNĐ):", min_value=0, value=10000000, step=1000000, format="%d")
    ky_han_options = {
        "Không kỳ hạn": 0, "1 tháng": 1, "3 tháng": 3, "6 tháng": 6, 
        "9 tháng": 9, "12 tháng (1 năm)": 12, "18 tháng": 18, "24 tháng (2 năm)": 24, "36 tháng (3 năm)": 36
    }
    ky_han_label = st.selectbox("Chọn kỳ hạn gửi:", list(ky_han_options.keys()), index=5)
    thang_gui = ky_han_options[ky_han_label]

with col2:
    lai_suat_nam = st.number_input("Lãi suất gửi (% / năm):", min_value=0.0, max_value=20.0, value=5.0, step=0.1, format="%.1f")
    loai_lai = st.radio("Phương thức tính lãi:", ("Lãi đơn (Nhận lãi hàng tháng/kỳ hạn)", "Lãi kép (Lãi nhập gốc cuối kỳ)"))

st.markdown("---")

thời_gian_tinh = 1 if thang_gui == 0 else thang_gui
lai_suat_thang = (lai_suat_nam / 100) / 12

if "Lãi đơn" in loai_lai:
    tien_lai = so_tien_goc * lai_suat_thang * thời_gian_tinh
    tong_tien = so_tien_goc + tien_lai
else:
    tong_tien = so_tien_goc * ((1 + lai_suat_thang) ** thời_gian_tinh)
    tien_lai = tong_tien - so_tien_goc

st.subheader("📊 Kết quả tính toán cuối kỳ:")
res_col1, res_col2 = st.columns(2)
with res_col1:
    st.metric(label="Tổng tiền gốc gửi vào", value=f"{so_tien_goc:,.0f} VNĐ")
    st.metric(label="Tiền lãi nhận được", value=f"{tien_lai:,.0f} VNĐ")
with res_col2:
    st.metric(label="Kỳ hạn áp dụng", value=ky_han_label)
    st.markdown("### **Tổng số tiền nhận được:**")
    st.markdown(f"## <span style='color:#ff4b4b'>{tong_tien:,.0f} VNĐ</span>", unsafe_allow_html=True)

st.info("💡 **Lưu ý:** Công thức trên áp dụng tính toán theo số tháng quy đổi chuẩn dựa trên số liệu bạn nhập.")