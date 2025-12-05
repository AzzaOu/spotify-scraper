import requests
from bs4 import BeautifulSoup
import pandas as pd
import matplotlib.pyplot as plt
import os

# Fonction pour scrapper une page
def scrape_site(url):
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.content, "html.parser")

    # Extraire les informations importantes sans inclure les images
    title = soup.title.string if soup.title else "Non spécifié"
    description = soup.find("meta", {"name": "description"})
    description = description["content"] if description else "Non spécifiée"
    keywords = soup.find("meta", {"name": "keywords"})
    keywords = keywords["content"] if keywords else "Non spécifiés"

    # Recherche de la date et des informations sur le réalisateur (si disponibles)
    footer_text = soup.find("footer").text if soup.find("footer") else "Non spécifié"
    date = "2020s" if "202" in footer_text else "Non spécifiée"
    developer = "Spotify" if "Spotify" in footer_text else "Non spécifié"

    return {
        "Titre": title,
        "Description": description,
        "Mots-clés": keywords,
        "Date de création (estimée)": date,
        "Réalisateur": developer,
        "URL": url
    }

# Fonction pour télécharger les images
def download_image(img_url, folder_path="images"):
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
    
    response = requests.get(img_url)
    if response.status_code == 200:
        img_name = os.path.join(folder_path, img_url.split("/")[-1])
        with open(img_name, 'wb') as f:
            f.write(response.content)
        print(f"Image téléchargée : {img_name}")
    else:
        print("Erreur lors du téléchargement de l'image.")

# Liste des URLs à scrapper
urls = [
    "https://www.spotify.com/",
    "https://www.spotify.com/about-us/",
    # Ajouter d'autres pages ici
]

# Liste pour stocker les données extraites
scraped_data = []

# Scraper chaque URL et sauvegarder les données
for url in urls:
    data = scrape_site(url)
    scraped_data.append(data)

# Convertir en DataFrame pandas
df = pd.DataFrame(scraped_data)

# Sauvegarder dans un fichier CSV
df.to_csv('spotify_metadata.csv', index=False)

# Afficher les données extraites
print("Données extraites :")
print(df)

# Analyser la fréquence des mots-clés
keywords_series = df['Mots-clés'].str.split(',').explode().str.strip()
keyword_counts = keywords_series.value_counts()

# Affichage des mots-clés
print("\nAnalyse des mots-clés :")
print(keyword_counts)

# Visualisation des mots-clés
keyword_counts.plot(kind='bar', figsize=(10, 6))
plt.title('Fréquence des mots-clés')
plt.xlabel('Mots-clés')
plt.ylabel('Fréquence')
plt.show()
