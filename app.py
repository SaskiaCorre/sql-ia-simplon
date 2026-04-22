import plotly.express as px
import pandas as pd

données = pd.read_csv('https://docs.google.com/spreadsheets/d/e/2PACX-1vSC4KusfFzvOsr8WJRgozzsCxrELW4G4PopUkiDbvrrV2lg0S19-zeryp02MC9WYSVBuzGCUtn8ucZW/pub?output=csv')

figure = px.pie(données, values='qte', names='region', title='quantité vendue par région')

figure.write_html('ventes-par-region.html')

print('ventes-par-région.html généré avec succès !')

figure1 = px.pie(données, values='qte', names='produit', title='quantité vendue par produit')
figure1.write_html('ventes-par-produit.html')
print('ventes-par-produit.html généré avec succès !')

données['ca'] = données['prix'] * données['qte']
ca_produit = données.groupby("produit")["ca"].sum().reset_index()
figure2 = px.pie(ca_produit, values='ca', names='produit', title='CA par produit')
figure2.write_html('ca-par-produit.html')
print('ca-par-produit.html généré avec succès !')