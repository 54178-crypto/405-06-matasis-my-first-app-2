import streamlit as st

st.title("แอปพลิเคชันคำนวณส่วนลดสินค้าและ VAT 7%")


price = st.number_input("กรุณากรอกราคาเต็มของสินค้า (บาท)", min_value=0.0, step=10.0)
discount_percent = st.number_input("กรุณากรอกเปอร์เซ็นต์ส่วนลด (%)", min_value=0.0, max_value=100.0, step=1.0)


if st.button("คำนวณราคาสุทธิ"):
    
    discount_amount = price * (discount_percent / 100)
    price_after_discount = price - discount_amount
    vat = price_after_discount * 0.07
    net_price = price_after_discount + vat

    
    st.subheader("สรุปรายการคำนวณ")
    st.write(f"ราคาเต็มสินค้า: {price:,.2f} บาท (ส่วนลด {discount_percent:.0f}%)")
    st.write(f"ส่วนลดที่ได้รับ: {discount_amount:,.2f} บาท")
    st.write(f"ภาษีมูลค่าเพิ่ม (VAT 7%): {vat:,.2f} บาท")
    st.success(f"ราคาสุทธิที่ต้องจ่าย: {net_price:,.2f} บาท")
    st.divider()
    st.write("เมธาสิทธิ์ ปานมีทรัพย์ เลขที่ 6 ม.4/5")
