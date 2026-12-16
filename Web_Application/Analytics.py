import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

st.title("Streamlit + Matplotlib")

with st.container(horizontal=True):
    quarter = st.segmented_control(
        "Functions", ["sin(x)", "cos(x)", "tan(x)", "e^x"],
        default="sin(x)", required = True,
    )

if quarter == "sin(x)":  
    freq = st.slider("Frequency", 1, 10, 3)
    amp = st.slider("Amplitude", 0.1, 5.0, 1.0)
    
    x = np.linspace(0, 2 * np.pi, 500)
    y = amp * np.sin(freq * x)
    
    fig, ax = plt.subplots()
    ax.plot(x, y)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Sine wave")
    
    st.pyplot(fig)
elif quarter == "cos(x)":
    freq = st.slider("Frequency", 1, 10, 3)
    amp = st.slider("Amplitude", 0.1, 5.0, 1.0)
    
    x = np.linspace(0, 2 * np.pi, 500)
    y = amp * np.cos(freq * x)
    
    fig, ax = plt.subplots()
    ax.plot(x, y)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Cosine wave")
    
    st.pyplot(fig)
elif quarter == "tan(x)":
    amp = st.slider("Amplitude", 0.1, 5.0, 1.0)
    
    x = np.linspace(0, 2 * np.pi, 500)
    y = amp * np.tan(x)
    
    fig, ax = plt.subplots()
    ax.plot(x, y)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Tangent wave")

    st.pyplot(fig)
elif quarter == "e^x":
    A = st.slider("A", 1, 10, 1)

    x = np.linspace(0, 20, 1000)
    y = A * np.exp(x)

    fig = plt.figure()
    plt.plot(x, y)
    plt.title("Exponential")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.show()

    st.pyplot(fig)

