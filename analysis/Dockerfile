FROM eclipse-temurin:8-jdk-jammy

# Install system dependencies
RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    wget \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
RUN pip3 install pandas

# Environment variables
ENV HADOOP_VERSION=3.2.4
ENV PIG_VERSION=0.17.0
ENV HADOOP_HOME=/opt/hadoop
ENV PIG_HOME=/opt/pig
ENV PATH=$PATH:$HADOOP_HOME/bin:$HADOOP_HOME/sbin:$PIG_HOME/bin

# Install Hadoop
RUN wget https://archive.apache.org/dist/hadoop/common/hadoop-$HADOOP_VERSION/hadoop-$HADOOP_VERSION.tar.gz && \
    tar -xzf hadoop-$HADOOP_VERSION.tar.gz && \
    mv hadoop-$HADOOP_VERSION $HADOOP_HOME && \
    rm hadoop-$HADOOP_VERSION.tar.gz

# Install Pig
RUN wget https://archive.apache.org/dist/pig/pig-$PIG_VERSION/pig-$PIG_VERSION.tar.gz && \
    tar -xzf pig-$PIG_VERSION.tar.gz && \
    mv pig-$PIG_VERSION $PIG_HOME && \
    rm pig-$PIG_VERSION.tar.gz

# Configure Hadoop for pseudo-distributed/client mode (minimal config)
RUN mkdir -p $HADOOP_HOME/etc/hadoop
COPY analysis/config/core-site.xml $HADOOP_HOME/etc/hadoop/
COPY analysis/config/hdfs-site.xml $HADOOP_HOME/etc/hadoop/

# Create directories
WORKDIR /app
RUN mkdir -p /app/data /app/scripts /app/pig_scripts /app/output

# Entrypoint
COPY analysis/run_analysis.sh /app/run_analysis.sh
RUN chmod +x /app/run_analysis.sh

CMD ["/bin/bash"]
