import streamlit as st

# Salario neto mensual
salario = 1800

# Guardamos los gastos en el estado de la sesión
if "gastos" not in st.session_state:
    st.session_state.gastos = []

st.title("💰 Control de Gastos Mensual")

# Formulario para registrar un gasto
with st.form(key="gasto_form"):
    fecha = st.text_input("Fecha del gasto (dd/mm)")
    descripcion = st.text_input("Descripción del gasto")
    monto = st.number_input("Monto del gasto", min_value=0.0, step=0.01)
    registrar = st.form_submit_button("Registrar gasto")

    if registrar:
        if fecha and descripcion and monto > 0:
            st.session_state.gastos.append({
                "fecha": fecha,
                "descripcion": descripcion,
                "monto": monto
            })
            st.success("Gasto registrado correctamente.")
        else:
            st.error("Por favor completa todos los campos correctamente.")

# Botón para reiniciar todos los gastos
if st.button("🔄 Reiniciar todos los gastos"):
    st.session_state.gastos = []
    st.success("Todos los gastos han sido eliminados.")

# Mostrar resumen de gastos
st.header("📊 Resumen de Gastos")
total_gastado = sum(gasto["monto"] for gasto in st.session_state.gastos)
ahorro = salario - total_gastado

st.write(f"**Salario neto mensual:** ${salario}")
st.write(f"**Total gastado:** ${total_gastado}")
st.write(f"**Ahorro restante:** ${ahorro}")

# Mostrar detalle de los gastos
st.subheader("Detalle de gastos")
if st.session_state.gastos:
    for gasto in st.session_state.gastos:
        st.write(f"{gasto['fecha']} - {gasto['descripcion']}: ${gasto['monto']}")
else:
    st.write("No hay gastos registrados.")
