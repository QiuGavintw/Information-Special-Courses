import streamlit as st
import pandas as pd

scores = pd.DataFrame(
    {"name": ["小安", "小華", "小美", "小傑"], "Math": [85, 58, 92, 65]}
)
total = len(scores)
average = scores["Math"].mean()
highest = scores["Math"].max()
lowest = scores["Math"].min()
st.title("📈成績儀錶板📊")
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric(label="學生人數", value=total)
with col2:
    st.metric(label="平均分數", value=round(average, 1))
with col3:
    st.metric(label="最高分", value=highest)
with col4:
    st.metric(label="最低分", value=lowest)
