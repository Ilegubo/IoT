const QUIZ_DATASET = {
  "iot_subjective": {
    "course": "IoT Subjective & Applied Design Exam (ENCE 356)",
    "course_code": "ENCE 356",
    "institution": "Ghana Communication Technology University",
    "description": "Official ENCE 356 Section B (Essay) & Section C (Applied Design) Exam Model Solutions",
    "questions": [
      {
        "id": 1,
        "text": "1. (a) Explain what 6LoWPAN is and why IPv6 must be adapted to run over IEEE 802.15.4 links, referring to header compression and fragmentation. [5]\n(b) Contrast IPv6/6LoWPAN addressing with a LoRaWAN DevEUI/DevAddr scheme. [5]",
        "options": [
          "View Model Solution"
        ],
        "answer_index": 0,
        "explanation": "### 1(a) 6LoWPAN Concept and Adaptation\n6LoWPAN stands for IPv6 over Low-Power Wireless Personal Area Networks. It is an adaptation layer that operates between the Data Link layer and Network layer to allow standard IPv6 packets to be transmitted over constrained IEEE 802.15.4 radio links.\n\nAdaptation is necessary because a standard IPv6 header requires 40 bytes, whereas an IEEE 802.15.4 frame has a maximum physical payload of only 127 bytes. Without adaptation, protocol headers would consume over 30% of the available network bandwidth.\n\nTo solve this issue, 6LoWPAN uses two key mechanisms:\n• **Header Compression**: It compresses the 40-byte IPv6 header down to 2–7 bytes by omitting redundant fields that can be inferred from the MAC layer.\n• **Fragmentation and Reassembly**: It splits larger IPv6 datagrams into small radio frames at the sender and reassembles them at the receiving node.\n\n### 1(b) Addressing Distinction Table\n\n| Feature | 6LoWPAN Addressing | LoRaWAN Addressing |\n| :--- | :--- | :--- |\n| **Address Format** | Standard 128-bit IPv6 address derived from MAC addresses | 64-bit hardware DevEUI and dynamic 32-bit DevAddr |\n| **Routing Mechanism** | Global end-to-end IP routing across standard networks | MAC-layer routing between node, gateway, and network server |\n| **Identity Scope** | Globally unique IP address for direct device reachability | DevEUI provides global hardware identity; DevAddr routes locally |",
        "category": "Section B: Essay"
      },
      {
        "id": 2,
        "text": "2. Compare MQTT, HTTP/REST and AMQP as IoT application-layer protocols in terms of communication pattern, transport, overhead and a suitable use case for each. [10]",
        "options": [
          "View Model Solution"
        ],
        "answer_index": 0,
        "explanation": "### Protocol Comparison Overview\nMQTT, HTTP/REST, and AMQP are three fundamental application-layer protocols used in IoT systems. Each protocol serves distinct communication requirements depending on bandwidth, power constraints, and message routing requirements.\n\n### Protocol Distinctions Table\n\n| Protocol | Communication Pattern | Transport Layer | Header Overhead | Suitable Primary Use Case |\n| :--- | :--- | :--- | :--- | :--- |\n| **MQTT** | Publish / Subscribe via central broker | TCP / IP (TLS optional) | Ultra-Low (2-byte fixed header) | Battery-powered sensor telemetry in remote areas |\n| **HTTP/REST** | Request / Response (Client / Server) | TCP / IP (TLS mandatory) | High (ASCII headers, 200+ bytes) | Web dashboards, REST APIs, and firmware downloads |\n| **AMQP** | Brokered Queues and Message Exchanges | TCP / IP | Moderate to High (Binary framing) | Enterprise server-to-server transaction routing |",
        "category": "Section B: Essay"
      },
      {
        "id": 3,
        "text": "3. (a) Describe the Lambda and Kappa data-pipeline architectures and the role of each layer. [6]\n(b) State one IoT scenario better suited to each, with justification. [4]",
        "options": [
          "View Model Solution"
        ],
        "answer_index": 0,
        "explanation": "### Data Pipeline Architecture Overview\nData pipeline architectures define how incoming sensor streams are processed, stored, and analyzed in the cloud.\n\nThe **Lambda Architecture** uses a dual-path design consisting of three layers:\n• **Speed Layer**: Processes live streaming data with low latency to provide real-time updates and alerts.\n• **Batch Layer**: Stores the raw immutable dataset and periodically pre-computes historical views with high accuracy.\n• **Serving Layer**: Merges query results from both the speed layer and batch layer to return complete answers.\n\nThe **Kappa Architecture** simplifies this pipeline by eliminating the separate batch layer. It treats all data as a single continuous stream reprocessed directly from an append-only event log (such as Apache Kafka).\n\n### Architecture Distinctions Table\n\n| Architecture | Processing Model | Maintenance Complexity | Ideal IoT Use Case |\n| :--- | :--- | :--- | :--- |\n| **Lambda Architecture** | Dual-path: Real-time streaming speed layer + Historical batch layer | Higher complexity (maintains two distinct processing codebases) | **Smart Grid Electric Metering** (Requires instant overload alerts plus monthly billing reconciliation) |\n| **Kappa Architecture** | Single-path: Continuous stream reprocessing from an immutable log | Lower complexity (uses a single unified streaming codebase) | **Vehicle Telemetry** (Requires pure real-time traffic flow monitoring and anomaly detection) |",
        "category": "Section B: Essay"
      },
      {
        "id": 4,
        "text": "4. (a) Explain Zero Trust, mutual TLS (mTLS) and the X.509 certificate lifecycle (issue, deploy, rotate, revoke) for an IoT fleet. [7]\n(b) Give one advantage and one operational challenge of certificate-based device identity at scale. [3]",
        "options": [
          "View Model Solution"
        ],
        "answer_index": 0,
        "explanation": "### Security Concepts Summary\n• **Zero Trust Principle**: Zero Trust is a security paradigm based on the principle of 'Never trust, always verify.' It requires authenticating and authorizing every connection request regardless of network boundaries.\n• **Mutual TLS (mTLS)**: Mutual TLS is a cryptographic protocol where both the IoT device and the cloud server present X.509 digital certificates to authenticate each other bi-directionally over TLS.\n\n### X.509 Certificate Lifecycle Stages\n\n| Stage | Process Description in Plain Language |\n| :--- | :--- |\n| **1. Issue** | A trusted Certificate Authority signs an X.509 digital certificate containing the device's public key and identity. |\n| **2. Deploy** | The certificate and private key are securely provisioned into the device's hardware Secure Element during manufacturing. |\n| **3. Rotate** | Certificates are renewed and updated automatically before their expiration date to maintain secure communication. |\n| **4. Revoke** | Compromised or decommissioned certificates are immediately invalidated using a Certificate Revocation List (CRL) or OCSP. |\n\n### Advantages and Operational Challenges\n• **Primary Advantage**: Cryptographically strong hardware-backed device identity prevents credential theft and device impersonation.\n• **Operational Challenge**: Managing Certificate Authority operations, automated rotation, and revocation lists across thousands of distributed remote nodes is operationally complex.",
        "category": "Section B: Essay"
      },
      {
        "id": 5,
        "text": "1. Poultry Farm, Techiman. A broiler farm needs to monitor ammonia (NH3), temperature and humidity in four sheds, sampling every 5 minutes; nodes are mains-powered.\n(a) Select a sensor for each quantity and state its output type and interface. [3]\n(b) Choose a wireless technology and justify it via range, node count and data volume. [3]\n(c) Map the design to the five-layer IoT architecture, naming a component per layer. [2]\n(d) If each node sends a 40-byte message every 5 minutes, calculate the daily uplink data per node in kilobytes. [2]",
        "options": [
          "View Model Solution"
        ],
        "answer_index": 0,
        "explanation": "### Poultry Farm Applied Design Solution\n\n### (a) Sensor Selection Table\n| Monitored Quantity | Selected Sensor Model | Output Signal & Interface Type |\n| :--- | :--- | :--- |\n| **Ammonia ($NH_3$)** | MQ-137 Gas Sensor | Analog voltage signal requiring an ADC interface |\n| **Temperature and Humidity** | SHT31 / DHT22 Sensor | Digital signal output using an $I^2C$ or single-wire interface |\n\n### (b) Wireless Technology Selection and Justification\nWi-Fi (IEEE 802.11) is the recommended wireless technology for this deployment.\n• **Power & Range**: Since the sensor nodes are mains-powered, battery life is not a constraint. The four sheds fall within a standard 100-meter Wi-Fi coverage area.\n• **Node Count & Volume**: The low node count and small payload size are easily handled by a standard commercial Wi-Fi access point.\n\n### (c) Five-Layer IoT Architecture Mapping\n1. **Perception Layer**: MQ-137 ammonia sensors and SHT31 temperature/humidity sensors.\n2. **Network Layer**: Local Wi-Fi router and gateway access point.\n3. **Service Layer**: An MQTT message broker managing telemetry data streams.\n4. **Application Layer**: A mobile and web dashboard displaying environmental conditions in real time.\n5. **Business Layer**: Automated control logic that activates ventilation fans when ammonia levels exceed safety thresholds.\n\n### (d) Daily Uplink Data Volume Calculation\n• **Sampling Frequency**: Sampling occurs every 5 minutes, yielding 12 messages per hour ($60 / 5 = 12$).\n• **Daily Messages**: Over 24 hours, a single node transmits 288 messages ($12 \\times 24 = 288$).\n• **Total Daily Volume**: Multiplying 288 messages by 40 bytes gives **11,520 bytes**, which equals **11.52 KB per day per node** (or 11.25 KiB in binary kilobytes).",
        "category": "Section C: Applied Design"
      },
      {
        "id": 6,
        "text": "2. Water-Quality Monitoring, Volta Lake. Twelve landing sites must report pH, turbidity and dissolved oxygen hourly to a national dashboard; sites are remote and solar-powered.\n(a) Select sensors and justify the connectivity choice (e.g., NB-IoT vs LoRaWAN) for remote, low-power, low-volume telemetry. [3]\n(b) Choose a managed cloud ingestion service (AWS IoT Core, Azure IoT Hub or GCP Pub/Sub) and justify it. [3]\n(c) Decide edge vs cloud for an out-of-range alert and give one advantage and one limitation. [2]\n(d) Identify two total-cost-of-ownership factors beyond hardware for this deployment. [2]",
        "options": [
          "View Model Solution"
        ],
        "answer_index": 0,
        "explanation": "### Volta Lake Applied Design Solution\n\n### (a) Sensor Selection and Connectivity Choice\n• **Sensors**: Glass electrode pH probes, optical turbidity sensors, and galvanic dissolved oxygen probes are selected for water quality measurements.\n• **Connectivity Selection**: **LoRaWAN** is chosen over cellular NB-IoT because Volta Lake landing sites are remote off-grid locations where cellular coverage may be unreliable. LoRaWAN provides up to 15 kilometers of coverage over open water, consumes minimal solar power, and incurs zero recurring cellular SIM data charges.\n\n### (b) Cloud Ingestion Service\n**AWS IoT Core** (or Azure IoT Hub) is selected for cloud ingestion. It provides native MQTT broker scaling, strong per-device X.509 certificate authentication, and Device Shadow state tracking to maintain the last known status of remote nodes.\n\n### (c) Edge vs Cloud Alerting Decision\n**Edge Alerting** is selected for out-of-range water quality warnings.\n• **Advantage**: Edge processing triggers instant local visual and audible alarms with zero network latency, operating reliably even if cloud connectivity fails.\n• **Limitation**: Local edge alerts cannot notify central authorities remotely if the landing site is unstaffed and offline.\n\n### (d) Total Cost of Ownership (TCO) Factors Table\n\n| TCO Category | Description of Lifecycle Expenses |\n| :--- | :--- |\n| **System Maintenance** | Costs associated with solar panel cleaning, battery replacements, and periodic sensor recalibration. |\n| **Operational Expenses** | Expenses for field technician boat travel to remote sites and cloud messaging/storage fees. |",
        "category": "Section C: Applied Design"
      },
      {
        "id": 7,
        "text": "3. Secure Campus Smart-Metering, GCTU. Design a secure ingestion pipeline for 300 smart electricity meters reporting every minute.\n(a) Specify an end-to-end security design using mTLS and X.509 device certificates, including how a compromised meter is revoked. [4]\n(b) Choose Lambda or Kappa for the analytics (real-time overload alerts plus monthly billing) and justify. [3]\n(c) Name one Zero Trust control and one data-integrity measure you would enforce. [3]",
        "options": [
          "View Model Solution"
        ],
        "answer_index": 0,
        "explanation": "### Smart Metering Design and Security Solution\n\n### (a) End-to-End Security Architecture\nEach of the 300 smart meters is provisioned during manufacturing with a unique X.509 digital certificate signed by a private Certificate Authority. Meters establish mutual TLS (mTLS) encrypted connections to the cloud ingestion endpoint on port 8883. If a meter is compromised, its certificate serial number is added to the Certificate Revocation List (CRL) or revoked via OCSP, instantly preventing it from publishing data.\n\n### (b) Analytics Architecture Choice\nThe **Lambda Architecture** is selected. The real-time **Speed Layer** processes 1-minute telemetry streams to issue instant grid overload and outage alerts, while the immutable **Batch Layer** stores raw meter readings to calculate accurate monthly billing statements.\n\n### (c) Security Controls Summary Table\n\n| Security Control | Technical Implementation Description |\n| :--- | :--- |\n| **Zero Trust Control** | Enforce per-device mTLS authentication paired with strict least-privilege IAM topic authorization policies. |\n| **Data Integrity Measure** | Implement SHA-256 HMAC payload signatures and TLS AES-256-GCM authenticated encryption. |",
        "category": "Section C: Applied Design"
      }
    ]
  },
  "iot": {
    "course": "Internet of Things & Cloud Computing (ENCE 356)",
    "course_code": "ENCE 356",
    "institution": "Ghana Communication Technology University",
    "description": "Official ENCE 356 Revision Question Package (25 Multiple Choice Questions)",
    "questions": [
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
          "Never trust, always verify \u2014 authenticate/authorise every request regardless of network location",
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
  },
  "ml": {
    "course": "Machine Learning",
    "description": "Foundations of Supervised, Unsupervised, and Deep Learning",
    "questions": [
      {
        "id": 1,
        "text": "Which evaluation metric is most appropriate for assessing a classifier on a highly imbalanced dataset?",
        "options": [
          "Accuracy",
          "Mean Squared Error (MSE)",
          "Area Under the Precision-Recall Curve (PR-AUC)",
          "R-squared"
        ],
        "answer_index": 2,
        "explanation": "PR-AUC focuses on minority positive class performance without being skewed by large true negative counts.",
        "category": "Model Evaluation"
      },
      {
        "id": 2,
        "text": "What phenomenon occurs when a model fits training noise and performs poorly on unseen data?",
        "options": [
          "Underfitting",
          "Overfitting",
          "High Bias",
          "Gradient Vanishing"
        ],
        "answer_index": 1,
        "explanation": "Overfitting happens when a model learns training data noise, leading to high variance on test data.",
        "category": "Learning Theory"
      },
      {
        "id": 3,
        "text": "Which activation function helps mitigate the vanishing gradient problem in deep neural networks?",
        "options": [
          "Sigmoid",
          "Tanh",
          "ReLU (Rectified Linear Unit)",
          "Step Function"
        ],
        "answer_index": 2,
        "explanation": "ReLU maintains a constant derivative of 1 for positive inputs, avoiding gradient saturation.",
        "category": "Deep Learning"
      },
      {
        "id": 4,
        "text": "L2 Regularization (Ridge) adds which penalty term to the cost function?",
        "options": [
          "Sum of absolute values of weights",
          "Sum of squared values of weights",
          "Maximum absolute weight value",
          "Log likelihood of weights"
        ],
        "answer_index": 1,
        "explanation": "L2 regularization penalizes the sum of squared weights, shrinking parameters smoothly towards zero.",
        "category": "Regularization"
      },
      {
        "id": 5,
        "text": "Which unsupervised clustering algorithm partitions data into K centroids by minimizing inertia?",
        "options": [
          "Random Forest",
          "K-Means Clustering",
          "Support Vector Machine",
          "Naive Bayes"
        ],
        "answer_index": 1,
        "explanation": "K-Means iterative optimization minimizes the sum of squared distances from points to assigned centroids.",
        "category": "Unsupervised Learning"
      }
    ]
  },
  "dsp": {
    "course": "Digital Signal Processing",
    "description": "Signals, Systems, Fourier Transforms, and Filter Design",
    "questions": [
      {
        "id": 1,
        "text": "According to the Nyquist-Shannon sampling theorem, to prevent aliasing, the sampling frequency must be at least:",
        "options": [
          "Equal to the highest signal frequency component",
          "Twice the highest signal frequency component (2 * f_max)",
          "Half the highest signal frequency component",
          "Ten times the highest signal frequency component"
        ],
        "answer_index": 1,
        "explanation": "Sampling at f_s >= 2*f_max ensures spectral copies do not overlap, preserving complete signal information.",
        "category": "Sampling Theory"
      },
      {
        "id": 2,
        "text": "Which filter type guarantees linear phase response with constant group delay?",
        "options": [
          "IIR (Infinite Impulse Response) Filter",
          "FIR (Finite Impulse Response) Filter",
          "Chebyshev Type I Filter",
          "Elliptic Filter"
        ],
        "answer_index": 1,
        "explanation": "Symmetric or anti-symmetric FIR filters achieve exact linear phase, preventing phase distortion.",
        "category": "Filter Design"
      },
      {
        "id": 3,
        "text": "The Fast Fourier Transform (FFT) reduces the computational complexity of DFT from O(N^2) to:",
        "options": [
          "O(N)",
          "O(N log N)",
          "O(log N)",
          "O(N^3)"
        ],
        "answer_index": 1,
        "explanation": "The Cooley-Tukey FFT algorithm leverages butterfly symmetry to calculate DFT in O(N log N) operations.",
        "category": "Transformations"
      },
      {
        "id": 4,
        "text": "In the Z-transform, a system is Linear Time-Invariant (LTI) and stable if all poles lie:",
        "options": [
          "On the imaginary axis",
          "Strictly inside the unit circle (|z| < 1)",
          "Outside the unit circle (|z| > 1)",
          "At origin z = 0"
        ],
        "answer_index": 1,
        "explanation": "Bounded-Input Bounded-Output (BIBO) stability requires the Region of Convergence to include the unit circle, meaning all system poles must be inside |z| < 1.",
        "category": "System Analysis"
      },
      {
        "id": 5,
        "text": "What causes spectral leakage when applying Discrete Fourier Transform (DFT) to finite length signals?",
        "options": [
          "Thermal noise in analog front-end",
          "Windowing non-integer number of signal cycles",
          "Quantization error in ADC",
          "Zero-padding the time domain signal"
        ],
        "answer_index": 1,
        "explanation": "Truncating a signal using a rectangular window introduces side lobes in the frequency domain if signal period is not aligned.",
        "category": "Spectral Analysis"
      }
    ]
  },
  "routing": {
    "course": "Routing & Switching",
    "description": "Network Architecture, IP Routing, VLANs, and Switching Protocols",
    "questions": [
      {
        "id": 1,
        "text": "Which interior gateway routing protocol (IGP) uses the Dijkstra Shortest Path First (SPF) algorithm?",
        "options": [
          "RIP (Routing Information Protocol)",
          "EIGRP",
          "OSPF (Open Shortest Path First)",
          "BGP (Border Gateway Protocol)"
        ],
        "answer_index": 2,
        "explanation": "OSPF is a link-state routing protocol that uses Dijkstra SPF algorithm to build loop-free shortest path trees.",
        "category": "Routing Protocols"
      },
      {
        "id": 2,
        "text": "What is the primary function of Spanning Tree Protocol (STP, IEEE 802.1D)?",
        "options": [
          "Encrypt Ethernet frames between switches",
          "Prevent Layer 2 switching loops in redundant topologies",
          "Dynamically assign IP addresses to hosts",
          "Compress VLAN trunking headers"
        ],
        "answer_index": 1,
        "explanation": "STP blocks redundant paths to eliminate broadcast storms and MAC table instability caused by Layer 2 loops.",
        "category": "Switching Protocols"
      },
      {
        "id": 3,
        "text": "In IPv4 CIDR notation, how many usable host addresses are available in a /28 subnet?",
        "options": [
          "14 usable hosts",
          "16 usable hosts",
          "30 usable hosts",
          "62 usable hosts"
        ],
        "answer_index": 0,
        "explanation": "A /28 subnet has 32 - 28 = 4 host bits (2^4 = 16 IPs). Subtracting 1 network IP and 1 broadcast IP yields 14 usable host IPs.",
        "category": "IP Subnetting"
      },
      {
        "id": 4,
        "text": "Which administrative distance (AD) is assigned by default to directly connected interfaces on a router?",
        "options": [
          "0",
          "1",
          "90",
          "110"
        ],
        "answer_index": 0,
        "explanation": "Directly connected interfaces have the highest trustworthiness with an administrative distance of 0.",
        "category": "IP Routing"
      },
      {
        "id": 5,
        "text": "Standard IEEE 802.1Q encapsulation adds how many bytes of VLAN tagging header to standard Ethernet frames?",
        "options": [
          "2 Bytes",
          "4 Bytes",
          "8 Bytes",
          "12 Bytes"
        ],
        "answer_index": 1,
        "explanation": "802.1Q trunking inserts a 4-byte VLAN tag into the Ethernet frame header (including TPID and TCI fields).",
        "category": "VLAN Architecture"
      }
    ]
  }
};
