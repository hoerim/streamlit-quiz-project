import streamlit as st
import datetime

st.title('2024742020 정회림')

# 사용자 정보
USER_DB = {
    "hoerim": "wjdghlfla"
}

# 상태 초기화
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "page" not in st.session_state:
    st.session_state.page = "login"
    
if "q_index" not in st.session_state:
    st.session_state.q_index = 0
    
if "answered" not in st.session_state:
    st.session_state.answered = False
    
if "result" not in st.session_state:
    st.session_state.result = None

if "score" not in st.session_state:
    st.session_state.score = 0
    
if "decline" not in st.session_state:
    st.session_state.decline = False
    
if "wrong_list" not in st.session_state:
    st.session_state.wrong_list = []
    

# 퀴즈 데이터
quiz_list = [
    {   "type": "subjective",
        "question": "**Q1**. 제가 나온 초등학교는 어디일까요?(1점)  \n(힌트: ㅇㅇ 옥수수)", 
        "answer": "초당초등학교",
        "score": 1},
    {   "type": "objective",
        "question": "**Q2**. 제가 처음으로 휴대폰을 갖게 된 해는 몇 년도일까요?(3점)", 
        "options": ["2012년", "2013년", "2014년", "2015년"], 
        "answer": "2014년",
        "score": 3},
    {   "type": "objective",
        "question": "**Q3**. 다음 중 제가 좋아한 적이 ***없는*** 남자 아이돌(밴드)은 누구일까요?(2점)", 
        "options": ["EXO(엑소)", "방탄소년단(BTS)", "DAY6(데이식스)", "Xdinary Heros(엑스디너리 히어로즈)"], 
        "answer": "방탄소년단(BTS)",
        "score": 2},
    {   "type": "subjective",
        "question": "**Q4**. 저는 KIA 타이거즈의 팬입니다. 제가 가장 좋아하는 KIA 타이거즈 선수는 누구일까요?(2점)", 
        "answer": "양현종",
        "score": 2},
    {   "type": "objective",
        "question": "**Q5**. 저는 박찬욱 감독의 '복수 3부작'을 참 좋아하는데요, 그 중 제가 가장 좋아하는 영화는 무엇일까요?(3점)", 
        "options": ["복수는 나의 것", "올드보이", "친절한 금자씨"], 
        "answer": "복수는 나의 것",
        "score": 3},
    {   "type": "objective",
        "question": "**Q6**. 제가 갖고 있는 만화책은 총 몇 권일까요?(4점)", 
        "options": ["68권", "88권", "108권", "128권"], 
        "answer": "128권",
        "score": 4},
    {   "type": "subjective",
        "question": "**Q7**. 제가 인생에서 가장 좋아했던 만화 캐릭터는 누구일까요? 풀네임을 적어주세요.(3점)", 
        "answer": "후시구로 메구미",
        "score": 3},
    {   "type": "objective",
        "question": "**Q8**. 저의 형제자매 관계와 나이 차이로 알맞은 것은 무엇일까요?(3점)", 
        "options": ["오빠만 있고, 4살이 차이난다.", "언니와 남동생이 있고, 각각 3살, 2살이 차이난다", "오빠와 언니가 있고, 각각 5살, 2살이 차이난다.", "언니와 오빠가 있고, 각각 6살, 3살이 차이난다.", "외동이다."], 
        "answer": "오빠와 언니가 있고, 각각 5살, 2살이 차이난다.",
        "score": 3},
    {   "type": "objective",
        "question": "**Q9**. 다음 중 제가 가장 좋아하는 소속사는 어디일까요?(1점)", 
        "options": ["SM", "YG", "JYP", "HYBE"], 
        "answer": "JYP",
        "score": 1},
    {   "type": "image_objective",
        "question": "**Q10**. 다음 중 제가 **가장** 좋아하는 초록색은 어떤 것일까요?(4점)",
        "options": [
        {"label": "1번", "img": "green1.jpg"},
        {"label": "2번", "img": "green2.jpg"},
        {"label": "3번", "img": "green3.jpg"},
        {"label": "4번", "img": "green4.jpg"}
        ],
        "answer": "3번",
        "score": 4},
    {   "type": "objective",
        "question": "**Q11**. 다음 중 제가 싫어하는 음식은 무엇일까요?(4점)", 
        "options": ["하와이안 피자", "닭발", "번데기", "건포도"], 
        "answer": "닭발",
        "score": 4}
]

# 로그인 함수
def login(username, password):
    if username in USER_DB and USER_DB[username] == password:
        st.session_state.logged_in = True
        st.session_state.page = "confirm"   # 🔥 페이지 이동
        st.rerun()
        return True
    return False

# 로그아웃 함수
def logout():
    st.session_state.logged_in = False
    st.session_state.page = "login"
    st.session_state.q_index = 0
    st.session_state.score = 0
    st.session_state.answered = False
    st.session_state.result = None
    st.session_state.decline = False
    st.rerun()
    
# 점수별 결과 함수
@st.cache_data
def analyze_score(score):

    if score == 30:
        return "당신은 저와 다름이 없습니다! 저 대신 살아가셔도 되겠어요!"
    elif score >= 26:
        return "저에 대해 잘 알고 계시네요! 소름돋아요."
    elif score >= 20:
        return "저에 대해 어느 정도 알고 계시네요! 대단해요."
    elif score >= 15:
        return "저에 대해 조금 알고 계시네요! 더 알아가보세요."
    else:
        return "저를 거의 모르시는군요! 누구시죠?"
    
# 틀린 문제 수 분석 함수
@st.cache_data
def analyze_wrong(wrong_list):
    count = len(wrong_list)
    numbers = ", ".join(str(num) for num in wrong_list)
    return f"틀린 문제 수: {count}개  \n틀린 문제 번호: {numbers}"


# 로그인 페이지
if st.session_state.page == "login":
    st.title("🧩 로그인")
    st.subheader("환영합니다! 퀴즈를 풀려면 로그인을 해주세요.")

    username = st.text_input("아이디")
    password = st.text_input("비밀번호", type="password")

    if st.button("로그인"):
        if login(username, password):
            st.success("로그인 성공!")
        else:
            st.error("아이디 또는 비밀번호가 일치하지 않습니다.")


# 확인 페이지
elif st.session_state.page == "confirm":
    st.title("🧩 로그인 성공!")

    # 👉 아직 선택 안 했을 때
    if not st.session_state.decline:
        st.write("퀴즈에 도전하시겠습니까?")
        
        col1, col2 = st.columns(2)

        with col1:
            if st.button("예"):
                st.session_state.page = "quiz"
                st.rerun()

        with col2:
            if st.button("아니오"):
                st.session_state.decline = True
                st.rerun()

    # 👉 "아니오" 눌렀을 때
    else:
        st.write("퀴즈를 시작하지 않습니다. 로그아웃 하시겠습니까?")

        if st.button("로그아웃"):
            logout()

# 퀴즈 페이지
elif st.session_state.page == "quiz":
    st.title("📝 퀴즈!")
    st.subheader("문제를 잘 읽고 정답을 맞춰보세요.")

    # 문제 끝났는지 체크
    if st.session_state.q_index >= len(quiz_list):
        st.session_state.page = "quiz_end"
        st.rerun()

    else:
        q = quiz_list[st.session_state.q_index]

        st.write(q["question"])
        
        # 🔥 타입별 분기
        if q["type"] == "subjective":
            user_answer = st.text_input("정답을 입력해주세요.")
            
        elif q["type"] == "image_objective":

            cols = st.columns(4)

            for i, option in enumerate(q["options"]):
                with cols[i]:
                    st.image(option["img"], width=120)

                    if st.button(option["label"], key=f"img_{i}"):

                        if option["label"] == q["answer"]:
                            st.session_state.result = "correct"
                            st.session_state.score += q["score"]
                        else:
                            st.session_state.result = "wrong"

                        st.session_state.answered = True
                        st.rerun()

        elif q["type"] == "objective":
            user_answer = st.radio("", q["options"])
        
        # 제출 단계
        if not st.session_state.answered:

            if st.button("제출"):
                if user_answer == q["answer"]:
                    st.session_state.result = "correct"
                    st.session_state.score += q["score"]
                else:
                    st.session_state.result = "wrong"
                    wrong_num = st.session_state.q_index + 1

                    if wrong_num not in st.session_state.wrong_list:
                        st.session_state.wrong_list.append(wrong_num)

                    if wrong_num not in st.session_state.wrong_list:
                        st.session_state.wrong_list.append(wrong_num)
                st.session_state.answered = True
                st.rerun()

        # 결과 표시 단계
        if st.session_state.answered:
            if st.session_state.result == "correct":
                st.success("정답입니다!")
            elif st.session_state.result == "wrong":
                st.error("땡! 틀렸습니다.")

            # 마지막 문제인지 확인
            is_last = st.session_state.q_index == len(quiz_list) - 1

            # 버튼 이름 변경
            button_text = "결과 확인하기" if is_last else "다음 문제"

            if st.button(button_text):

                if is_last:
                    st.session_state.page = "quiz_end"
                else:
                    st.session_state.q_index += 1

                st.session_state.answered = False
                st.session_state.result = None
                st.rerun()
            
# 퀴즈 종료 페이지
elif st.session_state.page == "quiz_end":
    st.title("📝 퀴즈 종료!")
    total_score = sum(q["score"] for q in quiz_list)
    st.write(f"점수: **{st.session_state.score}점!** ({total_score}점 만점)")
    
    st.subheader("📊 점수 분석")
    msg = analyze_score(st.session_state.score)
    st.success(msg)
    msg_wrong = analyze_wrong(tuple(st.session_state.wrong_list))
    st.write(msg_wrong)
    st.balloons()
    
    st.write("")
    st.write("")
    st.write("")
    st.markdown("## 문제 해설")
    st.markdown("#### **Q1**. 제가 나온 초등학교는 어디일까요?(1점)  \n(힌트: ㅇㅇ 옥수수)")
    st.write("-> 정답: 초당초등학교  \n제가 나온 초등학교는 '초당초등학교'입니다.")
    st.markdown("#### **Q2**. 제가 처음으로 휴대폰을 갖게 된 해는 몇 년도일까요?(3점)")
    st.write("-> 정답: 2014년  \n저는 2014년 초등학교 4학년 때 부모님을 졸라서 처음으로 휴대폰을 갖게 되었습니다.")
    st.markdown("#### **Q3**. 다음 중 제가 좋아한 적이 *없는* 남자아이돌은 누구일까요?(2점)")
    st.write("-> 정답: 방탄소년단(BTS)  \n저는 방탄소년단을 좋아한 적이 없습니다...")
    st.markdown("#### **Q4**. 저는 KIA 타이거즈의 팬입니다. 제가 가장 좋아하는 KIA 타이거즈 선수는 누구일까요?(2점)")
    st.write("-> 정답: 양현종  \n저는 KIA 타이거즈의 선수 중 양현종 선수를 가장 좋아합니다. 제 두 번째 아버지로 생각하고 있습니다.")
    st.markdown("#### **Q5**. 저는 박찬욱 감독의 '복수 3부작'을 참 좋아하는데요, 그 중 제가 가장 좋아하는 영화는 무엇일까요?(3점)")
    st.write("-> 정답: 복수는 나의 것  \n저는 박찬욱 감독의 '복수 3부작' 중 '복수는 나의 것'을 가장 좋아합니다. 내용이 정말 흥미롭고, 배우들의 연기도 뛰어나기 때문입니다. 보신 적이 없다면 한 번쯤은 꼭 보시길 추천드립니다.")
    st.markdown("#### **Q6**. 제가 갖고 있는 만화책은 총 몇 권일까요?(4점)")
    st.write("-> 정답: 128권  \n저는 총 128권의 만화책을 갖고 있습니다.")
    st.markdown("#### **Q7**. 제가 인생에서 가장 좋아했던 만화 캐릭터는 누구일까요? 풀네임을 적어주세요.(3점)")
    st.write("-> 정답: 후시구로 메구미  \n제가 가장 좋아했던 만화 캐릭터는 만화 주술회전에 나오는 '후시구로 메구미'입니다. 지금은 예전만큼 좋아하진 않습니다.")
    st.markdown("#### **Q8**. 저의 형제자매 관계와 나이 차이로 알맞은 것은 무엇일까요?(3점)")
    st.write("-> 정답: 오빠와 언니가 있고, 각각 5살, 2살이 차이난다.  \n저는 삼남매 중 막내입니다.")
    st.markdown("#### **Q9**. 다음 중 제가 가장 좋아하는 소속사는 어디일까요?(1점)")
    st.write("-> 정답: JYP  \n제가 가장 좋아하는 소속사는 JYP입니다.. 그렇게 태어났기 때문입니다")
    st.markdown("#### **Q10**. 다음 중 제가 **가장** 좋아하는 초록색은 어떤 것일까요?(4점)")
    st.write("-> 정답: 3번  \n제가 가장 좋아하는 초록색은 3번입니다.")
    st.markdown("#### **Q11**. 다음 중 제가 싫어하는 음식은 무엇일까요?(4점)")
    st.write("-> 정답: 닭발  \n제가 가장 싫어하는 음식은 닭발입니다. 전 닭발의 식감을 좋아하지 않기 때문입니다.")
    st.write("")
    
    st.markdown("퀴즈를 다시 풀어보시겠습니까?")
    if st.button("다시 풀기"):
        st.session_state.q_index = 0
        st.session_state.score = 0
        st.session_state.wrong_list = []
        st.session_state.page = "quiz"
        st.rerun()
        
    if st.button("로그아웃 하기"):
        logout()