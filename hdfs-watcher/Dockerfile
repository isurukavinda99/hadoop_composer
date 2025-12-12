FROM openjdk:17.0.1-jdk-slim

RUN apt-get update && apt-get install -y wget tar && \
    wget https://downloads.apache.org/hadoop/common/hadoop-3.3.6/hadoop-3.3.6.tar.gz && \
    tar -xzf hadoop-3.3.6.tar.gz -C /opt && \
    mv /opt/hadoop-3.3.6 /opt/hadoop

ENV HADOOP_HOME=/opt/hadoop
ENV PATH=$PATH:$HADOOP_HOME/bin

WORKDIR /app
COPY target/hdfs-watcher-1.0-SNAPSHOT.jar .

ENTRYPOINT ["java", "-cp", "/app/hdfs-watcher-1.0-SNAPSHOT.jar:/opt/hadoop/share/hadoop/common/*:/opt/hadoop/share/hadoop/common/lib/*:/opt/hadoop/share/hadoop/hdfs/*:/opt/hadoop/share/hadoop/hdfs/lib/*", "HdfsWatcher"]
