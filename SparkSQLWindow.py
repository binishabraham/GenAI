# include required modules
## This code shows various Window functions in pyspark
from pyspark.sql import SparkSession,Window
import pyspark.sql.functions as F

spark = SparkSession.builder.appName(" Spark SQL Window functions").getOrCreate()

data = [(1001, "Satılmış", "İdari", 4000),
 (1002, "Özge", "Personel", 3000),
 (1003, "Hüsnü", "Bilgi Sistemleri", 4000),
 (1004, "Menşure", "Muhasebe", 6500),
 (1005, "Doruk", "Personel", 3000),
 (1006, "Şilan", "Muhasebe", 5000),
 (1007, "Baran", "Personel", 7000),
 (1008, "Ülkü", "İdari", 4000),
 (1009, "Cüneyt", "Bilgi Sistemleri", 6500),
 (1010, "Gülşen", "Bilgi Sistemleri", 7000),
 (1011, "Melih", "Bilgi Sistemleri", 8000),
 (1012, "Gülbahar", "Bilgi Sistemleri", 10000),
 (1013, "Tuna", "İdari", 2000),
 (1014, "Raşel", "Personel", 3000),
 (1015, "Şahabettin", "Bilgi Sistemleri", 4500),
 (1016, "Elmas", "Muhasebe", 6500),
 (1017, "Ahmet Hamdi", "Personel", 3500),
 (1018, "Leyla", "Muhasebe", 5500),
 (1019, "Cuma", "Personel", 8000),
 (1020, "Yelda", "İdari", 5000),
 (1021, "Rojda", "Bilgi Sistemleri", 6000),
 (1022, "İbrahim", "Bilgi Sistemleri", 8000),
 (1023, "Davut", "Bilgi Sistemleri", 8000),
 (1024, "Arzu", "Bilgi Sistemleri", 11000) ]

schema = [ "id", "name", "dept", "salary"]
employee_df = spark.createDataFrame(data,schema)
employee_df.show(3)


## 1. Ranking Functions RANK | DENSE_RANK | PERCENT_RANK | NTILE | ROW_NUMBER
## 2. Analytic Functions CUME_DIST | LAG | LEAD | NTH_VALUE | FIRST_VALUE | LAST_VALUE
## 3. Aggregate Functions MAX | MIN | COUNT | SUM | AVG | ...

##### Perform Using DataFrames ######
## 1.1 RANK
# Select first two ranked employees with highest salary in each department


# Provide rownumbers to employees for each deplartment
emp_dept_row_num_df = employee_df.withColumn( "Row_Num", F.row_number().over(Window.partitionBy("dept").orderBy("salary")))
#emp_dept_row_num_df.show(emp_dept_row_num_df.count(),truncate=False)

# Select first two ranked employees with highest salary in each department
emp_hihg_sal_2_dept_df = employee_df.withColumn("Rank",F.rank().
                        over(Window.partitionBy("dept").orderBy(F.col("salary").desc()))).filter(F.col("Rank")<=2)
#emp_hihg_sal_2_dept_df.show(emp_hihg_sal_2_dept_df.count(),truncate=False)

# Select all employees from each department whose salary >= average salary of the department, define window first
WindowDept = Window.partitionBy("dept")
emp_sal_grt_avg_sal_df = employee_df.withColumn("avg_sal", F.avg("salary").
                                                over(WindowDept)).filter(F.col("salary") >= F.col("avg_sal"))
#emp_sal_grt_avg_sal_df.show(emp_sal_grt_avg_sal_df.count(),truncate=False)

# Create a table with salary details of the paerson above and below based on salary chart in each dept
Window_prev_next = Window.partitionBy("dept").orderBy(F.col("salary"))
emp_sal_prev_next_df = employee_df.withColumn("next", F.lead("salary",1,0).over(Window_prev_next)).withColumn("prev",F.lag("salary",1,0).over(Window_prev_next))
emp_sal_prev_next_df.show(emp_sal_prev_next_df.count(),truncate=False)

##### Perform all the above using sparksql ######
employee_df.createOrReplaceTempView("employee_table")
print("==== Using SparkSQL ====")
spark.sql("select * from employee_table limit 3").show()

# Provide rownumbers to employees for each deplartment
emp_dept_row_num_df_sql = spark.sql("""select emp.*, row_number() over(partition by dept order by salary) as row_num from employee_table emp""")
#emp_dept_row_num_df_sql.show(emp_dept_row_num_df_sql.count(),truncate=False)

# Select first two ranked employees with highest salary in each department
emp_hihg_sal_2_dept_df_sql = spark.sql("""select emp_rank.* from (select emp.*, rank() over(partition by dept order by salary desc) as rank from employee_table emp) emp_rank where emp_rank.rank <=2 """)
#emp_hihg_sal_2_dept_df_sql.show(emp_hihg_sal_2_dept_df_sql.count(),truncate=False)

# Select all employees from each department whose salary >= average salary of the department

emp_sal_grt_avg_sal_df_sql = spark.sql("""select * from (select emp.*, avg(salary) over(partition by dept) as avg_sal from employee_table emp) emp_avg_sal where salary >= emp_avg_sal.avg_sal order by salary desc""")
#emp_sal_grt_avg_sal_df_sql.show(emp_sal_grt_avg_sal_df_sql.count(),truncate=False)


# Create a table with salary details of the paerson above and below based on salary chart in each dept
emp_sal_prev_next_df_sql = spark.sql("""select emp.*, lead(salary,1,0) over(partition by dept order by salary) as next, lag(salary,1,0) over(partition by dept order by salary) as prev from employee_table emp""")
emp_sal_prev_next_df_sql.show(emp_sal_prev_next_df_sql.count(),truncate=False)

spark.stop()