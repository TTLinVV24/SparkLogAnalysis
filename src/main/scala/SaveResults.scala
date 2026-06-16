import org.apache.spark.sql.{SparkSession, DataFrame}
import org.apache.spark.sql.functions._

object SaveResults {
  def main(args: Array[String]): Unit = {

    val spark = SparkSession.builder()
      .appName("SaveResults")
      .master("local[*]")
      .getOrCreate()

    import spark.implicits._

    val df = spark.read
      .option("header", "false")
      .option("inferSchema", "true")
      .csv("hdfs://localhost:9000/user/input/access.log")
      .toDF("userId", "pageUrl", "visitTime", "statusCode", "ipAddress")

    df.cache()

    val pv = df.count()

    // Top 10 页面
    df.groupBy("pageUrl")
      .count()
      .orderBy(desc("count"))
      .limit(10)
      .coalesce(1)
      .write
      .option("header", "true")
      .csv("hdfs://localhost:9000/user/output/top10_pages")

    // 状态码分布
    df.groupBy("statusCode")
      .count()
      .withColumn("percentage", round(col("count") / pv * 100, 2))
      .orderBy(desc("count"))
      .coalesce(1)
      .write
      .option("header", "true")
      .csv("hdfs://localhost:9000/user/output/status_distribution")

    // 小时趋势
    df.withColumn("hour", substring(col("visitTime"), 1, 13))
      .groupBy("hour")
      .count()
      .orderBy("hour")
      .coalesce(1)
      .write
      .option("header", "true")
      .csv("hdfs://localhost:9000/user/output/hourly_trend")

    println("[完成] 三个结果文件已写入 HDFS /user/output/")

    df.unpersist()
    spark.stop()
  }
}import org.apache.spark.sql.{SparkSession, DataFrame}
import org.apache.spark.sql.functions._

object SaveResults {
  def main(args: Array[String]): Unit = {

    val spark = SparkSession.builder()
      .appName("SaveResults")
      .master("local[*]")
      .getOrCreate()

    import spark.implicits._

    val df = spark.read
      .option("header", "false")
      .option("inferSchema", "true")
      .csv("hdfs://localhost:9000/user/input/access.log")
      .toDF("userId", "pageUrl", "visitTime", "statusCode", "ipAddress")

    df.cache()

    val pv = df.count()

    // Top 10 页面
    df.groupBy("pageUrl")
      .count()
      .orderBy(desc("count"))
      .limit(10)
      .coalesce(1)
      .write
      .option("header", "true")
      .csv("hdfs://localhost:9000/user/output/top10_pages")

    // 状态码分布
    df.groupBy("statusCode")
      .count()
      .withColumn("percentage", round(col("count") / pv * 100, 2))
      .orderBy(desc("count"))
      .coalesce(1)
      .write
      .option("header", "true")
      .csv("hdfs://localhost:9000/user/output/status_distribution")

    // 小时趋势
    df.withColumn("hour", substring(col("visitTime"), 1, 13))
      .groupBy("hour")
      .count()
      .orderBy("hour")
      .coalesce(1)
      .write
      .option("header", "true")
      .csv("hdfs://localhost:9000/user/output/hourly_trend")

    println("[完成] 三个结果文件已写入 HDFS /user/output/")

    df.unpersist()
    spark.stop()
  }
}