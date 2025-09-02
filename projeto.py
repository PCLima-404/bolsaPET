import folium
from folium.plugins import HeatMap

mapa = folium.Map(location=[-14.868, -40.847], zoom_start=14)

pontos = [
    {
        "id": "1",
        "nome": "Policlínica Dr. Ademário Silva Santos",
        "coords": [-14.8368, -40.8393],
        "pontuacao": 1.0,
        "telefone": "(77) 9999-0001",
        "endereco": "Rua A, 123",
        "horario": "08:00 - 17:00"
    },
    {
        "id": "2",
        "nome": "Centro de Saúde Dr. João Melo Filho",
        "coords": [-14.8730, -40.85597],
        "pontuacao": 0.8,
        "telefone": "(77) 9999-0002",
        "endereco": "Rua B, 456",
        "horario": "07:30 - 16:30"
    },
    {
        "id": "3",
        "nome": "Policlínica Dr. Ademário Silva Santos 2",
        "coords": [-14.8730, -40.85597],
        "pontuacao": 0.95,
        "telefone": "(77) 9999-0003",
        "endereco": "Rua C, 789",
        "horario": "08:00 - 18:00"
    },
    {
        "id": "4",
        "nome": "Unidade de Saúde Morada dos Pássaros",
        "coords": [-14.8665, -40.8398],
        "pontuacao": 0.6,
        "telefone": "(77) 9999-0004",
        "endereco": "Rua D, 321",
        "horario": "08:00 - 17:00"
    },
    {
        "id": "5",
        "nome": "Unidade de Saúde Nova Cidade",
        "coords": [-14.8690, -40.8580],
        "pontuacao": 0.5,
        "telefone": "(77) 9999-0005",
        "endereco": "Rua E, 654",
        "horario": "08:00 - 17:00"
    },
    {
        "id": "6",
        "nome": "Unidade de Saúde Nestor Guimarães",
        "coords": [-14.8605, -40.8455],
        "pontuacao": 0.55,
        "telefone": "(77) 9999-0006",
        "endereco": "Rua F, 987",
        "horario": "08:00 - 17:00"
    },
]

grupo_pontos = folium.FeatureGroup(name="Pontos de Referência")
for p in pontos:
    html_popup = f"""
    <b>{p['nome']}</b><br>
    Telefone: {p.get('telefone', 'N/A')}<br>
    Endereço: {p.get('endereco', 'N/A')}<br>
    Horário: {p.get('horario', 'N/A')}<br>
    """
    folium.Marker(
        icon=folium.Icon(icon="medkit", prefix="fa", color="red"),
        location=p["coords"],
        tooltip=p["nome"],
        popup=folium.Popup(html_popup, max_width=300) 
    ).add_to(grupo_pontos)

mapa.add_child(grupo_pontos)

grupo_calor = folium.FeatureGroup(name="Mapa de Calor", show=False)
HeatMap(
    [[p["coords"][0], p["coords"][1], p["pontuacao"]] for p in pontos],
    radius=25,      
    blur=15,        
    max_val=1.0,     
    gradient={0.2: 'red', 0.5: 'orange', 1.0: 'darkred'}  
).add_to(grupo_calor)

mapa.add_child(grupo_calor)

folium.LayerControl().add_to(mapa)


mapa.save("mapa.html")
print("Mapa gerado! Abra o arquivo 'mapa.html' no navegador.")
