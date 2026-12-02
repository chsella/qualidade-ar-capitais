from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
# ETAPA 08 — MVP FUNCIONAL
# MonitorAr Analytics

import gradio as gr
import pandas as pd
import numpy as np
import joblib

modelo_mvp = joblib.load(
    "modelos/modelo_final.joblib"
)

variaveis_mvp = joblib.load(
    "modelos/variaveis.joblib"
)

def classificar_qualidade(
    so2, no2, pm10, pm25, co, o3,
    hora, mes, dia_semana
):

    concentracoes = [
        so2, no2, pm10, pm25, co, o3
    ]

    if all(v is None for v in concentracoes):
        raise gr.Error(
            "Informe pelo menos uma concentração."
        )

    if any(
        v is not None and v < 0
        for v in concentracoes
    ):
        raise gr.Error(
            "As concentrações não podem ser negativas."
        )

    valores = concentracoes + [
        int(hora),
        int(mes),
        int(dia_semana)
    ]

    entrada = pd.DataFrame(
        [valores],
        columns=variaveis_mvp
    ).astype(float)

    previsao = modelo_mvp.predict(entrada)[0]

    probabilidades = (
        modelo_mvp.predict_proba(entrada)[0]
    )

    resultado = {
        str(classe): float(probabilidade)
        for classe, probabilidade in zip(
            modelo_mvp.classes_,
            probabilidades
        )
    }

    mensagem = (
        f"### Classe estimada: {previsao}\n\n"
        "**Modelo:** Random Forest\n\n"
        "**F1 macro informado no teste:** 0,3217\n\n"
        "Protótipo acadêmico experimental. "
        "Não substitui o monitoramento oficial "
        "nem deve orientar decisões de saúde."
    )

    return mensagem, resultado


with gr.Blocks(
    title="MonitorAr Analytics"
) as app:

    gr.Markdown(
        """
        # MonitorAr Analytics
        ### Classificador Inteligente da Qualidade do Ar

        Projeto Aplicado — Ciência de Dados

        Informe as concentrações na mesma unidade
        e escala da base original MonitorAr.
        Campos vazios serão tratados pelo pipeline.

        **Atenção:** ferramenta experimental,
        não destinada à emissão de alertas oficiais.
        """
    )

    with gr.Row():

        with gr.Column():

            gr.Markdown("### Concentrações")

            so2 = gr.Number(
                label="Dióxido de Enxofre (SO₂)",
                value=5.48
            )

            no2 = gr.Number(
                label="Dióxido de Nitrogênio (NO₂)",
                value=23.97
            )

            pm10 = gr.Number(
                label="Material Particulado PM10",
                value=20.67
            )

            pm25 = gr.Number(
                label="Material Particulado PM2,5",
                value=12.5
            )

            co = gr.Number(
                label="Monóxido de Carbono (CO)",
                value=0.490
            )

            o3 = gr.Number(
                label="Ozônio (O₃)",
                value=23.39
            )

            gr.Markdown("### Informações temporais")

            hora = gr.Slider(
                0, 23,
                value=0,
                step=1,
                label="Hora"
            )

            mes = gr.Slider(
                1, 12,
                value=1,
                step=1,
                label="Mês"
            )

            dia_semana = gr.Slider(
                0, 6,
                value=2,
                step=1,
                label="Dia da semana (0=segunda)"
            )

            botao = gr.Button(
                "Classificar qualidade do ar",
                variant="primary"
            )

        with gr.Column():

            gr.Markdown("### Resultado da classificação")

            saida = gr.Markdown()

            probabilidades_saida = gr.Label(
                label="Probabilidades estimadas",
                num_top_classes=5
            )

            gr.Markdown(
                """
                ### Classes do projeto

                - Boa: 0 a 40
                - Moderada: acima de 40 até 80
                - Ruim: acima de 80 até 120
                - Muito ruim: acima de 120 até 200
                - Péssima: acima de 200 até 400

                ### Limitações

                O modelo apresentou dificuldades
                para identificar classes graves.
                A meta de F1 macro não foi atingida.
                """
            )

    botao.click(
        fn=classificar_qualidade,
        inputs=[
            so2, no2, pm10, pm25, co, o3,
            hora, mes, dia_semana
        ],
        outputs=[
            saida,
            probabilidades_saida
        ]
    )

if __name__ == "__main__":
    app.launch()

