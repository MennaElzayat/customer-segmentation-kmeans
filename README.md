# Customer Segmentation using K-Means

[![MIT License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python Version](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://python.org)
[![Category](https://img.shields.io/badge/Category-Unsupervised%20Learning-brightgreen.svg)]()

This repository contains the complete implementation and artifacts for the **Customer Segmentation using K-Means** project. 

## 📖 Overview
An unsupervised learning project grouping e-commerce buyers based on purchasing behaviors using K-Means and Principal Component Analysis.

---

## 🔍 Problem Statement & Objectives
* **Problem Statement:** A 'one-size-fits-all' marketing campaign is inefficient. Marketing teams need to target distinct groups of buyers with personalized offers.
* **Objective:** Build a customer segmentation model utilizing K-Means clustering and visualize clusters in a reduced dimension space using PCA.

---

## 🛠 Tech Stack & Methodology
* **Dataset Used:** Online Retail Dataset (UCI Machine Learning Repository).
* **Primary Technologies:** Python, Scikit-learn, PCA, K-Means, Seaborn, Matplotlib.
* **Key Methods:** RFM parsing, feature log-transformations, standard scaling, Elbow Method, Silhouette score analysis, dimensionality reduction.

---

## 📈 Results Summary
Identified 4 distinct consumer segments (VIP buyers, churn risk buyers, bargains hunters, new buyers) to tailor retail campaigns.

---

## 📂 Repository Structure
```text
customer-segmentation-kmeans/
├── data/                  # Raw and preprocessed dataset folders (gitignored)
├── docs/                  # Project documentations and specifications
├── images/                # Visualization charts, dashboards, and schematics
├── models/                # Trained serialization model files (.pkl, .h5, etc.)
├── notebooks/             # Step-by-step Jupyter development notebooks
│   └── customer-segmentation-kmeans_development.ipynb
├── src/                   # Production-ready Python source code scripts
│   └── src/segment.py
├── .gitignore             # Standard Python ignore file
├── LICENSE                # MIT Open-source license
├── README.md              # Detailed repository handbook
└── requirements.txt       # Environment dependencies list
```

---

## 🚀 Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com/mennaelzayat/customer-segmentation-kmeans.git
   cd customer-segmentation-kmeans
   ```

2. **Set up virtual environment & install requirements:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Run the model training or dashboard:**
   ```bash
   python src/segment.py
   ```

---

## 🎓 Author & Contact
* **Name:** Menna Elzayat
* **Graduation:** June 2026 (IT Graduate, Tanta University)
* **LinkedIn:** [menna-elzayat](https://linkedin.com/in/menna-elzayat-686916272)
* **GitHub:** [mennaelzayat](https://github.com/mennaelzayat)
