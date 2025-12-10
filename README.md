# 🗺️ Mapa Interativo de Unidades de Saúde com HeatMap  
### Projeto em Python utilizando **Folium** e **HeatMap**

Este projeto tem como objetivo gerar um **mapa interativo** exibindo unidades de saúde de Vitória da Conquista (BA), contendo **informações detalhadas**, **marcadores personalizados** e uma **camada de calor (HeatMap)** que representa a pontuação atribuída a cada unidade.

O resultado final é exportado para o arquivo **`mapa.html`**, podendo ser aberto em qualquer navegador.

---

## 📌 Funcionalidades Implementadas

- Exibição de mapa centrado em Vitória da Conquista.
- Marcação de pontos de unidades de saúde com:
  - Nome
  - Telefone
  - Endereço
  - Horário de atendimento
- Marcadores personalizados com ícone de saúde (medkit).
- Criação de **camada de calor (HeatMap)** baseada na pontuação de cada ponto.
- Controle de camadas (marcadores e heatmap).
- Exportação do mapa para **arquivo HTML interativo**.

  
---

## 🧪 Tecnologias Utilizadas

- **Python 3**
- **Folium**
- **Folium.plugins.HeatMap**

---

## ▶️ Como Executar o Projeto

### 1️⃣ Instale as dependências  
Caso ainda não tenha Folium instalado:

## 🧭 Pontos Plotados no Mapa

Cada unidade contém:

- **Nome da unidade**
- **Coordenadas geográficas**
- **Pontuação** (usada no HeatMap)
- **Telefone**
- **Endereço**
- **Horário de funcionamento**

Essas informações aparecem ao clicar no marcador.

---

## 🔥 Sobre o HeatMap

O HeatMap utiliza as pontuações para indicar intensidade no mapa:

- **Vermelho** → menor intensidade  
- **Laranja** → média intensidade  
- **Vermelho escuro** → maior intensidade  


}

```bash
pip install folium

python projeto.py

mapa.html

