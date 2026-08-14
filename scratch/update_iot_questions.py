import json

questions_data = [
    {
        "id": 1,
        "text": "The primary purpose of 6LoWPAN is to:",
        "options": [
            "Encrypt IoT traffic end-to-end",
            "Carry IPv6 packets efficiently over low-power IEEE 802.15.4 links",
            "Provide cellular wide-area connectivity",
            "Replace the MQTT broker"
        ],
        "answer_index": 1,
        "explanation": "6LoWPAN is an adaptation layer letting IPv6 run over constrained 802.15.4 radios; it compresses the 40-byte IPv6 header and fragments/reassembles packets to fit the ~127-byte frame.",
        "category": "Network Protocols"
    },
    {
        "id": 2,
        "text": "An IPv6 address is:",
        "options": [
            "32 bits",
            "48 bits",
            "64 bits",
            "128 bits"
        ],
        "answer_index": 3,
        "explanation": "IPv6 addresses are 128 bits long, providing 2^128 unique addresses.",
        "category": "IP Networking"
    },
    {
        "id": 3,
        "text": "Which HTTP method is safe and used to retrieve a resource in REST?",
        "options": [
            "GET",
            "POST",
            "PATCH",
            "DELETE"
        ],
        "answer_index": 0,
        "explanation": "GET is a safe and idempotent HTTP method used exclusively for resource retrieval without modifying server state.",
        "category": "Web Protocols & REST"
    },
    {
        "id": 4,
        "text": "In REST, \"stateless\" means:",
        "options": [
            "The server stores each client's session",
            "Each request carries all information needed; the server keeps no client session state",
            "Only GET is allowed",
            "State is kept in server-side cookies"
        ],
        "answer_index": 1,
        "explanation": "In RESTful architecture, every client request must contain all contextual data required, without relying on server-side session persistence.",
        "category": "Web Protocols & REST"
    },
    {
        "id": 5,
        "text": "Compared with HTTP polling, WebSockets provide:",
        "options": [
            "A stateless request per message",
            "A persistent, full-duplex connection over a single TCP socket",
            "UDP multicast",
            "Guaranteed exactly-once delivery"
        ],
        "answer_index": 1,
        "explanation": "WebSockets enable full-duplex bidirectional streaming over a single TCP socket connection.",
        "category": "Communication Protocols"
    },
    {
        "id": 6,
        "text": "AMQP differs from MQTT mainly in that AMQP:",
        "options": [
            "Is a minimal, lightweight pub/sub",
            "Provides queues, exchanges and richer routing/reliability at higher overhead",
            "Runs only over UDP",
            "Cannot be brokered"
        ],
        "answer_index": 1,
        "explanation": "AMQP supports advanced message exchanges, queues, and complex routing topologies at the cost of higher protocol overhead compared to MQTT.",
        "category": "Messaging Protocols"
    },
    {
        "id": 7,
        "text": "Google Cloud Pub/Sub is best described as:",
        "options": [
            "A relational database",
            "A managed asynchronous messaging (pub/sub) service",
            "A container registry",
            "A certificate authority"
        ],
        "answer_index": 1,
        "explanation": "GCP Pub/Sub is a fully-managed, scalable asynchronous messaging service for event ingestion and stream distribution.",
        "category": "Cloud Platforms"
    },
    {
        "id": 8,
        "text": "AWS IoT Core's stored, addressable device state is called the:",
        "options": [
            "Device Twin",
            "Device Shadow",
            "Event Hub",
            "Pub/Sub topic"
        ],
        "answer_index": 1,
        "explanation": "AWS IoT Core uses Device Shadows to maintain a persistent virtual representation of a device's current and desired state.",
        "category": "Cloud Platforms"
    },
    {
        "id": 9,
        "text": "Azure IoT Hub primarily provides:",
        "options": [
            "Only cloud storage",
            "Bi-directional device-to-cloud and cloud-to-device messaging at scale",
            "GPU training clusters",
            "A content-delivery network"
        ],
        "answer_index": 1,
        "explanation": "Azure IoT Hub enables secure, bi-directional communication between millions of IoT devices and cloud backends.",
        "category": "Cloud Platforms"
    },
    {
        "id": 10,
        "text": "The Lambda architecture is characterised by:",
        "options": [
            "A single streaming layer only",
            "Separate batch and speed layers combined at a serving layer",
            "No storage",
            "Only batch processing"
        ],
        "answer_index": 1,
        "explanation": "Lambda architecture processes data via parallel batch (historical accuracy) and speed (low latency streaming) layers merged at the serving layer.",
        "category": "Data Pipeline Architectures"
    },
    {
        "id": 11,
        "text": "The Kappa architecture:",
        "options": [
            "Adds a third batch layer",
            "Removes the batch layer and treats all data as a stream reprocessed from a log",
            "Is only for image data",
            "Requires no message log"
        ],
        "answer_index": 1,
        "explanation": "Kappa architecture simplifies data processing by removing the batch layer, processing all data through a single stream engine fed from an append-only log.",
        "category": "Data Pipeline Architectures"
    },
    {
        "id": 12,
        "text": "Total cost of ownership (TCO) for an IoT deployment includes:",
        "options": [
            "Only the device purchase price",
            "Devices plus connectivity, power, maintenance and cloud costs over the lifecycle",
            "Only cloud fees",
            "Only installation labour"
        ],
        "answer_index": 1,
        "explanation": "IoT TCO spans hardware, cellular/wireless subscriptions, battery/power maintenance, cloud storage, operational downtime, and security lifecycle management.",
        "category": "IoT Economics"
    },
    {
        "id": 13,
        "text": "The Zero Trust principle is best summarised as:",
        "options": [
            "Trust everything inside the firewall",
            "Never trust, always verify — authenticate/authorise every request regardless of network location",
            "Trust a device after its first connection",
            "Disable authentication for speed"
        ],
        "answer_index": 1,
        "explanation": "Zero Trust enforces continuous authentication and explicit authorization for every device and request regardless of network location.",
        "category": "IoT Security"
    },
    {
        "id": 14,
        "text": "Mutual TLS (mTLS) means:",
        "options": [
            "Only the server is authenticated",
            "Both client and server authenticate each other using X.509 certificates",
            "No certificates are used",
            "Traffic is signed but unencrypted"
        ],
        "answer_index": 1,
        "explanation": "mTLS requires both client node and cloud server to exchange and validate X.509 digital certificates before establishing an encrypted tunnel.",
        "category": "IoT Security"
    },
    {
        "id": 15,
        "text": "Revoking a compromised X.509 certificate before expiry is handled via:",
        "options": [
            "DHCP",
            "A Certificate Revocation List (CRL) or OCSP",
            "NTP",
            "MQTT retained messages"
        ],
        "answer_index": 1,
        "explanation": "Compromised device certificates are invalidated prior to expiration using CRLs (Certificate Revocation Lists) or OCSP (Online Certificate Status Protocol).",
        "category": "IoT Security"
    },
    {
        "id": 16,
        "text": "A typical streaming-analytics use in IoT is:",
        "options": [
            "A monthly payroll batch",
            "Real-time anomaly detection on live sensor telemetry",
            "Static website hosting",
            "Firmware compilation"
        ],
        "answer_index": 1,
        "explanation": "Streaming analytics processes real-time telemetry events instantly to trigger immediate alerts upon detecting anomalies.",
        "category": "Edge & Analytics"
    },
    {
        "id": 17,
        "text": "A key benefit of edge analytics is:",
        "options": [
            "It always requires the cloud",
            "It reduces bandwidth and latency by processing data near the source",
            "It removes the need for sensors",
            "It increases raw-data upload"
        ],
        "answer_index": 1,
        "explanation": "Edge analytics filters and processes raw telemetry locally, reducing WAN bandwidth utilization and response latency.",
        "category": "Edge & Analytics"
    },
    {
        "id": 18,
        "text": "The LoRaWAN device class with continuously open receive windows (lowest downlink latency, highest power) is:",
        "options": [
            "Class A",
            "Class B",
            "Class C",
            "Class D"
        ],
        "answer_index": 2,
        "explanation": "Class C devices keep receive windows open continuously when not transmitting, offering lowest downlink latency at higher power consumption.",
        "category": "Wireless Technologies"
    },
    {
        "id": 19,
        "text": "In LoRaWAN, the key that secures the application payload end-to-end is the:",
        "options": [
            "NwkSKey",
            "AppSKey",
            "DevEUI",
            "JoinEUI"
        ],
        "answer_index": 1,
        "explanation": "AppSKey (Application Session Key) encrypts and decrypts the application payload end-to-end between node and application server.",
        "category": "Wireless Technologies"
    },
    {
        "id": 20,
        "text": "CoAP mirrors REST; its method to retrieve a resource is:",
        "options": [
            "FETCH",
            "GET",
            "PULL",
            "READ"
        ],
        "answer_index": 1,
        "explanation": "CoAP maps directly to RESTful HTTP semantics, using GET to retrieve representations of target resources.",
        "category": "Application Protocols"
    },
    {
        "id": 21,
        "text": "Which cloud service model gives the customer the most control over the operating system?",
        "options": [
            "SaaS",
            "PaaS",
            "IaaS",
            "Managed SaaS"
        ],
        "answer_index": 2,
        "explanation": "IaaS (Infrastructure as a Service) provides raw virtual machines, giving users root control over OS configuration and software stack.",
        "category": "Cloud Platforms"
    },
    {
        "id": 22,
        "text": "A digital twin is:",
        "options": [
            "A firmware backup",
            "A live virtual representation of a physical asset kept in sync by telemetry",
            "A duplicate SIM card",
            "A second gateway"
        ],
        "answer_index": 1,
        "explanation": "A digital twin is a dynamic, up-to-date digital mirror of a physical device or asset updated continuously via real-time telemetry.",
        "category": "IoT Architecture"
    },
    {
        "id": 23,
        "text": "Which sensor family measures particulate matter for air quality?",
        "options": [
            "PMS5003",
            "DS18B20",
            "MPU-6050",
            "HC-SR04"
        ],
        "answer_index": 0,
        "explanation": "PMS5003 is a laser-based optical particulate matter sensor measuring PM1.0, PM2.5, and PM10 concentrations.",
        "category": "Sensory Hardware"
    },
    {
        "id": 24,
        "text": "NB-IoT operates over:",
        "options": [
            "Unlicensed 2.4 GHz Wi-Fi",
            "Licensed LTE/cellular spectrum",
            "Bluetooth",
            "Wired Ethernet"
        ],
        "answer_index": 1,
        "explanation": "Narrowband IoT (NB-IoT) is a LPWAN technology deployed over licensed cellular (LTE/5G) frequency spectrum.",
        "category": "Cellular LPWAN"
    },
    {
        "id": 25,
        "text": "The main advantage of a publish/subscribe broker for IoT is:",
        "options": [
            "It couples producers and consumers tightly",
            "It decouples producers from consumers and scales message fan-out",
            "It requires a static IP per sensor",
            "It removes the need for security"
        ],
        "answer_index": 1,
        "explanation": "Pub/sub brokers decouple publishers and subscribers in space, time, and synchronization, enabling high-scale message distribution.",
        "category": "Messaging Protocols"
    }
]

output_json = {
    "course": "Internet of Things & Cloud Computing (ENCE 356)",
    "course_code": "ENCE 356",
    "institution": "Ghana Communication Technology University",
    "description": "Official ENCE 356 Revision Question Package (25 Multiple Choice Questions)",
    "questions": questions_data
}

with open("data/iot_questions.json", "w", encoding="utf-8") as f:
    json.dump(output_json, f, indent=2)

print(f"Successfully wrote {len(questions_data)} questions to data/iot_questions.json")
