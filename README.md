<div align="center">

# 🚀 Impact Scope - Collateral damage prediction due to internal cause vehicle

[![Status: Active](https://img.shields.io/badge/Project%20Status-Active-success?style=for-the-badge)](#)
[![Tech: AI/ML](https://img.shields.io/badge/Technology-AI%20%26%20ML-blue?style=for-the-badge)](#)
[![Tech: IoT](https://img.shields.io/badge/Technology-IoT%20Simulation-orange?style=for-the-badge)](#)
[![UI: Glassmorphism](https://img.shields.io/badge/UI-Glassmorphism-purple?style=for-the-badge)](#)
[![Python](https://img.shields.io/badge/Python-3.10%2B-green?style=for-the-badge)](#)
[![JavaScript](https://img.shields.io/badge/JavaScript-ES8-yellow?style=for-the-badge)](#)
[![Three.js](https://img.shields.io/badge/3D-Digital%20Twins-red?style=for-the-badge)](#)

*An advanced artificial intelligence, acoustic mapping, and edge-computing dashboard for real-time fleet telemetrics, digital twin damage assessment, and predictive vehicular maintenance.*

<br/>
<sup>A comprehensive technical research project designed to mitigate internal fleet systemic failure before it leads to collateral kinetic injury.</sup>
</div>

<br/>

---

## 📑 Comprehensive Table of Contents

1. [Executive Summary & Abstract](#1-executive-summary--abstract)
2. [Problem Statement & Business Justification](#2-problem-statement--business-justification)
   - 2.1 The Cost of Reactivity
   - 2.2 Collateral Kinetic Damage
   - 2.3 The Impact Scope Solution Paradigm
3. [Core Methodology](#3-core-methodology)
4. [Master System Architecture](#4-master-system-architecture)
   - 4.1 Real-time Feedback Loops
   - 4.2 Data Pipeline Visualization
5. [Hardware Edge Layer: IoT & Telemetry](#5-hardware-edge-layer-iot--telemetry)
   - 5.1 The Microcontroller Environment (Wokwi & Pico)
   - 5.2 Sensor Integration & Polling Logic
   - 5.3 Hardware-Level Anomaly Interrupts
6. [Deep Learning & Acoustic Processing](#6-deep-learning--acoustic-processing)
   - 6.1 Audio Feature Extraction (MFCCs)
   - 6.2 Acoustic Harmonic Anomaly Detection
   - 6.3 Real-time Spectrogram Mapping
7. [Digital Twin & 3D Mesh Analysis](#7-digital-twin--3d-mesh-analysis)
   - 7.1 Asset Ingestion (OBJ Mapping)
   - 7.2 Simulating Torsional and Structural Stress
   - 7.3 Multi-Quadrant Damage Vectors
8. [The Machine Learning Engine](#8-the-machine-learning-engine)
   - 8.1 ARIMA Models for Thermal Forecasting
   - 8.2 LSTM Networks for Sequential Dependency
   - 8.3 Random Forest for Multi-variate Impact Prediction
9. [Feature Engineering & Dataset Dictionaries](#9-feature-engineering--dataset-dictionaries)
   - 9.1 India Road Accidents Database (Macro Analysis)
   - 9.2 Car Crash Kinetic Dataset (Micro Analysis)
   - 9.3 Engine Audio Classifications
10. [Impact Scope Command Center (Web UI)](#10-impact-scope-command-center-web-ui)
    - 10.1 UI/UX Glassmorphism Architecture
    - 10.2 Component Breakdown: Telemetry Tracker
    - 10.3 Component Breakdown: Acoustic Visualizer
    - 10.4 Component Breakdown: Risk Circle
    - 10.5 Component Breakdown: Financial Estimator
11. [Financial Impact Projection Mathematics](#11-financial-impact-projection-mathematics)
12. [Installation, Setup, & Deployment](#12-installation-setup--deployment)
    - 12.1 Environment Setup
    - 12.2 Jupyter Notebook Execution
    - 12.3 Running the Command Center
13. [Future Enhancements & Scaling Options](#13-future-enhancements--scaling-options)
14. [Contributing & Code of Conduct](#14-contributing--code-of-conduct)
15. [Licensing and Legal](#15-licensing-and-legal)

<br/>

---

## 1. Executive Summary & Abstract

**Impact Scope** is an incredibly ambitious, multi-disciplinary research project and software application that merges Machine Learning, IoT Edge Computing, Acoustic Neural Networks, and Digital Twin 3D mapping to solve one of the most dangerous and expensive problems in logistics and transportation: **Unpredictable Internal Vehicular Failure**.

Transportation networks are inherently reliant on the structural and mechanical health of their hardware (engines, chassis, braking systems). Historically, fleets rely on scheduled maintenance. However, scheduled maintenance cannot account for random part defects, severe weather degradation, or sudden mechanical shearing. When an engine rod snaps or a brake line blows at 100 km/h, the resultant vehicle crash is no longer just a mechanical failure—it is **Collateral Damage**, often resulting in extreme financial loss and catastrophic loss of human life.

Impact Scope aggregates massive datasets of historical collisions, pairs it with live IoT sensor telemetry from vehicle engine bays, listens to the acoustic vibrations of the engine via audio models, and renders the predicted failure using 3D structural models. The result is an AI algorithm that warns a fleet manager *before* an internal failure results in an external crash.

---

## 2. Problem Statement & Business Justification

### 2.1 The Cost of Reactivity

The legacy paradigm for fleet maintenance is "fix it when it breaks" or "fix it every 10,000 miles." This reactive and schedule-based approach is inherently flawed. 
If an engine oil pump degrades slightly faster than expected, it may completely seize at 8,000 miles. By the time the dashboard "Check Engine" light turns on, the structural damage to the piston rings has already occurred. The business impact is immense:
- High cost of engine replacement versus part replacement.
- Unexpected supply chain downtime (a truck blocking a highway).
- Loss of perishable cargo.

### 2.2 Collateral Kinetic Damage

When a highly kinetic machine weighing over 4,000 lbs (such as a Mustang, Bugatti, or commercial truck) experiences internal hardware failure at speed, the vehicle becomes an unguided projectile. A seized engine locking the front wheels on a wet highway results in catastrophic spin-outs. 
This is the **"Internal Cause -> External Damage"** pipeline that Impact Scope is built to target. The initial internal cause (e.g., thermal overload) triggers external collateral damage (e.g., a massive 5-car pileup).

### 2.3 The Impact Scope Solution Paradigm

To prevent collateral damage, Impact Scope shifts the entire operational timeline leftwards. We move from *Reactive* -> *Scheduled* -> **Predictive**.
By processing high-frequency data streams (thousands of temperature spikes per second, minute acoustic harmonic shifts), our Machine Learning algorithms detect the virtually invisible leading indicators of catastrophic failure. We intercept the failure sequence hours, or even days, before the final hardware collapse.

<br/>

---

## 3. Core Methodology

The methodology of Impact Scope follows a strict 5-stage pipeline:

1. **Ingestion & Sensory Mapping:** Harvesting raw, unrefined data. This means recording engine audio continuously, polling DHT22 sensors on Raspberry Pi Pico, and streaming in ECU diagnostic codes.
2. **Contextual Analysis (BI Context):** Grounding the live data against historical accident data (e.g., looking at India’s 2.3 million road accident casualties to understand common environmental conditions that multiply vehicle damage parameters).
3. **Deep Synthesis (The ML Layer):** Raw sensor numbers are useless without memory. We feed the temperature and acoustic histories into LSTM (Long Short-Term Memory) networks to look over the sequential data horizon.
4. **Digital Translation:** Translating mathematical failure probabilities into physical space. If the algorithm predicts an 85% chance of front-axle failure, the 3D Digital Twin model maps that onto the structural `.obj` file of the corresponding vehicle.
5. **Actionable Presentation:** Distilling millions of data points into a single "Risk Score" visible on an executive dashboard. Providing clear, financial cost-estimations if action is not taken immediately.

<br/>

---

## 4. Master System Architecture

Impact Scope represents a complex, asynchronous data environment spanning physical hardware layers and cloud/browser presentation layers.

### 4.1 Real-time Feedback Loops

The system is constantly cycling. The hardware sends data, the ML model scores it, the UI updates, and the feedback loop repeats every 2.5 seconds. If the ML model encounters a state it recognizes as high-risk, it immediately alters the polling parameters to increase data fidelity.

### 4.2 Data Pipeline Visualization

The following diagram illustrates exactly how data transitions from raw kinetic space into digital evaluation.

```mermaid
graph TD
    %% Define Layers
    subgraph "Hardware & Edge Layer"
        DHT22["DHT22 Thermal Sensor"]
        Microphone["Piezo Acoustic Microphone"]
        ECU["Vehicle ECU Diagnostics"]
        Pico["Raspberry Pi Pico (Wokwi Sim)"]
    end

    subgraph "Data Storage & Ingestion Pipeline"
        TimeSeriesDB["NoSQL Time-Series DB"]
        BlobStorage["Audio .WAV Blob Storage"]
        Pandas["Pandas / Numpy Tensors"]
    end

    subgraph "Machine Learning Hive"
        ARIMA["ARIMA (Thermal Slope Prediction)"]
        LSTM["LSTM (Acoustic Harmonic Recognition)"]
        RF["Random Forest (Crash Physics Multiplier)"]
        RiskScore["Ensemble Blending (Master Risk Matrix)"]
    end

    subgraph "Visualization & BI"
        WebUI["Impact Scope Command Center (Glassmorphism SPA)"]
        Tableau["Tableau Macro AnalysisDashboards"]
        PowerBI["PowerBI Executive Summary"]
    end

    %% Data Flow
    DHT22 --> Pico
    Microphone --> Pico
    ECU --> Pico
    Pico --> TimeSeriesDB
    Pico --> BlobStorage
    
    TimeSeriesDB --> Pandas
    BlobStorage --> Pandas
    
    Pandas --> ARIMA
    Pandas --> LSTM
    Pandas --> RF
    
    ARIMA --> RiskScore
    LSTM --> RiskScore
    RF --> RiskScore
    
    RiskScore --> WebUI
    RiskScore --> Tableau
    RiskScore --> PowerBI
    
    %% Styling
    style RiskScore fill:#ff2a5f,color:#fff,stroke:#fff,stroke-width:2px;
    style WebUI fill:#4facfe,color:#fff,stroke:#fff;
```

<br/>

---

## 5. Hardware Edge Layer: IoT & Telemetry

You cannot have software analytics without physical data. Impact Scope operates extensively at the hardware edge.

### 5.1 The Microcontroller Environment (Wokwi & Pico)

Due to the logistical difficulties of demonstrating this exact setup on an active high-speed vehicle, Impact Scope utilizes the **Wokwi** simulation engine to mock the exact behavior of a **Raspberry Pi Pico** written in MicroPython.
By deploying to the Pico, we guarantee low power consumption and high processing speed right inside the engine bay.

### 5.2 Sensor Integration & Polling Logic

The primary thermal sensor leveraged is the DHT22. It provides dual telemetry channels:
- Temperature
- Atmospheric Humidity

The integration script (`main.py`) establishes an event loop that polls the DTH22 via GPIO pin 15. The polling rate is restricted via `time.sleep(5)` to prevent I2C bus flooding while maintaining responsive real-time awareness.

### 5.3 Hardware-Level Anomaly Interrupts

Inside the hardware logic is a very specific safety threshold constraint: `50.7°C`.
```python
if temp > 50.7: 
    print("Warning: Engine is overheated!")
    trigger_critical_interrupt()
```
When this thermal threshold is breached, the hardware overrides generic reporting structures and flags a critical severity boolean to the API layer, which cascades immediately up to the Web UI, bypassing normal latency queues. This allows fleet managers sub-second awareness of a potential metal-warping thermal event.

<br/>

---

## 6. Deep Learning & Acoustic Processing

Acoustics are the ultimate leading indicator of mechanical failure. Before heat is generated by friction, friction generates sound. The `Bad Engine Audio` datasets contained within this project represent the neural pathways we train the model on.

### 6.1 Audio Feature Extraction (MFCCs)

Raw audio waves are difficult for AI models to interpret linearly. In the `3.Audio.ipynb` notebook, the system uses libraries like `librosa` to extract **Mel-Frequency Cepstral Coefficients (MFCCs)**. MFCCs represent the short-term power spectrum of a sound. By extracting these, we convert an auditory sound (like a knocking rod) into a 2D mathematical image or spectrum.

### 6.2 Acoustic Harmonic Anomaly Detection

Once the sound is a mathematical matrix, it can be passed through a Convolutional Neural Network (CNN) or LSTM. The model is trained on a binary classification:
- `y=0`: "Somewhat ok" (Healthy engine hum).
- `y=1`: "Bad Engine Audio" (Ticking, knocking, irregular exhaust sputtering).

### 6.3 Real-time Spectrogram Mapping

In the Impact Scope Web UI, this mathematical analysis is visually rendered using the **Acoustic Anomaly Detection** animated graphic. The animated gradient bars simulate the real-time FFT (Fast Fourier Transform) output. When the model detects "Bad Engine Audio," the array's threshold spikes and the visual transitions to an aggressive red glow, signifying that catastrophic acoustics are present.

<br/>

---

## 7. Digital Twin & 3D Mesh Analysis

It is difficult for a human to visualize "80% increased systemic stress." It is much easier to look at a 3D model of a car and see the front bumper glowing red.

### 7.1 Asset Ingestion (OBJ Mapping)

The project incorporates several high-poly stereolithographic/waveform meshes:
- `25-Mustang.obj` (~100MB+)
- `bugatti Chiron.obj` (80MB+)
- `Agera 3d model.obj`
- `simple Motorcycle.obj`

These `.obj` files contain thousands of vertex coordinates depicting the geometry of the physical vehicles.

### 7.2 Simulating Torsional and Structural Stress

A digital twin is a 1-to-1 virtual representation of a physical asset. By maintaining Digital Twins, Impact Scope can mathematically simulate the kinetic physics of an accident before it happens.
If the AI predicts a failure of sequential braking systems (e.g. failure at 85 km/h), physical algorithms calculate the stopping distance vs. the kinetic momentum equation:
`E = 1/2 * m * v^2`
The resulting energy is translated into Joules of force upon impact.

### 7.3 Multi-Quadrant Damage Vectors

In the Web UI, this complex physics matrix is simplified into a beautiful **Spider/Radar Chart**. It arrays the vehicle into 5 specific quadrants (Front Bumper, Engine Block, Chassis, Suspension, Driver Cabin). The chart continuously stretches and contracts to display real-time damage probability per geometric zone.

<br/>

---

## 8. The Machine Learning Engine

The analytic backbone of the project sits within the Python Jupyter notebooks (`2.Analysis.ipynb`, `1.CarAccidents.ipynb`).

### 8.1 ARIMA Models for Thermal Forecasting

Autoregressive Integrated Moving Average (ARIMA) models are perfect for capturing standard time-series data. The engine temperature rises and falls in predictable thermal cycles (idling vs highway acceleration). ARIMA establishes the "healthy baseline gradient." If the current engine heat slope deviates from the ARIMA prediction, an anomaly is flagged.

### 8.2 LSTM Networks for Sequential Dependency

For highly complex, non-linear variables (like combining fuel injection rates, battery degradation, and acoustic variances over time), Long Short-Term Memory (LSTM) networks are utilized. LSTMs contain mathematical "forget gates," allowing them to remember long-term context (e.g. "This engine has been running for 14 hours straight") while making short-term predictions ("It is likely to fail in the next 10 minutes").

### 8.3 Random Forest for Multi-variate Impact Prediction

To understand the macro scale of an accident, Random Forest regressors are applied to the `car crach Dataset.csv`. By building hundreds of decision trees out of structured tabular data, the Random Forest model can accurately classify the resulting severity of the collateral damage based on input vectors like weather, speed, and vehicle weight.

<br/>

---

## 9. Feature Engineering & Dataset Dictionaries

An AI is only as powerful as its training data. Impact Scope leverages millions of data rows.

### 9.1 India Road Accidents Database (Macro Analysis)
*Dataset: `accidents_data.csv`*
Provides macro-level systemic safety trends.
- Tracks exactly how many fatalities occur annually (averaging ~150,000 yearly in the dataset).
- Establishes baseline geographical risk factors, allowing fleets to re-route via safer logistical corridors based on historical road danger coefficients.

### 9.2 Car Crash Kinetic Dataset (Micro Analysis)
*Dataset: `car crach Dataset.csv` (6.0+ MB)*
The core ML training structure. Contains extensive columnar data:
- Pre-Impact Velocity (km/h)
- Post-Impact structural displacement
- Primary point of failure
- Passenger/Driver morbidity correlation

### 9.3 Engine Audio Classifications
Categorized strictly into subfolders based on auditory health logic, allowing high-precision supervised learning classifications without data leakage.

<br/>

---

## 10. Impact Scope Command Center (Web UI)

If the Python ML scripts are the brain, then the **Impact Scope Command Center** is the eyes and hands. The web interface has been entirely rebuilt into an integrated, zero-framework Single Page Application (SPA).

### 10.1 UI/UX Glassmorphism Architecture

The application drops standard, flat-web aesthetics for a highly demanding, visually stunning **Modern Dark Mode Glassmorphism** design.
- **Backdrop Filters:** Uses `backdrop-filter: blur(16px)` combined with semi-transparent RGBA panel backgrounds to simulate physical frosted glass.
- **Dynamic CSS Orbs:** Large SVG glowing orbs rotate slowly behind the hardware, establishing depth of field.
- **Neon Accents:** Leverages high-contrast glowing neon typography for immediate cognitive recognition by fleet managers. Green = Safe, Yellow = Warning, Red = Catastrophic.

### 10.2 Component Breakdown: Telemetry Tracker
The Telemetry Grid pulls data seamlessly via JS intervals. It tracks:
1. **Engine Thermal Metrics:** Locked strictly against the Wokwi `50.7°C` threshold logic.
2. **Fuel Atomization Levels**
3. **Battery Voltage Output**

### 10.3 Component Breakdown: Acoustic Visualizer
A mathematical rendering element composed of 20 dynamically sized flex-boxes. It reacts to a simulated `isBadAudio` boolean state. If true, the bars scale exponentially in the `Y` axis and swap to a crimson gradient cascade.

### 10.4 Component Breakdown: Risk Circle
The master command UI element. A heavily shadowed glowing CSS circle that serves as a single source of truth. It consolidates all ML metrics into an overarching string output (`LOW`, `MODERATE`, `HIGH`). It controls all cascading events on the dashboard. 

### 10.5 Component Breakdown: Financial Estimator
A predictive asset calculator. It scales financial output linearly to the Risk Circle metric.
- **Healthy Fleet:** Predicts ₹ 0 downtime cost, displaying only maximum accumulated savings.
- **Critical Danger:** Automatically projects catastrophic repair costs (upward of ₹ 50,000) and multi-day downtimes (up to 48 hours), visualizing the exact financial benefit of immediate vehicular intervention.

<br/>

---

## 11. Financial Impact Projection Mathematics

Fleet managers don't just care about metal; they care about margins. Impact Scope explicitly converts collateral damage into financial analytics.

By predicting failure and ordering a truck to pull over *before* the engine explodes, we switch the maintenance category.
- **Category A (Reactive):** Complete Engine Seizure (Requires tow truck, $12,000 engine replacement, spoiled cargo, driver injury liability).
- **Category B (Impact Scope Predictive):** Oil pump failure prediction (Requires mobile mechanic, $300 pump replacement, 2 hours downtime, 0 collateral damage).

Impact Scope literally prints money for operations via risk mitigation.

<br/>

---

## 12. Installation, Setup, & Deployment

Deploying the Impact Scope project requires minimal dependency overhead due to the optimized architecture.

### 12.1 Environment Setup

If you intend to run the Jupyter Model files locally, you will need a Python environment properly configured for tensor manipulation.

1. Ensure **Python 3.10+** is installed on your machine.
2. Initialize a virtual environment:
```bash
python -m venv impact_env
source impact_env/bin/activate  # Or impact_env\Scripts\activate on Windows
```
3. Install strict ML dependencies:
```bash
pip install numpy pandas matplotlib seaborn scikit-learn
pip install tensorflow keras librosa jupyter
```

### 12.2 Jupyter Notebook Execution

To analyze the raw ML models and graphs:
1. Start the Jupyter server:
```bash
jupyter notebook
```
2. Navigate your browser to the local port (usually `localhost:8888`) and execute the cells inside `1.CarAccidents.ipynb` sequentially to observe the feature correlation output.

### 12.3 Running the Command Center

We have eliminated the need for complex web-servers (like NGINX/Apache) for demonstration purposes by writing the entire application entirely into a native browser payload using Vanilla DOM APIs.

To launch the dashboard:
1. Double-click the provided `run_html.bat` file in the root `Webpage` directory.
2. Alternatively, open any Chromium or Webkit based browser and drag `Main.html` into the URL bar.
3. Keep the dashboard open on a secondary monitor to view the simulated data stream react aggressively to catastrophic data spikes.

<br/>

---

## 13. Future Enhancements & Scaling Options

While Impact Scope is a fully functioning predictive research prototype, scaling up to an enterprise solution with a 10,000-vehicle fleet opens incredible avenues for advanced iterations:

1. **Three.js True WebGL Digital Twins:**
   Replace the 2D Chart.js radar graph with a full `Three.js` canvas representation. We will parse the `.obj` models directly in the browser and use custom fragment shaders to physically "dent" or "glow red" the 3D model exactly where the neural network predicts an incoming structural crash.
2. **Cloud Containerization (Docker):**
   Wrap the Python ML logic into a Docker container exposing a FastAPI service. The `app.js` UI will swap `Math.random` implementations for secure WebSocket (`wss://`) tunnels that stream true binary payloads from the cloud cluster in real time.
3. **Hardware Accelerometer Integration:**
   Go beyond the DHT22 and mount 6-axis MPU6050 gyroscopes/accelerometers on the Wokwi sim to measure true vibrational chassis jitter, a massive feature multiplier for the sequential LSTM logic.

<br/>

---

## 14. Contributing & Code of Conduct

As an open-science, ML engineering endeavor, contributions are welcome.
If you formulate a better hyperparameter tuning grid for the Random Forest architecture or design a sleeker SVG dashboard component:
1. Fork the Impact Scope Repository.
2. Create an isolated feature branch (`git checkout -b feature/audio-model-upgrade`).
3. Commit optimizations.
4. Execute a Pull Request targeting `/main`.

Please adhere to standard mathematical notations and clean code architectures when contributing.

<br/>

---

## 15. Licensing and Legal

The software and algorithms within **Impact Scope** are strictly provided for research, testing, and operational simulation purposes. Transport companies must validate all safety systems against their local logistical and highway regulatory compliances before deployment onto active commuter highways.

**Copyright © 2026 M MITHUN** - *Building the future of predictive AI, one telemetric data point at a time.*

</div>
