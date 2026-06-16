\# Spark 电商访问日志数据统计系统



\## 项目简介

本项目基于 Apache Spark 框架，对模拟的电商网站访问日志进行分布式数据统计分析，计算 PV、UV、热门页面、状态码分布、小时访问量趋势等核心指标，并将结果可视化。



\## 技术栈

\- \*\*数据存储\*\*: HDFS（Hadoop 分布式文件系统）

\- \*\*计算引擎\*\*: Apache Spark 3.0.2（Spark SQL + DataFrame API）

\- \*\*开发语言\*\*: Scala 2.12

\- \*\*构建工具\*\*: SBT 1.x

\- \*\*数据生成\*\*: Python 3

\- \*\*可视化\*\*: Python matplotlib + pandas



\## 项目结构

SparkLogAnalysis/

├── build.sbt # SBT 构建配置文件

├── src/main/scala/

│ ├── LogAnalysis.scala # 主程序：统计并打印五个指标

│ └── SaveResults.scala # 将统计结果保存到 HDFS

├── generate\_data.py # 模拟日志数据生成脚本

├── plot\_charts.py # matplotlib 可视化脚本

├── results/ # 统计结果 CSV 文件

│ ├── top10\_pages.csv

│ ├── status\_distribution.csv

│ └── hourly\_trend.csv

├── charts/ # 可视化图表

│ ├── top10\_pages.png

│ ├── status\_distribution.png

│ └── hourly\_trend.png

└── .gitignore



2\.上传数据到HDFS

hdfs dfs -mkdir -p /user/input

hdfs dfs -put access.log /user/input/



3\.编译打包

cd spark-log-analysis

sbt package



4\.运行统计分析

spark-submit --class LogAnalysis --master local\[\*] target/scala-2.12/sparkloganalysis\_2.12-1.0.jar



5\.保存结果到HDFS

spark-submit --class SaveResults --master local\[\*] target/scala-2.12/sparkloganalysis\_2.12-1.0.jar



6\.可视化

python plot\_charts.py



实验环境：



操作系统: Linux（头歌教学平台）

Hadoop: 3.x 伪分布式

Spark: 3.0.2

Scala: 2.12.15

Java: 1.8



作者

LinLitao

