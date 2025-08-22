# scripts/analysis.py
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def load_and_clean_data(path):
    df = pd.read_csv(r'F:\organised\project-ppts,word\data-science\tech-quanta\flipkart-product-analysis\data\dataset.csv')
    # Drop unnecessary columns
    df.drop(['image_links'], axis=1, inplace=True)
    
    # Handle missing values
    df['title'].fillna('Other', inplace=True)
    df['product_rating'].fillna('0', inplace=True)
    df['selling_price'].fillna('0', inplace=True)
    df['mrp'].fillna('0', inplace=True)
    df['seller_name'].fillna('Null', inplace=True)
    df['seller_rating'].fillna('0', inplace=True)

    # Drop unused columns
    df.drop(['highlights', 'description'], axis=1, inplace=True)

    # Convert datatypes
    df['product_rating'] = df['product_rating'].astype(int)
    df['seller_rating'] = df['seller_rating'].astype(int)

    def remove_char(val):
        return int(val.replace(' ', '').replace(',', ''))

    df.mrp = df.mrp.map(remove_char)
    df.selling_price = df.selling_price.map(remove_char)

    return df

def visualize_data(df):
    # Example visualization: Top categories
    plt.figure(figsize=(3,3))
    mylabels = ["Women's wear", "Men's wear", 'Bady & Kids', 'Home and Furn', 'Sports & Books', 'Electronics']
    plt.pie(df.category_1.value_counts(), labels=mylabels, autopct='%0.1f%%', radius=1.25,
            wedgeprops={'edgecolor': 'white'}, textprops={'size': 10}, shadow=True)
    plt.title('Category_1\n')
    plt.show()

if __name__ == "__main__":
    path = "../data/dataset.csv"   # Adjust path if needed
    df = load_and_clean_data(path)
    print(df.head())
    visualize_data(df)
