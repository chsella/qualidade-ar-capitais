# MonitorAr Analytics — Qualidade do ar nas capitais brasileiras

Projeto Aplicado — Ciência de Dados. Protótipo acadêmico de classificação contemporânea do IQAr, não de previsão futura.

## Dados e método
Fonte: [MonitorAr 2025 — MMA](https://dados.mma.gov.br/dataset/5be05b46-3bda-4f6e-9bf2-810e716fff33/resource/e4f35322-b8a7-423c-bc12-21bbd0804a0a/download/dados_monitorar_2025.zip). Base original: 4.926.747 registros; dez capitais identificadas. Corte cronológico: 20/10/2025. Treino tratado: 153.351 observações; teste: 80.859, em nove capitais. Unidade de análise: estação e horário; alvo: maior IQAr disponível. Classes: Boa 0–40, Moderada >40–80, Ruim >80–120, Muito ruim >120–200, Péssima >200–400 (limite operacional). Seis concentrações e três atributos temporais. Imputação por mediana dentro do pipeline. TimeSeriesSplit por dias, cinco folds; comparação entre baseline majoritário, Random Forest e regressão logística.

## Resultados
Random Forest selecionado pela validação temporal. No teste: acurácia 91,47%; F1 macro 0,3217 (meta 0,70 não atingida). Nenhum acerto nas duas classes mais graves. São Paulo não aparece no teste tratado. A seleção de concentrações condicionada à disponibilidade do IQAr pode introduzir viés. Não é possível garantir que versões anteriores não tenham consultado o teste. Consulte o relatório e os CSVs para detalhes.

## Como executar
Em um ambiente Python compatível com as dependências exportadas do Colab, na raiz do repositório:

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# Linux/macOS: source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```
Abra o endereço local exibido pelo Gradio. O modelo salvo permite demonstrar o MVP sem novo treinamento. Informe concentrações na unidade e escala da base original; campos vazios são imputados. Probabilidades não foram calibradas. Não utilizar para alertas oficiais ou decisões de saúde. Carregue somente modelos joblib de origem confiável.

## Reprodução da análise
O notebook `notebooks/01_analise_qualidade_ar_final.ipynb` preserva as saídas originais e pode ser aberto no Colab. O script `python scripts/01_analise.py` adapta as etapas 1–7 para execução local e baixa a fonte oficial. Requer conexão, memória e tempo de processamento; reexecutá-lo sobrescreve os resultados e refaz a avaliação, portanto use uma cópia separada para reprodução. A versão local foi verificada sintaticamente, mas não reexecutada integralmente. O notebook contém também a interface e a exportação específicas do Colab.

## Arquivos
- `dados/brutos/`: instruções para obter a fonte oficial.
- `dados/tratados/`: treino e teste com previsões armazenadas.
- `modelos/`: pipeline treinado e ordem dos atributos.
- `resultados/`: tabelas e nove gráficos.
- `relatorio/`: relatório técnico em PDF.
- `app.py`: MVP independente.

## Uso de IA
ChatGPT auxiliou na elaboração e revisão do código, documentação e apresentação dos resultados. A declaração detalhada está no relatório. Os resultados devem ser conferidos pelos responsáveis pela entrega.
