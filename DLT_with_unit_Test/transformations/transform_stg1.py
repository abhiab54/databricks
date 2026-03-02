from pyspark import pipelines as dp
from utilities.utils import region_select_employee

# This file defines a sample transformation.
# Edit the sample below or add new transformations
# using "+ Add" in the file browser.



@dp.table
def india_employee():

    df = spark.read.table("samples.wanderbricks.employees")

    return df.transform(region_select_employee,"India")

