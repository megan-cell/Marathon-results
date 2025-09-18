import streamlit as st
import pandas as pd

df = pd.read_excel('top 100.xlsx', sheet_name='Sheet1')
wdf = pd.read_excel('top 100 w.xlsx', sheet_name='Sheet1')
st.title("Marathon Results Explorer")

gender = st.radio("Select gender:", ['Male', 'Female'])
if gender == 'Male':
    option = st.selectbox(
        "Choose an action:",
        [
            "Show top runners",
            "Show top runners with only their fastest results",
            "Filter by country with all performances",
            "Filter by country with top performance",
            "Top runners at specific courses",
            "Top performance by a runner"
        ]
    )

    if option == "Show top runners":
        top_n = st.number_input("How many top results would you like to see?", min_value=1, max_value=len(df), value=10)
        st.dataframe(df[['Name', 'Time']].head(top_n))

    elif option == "Show top runners with only their fastest results":
        filtered_df = df.drop_duplicates(subset='Name')
        top_n = st.number_input("How many top runners with only their fastest results?", min_value=1, max_value=len(filtered_df), value=10)
        st.dataframe(filtered_df[['Name', 'Time']].head(top_n))

    elif option == "Filter by country with all performances":
        country = st.text_input("Enter country code (e.g., GBR):")
        if country:
            filtered_df = df[df['Country'] == country]
            st.dataframe(filtered_df[['Name', 'Time']])

    elif option == "Filter by country with top performance":
        filtered_df = df.drop_duplicates(subset='Name')
        country = st.text_input("Enter country code (e.g., GBR):")
        if country:
            filtered_df = filtered_df[filtered_df['Country'] == country]
            st.dataframe(filtered_df[['Name', 'Time']])

    elif option == "Top runners at specific courses":
        course = st.text_input("Enter course name (e.g., London):")
        top_n = st.number_input("How many top runners at this course?", min_value=1, max_value=len(df), value=10)
        if course:
            filtered_df = df[df['Course'] == course]
            st.dataframe(filtered_df[['Name', 'Time']].head(top_n))

    elif option == "Top performance by a runner":
        name = st.text_input("Enter runner's full name (e.g., Eliud Kipchoge):")
        if name:
            filtered_df = df[df['Name'] == name]
            st.dataframe(filtered_df[['Name', 'Time', 'Course', 'Date']])
elif gender == 'Female':
    option = st.selectbox(
        "Choose an action:",
        [
            "Show top runners",
            "Show top runners with only their fastest results",
            "Filter by country with all performances",
            "Filter by country with top performance",
            "Top runners at specific courses",
            "Top performance by a runner"
        ]
    )

    if option == "Show top runners":
        top_n = st.number_input("How many top results would you like to see?", min_value=1, max_value=len(wdf), value=10)
        st.dataframe(wdf[['Name', 'Time']].head(top_n))

    elif option == "Show top runners with only their fastest results":
        filtered_df = wdf.drop_duplicates(subset='Name')
        top_n = st.number_input("How many top runners with only their fastest results?", min_value=1, max_value=len(filtered_df), value=10)
        st.dataframe(filtered_df[['Name', 'Time']].head(top_n))

    elif option == "Filter by country with all performances":
        country = st.text_input("Enter country code (e.g., GBR):")
        if country:
            filtered_df = wdf[wdf['Country'] == country]
            st.dataframe(filtered_df[['Name', 'Time']])

    elif option == "Filter by country with top performance":
        filtered_df = wdf.drop_duplicates(subset='Name')
        country = st.text_input("Enter country code (e.g., GBR):")
        if country:
            filtered_df = filtered_df[filtered_df['Country'] == country]
            st.dataframe(filtered_df[['Name', 'Time']])

    elif option == "Top runners at specific courses":
        course = st.text_input("Enter course name (e.g., London):")
        top_n = st.number_input("How many top runners at this course?", min_value=1, max_value=len(wdf), value=10)
        if course:
            filtered_df = wdf[wdf['Course'] == course]
            st.dataframe(filtered_df[['Name', 'Time']].head(top_n))

    elif option == "Top performance by a runner":
        name = st.text_input("Enter runner's full name (e.g., Paula Radcliffe):")
        if name:
            filtered_df = wdf[wdf['Name'] == name]
            st.dataframe(filtered_df[['Name', 'Time', 'Course', 'Date']])