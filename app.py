import streamlit as st

st.set_page_config(
    page_title="면접핏 메이크업 진단",
    page_icon="💼",
    layout="wide"
)

st.markdown("""
<style>
body {
    background-color: #fbf7f4;
}

.hero {
    padding: 56px 48px;
    border-radius: 32px;
    background: linear-gradient(135deg, #fff3ed, #f7e7ef);
    border: 1px solid #f0d8d8;
    margin-bottom: 28px;
}

.hero-title {
    font-size: 48px;
    font-weight: 900;
    color: #252525;
    line-height: 1.25;
}

.hero-sub {
    font-size: 18px;
    color: #555;
    line-height: 1.8;
    margin-top: 18px;
}

.badge {
    display: inline-block;
    padding: 8px 14px;
    margin: 6px 4px 0 0;
    border-radius: 999px;
    background: white;
    border: 1px solid #ead3d3;
    color: #555;
    font-size: 14px;
    font-weight: 700;
}

.section-title {
    font-size: 30px;
    font-weight: 900;
    margin-top: 42px;
    margin-bottom: 12px;
    color: #252525;
}

.section-desc {
    color: #666;
    font-size: 16px;
    line-height: 1.7;
    margin-bottom: 20px;
}

.card {
    background: white;
    border: 1px solid #eee0dc;
    border-radius: 24px;
    padding: 24px;
    box-shadow: 0 4px 14px rgba(80, 50, 40, 0.06);
    height: 100%;
}

.card-title {
    font-size: 20px;
    font-weight: 900;
    color: #9a4d58;
    margin-bottom: 10px;
}

.mini-title {
    font-size: 15px;
    font-weight: 800;
    color: #777;
}

.result-box {
    background: linear-gradient(135deg, #292929, #4a3138);
    color: white;
    padding: 30px;
    border-radius: 28px;
    margin-top: 20px;
}

.keyword {
    display: inline-block;
    background: #fff;
    color: #9a4d58;
    padding: 8px 14px;
    border-radius: 999px;
    margin: 4px;
    font-weight: 800;
}

.timeline {
    background: white;
    border-left: 5px solid #9a4d58;
    padding: 18px 22px;
    border-radius: 18px;
    margin-bottom: 12px;
    border-top: 1px solid #eee0dc;
    border-right: 1px solid #eee0dc;
    border-bottom: 1px solid #eee0dc;
}

.check-item {
    background: #fff8f6;
    border: 1px solid #f0d8d8;
    border-radius: 16px;
    padding: 14px 16px;
    margin-bottom: 8px;
    font-weight: 600;
}

.footer-box {
    background: #252525;
    color: white;
    text-align: center;
    padding: 42px;
    border-radius: 32px;
    margin-top: 48px;
}
</style>
""", unsafe_allow_html=True)


# -----------------------------
# Hero
# -----------------------------
st.markdown("""
<div class="hero">
    <div class="hero-title">
        면접핏 메이크업 진단
    </div>
    <div class="hero-sub">
        20대 초중반 취업 준비생을 위한<br>
        <b>면접 TPO 이미지 브랜딩 & 메이크업 커리큘럼 웹 프로토타입</b>
    </div>
    <br>
    <span class="badge">취업 준비생</span>
    <span class="badge">면접 TPO</span>
    <span class="badge">이미지 브랜딩</span>
    <span class="badge">메이크업 진단</span>
    <span class="badge">3시간 커리큘럼</span>
</div>
""", unsafe_allow_html=True)


# -----------------------------
# Project Overview
# -----------------------------
st.markdown('<div class="section-title">프로젝트 개요</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-desc">본 프로젝트는 면접 상황에 맞는 신뢰감·단정함·전문성의 이미지를 이해하고, 자신에게 맞는 메이크업 전략을 설계할 수 있도록 돕는 교육 콘텐츠입니다.</div>',
    unsafe_allow_html=True
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div class="card">
        <div class="mini-title">교육대상</div>
        <h3>20대 초중반<br>취업 준비생</h3>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
        <div class="mini-title">교육시간</div>
        <h3>총 3시간<br>180분</h3>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="card">
        <div class="mini-title">교육형태</div>
        <h3>강의 · 진단<br>시연 · 실습 · 피드백</h3>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="card">
        <div class="mini-title">최종산출물</div>
        <h3>면접 이미지<br>브랜딩 카드</h3>
    </div>
    """, unsafe_allow_html=True)


# -----------------------------
# Background
# -----------------------------
st.markdown('<div class="section-title">기획 배경</div>', unsafe_allow_html=True)

st.markdown("""
<div class="card">
20대 초중반 취업 준비생은 면접에서 어떤 인상을 보여주어야 하는지 고민하지만, 
자신에게 맞는 메이크업 기준과 직무별 이미지 전략을 체계적으로 배우기 어렵습니다. 
<br><br>
이에 본 콘텐츠는 면접 TPO를 이해하고, 자신의 얼굴 인상과 이미지 키워드를 분석한 뒤, 
실습과 피드백을 통해 실전 면접에 적용 가능한 메이크업 전략을 설계하도록 기획되었습니다.
</div>
""", unsafe_allow_html=True)


# -----------------------------
# Diagnosis
# -----------------------------
st.markdown('<div class="section-title">나의 면접 이미지 진단</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-desc">지원 직무와 원하는 이미지, 메이크업 고민을 선택하면 면접 TPO에 맞는 이미지 키워드와 메이크업 방향을 확인할 수 있습니다.</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    job = st.selectbox(
        "지원 직무를 선택하세요.",
        ["금융/사무/행정", "마케팅/기획", "서비스/영업", "디자인/콘텐츠", "교육/상담"]
    )

    image_goal = st.selectbox(
        "면접에서 주고 싶은 이미지를 선택하세요.",
        ["신뢰감 있는", "차분한", "밝고 친근한", "또렷하고 자신감 있는", "전문적인"]
    )

with col2:
    concern = st.selectbox(
        "현재 메이크업 고민을 선택하세요.",
        ["피부 표현이 쉽게 무너짐", "눈화장이 과해 보임", "립 색을 고르기 어려움", "얼굴이 흐릿해 보임", "면접 메이크업 기준을 모르겠음"]
    )

    interview_type = st.radio(
        "면접 방식을 선택하세요.",
        ["대면 면접", "비대면 면접", "둘 다 준비"]
    )


# -----------------------------
# Recommendation Logic
# -----------------------------
job_keywords = {
    "금융/사무/행정": ["신뢰감", "단정함", "안정감"],
    "마케팅/기획": ["센스", "명확함", "적극성"],
    "서비스/영업": ["친근함", "생기", "호감"],
    "디자인/콘텐츠": ["개성", "감각", "깔끔함"],
    "교육/상담": ["부드러움", "신뢰감", "편안함"]
}

image_makeup = {
    "신뢰감 있는": {
        "피부": "세미매트하고 균일한 베이스 표현",
        "눈썹": "자연스럽고 정돈된 일자 또는 세미 아치형",
        "눈": "음영은 최소화하고 속눈썹 중심으로 또렷하게",
        "립": "MLBB 로즈 또는 차분한 코랄 계열",
        "주의": "과한 글리터, 진한 아이라인, 과한 쉐딩은 지양"
    },
    "차분한": {
        "피부": "붉은기와 잡티를 자연스럽게 정돈한 얇은 베이스",
        "눈썹": "결을 살린 부드러운 눈썹",
        "눈": "브라운 계열의 은은한 음영",
        "립": "말린 장미, 누드 로즈 계열",
        "주의": "채도가 너무 높은 립 컬러는 지양"
    },
    "밝고 친근한": {
        "피부": "너무 매트하지 않은 생기 있는 피부 표현",
        "눈썹": "부드러운 곡선형 눈썹",
        "눈": "눈매를 답답하지 않게 밝히는 자연스러운 음영",
        "립": "코랄, 피치, 로즈 계열",
        "주의": "과한 블러셔나 반짝임은 면접 상황에서 주의"
    },
    "또렷하고 자신감 있는": {
        "피부": "깔끔하고 무너지지 않는 베이스",
        "눈썹": "윤곽이 정돈된 눈썹",
        "눈": "아이라인을 얇게 정리하고 눈매 중심 강조",
        "립": "선명하지만 과하지 않은 로즈/코랄",
        "주의": "스모키, 두꺼운 아이라인, 진한 음영은 지양"
    },
    "전문적인": {
        "피부": "잡티와 유분감을 정돈한 지속력 있는 베이스",
        "눈썹": "깔끔하게 정리된 세미 아치형",
        "눈": "브라운 톤 중심의 절제된 음영",
        "립": "차분한 로즈 브라운 또는 MLBB",
        "주의": "트렌디한 컬러보다 안정감 있는 컬러를 우선"
    }
}

concern_tip = {
    "피부 표현이 쉽게 무너짐": "면접 전에는 두꺼운 베이스보다 얇게 여러 번 밀착시키고, 유분이 많은 부위만 파우더로 고정하는 것이 좋습니다.",
    "눈화장이 과해 보임": "섀도우 색 수를 줄이고, 아이라인은 점막 가까이 얇게 정리하는 방식이 안정적입니다.",
    "립 색을 고르기 어려움": "면접용 립은 혈색을 주되 튀지 않는 MLBB, 코랄, 로즈 계열이 무난합니다.",
    "얼굴이 흐릿해 보임": "눈썹과 립의 선명도를 살짝 올리면 전체 인상이 또렷해집니다.",
    "면접 메이크업 기준을 모르겠음": "기준은 화려함보다 신뢰감, 단정함, 지속력입니다. 피부·눈썹·립 세 가지만 정돈해도 충분합니다."
}

type_tip = {
    "대면 면접": "실제 조명 아래에서 피부 표현과 립 컬러가 과하지 않은지 확인하세요.",
    "비대면 면접": "카메라 화면에서는 눈썹과 립이 흐려질 수 있어 선명도를 살짝 높이는 것이 좋습니다.",
    "둘 다 준비": "대면에서는 자연스러움, 비대면에서는 화면 속 선명도를 함께 고려해야 합니다."
}

keywords = job_keywords[job]
makeup = image_makeup[image_goal]

st.markdown('<div class="section-title">진단 결과</div>', unsafe_allow_html=True)

st.markdown(f"""
<div class="result-box">
    <h2>당신의 면접 이미지 키워드</h2>
    <span class="keyword">{keywords[0]}</span>
    <span class="keyword">{keywords[1]}</span>
    <span class="keyword">{keywords[2]}</span>
    <br><br>
    <p><b>{job}</b> 직무와 <b>{image_goal}</b> 이미지를 기준으로 추천된 면접 이미지 방향입니다.</p>
</div>
""", unsafe_allow_html=True)

st.markdown("### 부위별 추천 메이크업 방향")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="card">
        <div class="card-title">피부</div>
        {makeup["피부"]}
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="card">
        <div class="card-title">눈썹</div>
        {makeup["눈썹"]}
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="card">
        <div class="card-title">눈</div>
        {makeup["눈"]}
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="card">
        <div class="card-title">립</div>
        {makeup["립"]}
    </div>
    """, unsafe_allow_html=True)

st.markdown(f"""
<div class="card" style="margin-top:18px;">
    <div class="card-title">주의할 점</div>
    {makeup["주의"]}
</div>
""", unsafe_allow_html=True)

st.markdown("### 개인 고민별 팁")

st.info(concern_tip[concern])
st.warning(type_tip[interview_type])


# -----------------------------
# Curriculum
# -----------------------------
st.markdown('<div class="section-title">3시간 커리큘럼</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-desc">면접 TPO 이해에서 시작해 나의 이미지 분석, 메이크업 핵심 학습, 맞춤 실습, 최종 이미지 점검으로 이어집니다.</div>',
    unsafe_allow_html=True
)

curriculum = [
    ("25분", "면접 TPO 이해", "첫인상 3요소, TPO 관점의 면접 메이크업 기준, 업종·직무별 인상 차이"),
    ("35분", "나의 이미지 분석", "얼굴 인상 진단, 직무별 적합 이미지 설정, 개인 이미지 키워드 도출"),
    ("50분", "면접 메이크업 핵심", "피부·눈·눈썹·립 메이크업 기준 학습 및 과한 메이크업 요소 점검"),
    ("45분", "맞춤 메이크업 실습", "개인별 메이크업 적용, 단계별 실습, 강사 피드백 반영"),
    ("25분", "최종 이미지 점검", "Before/After 비교, 표정·시선·자세 점검, 비대면 면접 대비")
]

for time, title, desc in curriculum:
    st.markdown(f"""
    <div class="timeline">
        <b style="color:#9a4d58;">{time}</b> &nbsp; 
        <b>{title}</b><br>
        <span style="color:#666;">{desc}</span>
    </div>
    """, unsafe_allow_html=True)


# -----------------------------
# Checklist
# -----------------------------
st.markdown('<div class="section-title">면접 전 체크리스트</div>', unsafe_allow_html=True)

checklist = [
    "피부 표현이 너무 번들거리거나 두껍지 않은가?",
    "눈썹이 자연스럽고 단정하게 정리되어 있는가?",
    "립 컬러가 혈색은 주되 과하지 않은가?",
    "눈 메이크업이 면접 상황에 맞게 절제되어 있는가?",
    "지원 직무의 이미지와 전체 스타일이 어울리는가?",
    "비대면 면접 화면에서 눈썹과 립이 흐려 보이지 않는가?"
]

for item in checklist:
    st.markdown(f'<div class="check-item">✓ {item}</div>', unsafe_allow_html=True)


# -----------------------------
# Final Output
# -----------------------------
st.markdown('<div class="section-title">최종 산출물</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="card">
        <div class="card-title">나만의 면접 이미지 브랜딩 카드</div>
        • 나의 이미지 키워드 3개<br>
        • 지원 직무별 이미지 목표<br>
        • 피부/눈썹/눈/립 메이크업 기준<br>
        • 보유 제품 활용 리스트<br>
        • 대면/비대면 면접 체크리스트
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
        <div class="card-title">SME 설계 포인트</div>
        본 과정은 단순한 메이크업 따라하기가 아니라, 
        <b>면접 TPO 이해 → 자기 이미지 분석 → 메이크업 기준 학습 → 개인별 실습 → 최종 이미지 점검</b>으로 이어지도록 설계되었습니다.
    </div>
    """, unsafe_allow_html=True)


# -----------------------------
# Footer
# -----------------------------
st.markdown("""
<div class="footer-box">
    <h2>면접 메이크업의 목표는 더 화려해지는 것이 아니라,</h2>
    <h2>나의 강점을 단정하고 신뢰감 있게 전달하는 것입니다.</h2>
</div>
""", unsafe_allow_html=True)