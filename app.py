import streamlit as st

# 1. 제목 및 제출자
st.title("OSS 실습 과제 3 - EC2 배포")
st.write("2024404081 유효주")

# 2. 텍스트 입력
name = st.text_input("이름을 입력하세요:")

# 3. 버튼 [과제 요건]
if st.button("인사하기"):
    # 4. 간단한 결과 출력
    if name:
        st.success(f"안녕하세요, {name}님!")
        st.balloons()
        # 터미널 로그 출력
        print(f"로그: {name}님이 버튼을 클릭함")
    else:
        st.warning("이름을 먼저 입력해주세요.")
        print(f"로그: 이름을 입력하지 않음")