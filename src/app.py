from pyspark.sql import SparkSession, DataFrame
from pyspark.sql import functions as F
from pyspark.sql.types import StructType, StructField, StringType, IntegerType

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

    
