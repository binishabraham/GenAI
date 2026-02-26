
import pyspark.sql.functions as F
from pyspark.sql import SparkSession

import pandas as pd


spark = SparkSession.builder.appName("Citi app").getOrCreate()

#emp_data = spark.load.csv()

pandas_df = pd.read_csv("/Users/binishabraham/Technologies/Data/Employee.csv")
print(pandas_df.sample())

employee,- emp_name,dept_id dept - dept_id

select emp_name, dept_id from 
(select emp.id,dept.id, emp.salary from employee emp join dept d on dept_id avg(salary) as avg_sal group by (dept_id))
where emp_sal >= avg_sal




