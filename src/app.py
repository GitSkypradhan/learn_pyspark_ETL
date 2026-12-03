from pyspark.sql import SparkSession, DataFrame
from pyspark.sql import functions as F
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, DoubleType

schema = StructType([
    StructField("PlantId", IntegerType(), True),
    StructField("Temperature", DoubleType(), True)
])

class PlantETL:

    def initialize_spark_session(self) -> SparkSession:
        """
        Initialize a SparkSession.
        """
        spark = self.SparkSession.builder\
            .appName("PlantETL")\
            .master("local[*]")\
            .getOrCreate()
        return spark

    def read_csv(self,spark:SparkSession, file_path:str) -> DataFrame:
        """
        Read a csv file into a DataFrame.
        """
        df = (spark.read.format('csv').option('header','true')
              .schema(schema)
              .load(file_path)
              )