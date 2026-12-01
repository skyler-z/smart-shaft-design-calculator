import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

from calculations import (
    calculate_shaft_diameter,
    calculate_shear_stress,
    calculate_factor_of_safety
)

st.set_page_config(
    page_title="Smart Shaft Design Calculator",
    page_icon="⚙️",
    layout="wide"
)

st.title("⚙️ Smart Shaft Design Calculator")
st.caption("Mechanical Engineering | Solid Circular Shaft Design")

st.divider()

st.subheader("Design Input Parameters")

col1, col2, col3 = st.columns(3)

with col1:
    bending = st.number_input(
        "Bending Moment (N.mm)",
        min_value=0.0,
        value=50000.0,
        step=5000.0
    )

with col2:
    torque = st.number_input(
        "Torque (N.mm)",
        min_value=0.0,
        value=30000.0,
        step=5000.0
    )

with col3:
    allowable_stress = st.number_input(
        "Allowable Shear Stress (N/mm²)",
        min_value=0.1,
        value=40.0,
        step=5.0
    )

if bending == 0 and torque == 0:
    st.warning("Enter a non-zero bending moment or torque.")
else:
    results = calculate_shaft_diameter(
        bending,
        torque,
        allowable_stress
    )

    diameter = results["required_diameter"]
    equivalent_moment = results["equivalent_twisting_moment"]

    actual_stress = calculate_shear_stress(
    equivalent_moment,
    diameter
)

    fos = calculate_factor_of_safety(
        allowable_stress,
        actual_stress
    )

    st.divider()
    st.subheader("Calculated Results")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Required Shaft Diameter",
        f"{diameter:.2f} mm"
    )

    c2.metric(
        "Equivalent Twisting Moment",
        f"{equivalent_moment:.2f} N.mm"
    )

    c3.metric(
        "Factor of Safety",
        f"{fos:.2f}"
    )

    st.subheader("Shaft Visualization")

    fig = plt.figure(figsize=(9, 3))
    ax = fig.add_subplot(111, projection="3d")

    x = np.linspace(0, 1, 50)
    theta = np.linspace(0, 2 * np.pi, 50)

    X, THETA = np.meshgrid(x, theta)

    radius = diameter / 2

    Y = radius * np.cos(THETA)
    Z = radius * np.sin(THETA)

    ax.plot_surface(X, Y, Z, alpha=0.8)

    ax.set_xlabel("Shaft Length (illustrative)")
    ax.set_ylabel("Diameter direction")
    ax.set_zlabel("Diameter direction")

    ax.set_title(f"Solid Circular Shaft | d = {diameter:.2f} mm")

    st.pyplot(fig)
    plt.close(fig)

    st.success("Shaft design calculation completed.")

    st.caption(
        "Design basis: Maximum shear stress theory. "
        "This is a preliminary sizing calculator, not a complete "
        "industrial shaft design verification."
    )