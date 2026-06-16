import org.apache.spark.sql.{SparkSession, DataFrame}
import org.apache.spark.sql.functions._

object LogAnalysis {
  def main(args: Array[String]): Unit = {

    val spark = SparkSession.builder()
      .appName("LogAnalysis")
      .master("local[*]")
      .getOrCreate()

    import spark.implicits._

    val df: DataFrame = spark.read
      .option("header", "false")
      .option("inferSchema", "true")
      .csv("hdfs://localhost:9000/user/input/access.log")
      .toDF("userId", "pageUrl", "visitTime", "statusCode", "ipAddress")

    df.cache()

    val pv = df.count()
    println(s"[结果] PV (页面总浏览量): $pv")

    val uv = df.select("userId").distinct().count()
    println(s"[结果] UV (独立访客数): $uv")

    println("[结果] Top 10 热门页面:")
    df.groupBy("pageUrl")
      .count()
      .orderBy(desc("count"))
      .limit(10)
      .show(false)

    println("[结果] 状态码分布:")
    df.groupBy("statusCode")
      .count()
      .withColumn("percentage", round(col("count") / pv * 100, 2))
      .orderBy(desc("count"))
      .show(false)

    println("[结果] 小时访问量趋势 (前 20 行):")
    df.withColumn("hour", substring(col("visitTime"), 1, 13))
      .groupBy("hour")
      .count()
      .orderBy("hour")
      .show(20, false)

    df.unpersist()
    spark.stop()
  }
}