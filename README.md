# 📊 Flipkart Product Analysis

## 📌 Overview
This project analyzes a Flipkart product dataset to uncover insights about pricing trends, seller performance, and product categories.  
It involves **data cleaning, transformation, and visualizations** using Python libraries.

## 🔧 Technologies Used
- Python
- Pandas, NumPy
- Matplotlib, Seaborn
- Jupyter Notebook

## 📂 Project Structure
 flipkart-product-analysis/
├── data/ # raw/processed datasets (not uploaded if too large)
├── notebooks/ # Jupyter notebooks
├── scripts/ # python files (cleaned analysis script)
├── results/ # charts, outputs
├── requirements.txt # Python libraries
└── README.md # project description

## 🚀 Key Steps
1. Data Cleaning  
   - Handled missing values (product rating, selling price, etc.)  
   - Removed unwanted columns (image links, highlights, description)  
   - Converted text prices (₹ 1,200) to numeric  

2. Exploratory Data Analysis (EDA)  
   - Distribution of product categories  
   - Top 10 most sold products  
   - Seller-wise analysis  
   - Price vs rating distribution  

3. Visualizations  
   - Pie charts for categories  
   - Barplots for top sellers & products  
   - Boxplots for category vs rating  
   - Joint plots for price vs rating  

## 📊 Results
- **Most common product categories**: Electronics & Clothing dominate.  
- **Sellers with highest presence**: Top 10 sellers contribute major listings.  
- **Pricing vs Rating**: Higher-rated products are often mid-range priced.  

## 🛠 How to Run
```bash
git clone https://github.com/yourusername/flipkart-product-analysis.git
cd flipkart-product-analysis
pip install -r requirements.txt

Open Jupyter Notebook:
jupyter notebook notebooks/

Or run Python script:
python scripts/analysis.py

CreateTextDoc - shortcut is used for creating new text doc by opening this file

