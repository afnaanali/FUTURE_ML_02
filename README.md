# Support Ticket Classification & Prioritization System

## 📌 Project Overview
This project is an end-to-end Machine Learning pipeline designed to automate the triage of customer support tickets. By analyzing the raw text of customer complaints, the system automatically predicts the **Ticket Category** (e.g., Billing, Technical Issue) and the **Ticket Priority** (e.g., High, Medium, Low). 

This automation acts as a "Virtual Dispatcher," routing tickets to the correct department instantly and allowing human agents to focus on solving high-priority issues first, thereby significantly reducing response times and improving overall customer satisfaction.

## 🛠️ Technology Stack
* **Language:** Python
* **Data Manipulation:** Pandas, NumPy
* **NLP Processing:** NLTK (Natural Language Toolkit)
* **Machine Learning:** Scikit-learn (Naive Bayes, Logistic Regression, Random Forest, Linear SVM)
* **Visualization:** Matplotlib, Seaborn
* **Environment:** Jupyter Notebook

## 📂 Project Structure
```text
customer_support_system/
├── archive/                  # Older versions and unused files
├── data/
│   ├── raw/                  # Original raw dataset
│   └── processed/            # Cleaned data after NLP preprocessing
├── models/                   # Saved Scikit-learn models (.joblib)
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_text_preprocessing.ipynb
│   ├── 03_feature_engineering.ipynb
│   ├── 04_machine_learning_models.ipynb
│   ├── 05_model_evaluation.ipynb
│   ├── 06_final_prediction_system.ipynb
│   └── 07_save_and_load_model.ipynb
├── src/
│   └── preprocessing.py      # Modular text cleaning functions
├── Business_Impact_Report.md # Analysis of real-world value
├── requirements.txt          # Python dependencies
└── README.md                 # Project documentation
```

## 🚀 Workflow & Methodology

1. **Data Understanding (EDA):** Analyzed the distribution of ticket categories, priority levels, and text lengths to understand the balance of the dataset.
2. **Text Preprocessing:** Built a robust NLP pipeline using `nltk` and `re` to perform lowercasing, punctuation removal, tokenization, stopword removal, and lemmatization.
3. **Feature Engineering:** Used `TfidfVectorizer` to convert cleaned text strings into numerical matrices, heavily weighting rare, important keywords.
4. **Model Training:** Trained four different classification algorithms on an 80/20 train-test split for two separate target variables (Category and Priority).
5. **Model Evaluation:** Evaluated models using Accuracy, Precision, Recall, and F1-Score. Generated Confusion Matrices to visualize model mistakes.
6. **Persistence:** Exported the winning models and the fitted TF-IDF vectorizer using `joblib` for future deployment in production environments.

## 💡 How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd customer_support_system
   ```

2. **Create a virtual environment and install dependencies:**
   ```bash
   python -m venv venv
   # On Windows
   .\venv\Scripts\Activate.ps1
   # On Mac/Linux
   source venv/bin/activate
   
   pip install -r requirements.txt
   ```

3. **Start Jupyter Notebook:**
   ```bash
   jupyter notebook
   ```
   Navigate to the `notebooks/` folder and run them sequentially!

## 🤝 Conclusion
This project demonstrates a complete understanding of the real-world Machine Learning lifecycle—from raw data ingestion and modular code design to model evaluation and business impact reporting. It is ready to be integrated into a larger web application or API backend.
