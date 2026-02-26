import pandas as pd

class DataFrameAnalyzer:
    def __init__(self,dataframe):
        self.df = dataframe

    def filter_by_age(self,min_age):
        filtered_df = self.df[self.df['Age']>min_age]
        return filtered_df
    


if __name__ == "__main__":
    data = {
    'Name:': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'Age': [25, 32, 18, 45, 30],
    'City': ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Miami']
}
    original_df = pd.DataFrame(data)

print("Original DataFrame:\n",original_df)

analyzer = DataFrameAnalyzer(original_df)

filtered_results = analyzer.filter_by_age(min_age=25)

print("\nFiltered DF: \n",filtered_results)