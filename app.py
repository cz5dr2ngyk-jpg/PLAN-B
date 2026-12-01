import streamlit as st
from datetime import datetime, timedelta

import math

# 두 장소 사이의 직선거리 계산

def calculate_distance(lat1, lon1, lat2, lon2):

    R = 6371

    lat1 = math.radians(lat1)

    lon1 = math.radians(lon1)

    lat2 = math.radians(lat2)

    lon2 = math.radians(lon2)

    dlat = lat2 - lat1

    dlon = lon2 - lon1

    a = (

        math.sin(dlat / 2) ** 2

        + math.cos(lat1)

        * math.cos(lat2)

        * math.sin(dlon / 2) ** 2

    )

    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return R * c

places = [

    {
        "name": "성심당",
        "category": "카페",
        "lat": 36.3275,
        "lon": 127.4271,
        "cost": 15000,
        "indoor": True,
        "time": 60
    },

    {
        "name": "한밭수목원",
        "category": "관광",
        "lat": 36.3670,
        "lon": 127.3880,
        "cost": 0,
        "indoor": False,
        "time": 60
    },

    {
        "name": "대전신세계",
        "category": "쇼핑",
        "lat": 36.3750,
        "lon": 127.3800,
        "cost": 10000,
        "indoor": True,
        "time": 90
    },

    {
        "name": "국립중앙과학관",
        "category": "관광",
        "lat": 36.3765,
        "lon": 127.3760,
        "cost": 3000,
        "indoor": True,
        "time": 90
    },
      {

        "name": "대전 엑스포 아쿠아리움",

        "category": "관광",

        "lat": 36.3750,

        "lon": 127.3800,

        "cost": 32000,

        "indoor": True,

        "time": 90

    },

    {

        "name": "국립중앙과학관",

        "category": "관광",

        "lat": 36.3765,

        "lon": 127.3760,

        "cost": 3000,

        "indoor": True,

        "time": 120

    },

    {

        "name": "하레하레 도안점",

        "category": "카페",

        "lat": 36.3370,

        "lon": 127.3350,

        "cost": 10000,

        "indoor": True,

        "time": 60

    },

    {

        "name": "대전시립박물관",

        "category": "관광",

        "lat": 36.3369,

        "lon": 127.3353,

        "cost": 0,

        "indoor": True,

        "time": 90

    },

    {

        "name": "꿈돌이 하우스",

        "category": "관광",

        "lat": 36.3320,

        "lon": 127.4290,

        "cost": 5000,

        "indoor": True,

        "time": 60

    },

    {

        "name": "갑천생태호수공원",

        "category": "관광",

        "lat": 36.3350,

        "lon": 127.3500,

        "cost": 0,

        "indoor": False,

        "time": 90

    },

    {

        "name": "태평소국밥 본점",

        "category": "식사",

        "lat": 36.3250,

        "lon": 127.3900,

        "cost": 12000,

        "indoor": True,

        "time": 60

    },

    {

        "name": "옥천뼈구이농민뜨끈이 본점",

        "category": "식사",

        "lat": 36.3220,

        "lon": 127.4260,

        "cost": 15000,

        "indoor": True,

        "time": 90

    },

    {

        "name": "시민칼국수",

        "category": "식사",

        "lat": 36.3150,

        "lon": 127.4070,

        "cost": 10000,

        "indoor": True,

        "time": 60
    }
]
# 페이지 기본 설정

st.set_page_config(

    page_title="PLAN:B",

    page_icon="📍",

    layout="centered"

)

# 제목

st.title("📍 PLAN:B")

# 소개 문구

st.subheader("예상치 못한 일정 변경, 새로운 계획으로!")

st.write(

    "갑작스러운 일정 변경에도 걱정하지 마세요. "

    "현재 상황과 조건에 맞는 새로운 일정을 추천해 드립니다."

)

st.divider()

# 사용자 정보 입력

st.header("현재 상황 입력하기")

location = st.selectbox(

    "현재 위치를 선택하세요.",

    ["대전역", "대전시청", "건양대학교"]

)

budget = st.number_input(

    "남은 예산 (원)",

    min_value=0,

    value=30000,

    step=5000

)

available_time = st.number_input(

    "남은 시간 (분)",

    min_value=10,

    value=120,

    step=10

)

max_distance = st.number_input(

    "이동 가능한 거리 (km)",

    min_value=0.1,

    value=5.0,

    step=0.5

)

weather = st.selectbox(

    "현재 날씨",

    ["맑음", "비", "눈"]

)

preference = st.selectbox(

    "선호 활동",

    ["전체", "관광", "카페", "쇼핑", "식사"]

)
if "top3" not in st.session_state:
    st.session_state.top3 = []
if st.button("PLAN:B 일정 추천받기"):

    # 현재 위치 좌표

    locations = {

        "대전역": (36.3325, 127.4341),

        "대전시청": (36.3504, 127.3848),

        "건양대학교": (36.3065, 127.3420)

    }

    user_lat, user_lon = locations[location]

    # 조건에 맞는 장소 찾기

    recommendations = []

    for place in places:

        distance = calculate_distance(

            user_lat,

            user_lon,

            place["lat"],

            place["lon"]

        )

        # 예산 조건

        if place["cost"] > budget:

            continue

        # 시간 조건

        if place["time"] > available_time:

            continue

        # 거리 조건

        if distance > max_distance:

            continue

        # 날씨 조건

        if weather in ["비", "눈"] and not place["indoor"]:

            continue

        # 선호 활동 조건

        if preference != "전체" and place["category"] != preference:

            continue

        recommendations.append({

            "name": place["name"],

            "category": place["category"],

            "cost": place["cost"],

            "distance": distance,

            "time": place["time"]

        })

    # 가까운 장소부터 정렬

    recommendations.sort(key=lambda x: x["distance"])

    # 최대 3개 추천

    top3 = recommendations[:3]
    st.session_state.top3 = top3

    st.subheader("🎯 PLAN:B 추천 결과")

    if len(top3) == 0:

        st.warning("조건에 맞는 장소가 없습니다.")

    else:

        for index, place in enumerate(top3, 1):

            st.markdown(f"### {index}순위. {place['name']}")

            st.write("분류:", place["category"])

            st.write("예상 비용:", f"{place['cost']:,}원")

            st.write("거리:", f"{place['distance']:.2f}km")

            st.write("소요 시간:", f"{place['time']}분")

            st.divider()
    # 추천 장소 선택

if len(st.session_state.top3) > 0:

    st.subheader("📍 원하는 장소 선택하기")

    selected_name = st.selectbox(

        "어떤 장소로 이동할까요?",

        [place["name"] for place in st.session_state.top3]

    )

    selected_place = next(

        place for place in st.session_state.top3

        if place["name"] == selected_name

    )

    st.success(f"{selected_name}을(를) 선택했습니다!")

    st.write("예상 비용:", f"{selected_place['cost']:,}원")

    st.write("예상 거리:", f"{selected_place['distance']:.2f}km")
   # 자동 대체 일정표 생성

st.divider()

st.subheader("🗓️ 나만의 대체 일정")

if len(st.session_state.top3) > 0:

    if st.button("나의 대체 일정 만들기"):

        travel_time = round(

            (selected_place["distance"] / 30) * 60

        )

        activity_time = selected_place["time"]

        total_time = travel_time + activity_time

        if total_time > available_time:

            st.warning("남은 시간이 부족합니다.")

        else:

            start_time = datetime.now()

            arrival_time = start_time + timedelta(

                minutes=travel_time

            )

            end_time = arrival_time + timedelta(

                minutes=activity_time

            )

            st.success("대체 일정이 완성되었습니다!")

            st.write("### 📍 PLAN:B 추천 일정")

            st.write(

                f"**{start_time.strftime('%H:%M')} ~ "

                f"{arrival_time.strftime('%H:%M')}**"

            )

            st.write("🚗 이동:", selected_place["name"], "방향으로 이동")

            st.write(

                f"**{arrival_time.strftime('%H:%M')} ~ "

                f"{end_time.strftime('%H:%M')}**"

            )

            st.write("📍 활동:", selected_place["name"])

            st.divider()

            st.write("예상 비용:", f"{selected_place['cost']:,}원")

            st.write("총 소요 시간:", f"{total_time}분")

            st.write("남은 시간:", f"{available_time - total_time}분")