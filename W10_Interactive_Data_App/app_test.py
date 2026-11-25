import streamlit as st

name = st.text_input("請輸入名稱")
if name:
    st.write(f"你好, {name}!")

option = st.selectbox("請選擇一個選項", ["國文", "英文", "數學"])
if option:
    st.write(f"你選擇的科目是 {option}")

mode = st.radio("分析方式", ["高於門檻", "低於門檻"])
if mode:
    st.write(f"你選擇的分析方式是 {mode}")

threshold = st.slider("分數門檻值", 0, 100, 60)
if threshold >= 60:
    st.write(f"分數門檻值為 {threshold}")
    st.balloons()
else:
    st.write(f"分數門檻值為 {threshold}")
    st.warning("分數低於門檻值，請加油！")
    st.snow()

snow = st.checkbox("是否顯示低於門檻值的資料", value=True)
if snow:
    st.write("顯示低於門檻值的資料")
