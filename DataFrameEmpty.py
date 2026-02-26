from pyspark.sql import SparkSession
import time
import pandas as pd

#initialize spark
spark = SparkSession.builder.appName("Dataframe empty check").getOrCreate()

# Check time taken by a method
def measure_time(method,df):
    start_time = time.time()
    result = method(df)
    end_time = time.time()
    return start_time-end_time,result

def method_count(df):
    return df.count() == 0

def method_head(df):
    return len(df.head()) == 0

def method_take(df):
    return len(df.take(1)) == 0

def method_rdd_empty(df):
    return df.rdd.isEmpty() 

def method_isEmpty(df):
    try:
        return df.isEmpty()
    except AttributeError:
        return "Method not available"
    
data_sizes = [1000, 10000, 100000]
methods = [method_count, method_head, method_take, method_rdd_empty, method_isEmpty]

results=[]
for size in data_sizes:
    data = [(i,) for i in  range(size)]
    df = spark.createDataFrame(data, ["number"])

    for method in methods:
        time_taken, result = measure_time(method,df)
        results.append({
            "Data Size":size,
            "Method": method.__name__,
            "TIme taken": time_taken
        })

spark.stop()

res = pd.DataFrame(results)

print(res)
