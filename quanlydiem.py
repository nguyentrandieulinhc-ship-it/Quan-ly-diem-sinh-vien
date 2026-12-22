import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

data = {
    "Họ tên": ["Nguyễn Văn A", "Nguyễn Văn B", "Nguyễn Văn C", "Nguyễn Văn D", "Nguyễn Văn H", "Nguyễn Văn L", "Nguyễn Văn M", "Nguyễn Văn N", "Nguyễn Văn P", "Nguyễn Văn T"],
    "Chuyên cần": [8, 9, 7, 9.5, 8, 5, 9, 7.5, 8, 10],
    "Giữa kỳ": [7.5, 8, 6.5, 9, 7, 4.5, 8.5, 6.5, 7, 9],
    "Cuối kỳ": [7.8, 8.2, 6.5, 9, 7.2, 4.2, 8.6, 7, 7.5, 9.4]
}
df = pd.DataFrame(data)

df["Tổng kết"] = (0.2 * df["Chuyên cần"] + 0.3 * df["Giữa kỳ"] + 0.5 * df["Cuối kỳ"]).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

st.subheader("Bảng điểm của 10 sinh viên")
st.dataframe(df)

st.subheader("Thống kê lớp")
diem_tb = df["Tổng kết"].mean()
sv_max = df.loc[df["Tổng kết"].idxmax()]
sv_min = df.loc[df["Tổng kết"].idxmin()]
so_sv_dat = (df["Tổng kết"] >= 5).sum()

st.write("Điểm trung bình lớp:", round(diem_tb, 2))
st.write("Sinh viên cao nhất:", sv_max["Họ tên"], "-", sv_max["Tổng kết"])
st.write("Sinh viên thấp nhất:", sv_min["Họ tên"], "-", sv_min["Tổng kết"])
st.write("Số sinh viên đạt:", so_sv_dat)

st.subheader("Tra cứu điểm sinh viên")
ten_sv = st.selectbox("Chọn sinh viên:", df["Họ tên"])
sv = df[df["Họ tên"] == ten_sv].iloc[0]

st.write("Chuyên cần:", sv["Chuyên cần"])
st.write("Giữa kỳ:", sv["Giữa kỳ"])
st.write("Cuối kỳ:", sv["Cuối kỳ"])
st.write("Điểm tổng kết:", sv["Tổng kết"])
st.write("Xếp loại:", sv["Xếp loại"])

st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots()
ax.barh(df["Họ tên"], df["Tổng kết"])
ax.invert_yaxis()
ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Sinh viên")
ax.set_xlim(0, 10)
st.pyplot(fig)

st.caption("Nguyễn Trần Diệu Linh - MSSV: 051308009937")
