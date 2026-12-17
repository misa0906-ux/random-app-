import random
import streamlit as st

# 1. 웹앱 기본 설정 (애니과: 직관적인 타이틀 및 레이아웃)
st.set_page_config(page_title="내 상처에 딱 맞는 밴드 추천기", page_icon="🩹")

st.title("🩹 내 상처에 딱 맞는 밴드 추천기")
st.write("상처의 종류와 크기를 입력하면 **실제 약국·편의점에서 파는 밴드**를 추천해 드립니다.")
st.divider()

# 2. 사용자 입력 구역
wound_type = st.selectbox(
    "어떤 상처인가요?",
    ["베인 상처", "긁힌 상처", "데인 상처 (화상)"]
)

wound_size = st.slider(
    "상처의 대략적인 크기(cm)를 선택해주세요.",
    min_value=1,
    max_value=15,
    value=2,
    step=1
)


# 4. 추천 실행 버튼 및 if-elif-else 로직
if st.button("딱 맞는 밴드 처방받기 ✨", type="primary"):
    st.divider()

    # 심각도(크기)에 따른 병원 방문 권장 여부 판단
    if wound_size >= 10:
        st.error("🚨 **병원 방문을 강력히 권장합니다!**")
        st.write(
            f"상처 크기가 **{wound_size}cm**로 꽤 큰 편입니다. 가정용 밴드로는 감당하기 어려우니 "
            "깨끗한 거즈나 수건으로 상처 부위를 보호한 뒤 가까운 **외과나 응급실**에 방문하세요."
        )
        band_name = "멸균 거즈 및 압박 붕대 (응급 처치용)"
        chem_info = "감염 방지를 위해 약국에서 파는 멸균된 순면/부직포 거즈를 임시로 사용하세요."
        quantity = 1
        unit_price = 2000

    elif wound_type == "베인 상처":
        if wound_size <= 3:
            st.success("✅ **추천 제품: 대일밴드 / 넥스케어 방수밴드 (일반 일회용 밴드)**")
            band_name = "일반·방수 일회용 밴드"
            chem_info = "피부를 보호하고 세균 유입을 막는 아크릴계 점착제와 부직포 패드 구조입니다."
            quantity = 1
            unit_price = 300
        else:
            st.warning("⚠️ **추천 제품: 듀오덤 엑스트라씬 / 이지덤 (하이드로콜로이드 습윤밴드)**")
            band_name = "하이드로콜로이드 습윤밴드 (잘라 쓰는 타입)"
            chem_info = "친수성 콜로이드 입자가 진물을 흡수해 습윤 환경을 유지하고 흉터를 줄여줍니다."
            quantity = (wound_size // 3) + 1
            unit_price = 2500

    elif wound_type == "긁힌 상처":
        if wound_size <= 4:
            st.success("✅ **추천 제품: 이지덤 / 메디폼 H (하이드로콜로이드)**")
            band_name = "하이드로콜로이드 밴드"
            chem_info = "외부 물과 세균은 차단하고 수분은 유지해 긁힌 피부의 재생을 돕습니다."
            quantity = 1
            unit_price = 2000
        else:
            st.warning("⚠️ **추천 제품: 메디폼 / 알레빈 (폴리우레탄 폼 드레싱)**")
            band_name = "폴리우레탄 폼 드레싱 (도톰한 습윤밴드)"
            chem_
