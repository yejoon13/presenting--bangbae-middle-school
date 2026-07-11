import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="방배중학교",
    page_icon="🏫",
    layout="wide"
)

# ---------------- CSS ----------------
st.markdown("""
<style>

.stApp{
background:linear-gradient(180deg,#E8F5E9,#F5F5F5);
}

.title{
text-align:center;
font-size:55px;
font-weight:bold;
color:#1B5E20;
}

.sub{
text-align:center;
font-size:22px;
color:#555555;
}

.box{
background:white;
padding:25px;
border-radius:15px;
box-shadow:0px 5px 15px rgba(0,0,0,0.1);
margin-bottom:20px;
}

.footer{
text-align:center;
color:gray;
padding-top:30px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- 제목 ----------------

st.markdown("<div class='title'>🏫 방배중학교</div>", unsafe_allow_html=True)
st.markdown("<div class='sub'>Bangbae Middle School</div>", unsafe_allow_html=True)

st.write("")

st.image(
    "https://images.unsplash.com/photo-1509062522246-3755977927d7?w=1400",
    use_container_width=True,
)

st.write("---")

# ---------------- 학교 소개 ----------------

st.header("📖 학교 소개")

st.markdown("""
방배중학교는 **서울특별시 서초구**에 위치한 공립 중학교입니다.

학생들이 바른 인성과 창의적인 사고를 기를 수 있도록 다양한 교육활동을 운영하며,
미래 사회를 이끌어 갈 인재 양성을 목표로 하고 있습니다.

학업뿐만 아니라 체육, 예술, 진로 활동 등
학생들의 균형 있는 성장을 위해 노력하는 학교입니다.
""")

# ---------------- 학교 정보 ----------------

st.header("🏫 학교 정보")

col1, col2 = st.columns(2)

with col1:
    st.info("""
**설립 유형**

공립 중학교
""")

    st.info("""
**설립일**

1980년 12월 27일
""")

    st.info("""
**개교기념일**

4월 30일
""")

with col2:
    st.success("""
**주소**

서울특별시 서초구 동광로 144
""")

    st.success("""
**관할 교육청**

서울특별시강남서초교육지원청
""")

    st.success("""
**지역**

서울특별시 서초구
""")

st.write("---")

# ---------------- 교육 목표 ----------------

st.header("🎯 교육 목표")

st.markdown("""
✅ 바른 인성을 갖춘 학생

✅ 스스로 배우고 성장하는 학생

✅ 창의적으로 생각하는 학생

✅ 서로 존중하고 배려하는 학생

✅ 미래 사회를 준비하는 학생
""")

# ---------------- 학교 생활 ----------------

st.header("🌸 학교 생활")

st.write("""
방배중학교에서는 다양한 활동을 경험할 수 있습니다.

- 📚 다양한 교과 수업
- 🎨 예술 활동
- ⚽ 체육 활동
- 💻 디지털 교육
- 🌱 진로 탐색
- 🤝 동아리 활동
""")

st.write("---")

# ---------------- 오늘의 응원 ----------------

quotes = [
"오늘도 즐거운 하루 보내세요 😊",
"배움은 작은 호기심에서 시작됩니다.",
"도전하는 사람에게 성장의 기회가 찾아옵니다.",
"오늘의 노력이 내일의 꿈이 됩니다.",
"웃으며 학교생활을 즐겨보세요!"
]

import random

st.header("💚 오늘의 응원")

st.success(random.choice(quotes))

# ---------------- 현재 시간 ----------------

st.header("🕒 현재 시간")

now = datetime.now()

st.metric(
    "현재 시각",
    now.strftime("%Y-%m-%d %H:%M:%S")
)

# ---------------- 푸터 ----------------

st.write("---")

st.markdown(
"""
<div class='footer'>

🏫 방배중학교 소개 페이지<br>
Made with ❤️ using Streamlit

</div>
""",
unsafe_allow_html=True
)
