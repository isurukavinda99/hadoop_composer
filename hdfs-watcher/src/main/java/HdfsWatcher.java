import org.apache.hadoop.hdfs.DFSInotifyEventInputStream;
import org.apache.hadoop.hdfs.inotify.*;
import org.apache.hadoop.hdfs.client.HdfsAdmin;
import org.apache.hadoop.conf.Configuration;
import org.apache.kafka.clients.producer.*;

import java.net.URI;
import java.util.Properties;

public class HdfsWatcher {
    public static void main(String[] args) throws Exception {
        String hdfsUri = "hdfs://namenode:9000";
        String topic = "hdfs_events";

        Properties props = new Properties();
        props.put("bootstrap.servers", "kafka:9092");
        props.put("key.serializer", "org.apache.kafka.common.serialization.StringSerializer");
        props.put("value.serializer", "org.apache.kafka.common.serialization.StringSerializer");

        Producer<String, String> producer = new KafkaProducer<>(props);

        DFSInotifyEventInputStream stream =
                new HdfsAdmin(new URI(hdfsUri), new Configuration())
                        .getInotifyEventStream();

        System.out.println("Watching HDFS for events...");

        while (true) {
            EventBatch batch = stream.take();
            for (Event event : batch.getEvents()) {
                if (event instanceof Event.CreateEvent) {
                    Event.CreateEvent e = (Event.CreateEvent) event;
                    String msg = "CREATE:" + e.getPath();
                    producer.send(new ProducerRecord<>(topic, msg));
                    System.out.println(msg);
                }

                if (event instanceof Event.CloseEvent) {
                    Event.CloseEvent e = (Event.CloseEvent) event;
                    String msg = "CLOSE:" + e.getPath();
                    producer.send(new ProducerRecord<>(topic, msg));
                    System.out.println(msg);
                }
            }
        }
    }
}