"""
Detailed Final-Year B.Tech EXTC Engineering Theory & Guided Colab Lab Metadata
for all 6 University of Mumbai Autonomous Vehicles Modules.
Developed by Dr. Rohan Borgalli — SAKEC, Chembur, Mumbai.
"""

MODULE_CONTENT = {
    1: {
        "co": "CO1: Analyze Autonomous Vehicle architectures, SAE J3016 automation levels, and Operational Design Domain (ODD) boundaries.",
        "notebook_file": "Module1_SAE_ODD_Simulator.ipynb",
        "overview": (
            "Autonomous Vehicles (AVs) integrate perception, localization, planning, and actuation to execute the "
            "Dynamic Driving Task (DDT) with progressively reduced human intervention. The SAE J3016 standard defines "
            "six levels (Level 0 to Level 5) based on who performs longitudinal/lateral motion control, who monitors "
            "the driving environment (OEDR — Object and Event Detection and Response), and who handles the DDT fallback."
        ),
        "concepts": [
            ("SAE J3016 Taxonomy (L0–L5)", "L0–L2 require continuous human OEDR supervision. The critical legal and architectural boundary occurs between L2 and L3, where the Automated Driving System (ADS) assumes environmental monitoring. L4 achieves full fallback inside a defined ODD; L5 removes ODD constraints."),
            ("Operational Design Domain (ODD)", "Formally specifies roadway types, speed limits, weather (rain/fog/snow), lighting, and geofenced maps under which the ADS is validated to operate safely (ISO 34503)."),
            ("Functional Safety & SOTIF", "ISO 26262 addresses hardware/software electrical faults (ASIL-D for steering/braking), while ISO 21448 (SOTIF) addresses performance limitations and rare 'long-tail' edge cases in nominal operation."),
            ("System-Level Latency & Reliability", "At 100 km/h (27.8 m/s), a 200 ms perception-to-actuation delay equals 5.56 meters of blind travel. Redundant compute, power, and braking architectures are mandatory for L3+ deployment.")
        ],
        "formulas": [
            "Stopping Distance: d_stop = v * t_reaction + v^2 / (2 * mu * g)",
            "ODD Compliance Score = f(Visibility, Road_Geometry, Speed, Localization_HDOP)"
        ],
        "colab_steps": [
            "Open the notebook in Google Colab (or download the .ipynb file and upload to colab.research.google.com).",
            "Run Cell 1 to load the SAE J3016 & ODD Decision Engine.",
            "In Cell 2, adjust the interactive sliders (Vehicle Speed, Visibility, Road Marking Quality, System Latency) to test ODD boundary violations.",
            "Run Cell 3 to plot Stopping Distance vs. Speed across Dry, Wet (Mumbai Monsoon), and Foggy conditions and record your engineering trade-off in the Learning Reflection below."
        ]
    },
    2: {
        "co": "CO2: Evaluate multi-modal AV sensor suites (Camera, LiDAR, mmWave Radar, Sonar, V2X) and design Kalman Filter sensor fusion pipelines.",
        "notebook_file": "Module2_Sensor_Fusion_Kalman_Filter.ipynb",
        "overview": (
            "No single sensor can guarantee 100% reliability across all weather, lighting, and range conditions. "
            "Modern AVs combine high-resolution RGB/Stereo Cameras (rich semantics, poor depth/night), Time-of-Flight "
            "3D LiDAR (centimeter 3D geometry, attenuated by heavy rain/fog), 77 GHz mmWave Radar (direct Doppler "
            "velocity, all-weather penetration, sparse angular resolution), Ultrasonic Sonar (short-range parking), "
            "and V2X (Non-Line-of-Sight cooperative awareness)."
        ),
        "concepts": [
            ("Time-of-Flight (ToF) LiDAR", "Emits 905 nm or 1550 nm laser pulses and measures round-trip time t to generate dense 3D point clouds (x, y, z, intensity)."),
            ("77 GHz FMCW mmWave Radar", "Uses Frequency-Modulated Continuous Wave chirps to simultaneously measure range (beat frequency) and radial velocity (Doppler shift), immune to darkness and heavy rain."),
            ("Kalman Filter Sensor Fusion", "Recursively fuses noisy asynchronous measurements using a Predict step (motion model) and Update step (Kalman Gain K weighting measurement uncertainty R vs. predicted covariance P)."),
            ("V2X (DSRC / C-V2X)", "Extends perception beyond line-of-sight via V2V (collision warning, platooning) and V2I (SPaT — Signal Phase and Timing from smart traffic lights).")
        ],
        "formulas": [
            "LiDAR Range: d = (c * t_tof) / 2",
            "Doppler Shift (Radar): f_d = (2 * v_r * f_c) / c",
            "Kalman Gain: K_k = P_k|k-1 * H^T * (H * P_k|k-1 * H^T + R)^(-1)"
        ],
        "colab_steps": [
            "Open Module 2 Notebook in Google Colab.",
            "Modify the LiDAR noise variance (R_lidar) and Radar noise variance (R_radar) in the interactive form.",
            "Simulate a monsoon weather degradation event where Camera/LiDAR noise spikes mid-trajectory.",
            "Observe how the 1D/2D Kalman Filter automatically shifts Kalman Gain toward Radar and compute the RMSE improvement."
        ]
    },
    3: {
        "co": "CO3: Analyze in-vehicle communication networks (CAN, CANopen, FlexRay) and real-time Autonomous Vehicle Operating Systems.",
        "notebook_file": "Module3_CAN_Bus_Arbitration_FlexRay.ipynb",
        "overview": (
            "An Autonomous Vehicle is a distributed real-time embedded system containing 50–100+ Electronic Control Units (ECUs). "
            "Safety-critical control loops (ABS, EPS steering, brake-by-wire) require deterministic, fault-tolerant "
            "in-vehicle networks and Real-Time Operating Systems (RTOS) such as QNX Neutrino, AUTOSAR Adaptive, and ROS 2 (DDS)."
        ),
        "concepts": [
            ("CAN 2.0 & Non-Destructive Bitwise Arbitration", "Multi-master serial bus (up to 1 Mbps, 8-byte payload). When ECUs transmit simultaneously, a Dominant bit (0) overrides a Recessive bit (1); the lower 11-bit/29-bit Hex ID wins without frame corruption."),
            ("CANopen Application Layer", "Built atop CAN physical/data-link layers; standardizes Object Dictionaries, PDOs (Process Data Objects for real-time telemetry), and SDOs (Service Data Objects for configuration)."),
            ("FlexRay Deterministic TDMA", "Up to 10 Mbps dual-channel fault-tolerant bus using Time-Division Multiple Access (static segment for guaranteed hard real-time x-by-wire slots + dynamic segment for event-driven frames)."),
            ("Autonomous Vehicle OS (RTOS & ROS 2)", "Guarantees bounded worst-case execution time (WCET), memory isolation, hardware watchdogs, and Quality-of-Service (QoS) pub/sub middleware via DDS.")
        ],
        "formulas": [
            "CAN Bus Utilization: U = sum(Frame_Bits_i / (Bitrate * Period_i)) <= 70% (safety guideline)",
            "FlexRay Cycle Time = Static_Segment_Slots * Slot_Duration + Dynamic_Segment + NIT"
        ],
        "colab_steps": [
            "Open Module 3 Notebook in Google Colab.",
            "Input custom 11-bit Hex Arbitration IDs for 3 competing ECUs (e.g., ABS, Steering, Infotainment).",
            "Run the bitwise arbitration simulator to inspect bit-by-bit dominant/recessive bus resolution.",
            "Calculate CAN bus utilization and compare deterministic latency against a FlexRay TDMA static schedule."
        ]
    },
    4: {
        "co": "CO4: Implement deep learning perception (YOLO, Semantic Segmentation) and localization/mapping algorithms (GNSS, Visual Odometry, SLAM).",
        "notebook_file": "Module4_YOLO_NMS_and_2D_SLAM.ipynb",
        "overview": (
            "Perception transforms raw camera/LiDAR streams into actionable semantic understanding, while Localization "
            "and SLAM determine the vehicle's precise 6-DoF pose (x, y, z, roll, pitch, yaw) at centimeter accuracy—even "
            "when GNSS suffers multipath reflections in dense urban canyons."
        ),
        "concepts": [
            ("YOLO Single-Stage Object Detection", "Divides the image into an SxS grid and predicts bounding boxes, objectness confidence, and class probabilities in a single forward pass for real-time FPS."),
            ("Intersection over Union (IoU) & NMS", "Non-Maximum Suppression sorts boxes by confidence, retains the highest-scoring box, and suppresses overlapping boxes whose IoU exceeds the NMS threshold."),
            ("Semantic Segmentation", "Encoder-decoder CNNs/Transformers (e.g., U-Net, DeepLab, SegFormer) classify every pixel into drivable road, lane markings, sidewalk, vehicle, or pedestrian."),
            ("GNSS Multipath & SLAM Loop Closure", "Urban buildings reflect satellite signals causing 5–15 m GNSS errors. Visual/LiDAR SLAM fuses odometry with scan matching and Loop Closure (pose-graph optimization) to eliminate cumulative drift.")
        ],
        "formulas": [
            "IoU = Area(Box_A intersect Box_B) / Area(Box_A union Box_B)",
            "SLAM Pose Graph Objective: min sum || z_ij - h(x_i, x_j) ||^2_Omega"
        ],
        "colab_steps": [
            "Open Module 4 Notebook in Google Colab.",
            "Adjust Confidence Threshold and NMS IoU Threshold sliders to run custom Python NMS on synthetic AV detections.",
            "Run the 2D Odometry vs. Loop-Closure SLAM simulation to visualize how drift accumulates without loop closure.",
            "Experiment with GNSS multipath noise levels and observe trajectory error metrics."
        ]
    },
    5: {
        "co": "CO5: Design hierarchical AV planning and control architectures including A* routing, behavioral decision making, and PID lateral control.",
        "notebook_file": "Module5_AStar_Routing_and_PID_Control.ipynb",
        "overview": (
            "Once the AV knows where it is and what surrounds it, the Planning & Control stack computes a safe, "
            "comfortable, and dynamically feasible trajectory: Mission/Route Planning (A*/Dijkstra) -> Behavioral "
            "Decision Making (Finite State Machines / POMDPs) -> Motion Planning (Lattice / RRT*) -> Feedback Control (PID / Stanley / MPC)."
        ),
        "concepts": [
            ("Global Route Planning (A* Search)", "Minimizes f(n) = g(n) + h(n), where g(n) is exact path cost from start and h(n) is an admissible heuristic (e.g., Euclidean distance) to the goal."),
            ("Behavioral Decision Layer", "Selects discrete maneuvers (Lane Keep, Overtake, Yield, Emergency Stop) using traffic rules and predicted trajectories of surrounding agents."),
            ("PID Lateral Steering Control", "Computes steering command from Cross-Track Error (CTE): Proportional (Kp) drives correction, Integral (Ki) removes steady-state bias, Derivative (Kd) damps overshoot and weaving."),
            ("Kinematic Bicycle Model", "Models vehicle heading rate as psi_dot = (v / L) * tan(delta), linking wheelbase L, velocity v, and front steering angle delta.")
        ],
        "formulas": [
            "A* Cost Function: f(n) = g(n) + h(n)",
            "PID Control Law: u(t) = Kp * e(t) + Ki * integral(e(t) dt) + Kd * de(t)/dt"
        ],
        "colab_steps": [
            "Open Module 5 Notebook in Google Colab.",
            "Part A: Modify obstacle coordinates on the 2D road grid and run the A* shortest-path planner.",
            "Part B: Tune Kp, Ki, and Kd gains in the Kinematic Bicycle PID simulator to keep average Cross-Track Error under 0.15 m.",
            "Compare underdamped (high Kp, Kd=0) vs. critically damped trajectories on the matplotlib plot."
        ]
    },
    6: {
        "co": "CO6: Evaluate end-to-end AV system architectures (DragonFly), autonomous space robotic explorers, and edge-optimized YOLO deployment.",
        "notebook_file": "Module6_DragonFly_Latency_and_Edge_YOLO.ipynb",
        "overview": (
            "Real-world autonomous systems—from urban robotaxis (DragonFly architecture) to NASA/commercial Mars and "
            "Lunar rovers—must balance perception accuracy, compute power (Watts), thermal limits, and strict end-to-end "
            "real-time latency budgets (<100 ms for highway AVs; full onboard AutoNav for deep-space rovers under 4–24 min radio delays)."
        ),
        "concepts": [
            ("DragonFly End-to-End Pipeline", "Unifies multi-camera/LiDAR perception, localization, and planning on embedded SoCs (e.g., NVIDIA Drive Orin) with deterministic frame-to-actuation latency budgets."),
            ("Edge Deep Learning Optimization", "FP16/INT8 quantization, layer fusion, and TensorRT compilation achieve 3x–5x YOLO speedup with minimal mAP drop."),
            ("Autonomous Space Robotic Explorers", "Mars rovers (Perseverance AutoNav) use stereo Hazcams/Navcams, IMUs, and onboard stereo disparity maps to autonomously avoid boulders and steep slopes without Earth teleoperation."),
            ("Real-Time Video Inference Metrics", "Evaluated via Frames Per Second (FPS = 1000 / Latency_ms), mAP@0.5:0.95, and safety-critical Worst-Case Latency (P99).")
        ],
        "formulas": [
            "End-to-End Latency: T_total = T_sensor + T_perception + T_localization + T_planning + T_actuation <= 100 ms",
            "Throughput: FPS = 1000 / T_inference_ms"
        ],
        "colab_steps": [
            "Open Module 6 Notebook in Google Colab.",
            "Configure the DragonFly Pipeline Latency Budget (FP32 vs. FP16 TensorRT vs. INT8) and compute safety stopping margins at 80 km/h.",
            "Run the Autonomous Lunar/Mars Rover Hazard-Avoidance path simulator with stereo terrain slope thresholds.",
            "Export your latency budget analysis and answer the final Module 6 assessment."
        ]
    }
}
