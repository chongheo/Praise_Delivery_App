import streamlit as st
import random
from datetime import datetime
from openai import OpenAI

# ==========================================
# 1. 페이지 기본 설정 및 사이드바 (팀 소개)
# ==========================================
st.set_page_config(page_title="칭찬_버튼_쿡!", page_icon="💌", layout="centered")

with st.sidebar:
    st.header("✨ 우리 팀 소개")
    st.write("**팀명:** 칭찬 마스터 팀!")
    st.write("- **콘텐츠 기획:** 남예서")
    st.write("- **파이썬 개발:** 정예준,박지안")
    
    st.divider()
    
    st.header("💡 앱을 만든 이유")
    st.info(
        "평소 고마운 친구, 가족, 선생님에게 쑥스러워 전하지 못했던 "
        "진심 어린 칭찬과 감사의 마음을 예쁘게 포장해 배달하기 위해 만들었습니다! "
        "칭찬을 나누면 행복이 두 배가 됩니다! 💌"
    )

# ==========================================
# 2. 메인 화면 및 API 키 설정
# ==========================================
st.title("💌 칭찬 딜리버리 앱!")
st.write("소중한 사람에게 보낼 감동과 위트가 가득한 칭찬 메시지를 AI가 정성껏 구워드립니다!")

st.divider()

st.subheader("🔑 AI 셰프 연결 설정")
# 심사 시연을 위해 화면에서 직접 API 키를 입력받도록 설정
api_key_input = st.text_input("OpenAI API 키를 입력하세요 (심사 시연용)", type="password")

st.divider()

# ==========================================
# 3. 칭찬 대상 및 사연 입력
# ==========================================
st.subheader("🎁 누구에게 어떤 칭찬을 보내고 싶나요?")

col1, col2 = st.columns([1, 1])

with col1:
    target = st.selectbox(
        "칭찬받을 대상:",
        ["소중한 친구 🧑‍🤝‍🧑", "사랑하는 부모님 👨‍👩‍👧", "존경하는 선생님 👩‍🏫", "귀여운 동생/선후배 🐣", "기타 고마운 분 💖"]
    )

with col2:
    sender = st.text_input("보내는 사람 이름/별명 (예: 너의 단짝 준우)", value="익명의 팬")

detail = st.text_area(
    "그 사람의 멋진 점이나 고마웠던 일을 적어주세요:",
    placeholder="예: 어제 수학 문제 친절하게 알려줘서 고마웠어 / 항상 맛있는 밥 챙겨주셔서 감사해요 / 발표할 때 목소리가 정말 멋져"
)

st.divider()

# ==========================================
# 4. 확률형 칭찬 편지 굽기 (OpenAI API 연동)
# ==========================================
if st.button("💌 칭찬 메시지 요리하기"):
    if not api_key_input:
        st.warning("위쪽에 OpenAI API 키를 먼저 입력해 주세요!")
    elif not detail:
        st.warning("칭찬할 내용이나 고마웠던 점을 한 줄이라도 적어주세요!")
    else:
        # 1부터 100까지 숫자 중 무작위 운세 뽑기
        luck = random.randint(1, 100)
        
        # 등급별 스타일 지정
        if luck <= 10: # 10% 확률 (레전드: 감동 폭발 & 센스 만점)
            grade = "레전드 감동 칭찬"
            ui_color = st.error
            effect = st.balloons
            style_prompt = "받는 사람이 감동해서 눈물 흘릴 만큼 깊은 진심과 센스 넘치는 최고의 극찬 편지 형식으로 작성해줘."
            
        elif luck <= 40: # 30% 확률 (레어: 유쾌하고 힙한 칭찬)
            grade = "레어 핵인싸 칭찬"
            ui_color = st.warning
            effect = st.snow
            style_prompt = "MZ세대 스타일의 트렌디하고 유쾌하며 기분 최고로 만들어주는 칭찬으로 작성해줘."
            
        else: # 60% 확률 (일반: 따뜻하고 다정한 칭찬)
            grade = "달콤 따뜻 칭찬"
            ui_color = st.success
            effect = None
            style_prompt = "마음이 몽글몽글해지는 다정하고 따뜻한 어조로 고마움과 칭찬을 표현해줘."

        with st.spinner(f"AI 셰프가 [{target}]을(를) 위한 {grade}을(를) 예쁘게 포장하는 중... 🎁"):
            try:
                client = OpenAI(api_key=api_key_input)
                
                # 타인 전달용 시스템 프롬프트
                system_prompt = (
                    "당신은 마음을 전하는 칭찬 메신저입니다. "
                    "사용자가 지정한 대상에게 직접 보낼 수 있는 칭찬 메시지/편지 본문을 작성하세요. "
                    "2~3문장 내외로 간결하면서도 받는 사람이 깊은 감동이나 큰 웃음을 느낄 수 있게 정성스럽게 쓰고, "
                    "어울리는 이모지를 적절히 넣어주세요."
                )
                
                user_prompt = (
                    f"받는 사람: {target}\n"
                    f"보내는 사람: {sender}\n"
                    f"칭찬 사연: {detail}\n"
                    f"요청 스타일: {style_prompt}\n\n"
                    "위 내용을 바탕으로 받는 사람에게 바로 카톡이나 문자로 보낼 수 있는 완성형 칭찬 메시지를 만들어줘."
                )
                
                response = client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt}
                    ],
                    temperature=0.85
                )
                
                letter_result = response.choices[0].message.content
                
                # 결과 출력 (카드 형태)
                st.markdown(f"### 📬 [{grade}] 완성!")
                ui_color(letter_result)
                
                # 복사해서 전송하기 편하도록 안내
                st.caption("💡 위 메시지를 꾹 눌러 복사한 뒤, 카카오톡이나 메시지로 친구에게 바로 선물해 보세요!")
                
                if effect:
                    effect()
                    
                # 파일에 칭찬 기록 저장
                now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                with open("타인칭찬기록.txt", "a", encoding="utf-8") as file:
                    file.write(f"[{now}] [To: {target} / From: {sender}] [{grade}]\n{letter_result}\n{'-'*40}\n")
                    
            except Exception as e:
                st.error("앗! 메시지를 포장하는 중에 문제가 발생했어요. API 키를 확인해 주세요!")
                st.write(f"상세 오류: {e}")