import streamlit as st
import random

st.set_page_config(page_title="Health & Height Predictor Pro", page_icon="📏")

# ส่วนหัว
st.markdown("<h1 style='text-align:center; color:#2e86de;'>📏 วิเคราะห์ส่วนสูงและสุขภาพ</h1>", unsafe_allow_html=True)

st.divider()

# กรอกข้อมูล
st.subheader("กรอกข้อมูลของคุณ")

father_h = st.number_input("ส่วนสูงคุณพ่อ (ซม.)", min_value=0.0, step=0.1)
mother_h = st.number_input("ส่วนสูงคุณแม่ (ซม.)", min_value=0.0, step=0.1)
self_h = st.number_input("ส่วนสูงของคุณ (ซม.)", min_value=0.0, step=0.1)
weight = st.number_input("น้ำหนักของคุณ (กก.)", min_value=0.0, step=0.1)

gender = st.radio("เพศของคุณ", ["ชาย ♂", "หญิง ♀"])

# ปุ่มคำนวณ
if st.button("คำนวณและวิเคราะห์"):
    try:
        # 1. คำนวณ MPH ส่วนสูงเป้าหมาย
        if gender == "ชาย ♂":
            target_h = (father_h + mother_h + 13) / 2
        else:
            target_h = (father_h + mother_h - 13) / 2

        # 2. คำนวณ BMI
        bmi = weight / ((self_h / 100) ** 2)

        # 3. จัดกลุ่ม BMI
        if bmi < 18.5:
            status = "น้ำหนักน้อย (Underweight)"
            color = "#3498db"
            advices = [
                "เน้นทานโปรตีนและคาร์โบไฮเดรตที่มีประโยชน์เพื่อเพิ่มมวลกล้ามเนื้อ",
                "ทานมื้อย่อยเพิ่มระหว่างวัน และอย่าลืมดื่มนมแคลเซียมสูง",
                "ออกกำลังกายแบบแรงต้าน (Weight Training) เพื่อสร้างกล้ามเนื้อ"
            ]
        elif 18.5 <= bmi < 23:
            status = "สมส่วน (Normal)"
            color = "#2ecc71"
            advices = [
                "สุขภาพดี! รักษาการกินอาหารให้ครบ 5 หมู่ต่อไป",
                "ออกกำลังกายสม่ำเสมอ สัปดาห์ละ 150 นาที",
                "พักผ่อนให้เพียงพอเพื่อซ่อมแซมร่างกาย"
            ]
        elif 23 <= bmi < 25:
            status = "น้ำหนักเกิน (Overweight)"
            color = "#f1c40f"
            advices = [
                "ลดของหวานและน้ำอัดลม เพิ่มผักผลไม้",
                "เดินหรือทำ Cardio 30 นาทีต่อวัน",
                "ดื่มน้ำเปล่าเยอะขึ้น"
            ]
        else:
            status = "โรคอ้วน (Obese)"
            color = "#e67e22"
            advices = [
                "หลีกเลี่ยงอาหารทอดและมัน",
                "ว่ายน้ำเพื่อลดแรงกระแทก",
                "ปรึกษาโภชนากรเพื่อวางแผน"
            ]

        # แสดงผลลัพธ์
        st.subheader("ผลลัพธ์")

        st.markdown(
            f"<h3 style='color:#2c3e50;'>เป้าหมายส่วนสูงโดยประมาณ: {target_h:.1f} ซม.</h3>",
            unsafe_allow_html=True
        )

        st.markdown(
            f"<h3 style='color:{color};'>BMI ของคุณ: {bmi:.1f} — {status}</h3>",
            unsafe_allow_html=True
        )

        selected_advice = random.choice(advices)

        st.info(
            f"""
            ### ผลวิเคราะห์สุขภาพ  
            {selected_advice}

            **เคล็ดลับความสูง:** กระโดดเชือกวันละ 15–20 นาที  
            **เคล็ดลับ Growth Hormone:** เข้านอนก่อน 22:00 น.  
            """
        )

    except ZeroDivisionError:
        st.error(" ส่วนสูงต้องไม่เป็นศูนย์")
    except:
        st.error(" กรุณากรอกข้อมูลให้ครบถ้วนและถูกต้อง")

        st.markdown("<h5>เด็กชาย เทพาธิป บัณฑิต เลขที่ 18</h5>", unsafe_allow_html=True)