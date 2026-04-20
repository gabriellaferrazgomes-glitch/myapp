import pandas as pd
import scipy.stats
import streamlit as st
import time

if 'experiment_no' not in st.session_state:
    st.session_state['experiment_no'] = 0

if 'df_experiment_results' not in st.session_state:
    st.session_state['df_experiment_results'] = pd.DataFrame(
        columns=['experiment_no', 'number_of_trials', 'mean']
    )

st.header('Jogando uma moeda')

chart = st.line_chart([0.5])

def toss_coin(n):
    trial_outcomes = scipy.stats.bernoulli.rvs(p=0.5, size=n)

    outcome_0 = 0
    outcome_1 = 0

    for i in range(n):
        if trial_outcomes[i] == 0:
            outcome_0 += 1
        else:
            outcome_1 += 1

        mean = outcome_1 / (outcome_0 + outcome_1)
        chart.add_rows([mean])
        time.sleep(0.05)

    st.session_state['experiment_no'] += 1

    new_row = pd.DataFrame(
        [[st.session_state['experiment_no'], n, mean]],
        columns=['experiment_no', 'number_of_trials', 'mean']
    )

    st.session_state['df_experiment_results'] = pd.concat(
        [st.session_state['df_experiment_results'], new_row],
        ignore_index=True
    )

number_of_trials = st.slider("Número de tentativas?", 1, 1000, 10)
start_button = st.button("Executar")

if start_button:
    st.write(f"Executando o experimento de {number_of_trials} tentativas.")
    toss_coin(number_of_trials)

st.dataframe(st.session_state['df_experiment_results'])
