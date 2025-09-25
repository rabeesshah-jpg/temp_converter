import streamlit as st

st.title("Temperature Converter")

# Step 1: Select unit
unit = st.radio(
    "Choose the input unit:",
    ("Celsius (°C)", "Fahrenheit (°F)", "Kelvin (K)"),
    horizontal=True
)

# Step 2: Enter temperature
temp = st.number_input(f"Enter temperature in {unit}:", step=0.1)

# Step 3: Conversion logic
if unit == "Celsius (°C)":
    celsius = temp
    fahrenheit = (celsius * 9/5) + 32
    kelvin = celsius + 273.15

elif unit == "Fahrenheit (°F)":
    fahrenheit = temp
    celsius = (fahrenheit - 32) * 5/9
    kelvin = celsius + 273.15

else:  # Kelvin
    kelvin = temp
    celsius = kelvin - 273.15
    fahrenheit = (celsius * 9/5) + 32

# Step 4: Show results
st.subheader("Converted Temperatures:")
st.write(f"Celsius: {celsius:.2f} °C")
st.write(f"Fahrenheit: {fahrenheit:.2f} °F")
st.write(f"Kelvin: {kelvin:.2f} K")
