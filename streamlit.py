import streamlit as st
import numpy 
import pandas
st.title("Hello Everyone! This is my second Streamlit Application !")
data1=pandas.DataFrame({
    "Emp_ID":[101,102,103,104],
    "Emp_Name":["Sachin","Rahul","Virat","Yash"]
})
st.write(data1)
data2=pandas.DataFrame(numpy.random.randn(25,3),columns=["A","B","C"])
st.bar_chart(data2)