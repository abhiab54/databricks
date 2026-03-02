from DLT_with_unit_Test.utilities.utils import region_select_employee
import pytest
from pyspark.sql import SparkSession

BASE_COLUMNS = ['employee_id', 'host_id', 'name', 'role', 'email', 'phone', 'country', 'joined_at', 'end_service_date', 'is_currently_employed']

SAMPLE_DATA = [
    [1, 101, 'Alice Smith', 'cleaner', 'alice@wander.com', '123-456-7890', 'US', '2022-01-10', None, True],
    [2, 102, 'Bob Johnson', 'chef', 'bob@wander.com', '234-567-8901', 'UK', '2021-11-05', '2023-02-15', False]
]

UK_DATA = [
    [2, 102, 'Bob Johnson', 'chef', 'bob@wander.com', '234-567-8901', 'UK', '2021-11-05', '2023-02-15', False]
]

@pytest.fixture(scope="session")
def spark_session():
    return SparkSession.builder.appName("unit_test").getOrCreate()

def test_region_filter(spark_session):
    df = spark.createDataFrame(SAMPLE_DATA, BASE_COLUMNS)
    expected_df = spark.createDataFrame(UK_DATA, BASE_COLUMNS)
    expected_df = expected_df.select("employee_id", "name", "email", "is_currently_employed")
    result_df = df.transform(region_select_employee,"UK")
    assert expected_df.collect() == result_df.collect()

@pytest.mark.skip
def test_region_filter_negative():
    df = spark.createDataFrame(SAMPLE_DATA, BASE_COLUMNS)
    expected_df = spark.createDataFrame(UK_DATA, BASE_COLUMNS)
    expected_df = expected_df.select("employee_id", "name", "email", "is_currently_employed")
    result_df = df.transform(region_select_employee,"UK")
    assert expected_df.collect() == result_df.collect()

def test_foo():
    assert "foo" == "blue", "dummy test failed"
