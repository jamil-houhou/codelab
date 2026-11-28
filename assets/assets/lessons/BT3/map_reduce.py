# Big Data idea: split the work (map), then combine the results (reduce).
# PySpark does this on many computers; here we simulate it.
from collections import Counter
from functools import reduce

documents = [
    "python data python",
    "big data tools",
    "python spark hadoop data",
    "data data science",
]

def mapper(doc):              # runs on each "computer"
    return Counter(doc.split())

def reducer(a, b):            # combines the partial results
    return a + b

partial = list(map(mapper, documents))
total = reduce(reducer, partial)
print("Word counts:", dict(total.most_common()))

# PySpark version (on a PC with Spark):
#   rdd = spark.sparkContext.parallelize(documents)
#   counts = rdd.flatMap(str.split).map(lambda w: (w, 1)).reduceByKey(lambda a, b: a + b)
