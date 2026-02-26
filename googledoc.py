import requests
from bs4 import BeautifulSoup as Soup
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def decode_google_doc(url):
    df = pd.read_html(url, header = 0, encoding='utf-8')[0]

    matrix = [[' ' for _ in range(df['x-coordinate'].max() + 1)] for _ in range(df['y-coordinate'].max() + 1)]
    for i, char, j in zip(df['x-coordinate'], df['Character'], df['y-coordinate']):
        matrix[j][i] = char
    
    for row in reversed(matrix):
        for i in range(len(row)):
            print(row[i], end='')
        print('\n', end=' ')
def pandas_analysis(url):
    df = pd.read_html(url, header = 0, encoding='utf-8')[0]

def main():
    url_google_doc1 = 'https://docs.google.com/document/d/e/2PACX-1vRMx5YQlZNa3ra8dYYxmv-QIQ3YJe8tbI3kqcuC7lQiZm-CSEznKfN_HYNSpoXcZIV3Y_O3YoUB1ecq/pub'
    url_google_doc2 = 'https://docs.google.com/document/d/e/2PACX-1vQGUck9HIFCyezsrBSnmENk5ieJuYwpt7YHYEzeNJkIb9OSDdx-ov2nRNReKQyey-cwJOoEKUhLmN9z/pub'
    #decode_google_doc(url_google_doc1)
    decode_google_doc(url_google_doc2)


if __name__ == "__main__":
    main()


