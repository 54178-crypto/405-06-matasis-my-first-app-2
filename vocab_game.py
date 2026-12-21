import time
import streamlit as st

st.title("⏱️ เกมเติมศัพท์จับเวลา")

# 1. กำหนดค่าเริ่มต้นใน session_state ถ้ายังไม่มี
if "ans1_val" not in st.session_state:
    st.session_state.ans1_val = ""
if "ans2_val" not in st.session_state:
    st.session_state.ans2_val = ""
if "ans3_val" not in st.session_state:
    st.session_state.ans3_val = ""
if "ans4_val" not in st.session_state:
    st.session_state.ans4_val = ""
if "ans5_val" not in st.session_state:
    st.session_state.ans5_val = ""
if "ans6_val" not in st.session_state:
    st.session_state.ans6_val = ""
if "ans7_val" not in st.session_state:
    st.session_state.ans7_val = ""
if "ans8_val" not in st.session_state:
    st.session_state.ans8_val = ""
if "ans9_val" not in st.session_state:
    st.session_state.ans9_val = ""
if "ans10_val" not in st.session_state:
    st.session_state.ans10_val = ""

# 📌 ฟังก์ชันเคลียร์ค่าเมื่อกดปุ่มเริ่มใหม่
def reset_game():
    st.session_state.ans1_val = ""  # เคลียร์ค่าช่องข้อ 1
    st.session_state.ans2_val = ""  # เคลียร์ค่าช่องข้อ 2
    st.session_state.ans3_val = ""
    st.session_state.ans4_val = ""
    st.session_state.ans5_val = ""
    st.session_state.ans6_val = ""
    st.session_state.ans7_val = ""
    st.session_state.ans8_val = ""
    st.session_state.ans9_val = "" 
    st.session_state.ans10_val = ""
    st.session_state.start = time.time()  # เริ่มเวลาใหม่
    st.session_state.is_ended = False  # ปิด Dialog


# ----------------------------------------------------
# 📌 ฟังก์ชัน MessageBox (Dialog)
# ----------------------------------------------------
@st.dialog("📊 สรุปผลการเล่นเกม")
def show_result_dialog(ans1, ans2, ans3, ans4, ans5, ans6, ans7, ans8, ans9, ans10):
    st.balloons()
    score = 0

    u_ans1 = ans1.strip().lower()
    u_ans2 = ans2.strip().lower()
    u_ans3 = ans1.strip().lower()
    u_ans4 = ans2.strip().lower()
    u_ans5 = ans1.strip().lower()
    u_ans6 = ans2.strip().lower()
    u_ans7 = ans1.strip().lower()
    u_ans8 = ans2.strip().lower()
    u_ans9 = ans2.strip().lower()
    u_ans10 = ans1.strip().lower()
    

    
    if u_ans1 == "apple":
            st.success("✅ ข้อ 1: ถูกต้อง")
            score += 1
        else:
            st.error(f"❌ ข้อ 1: ยังไม่ถูกต้อง (คุณตอบ '{u_ans1}')")

        if u_ans2 == "fish":
            st.success("✅ ข้อ 2: ถูกต้อง")
            score += 1
        else:
            st.error(f"❌ ข้อ 2: ยังไม่ถูกต้อง (คุณตอบ '{u_ans2}')")

        if u_ans3 == "banana":
            st.success("✅ ข้อ 3: ถูกต้อง")
            score += 1
        else:
            st.error(f"❌ ข้อ 3: ยังไม่ถูกต้อง (คุณตอบ '{u_ans3}')")

        if u_ans4 == "orange":
            st.success("✅ ข้อ 4: ถูกต้อง")
            score += 1
        else:
            st.error(f"❌ ข้อ 4: ยังไม่ถูกต้อง (คุณตอบ '{u_ans4}')")

        if u_ans5 == "coconut":
            st.success("✅ ข้อ 5: ถูกต้อง")
            score += 1
        else:
            st.error(f"❌ ข้อ 5: ยังไม่ถูกต้อง (คุณตอบ '{u_ans5}')")

        if u_ans6 == "car":
            st.success("✅ ข้อ 6: ถูกต้อง")
            score += 1
        else:
            st.error(f"❌ ข้อ 6: ยังไม่ถูกต้อง (คุณตอบ '{u_ans6}')")

        if u_ans7 == "books":
            st.success("✅ ข้อ 7: ถูกต้อง")
            score += 1
        else:
            st.error(f"❌ ข้อ 7: ยังไม่ถูกต้อง (คุณตอบ '{u_ans7}')")

        if u_ans8 == "key":
            st.success("✅ ข้อ 8: ถูกต้อง")
            score += 1
        else:
            st.error(f"❌ ข้อ 8: ยังไม่ถูกต้อง (คุณตอบ '{u_ans8}')")

        if u_ans9 == "gift":
            st.success("✅ ข้อ 9: ถูกต้อง")
            score += 1
        else:
            st.error(f"❌ ข้อ 9: ยังไม่ถูกต้อง (คุณตอบ '{u_ans9}')")

        if u_ans10 == "mango":
            st.success("✅ ข้อ 10: ถูกต้อง")
            score += 1
        else:
            st.error(f"❌ ข้อ 10: ยังไม่ถูกต้อง (คุณตอบ '{u_ans10}')")
 

    # ✏️ [พื้นที่สำหรับนักเรียน]: เพิ่มตรวจข้อ 3, 4 ตรงนี้

    st.info(f"🏆 ได้คะแนนรวม: {score} คะแนน")

    if score >= 5:
        st.success("🎉 You win!")
    else:
        st.error("💀 You lose!")


# ----------------------------------------------------
# 1. ปุ่มเริ่มเล่นเกม
# ----------------------------------------------------
st.button("🎮 เริ่มเล่นเกม", on_click=reset_game)

# 2. แถบแสดงเวลานับถอยหลัง
if "start" in st.session_state and not st.session_state.get("is_ended", False):
    time_left = int(30 - (time.time() - st.session_state.start))

    if time_left > 0:
        st.error(f"⏳ เหลือเวลา: {time_left} วินาที")
    else:
        st.session_state.is_ended = True
        st.rerun()

st.divider()

# 3. ช่องรับคำตอบ (ใช้ value ผูกกับตัวแปรตรงๆ เพื่อสั่งเคลียร์ได้)
ans1 = st.text_input(
    "ข้อ 1: An `a _ _ l e` a day keeps the doctor away. 🍎",
    value=st.session_state.ans1_val,
)
ans2 = st.text_input(
    "ข้อ 2: Cats love to eat `f _ s h`. 🐟",
    value=st.session_state.ans2_val,
)
ans3 = st.text_input(
    "ข้อ 3: Monkeys love eating `b _ n _ n _`. 🍌",
    value=st.session_state.ans3_val,
)
ans4 = st.text_input(
    "ข้อ 4: Drink fresh `o _ a _ g _` juice in the morning. 🍊",
    value=st.session_state.ans4_val,
)
ans5 = st.text_input(
    "ข้อ 5: Summer drink inside a `c _ c _ n _ t`. 🥥",
    value=st.session_state.ans5_val,
)
ans6 = st.text_input(
    "ข้อ 6: We drive a `c _ r` to school. 🚗",
    value=st.session_state.ans6_val,
)
ans7 = st.text_input(
    "ข้อ 7: Read `b _ _ k _` in the library. 📚",
    value=st.session_state.ans7_val,
)
ans8 = st.text_input(
    "ข้อ 8: Use a `k _ y` to open the door. 🔑",
    value=st.session_state.ans8_val,
)
ans9 = st.text_input(
    "ข้อ 9: A birthday `g _ f _` wrapped in ribbon. 🎁",
    value=st.session_state.ans9_val,
)
ans10 = st.text_input(
    "ข้อ 10: Sweet yellow `m _ n _ o` with sticky rice. 🥭",
    value=st.session_state.ans10_val,
)

# อัปเดตค่าล่าสุดเข้าตัวแปร
st.session_state.ans1_val = ans1
st.session_state.ans2_val = ans2

# ✏️ [พื้นที่สำหรับนักเรียน]: เพิ่มข้อ 3, 4 ตรงนี้
st.session_state.ans3_val = ans3
st.session_state.ans4_val = ans4
st.session_state.ans5_val = ans5
st.session_state.ans6_val = ans6
st.session_state.ans7_val = ans7
st.session_state.ans8_val = ans8
st.session_state.ans9_val = ans9
st.session_state.ans10_val = ans10

# 4. ปุ่มส่งคำตอบ
if "start" in st.session_state and not st.session_state.get("is_ended", False):
    if st.button("📥 ส่งคำตอบ"):
        st.session_state.is_ended = True
        st.rerun()

    time.sleep(1)
    st.rerun()

# 5. แสดง Dialog ผลลัพธ์
if st.session_state.get("is_ended", False):
    show_result_dialog(ans1, ans2, ans3, ans4, ans5, ans6, ans7, ans8, ans9, ans10)

st.divider()
st.write("นางเมธาสิทธิ์ ปานมีทรัพย์ เลขที่ 6 ม.4/5")
