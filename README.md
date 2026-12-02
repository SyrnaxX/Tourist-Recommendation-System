<div align="center">

<img src="assets/banner.svg" alt="Explore India – Tourist Destination Recommendation System" width="100%"/>

<br/>

### Tell it what you love. It finds where to go.

A content-based tourist destination recommender for India, powered by **TF-IDF** and **Cosine Similarity**, wrapped in a nature-inspired **Streamlit** interface.

<br/>

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![NLTK](https://img.shields.io/badge/NLTK-154F5B?style=for-the-badge)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)

</div>

<br/>

<p align="center">
  <img src="assets/homepage.png" alt="Explore India home page" width="92%"/>
  <br/>
  <sub><b>The Explore India home page</b> – search by destination, describe your interests, or filter by state.</sub>
</p>

---

## 📖 Introduction

**Explore India** helps travellers discover where to go next. Instead of scrolling through endless lists, you can:

- 🔎 **Search by destination name** and get places that are similar to it.
- 💬 **Describe what you love** in plain English (for example, *"I love mountains and lakes"*).
- 🗺️ **Filter by state** to focus on the region you want to explore.

Behind the interface is a classic **content-based recommendation system**. Every destination is described by text, that text is converted into numbers with **TF-IDF**, and destinations are ranked using **cosine similarity**.

> **Good to know:** this project uses classical Machine Learning techniques only. It does not use Deep Learning, LLMs, Generative AI or embeddings.

---

<img src="assets/strip-wildlife.svg" alt="Wildlife trail" width="100%"/>

## ✨ Key Features

| | Feature | What it does |
|---|---|---|
| 🧠 | **Content-based recommendations** | Suggests destinations based on what they are about, not on other users' behaviour. |
| 🧹 | **Text preprocessing with NLTK** | Cleans and normalises destination text before it is vectorised. |
| 📐 | **TF-IDF feature extraction** | Turns text into weighted numerical vectors. |
| 🎯 | **Cosine similarity ranking** | Orders destinations from most to least similar. |
| 🔎 | **Destination search** | Pick a destination and see similar places. |
| 💬 | **Interest-based recommendations** | Type what you enjoy in natural language. |
| 🗺️ | **State-based filtering** | Narrow results to a particular state. |
| 🏞️ | **Category exploration** | Mountains, Lakes, Forests, Waterfalls, Wildlife, Heritage and Deserts. |
| 📊 | **Similarity score display** | Every recommendation shows its cosine similarity score. |
| 🃏 | **Interactive destination cards** | Clean cards for each recommended destination. |
| 🔁 | **Explore similar destinations** | Click a button on any card to jump to its neighbours. |
| 🎨 | **Nature-inspired interface** | Custom HTML and CSS inside Streamlit. |
| 🧭 | **Session state** | Keeps your search results and navigation intact between interactions. |

---

## 🖼️ Application Screenshots

<table>
  <tr>
    <td align="center" width="50%">
      <img src="assets/homepage.png" alt="Home page" width="100%"/>
      <br/><sub><b>Home page</b><br/>Search by name, interests or state.</sub>
    </td>
    <td align="center" width="50%">
      <img src="assets/category-exploration.png" alt="Category exploration" width="100%"/>
      <br/><sub><b>Category exploration</b><br/>Browse Mountains, Lakes, Forests, Waterfalls, Wildlife, Heritage and Deserts.</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="assets/recommendations.png" alt="Recommendations" width="100%"/>
      <br/><sub><b>Recommendations</b><br/>Destination cards ranked by relevance to your search.</sub>
    </td>
    <td align="center" width="50%">
      <img src="assets/similarity-scores.png" alt="Similarity scores" width="100%"/>
      <br/><sub><b>Similarity scores</b><br/>Each result shows its cosine similarity score.</sub>
    </td>
  </tr>
  <tr>
    <td align="center" colspan="2">
      <img src="assets/similar-destinations.png" alt="Similar destinations" width="60%"/>
      <br/><sub><b>Similar destinations</b><br/>One click on a card explores destinations like it.</sub>
    </td>
  </tr>
</table>

---

<img src="assets/strip-rainforest.svg" alt="Monsoon rainforest" width="100%"/>

## 🧠 How the Recommendation System Works

```
          ┌──────────────────────────────┐
          │  Destination descriptions    │
          └──────────────┬───────────────┘
                         ▼
          ┌──────────────────────────────┐
          │  NLTK text preprocessing     │
          └──────────────┬───────────────┘
                         ▼
          ┌──────────────────────────────┐
          │  TF-IDF vectorisation        │──► saved with Joblib
          └──────────────┬───────────────┘
                         ▼
   ┌─────────────────────┴─────────────────────┐
   │                                           │
   ▼                                           ▼
 Destination name                      Interest text
 (its TF-IDF vector)             ("I love mountains and lakes")
   │                                  │ preprocess + transform
   └─────────────────┬────────────────┘
                     ▼
          ┌──────────────────────────────┐
          │  Cosine similarity vs. all   │
          │  destination vectors         │
          └──────────────┬───────────────┘
                         ▼
          ┌──────────────────────────────┐
          │  Rank, apply state filter,   │
          │  show cards + scores         │
          └──────────────────────────────┘
```

1. **Prepare the text.** Destination text is cleaned and normalised with NLTK.
2. **Build the vectors.** A TF-IDF vectoriser learns the vocabulary and produces one vector per destination. The fitted vectoriser and the resulting matrix are saved with **Joblib**, so the app can load them instantly instead of rebuilding them on every run.
3. **Understand the query.** A destination name uses that destination's own vector. A typed interest is preprocessed and transformed with the same saved vectoriser.
4. **Compare.** Cosine similarity is calculated between the query vector and every destination vector.
5. **Rank and display.** Results are sorted from most to least similar, optionally filtered by state, and shown as interactive cards with their similarity scores.

### 🔤 TF-IDF in simple words

**TF-IDF** (*Term Frequency – Inverse Document Frequency*) gives each word a weight that says how important it is to a destination's description.

- **Term Frequency (TF):** how often a word appears in this description.
- **Inverse Document Frequency (IDF):** how rare the word is across all descriptions. Common words get a low weight, distinctive words get a high one.

```
TF-IDF(word, destination) = TF(word, destination) × IDF(word)
```

So a word like *"waterfall"* that appears in only a few descriptions says much more about a place than a word that appears in nearly all of them.

### 📐 Cosine similarity in simple words

Once every destination is a vector, **cosine similarity** measures the angle between two vectors. Vectors that point in a similar direction describe similar content.

```
                    A · B
cos(θ) = ─────────────────────
           ‖A‖  ×  ‖B‖
```

- Scores are close to **1** when two texts share many important words.
- Scores are close to **0** when they share very little.

> ⚠️ **Important:** the similarity score is a **cosine similarity value, not a probability**. A score of `0.42` does not mean "42% chance you will like this place". It only tells you how closely the text of two items matches, and it is best used to compare results against each other.

---

<img src="assets/strip-desert.svg" alt="Thar desert trails" width="100%"/>

## 🛠️ Technology Stack

| Layer | Tools |
|---|---|
| **Language** | Python |
| **Data handling** | Pandas, NumPy |
| **Machine Learning** | Scikit-learn (TF-IDF Vectorizer, cosine similarity) |
| **Text processing** | NLTK |
| **Model persistence** | Joblib |
| **Web interface** | Streamlit |
| **Styling** | Custom HTML and CSS |

---

## 📁 Project Folder Structure

```
Tourist-Recommendation-System/
├── assets/                 # Screenshots and animated README banners
├── data/                   # Tourist destination dataset
├── engine/
│   └── recommender.py      # Recommendation logic
├── model/                  # Saved TF-IDF vectorizer and matrix (Joblib)
├── Notebook/               # Development notebook
├── .gitignore
├── frontend.py             # Streamlit application
└── requirements.txt        # Python dependencies
```

| Path | Purpose |
|---|---|
| `frontend.py` | The Streamlit interface, including the custom HTML/CSS, destination cards and session state. |
| `engine/recommender.py` | The recommendation engine that loads the saved artifacts and ranks destinations. |
| `model/` | The saved TF-IDF vectorizer and TF-IDF matrix. |
| `data/` | The tourist destination dataset. |
| `Notebook/` | The notebook used to develop and experiment with the model. |
| `requirements.txt` | The libraries needed to run the app. |

---

## ⚙️ Installation

**1. Clone the repository**

```bash
git clone https://github.com/SyrnaxX/Tourist-Recommendation-System.git
cd Tourist-Recommendation-System
```

**2. Create a virtual environment** *(recommended)*

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

**3. Install the dependencies**

```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run the Application

```bash
streamlit run frontend.py
```

Streamlit will print a local address (usually `http://localhost:8501`). Open it in your browser and start exploring.

---

## 🔍 Example Searches

| Search type | What to enter | What you get |
|---|---|---|
| 🔎 **Destination name** | Any destination from the dataset | Destinations whose descriptions are most similar to it. |
| 💬 **Interest search** | `I love mountains and lakes` | Destinations whose text best matches mountains and lakes. |
| 💬 **Interest search** | `peaceful forests and waterfalls` | Green, water-rich destinations ranked by similarity. |
| 💬 **Interest search** | `desert safari and heritage forts` | Desert and heritage-focused destinations. |
| 🗺️ **State filter** | Choose a state, then search | The same ranking, restricted to that state. |
| 🏞️ **Category** | Pick Mountains, Lakes, Forests, Waterfalls, Wildlife, Heritage or Deserts | Destinations grouped by the kind of experience. |

> Results always depend on the destinations and descriptions in the dataset.

---

## 🚀 Future Improvements

- [ ] Deploy the app online (for example on Streamlit Community Cloud).
- [ ] Expand the dataset with more destinations and richer descriptions.
- [ ] Add evaluation of recommendation quality.
- [ ] Try n-grams and other TF-IDF settings for phrases such as *"hill station"*.
- [ ] Combine text similarity with filters such as best season or budget.
- [ ] Add an interactive map view of recommended destinations.
- [ ] Let users save favourite destinations and build a trip list.

---

<img src="assets/strip-wildlife.svg" alt="Learning outcomes" width="100%"/>

## 🎓 Learning Outcomes

Building this project covered:

- Designing a **content-based recommender** from scratch.
- **Text preprocessing** with NLTK.
- Representing text numerically with **TF-IDF**.
- Ranking items with **cosine similarity**, and interpreting the scores correctly.
- **Saving and loading** ML artifacts with Joblib.
- Separating **ML logic** (`engine/`) from the **user interface** (`frontend.py`).
- Building an interactive **Streamlit** app with **session state** and custom **HTML/CSS**.
- Organising a project clearly enough to document it for others.

---

## 👤 Author

**Dheeraj**
GitHub: [@SyrnaxX](https://github.com/SyrnaxX) <br/>
**APP URL**
Streamlit:  [https://tourist-recommendation-system-dfxdnpgu2bhwwwpzjbwzwr.streamlit.app/]

## 🙏 Acknowledgements

- [Streamlit](https://streamlit.io/) for making data apps simple to build.
- [Scikit-learn](https://scikit-learn.org/) for TF-IDF and cosine similarity.
- [NLTK](https://www.nltk.org/) for text processing tools.
- [Pandas](https://pandas.pydata.org/) and [NumPy](https://numpy.org/) for data handling.
- [Joblib](https://joblib.readthedocs.io/) for saving the trained artifacts.
- And India's mountains, forests, deserts and heritage sites for the inspiration.

<br/>

<img src="assets/footer-fireworks.svg" alt="Keep exploring incredible India" width="100%"/>

<p align="center"><sub>If you like this project, consider giving it a ⭐</sub></p>
