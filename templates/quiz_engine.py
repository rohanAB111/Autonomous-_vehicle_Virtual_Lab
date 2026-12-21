import random

QUIZ_BANK = {
    1: [
        {
            "id": "m1_q1",
            "question": "At which SAE J3016 level is the Automated Driving System (ADS) responsible for the entire Dynamic Driving Task (DDT) within its ODD, while the human must act as a fallback-ready user upon request?",
            "options": [
                "Level 3 — Conditional Driving Automation",
                "Level 2 — Partial Driving Automation",
                "Level 4 — High Driving Automation",
                "Level 1 — Driver Assistance",
            ],
            "answer": "Level 3 — Conditional Driving Automation",
        },
        {
            "id": "m1_q2",
            "question": "What does Operational Design Domain (ODD) define for an Autonomous Vehicle?",
            "options": [
                "The specific operating conditions (roadway, weather, speed, geography) under which the ADS is designed to function safely",
                "The maximum battery range achievable under highway cruising",
                "The onboard GPU clock frequency required for deep learning inference",
                "The legal insurance tier assigned to commercial fleet vehicles",
            ],
            "answer": "The specific operating conditions (roadway, weather, speed, geography) under which the ADS is designed to function safely",
        },
        {
            "id": "m1_q3",
            "question": "Which transition marks the major architectural shift where the system—not the human—monitors the driving environment?",
            "options": [
                "From SAE Level 2 to SAE Level 3",
                "From SAE Level 0 to SAE Level 1",
                "From SAE Level 1 to SAE Level 2",
                "From SAE Level 4 to SAE Level 5",
            ],
            "answer": "From SAE Level 2 to SAE Level 3",
        },
        {
            "id": "m1_q4",
            "question": "Which of the following is a primary real-world deployment challenge for Level 4/5 Self-Driving Cars?",
            "options": [
                "Handling rare long-tail edge cases, adverse weather, and mixed human-AV traffic",
                "Increasing the number of analog dashboard gauges for manual drivers",
                "Eliminating GPS satellites from orbital trajectories",
                "Reducing the vehicle wheelbase below 1 meter",
            ],
            "answer": "Handling rare long-tail edge cases, adverse weather, and mixed human-AV traffic",
        },
        {
            "id": "m1_q5",
            "question": "How does SAE Level 4 differ from SAE Level 5?",
            "options": [
                "Level 4 operates without human fallback only inside a defined ODD, whereas Level 5 operates under all roadway and environmental conditions",
                "Level 4 requires constant steering input, whereas Level 5 only controls braking",
                "Level 4 uses cameras only, whereas Level 5 uses sonar only",
                "There is no technical difference; Level 5 only refers to electric vehicles",
            ],
            "answer": "Level 4 operates without human fallback only inside a defined ODD, whereas Level 5 operates under all roadway and environmental conditions",
        },
    ],
    2: [
        {
            "id": "m2_q1",
            "question": "Which sensor excels at directly measuring radial velocity (via Doppler shift) and remains highly reliable in heavy rain, fog, and darkness?",
            "options": [
                "Millimeter-Wave (mmWave) Radar",
                "Monocular RGB Camera",
                "Ultrasonic Sonar",
                "Passive Infrared Thermometer",
            ],
            "answer": "Millimeter-Wave (mmWave) Radar",
        },
        {
            "id": "m2_q2",
            "question": "How does a Time-of-Flight (ToF) LiDAR sensor calculate the distance to an obstacle?",
            "options": [
                "By measuring the round-trip travel time of emitted laser pulses and computing d = (c * t) / 2",
                "By comparing stereo pixel disparity between two RGB lenses",
                "By measuring acoustic echo frequency shift in air",
                "By triangulating cellular tower signal strength",
            ],
            "answer": "By measuring the round-trip travel time of emitted laser pulses and computing d = (c * t) / 2",
        },
        {
            "id": "m2_q3",
            "question": "Why is Sensor Fusion (e.g., Kalman Filter combining Camera, LiDAR, and Radar) essential in Autonomous Vehicles?",
            "options": [
                "It combines complementary sensor strengths to reduce state estimation uncertainty and provide redundancy when one modality degrades",
                "It eliminates the need for any onboard compute processor",
                "It allows the vehicle to operate without brakes or steering actuators",
                "It converts 3D point clouds into audio signals",
            ],
            "answer": "It combines complementary sensor strengths to reduce state estimation uncertainty and provide redundancy when one modality degrades",
        },
        {
            "id": "m2_q4",
            "question": "What is the primary role of Ultrasonic (Sonar) sensors on an Autonomous Vehicle?",
            "options": [
                "Short-range obstacle detection (0.2m to ~5m) for low-speed parking and curb proximity",
                "Long-range highway lane classification at 200 meters",
                "High-definition semantic segmentation of traffic signs",
                "Satellite-based global localization",
            ],
            "answer": "Short-range obstacle detection (0.2m to ~5m) for low-speed parking and curb proximity",
        },
        {
            "id": "m2_q5",
            "question": "In V2X (Vehicle-to-Everything) communication, what does V2I specifically enable?",
            "options": [
                "Communication between vehicles and roadside infrastructure such as smart traffic lights and RSUs",
                "Internal wiring between the steering wheel and battery pack",
                "Bluetooth audio streaming from a passenger smartphone",
                "Direct mechanical coupling between two vehicles",
            ],
            "answer": "Communication between vehicles and roadside infrastructure such as smart traffic lights and RSUs",
        },
    ],
    3: [
        {
            "id": "m3_q1",
            "question": "In the Controller Area Network (CAN) protocol, when two ECUs transmit simultaneously, which message wins bus arbitration?",
            "options": [
                "The message with the numerically lower arbitration ID (dominant 0 bit overrides recessive 1 bit)",
                "The message with the numerically higher arbitration ID",
                "The message with the largest payload size in bytes",
                "Both messages are destroyed and the bus permanently locks",
            ],
            "answer": "The message with the numerically lower arbitration ID (dominant 0 bit overrides recessive 1 bit)",
        },
        {
            "id": "m3_q2",
            "question": "Why is FlexRay preferred over standard CAN for safety-critical x-by-wire systems (e.g., steer-by-wire, brake-by-wire)?",
            "options": [
                "FlexRay provides deterministic Time-Division Multiple Access (TDMA) scheduling, higher data rates (up to 10 Mbps), and dual-channel redundancy",
                "FlexRay operates wirelessly over Wi-Fi without cables",
                "FlexRay uses lower voltage and has no error checking",
                "FlexRay only supports infotainment audio streams",
            ],
            "answer": "FlexRay provides deterministic Time-Division Multiple Access (TDMA) scheduling, higher data rates (up to 10 Mbps), and dual-channel redundancy",
        },
        {
            "id": "m3_q3",
            "question": "What is the relationship between CAN and CANopen?",
            "options": [
                "CANopen is a higher-layer communication protocol and device profile specification built on top of the CAN physical/data-link layers",
                "CANopen is a physical fiber-optic cable replacing copper wires",
                "CANopen is a deep learning framework for object detection",
                "CAN and CANopen are completely unrelated protocols",
            ],
            "answer": "CANopen is a higher-layer communication protocol and device profile specification built on top of the CAN physical/data-link layers",
        },
        {
            "id": "m3_q4",
            "question": "Which characteristic is most critical for an Autonomous Vehicle Operating System (e.g., QNX RTOS, ROS 2 with DDS)?",
            "options": [
                "Deterministic real-time scheduling, fault isolation, and low-latency inter-process communication",
                "Supporting 4K video gaming for rear-seat passengers",
                "Maximizing hard disk fragmentation",
                "Disabling all watchdog timers",
            ],
            "answer": "Deterministic real-time scheduling, fault isolation, and low-latency inter-process communication",
        },
        {
            "id": "m3_q5",
            "question": "What is the maximum standard data payload of a classical CAN 2.0 frame?",
            "options": [
                "8 bytes",
                "64 kilobytes",
                "1024 bytes",
                "1 bit",
            ],
            "answer": "8 bytes",
        },
    ],
    4: [
        {
            "id": "m4_q1",
            "question": "In YOLO (You Only Look Once) object detection, what is the purpose of Non-Maximum Suppression (NMS)?",
            "options": [
                "To eliminate redundant overlapping bounding boxes for the same object by keeping the highest-confidence box and suppressing boxes with high IoU",
                "To increase image resolution before convolution",
                "To convert LiDAR point clouds into GPS coordinates",
                "To randomly drop training images during backpropagation",
            ],
            "answer": "To eliminate redundant overlapping bounding boxes for the same object by keeping the highest-confidence box and suppressing boxes with high IoU",
        },
        {
            "id": "m4_q2",
            "question": "How does Semantic Segmentation differ from Object Detection in AV perception?",
            "options": [
                "Semantic segmentation assigns a class label (e.g., drivable road, sidewalk, vehicle) to every individual pixel rather than drawing bounding boxes",
                "Semantic segmentation only detects speed limits",
                "Semantic segmentation does not use neural networks",
                "Object detection labels every pixel while semantic segmentation only counts cars",
            ],
            "answer": "Semantic segmentation assigns a class label (e.g., drivable road, sidewalk, vehicle) to every individual pixel rather than drawing bounding boxes",
        },
        {
            "id": "m4_q3",
            "question": "What causes GNSS multipath error in dense urban canyons?",
            "options": [
                "Satellite signals reflecting off tall buildings before reaching the vehicle antenna, distorting pseudorange time-of-arrival measurements",
                "Excessive tire pressure on wet asphalt",
                "Too many LiDAR beams hitting the same pedestrian",
                "Low battery voltage in the infotainment display",
            ],
            "answer": "Satellite signals reflecting off tall buildings before reaching the vehicle antenna, distorting pseudorange time-of-arrival measurements",
        },
        {
            "id": "m4_q4",
            "question": "What does SLAM stand for, and what problem does it solve?",
            "options": [
                "Simultaneous Localization and Mapping — estimating the vehicle's pose while concurrently building a map of an unknown environment",
                "Sequential Lane Alignment Method — painting highway lane markings",
                "Sensor Latency and Attenuation Model — measuring cable resistance",
                "Supervised Linear Activation Mapping — normalizing neural weights",
            ],
            "answer": "Simultaneous Localization and Mapping — estimating the vehicle's pose while concurrently building a map of an unknown environment",
        },
        {
            "id": "m4_q5",
            "question": "What is the role of Loop Closure in a Visual or LiDAR SLAM pipeline?",
            "options": [
                "Recognizing a previously visited location to correct accumulated odometry drift across the entire trajectory graph",
                "Shutting down the vehicle engine when a parking loop is completed",
                "Closing the vehicle doors automatically at 20 km/h",
                "Increasing the camera frame rate during night driving",
            ],
            "answer": "Recognizing a previously visited location to correct accumulated odometry drift across the entire trajectory graph",
        },
    ],
    5: [
        {
            "id": "m5_q1",
            "question": "In the hierarchical AV Planning & Control stack, what is the correct top-to-bottom sequence?",
            "options": [
                "Mission/Route Planning -> Behavioral Decision Making -> Motion/Trajectory Planning -> Feedback Control",
                "Feedback Control -> Route Planning -> Perception -> Behavioral Decision",
                "Motion Planning -> Sensor Calibration -> Route Planning -> CAN Arbitration",
                "Behavioral Decision -> Tire Inflation -> Route Planning -> SLAM",
            ],
            "answer": "Mission/Route Planning -> Behavioral Decision Making -> Motion/Trajectory Planning -> Feedback Control",
        },
        {
            "id": "m5_q2",
            "question": "In a PID lateral steering controller, what typically happens if the proportional gain (Kp) is set excessively high with zero derivative gain (Kd)?",
            "options": [
                "The vehicle overshoots the lane centerline and exhibits sustained oscillations (weaving)",
                "The vehicle immediately stops moving forward",
                "Cross-track error becomes permanently zero with zero overshoot",
                "The GPS receiver loses satellite lock",
            ],
            "answer": "The vehicle overshoots the lane centerline and exhibits sustained oscillations (weaving)",
        },
        {
            "id": "m5_q3",
            "question": "Why is the A* (A-Star) algorithm widely used for global route planning in Autonomous Vehicles?",
            "options": [
                "It uses an admissible heuristic h(n) combined with path cost g(n) to find the optimal shortest path faster than pure Dijkstra search",
                "It requires no road network graph or map",
                "It directly controls hydraulic brake fluid pressure",
                "It trains convolutional neural networks for traffic sign recognition",
            ],
            "answer": "It uses an admissible heuristic h(n) combined with path cost g(n) to find the optimal shortest path faster than pure Dijkstra search",
        },
        {
            "id": "m5_q4",
            "question": "What is the primary responsibility of the Behavioral Decision-Making layer?",
            "options": [
                "Selecting high-level maneuvers (e.g., lane change, yield, overtake, stop at intersection) based on traffic rules and predicted agent intentions",
                "Computing raw PWM duty cycles for the steering motor",
                "Filtering noise from ultrasonic parking sensors",
                "Compressing video streams for cloud storage",
            ],
            "answer": "Selecting high-level maneuvers (e.g., lane change, yield, overtake, stop at intersection) based on traffic rules and predicted agent intentions",
        },
        {
            "id": "m5_q5",
            "question": "What does Cross-Track Error (CTE) measure in lateral vehicle control?",
            "options": [
                "The perpendicular lateral distance between the vehicle's current position and the desired reference trajectory",
                "The longitudinal distance to the final trip destination in kilometers",
                "The difference between engine RPM and wheel RPM",
                "The latency between camera capture and GPU output",
            ],
            "answer": "The perpendicular lateral distance between the vehicle's current position and the desired reference trajectory",
        },
    ],
    6: [
        {
            "id": "m6_q1",
            "question": "In the DragonFly Autonomous Vehicle architecture, what is the key design goal of integrating perception, localization, and planning on a unified real-time compute pipeline?",
            "options": [
                "Meeting strict end-to-end latency budgets (typically <100 ms) so the vehicle reacts safely at highway speeds",
                "Eliminating all cameras and LiDAR sensors from the vehicle",
                "Running all steering commands remotely over a 5-second satellite delay",
                "Replacing electric motors with steam turbines",
            ],
            "answer": "Meeting strict end-to-end latency budgets (typically <100 ms) so the vehicle reacts safely at highway speeds",
        },
        {
            "id": "m6_q2",
            "question": "Why must Autonomous Space Robotic Explorers (such as Mars rovers using AutoNav) rely heavily on onboard autonomous hazard avoidance?",
            "options": [
                "One-way Earth-to-Mars radio communication delays (4 to 24 minutes) make real-time human teleoperation impossible",
                "Space rovers travel at 300 km/h on paved highways",
                "Mars has dense 5G cellular towers for cloud offloading",
                "Astronauts sit inside the rover to steer manually",
            ],
            "answer": "One-way Earth-to-Mars radio communication delays (4 to 24 minutes) make real-time human teleoperation impossible",
        },
        {
            "id": "m6_q3",
            "question": "When deploying a YOLO object detection model for real-time video streams in an Autonomous Vehicle, which metric best evaluates inference speed?",
            "options": [
                "Frames Per Second (FPS) and per-frame latency in milliseconds (ms)",
                "Total gigabytes of training dataset stored on disk",
                "Number of colors in the user interface theme",
                "Length of the vehicle's power cable",
            ],
            "answer": "Frames Per Second (FPS) and per-frame latency in milliseconds (ms)",
        },
        {
            "id": "m6_q4",
            "question": "Which optimization technique is commonly used to accelerate YOLO inference on embedded AV edge hardware (e.g., NVIDIA Jetson / Drive)?",
            "options": [
                "Model quantization (FP16/INT8) and TensorRT compilation",
                "Increasing input image resolution to 16K without resizing",
                "Running inference exclusively on a single CPU thread in pure Python loops",
                "Disabling GPU acceleration",
            ],
            "answer": "Model quantization (FP16/INT8) and TensorRT compilation",
        },
        {
            "id": "m6_q5",
            "question": "In commercial autonomous space exploration, what sensor combination is typically used for stereo terrain hazard mapping?",
            "options": [
                "Stereo navigation cameras (Navcams/Hazcams) paired with Inertial Measurement Units (IMUs) and wheel odometry",
                "Underwater sonar arrays",
                "Commercial highway V2I traffic-light transponders",
                "FM radio broadcast receivers",
            ],
            "answer": "Stereo navigation cameras (Navcams/Hazcams) paired with Inertial Measurement Units (IMUs) and wheel odometry",
        },
    ],
}


def generate_shuffled_quiz(module_id: int):
    bank = QUIZ_BANK.get(module_id, [])
    if not bank:
        return []
    selected = random.sample(bank, min(5, len(bank)))
    shuffled_payload = []
    for q in selected:
        opts = list(q["options"])
        random.shuffle(opts)
        shuffled_payload.append({
            "id": q["id"],
            "question": q["question"],
            "options": opts,
            "answer": q["answer"],
        })
    return shuffled_payload


def grade_quiz(shuffled_quiz: list, form_data: dict):
    results = []
    score = 0
    for q in shuffled_quiz:
        raw_idx = form_data.get(f"q_{q['id']}")
        if raw_idx is None or raw_idx == "":
            return None, "Please answer all 5 questions before submitting."
        idx = int(raw_idx)
        chosen_text = q["options"][idx]
        is_correct = chosen_text == q["answer"]
        if is_correct:
            score += 1
        results.append({
            "question_id": q["id"],
            "question": q["question"],
            "chosen": chosen_text,
            "correct": q["answer"],
            "is_correct": is_correct,
        })
    passed = score >= 3
    return {"score": score, "total": len(shuffled_quiz), "passed": passed, "details": results}, None

def generate_compact_quiz_state(module_id: int):
    """Stores only question IDs and shuffled option indices (~120 bytes in cookie)."""
    bank = QUIZ_BANK.get(module_id, [])
    if not bank:
        return []
    selected = random.sample(bank, min(5, len(bank)))
    state = []
    for q in selected:
        order = list(range(len(q["options"])))
        random.shuffle(order)
        state.append({"id": q["id"], "order": order})
    return state


def hydrate_quiz(module_id: int, compact_state: list):
    """Reconstructs full quiz questions + shuffled options from compact session state."""
    bank_map = {q["id"]: q for q in QUIZ_BANK.get(module_id, [])}
    hydrated = []
    for item in compact_state:
        q = bank_map.get(item["id"])
        if not q:
            continue
        opts = [q["options"][i] for i in item["order"]]
        hydrated.append({
            "id": q["id"],
            "question": q["question"],
            "options": opts,
            "answer": q["answer"],
        })
    return hydrated
