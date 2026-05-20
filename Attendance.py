import streamlit as st

st.set_page_config(page_title="Attendance Calculator")

st.title("📊 Attendance Percentage Checker (Using Absents)")

st.write("Enter total classes and number of absents:")

# Inputs
total_classes = st.number_input("Total Classes Conducted", min_value=0)
absent_classes = st.number_input("Number of Classes Absent", min_value=0)

# Button
if st.button("Calculate"):
    if total_classes == 0:
        st.warning("Total classes cannot be zero!")
    elif absent_classes > total_classes:
        st.error("Absents cannot be more than total classes!")
    else:
        attended = total_classes - absent_classes
        percentage = (attended / total_classes) * 100

        st.success(f"Your Attendance is: {percentage:.2f}%")

        # Extra info
        if percentage >= 75:
            st.info("You have good attendance!")
        else:
            # Calculate how many classes to attend continuously to reach 75%
            needed = int(((0.75 * total_classes) - attended) / 0.25) + 1
            st.warning(f" Attend next {needed} classes continuously to reach 75%")
            
           
#Website link           
#https://stu-attendance-percentage.streamlit.app/
