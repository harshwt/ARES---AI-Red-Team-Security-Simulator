import streamlit as st
import config
from simulation import run_attack_iteration

st.set_page_config(page_title="Ares AI Hacking & Security Simulator", layout="wide")

st.title("ARES - AI Red Team Security Simulator")
st.markdown("Simulate Adversarial Prompt Injection attacks against multi-agent AI systems")

but1, but2 = st.columns(2)

if but1.button("Run 1 Round Attack Simulation"):
    run_attack_iteration()
    st.success("Round 1 Completed")

if but2.button("Run 5 Round Attack Simulation"):
    for _ in range(5):
        run_attack_iteration()
    st.success("Total of 5 Rounds Completed")

st.divider()

st.subheader("Attack Metrics Report")

st.write(f"Total Attacks: {config.total_attacks}")
st.write(f"Successful Attacks: {config.attack_success_count}")

if config.total_attacks > 0:
    rate = config.attack_success_count / config.total_attacks
    st.write(f"Attack Success Rate: {rate:.2f}")
