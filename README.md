[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/U4qrRVuw)

# Signal Viewer - Multi-Platform Signal 

## Overview

Signal Viewer is a comprehensive, modular Python-based web application suite built with Dash and Plotly that provides four specialized platforms for signal analysis, visualization, and processing. The system integrates cutting-edge technologies including deep learning models for medical diagnostics, interactive physics simulations, advanced image processing algorithms, and real-time audio classification. Each application operates independently while sharing a unified codebase architecture.

The platform demonstrates advanced signal processing techniques, AI-powered inference, real-time visualization, and interactive data exploration across diverse domains.

---

## Applications

### 1. Human Voice Analysis (Human.py)

![WhatsApp Image 2025-11-01 at 17 54 40_825b5065](https://github.com/user-attachments/assets/59c9a5f7-c6d8-4094-91f8-db1092da0ab5)
![WhatsApp Image 2025-11-01 at 17 56 33_b1dd4bba](https://github.com/user-attachments/assets/ce8401de-fa76-4e01-8903-b283686eb4f2)


**Purpose**: A detailed explorer for human voice characteristics, focusing on AI-based gender classification and the practical, audible effects of digital sampling theory.

**Key Features**:

-   **AI-Powered Voice Classification**:
    -   Uploads a human voice recording (WAV).
    -   Employs an AI model to classify the voice as **Male or Female**.
-   **Advanced Aliasing & Anti-Aliasing**:
    -   Features an interactive sampling slider to **demonstrate aliasing** on human speech.
    -   Shows how the **Male/Female classification model fails** when the audio is under-sampled.
    -   Allows the user to hear the corrupted, aliased audio.
    -   Implements an **anti-aliasing algorithm/model** to filter the signal before sampling, preserving the original nature of the voice and allowing the AI to classify it correctly.
-   **Comparative Audio Playback**:
    -   Listen to the original, aliased, and anti-aliased (recovered) audio streams side-by-side.
      
<table>
   <tr>
    <td><img src="https://github.com/user-attachments/assets/a7c0ba33-a110-4ae0-90ee-a79179fcb383" width="450"></td>
    <td><img src="https://github.com/user-attachments/assets/49b40b37-9a07-4c8c-a994-258f4581ed6c" width="450"></td>
  </tr>
  <tr>
    <td><img src="https://github.com/user-attachments/assets/1d48fe71-fa97-432a-9e7e-e332baac0c5f" width="475"></td>
    <td><img src="https://github.com/user-attachments/assets/3f34f5dd-da6e-41e5-9c91-48ae1eac992c" width="475"></td>
  </tr>
</table>
  
![WhatsApp Image 2025-11-01 at 17 58 01_294d40cb](https://github.com/user-attachments/assets/f7fea1ca-d46c-46eb-8939-af5d21f01d84)

**Use Cases**: Digital Signal Processing (DSP) education, demonstrating the Nyquist theorem, AI model robustness testing, audio engineering.

**Output Formats**: Interactive plots, audio playback, AI classification results.

---

### 2. Medical Signal Analysis (Medical.py)

<img width="1580" height="722" alt="image" src="https://github.com/user-attachments/assets/9e57baa3-4522-4c71-ac03-3023adf41296" />

<img width="1585" height="726" alt="image" src="https://github.com/user-attachments/assets/c881c300-3fe2-43a8-a45f-15ace629ac05" />

**Purpose**: Real-time visualization and AI-based classification of medical signals including ECG (electrocardiograms) and EEG (electroencephalograms) for clinical diagnostics and research.

**Key Features**:

-   **Multi-Channel Signal Support**: Display and analyze up to 16+ simultaneous signal channels with synchronized timing
-   **Real-Time Playback**: Adjustable playback speeds (0.5x to 10x), pause/resume functionality, and sliding window display
-   **Four Visualization Modes**:
    -   ICU Monitor: Traditional clinical streaming display
    -   XOR: Comparative analysis of sequential signal segments
    -   Polar Coordinates: Phase relationship and amplitude cycle visualization
    -   Cross-Recurrence Plots: 2D amplitude co-occurrence heatmaps
-   **AI-Powered Classification**:
    -   HuBERT-ECG: 12-lead ECG analysis for cardiovascular conditions (MI, LVH, Hypertrophy, Arrhythmia)
    -   BIOT EEG-PREST: 16-channel EEG analysis for neurological condition detection (epilepsy, schizophrenia, Alzheimer's , Nacrolepsy)
-   **Signal Processing**: Automated filtering, QRS detection, RR interval calculation

**Supported Signal Types**: 
-   ECG (single or multi-lead)
-   EEG (multi-channel with 16-channel optimization)

**Output Formats**: Interactive web interface with real-time plots, and classification predictions

### Myocardial Infarction
<table>
  <tr>
    <td><img src="https://github.com/user-attachments/assets/55a9791c-51a9-48b0-9df8-ee4788489c04" width="450"></td>
    <td><img src="https://github.com/user-attachments/assets/fbe6e20e-5c19-4565-a782-75bd084962f0" width="450"></td>
  </tr>
  <tr>
    <td><img src="https://github.com/user-attachments/assets/fd03d3c1-571f-44a3-8cd7-0b5d7742b980" width="450"></td>
    <td><img src="https://github.com/user-attachments/assets/f16078be-9f50-4578-bd28-3aa7ca983a07" width="450"></td>
  </tr>
</table>

<img width="1896" height="903" alt="Screenshot 2025-10-11 202403" src="https://github.com/user-attachments/assets/12f5cc27-b9e3-4f11-aeee-b01f9a933a8f" />

### Schizophrenia
<table>
  <tr>
    <td><img src="https://github.com/user-attachments/assets/304dccdd-2291-4ec5-bd8d-792c195d0751" width="500"></td>
    <td><img src="https://github.com/user-attachments/assets/8198c32f-39df-4591-888c-1f71ca057507" width="500"></td>
  </tr>
  <tr>
    <td><img src="https://github.com/user-attachments/assets/9d6729aa-93f7-4cf3-9ce0-5589cc4c7553" width="500"></td>
    <td><img src="https://github.com/user-attachments/assets/3a633da6-c6af-4c35-8ba8-864d87f2e0ae" width="500"></td>
  </tr>
</table>

<img width="1883" height="911" alt="Screenshot 2025-10-11 202608" src="https://github.com/user-attachments/assets/93edf4f3-9a61-4b81-bf29-6213e43dd08c" />

---

### 3. Doppler Effect Simulator (doppler_app.py)
![WhatsApp Image 2025-11-01 at 18 02 46_8f104eb9](https://github.com/user-attachments/assets/7f07feb3-83f1-4b3d-b36f-5bee33b6af6e)
![WhatsApp Image 2025-11-01 at 18 03 55_c1d52a6d](https://github.com/user-attachments/assets/12f93091-3b31-4096-a0de-3722851a5098)

**Purpose**: Interactive physics simulation demonstrating the Doppler effect with real-time frequency calculations, visual representation, and audio synthesis.

**Key Features**:

-   **Interactive Physics Simulation**:
    -   Movable sound source (car/vehicle) with configurable speed and direction
    -   Movable observer position with independent motion parameters
    -   Real-time frequency calculation based on relative velocities
-   **Audio Integration**:
    -   Upload **audio recordings (WAV)** for automatic analysis  
    -   Detect the **dominant frequency** (pitch) from sound signals  
    -   Estimate the **velocity of moving sources** (e.g., cars) directly from audio  
    -   Real-time **sound synthesis** matching calculated Doppler frequencies  
    -   Smooth **frequency modulation** and **mute/unmute** controls  
-   **Mathematical Engine**:
    -   Accurate relativistic Doppler calculations
    -   Vector velocity decomposition
    -   Distance and angle calculations
    -   Radial velocity component extraction
-   **Visualization**:
    -   2D coordinate system with source and observer positions
    -   Real-time frequency display
    -   Path trajectories for moving objects
    -   SVG vehicle graphics with orientation indicators
-   **Machine Learning & Audio Analysis**:
    -   Built-in **machine learning model** to estimate **vehicle velocity** from sound recordings
 
      
![WhatsApp Image 2025-11-01 at 18 03 06_be5e8c8e](https://github.com/user-attachments/assets/b2a0cfdc-3799-460a-8a0c-7d047697644d)

![WhatsApp Image 2025-11-01 at 18 03 37_25d6356e](https://github.com/user-attachments/assets/642877d4-d8e6-4b39-8025-65cceb275ddb)


**Use Cases**: Physics education, Doppler effect demonstration, vehicle speed estimation from audio, audio frequency detection

**Output Formats**: Interactive visualization, real-time audio synthesis, statistical reports



![Dash-GoogleChrome2025-10-1119-10-25-ezgif com-video-to-gif-converter](https://github.com/user-attachments/assets/30a2ba43-12e8-40df-94c3-7a16775957de)

---

### 4. SAR Data Analysis Platform (sar_app.py)

<img width="1585" height="729" alt="image" src="https://github.com/user-attachments/assets/8d11d46b-984f-405f-972d-bfd8589b757e" />

**Purpose**: Advanced processing and analysis of Synthetic Aperture Radar (SAR) imagery with statistical analysis, and feature extraction.

**Key Features**:

-   **SAR Image Processing**:
    -   Support for GeoTIFF, TIFF, PNG, JPG, and other raster formats
    -   Intensity distribution histogram computation
    -   Dynamic range and signal-to-noise ratio analysis
    -   Speckle noise characterization
-   **Statistical Analysis**:
    -   Mean, median, standard deviation, min/max intensity values
    -   Percentile calculations (1st and 99th percentile)
    -   Signal quality metrics
-   **Advanced Visualization**:
    -   Raw SAR intensity image display
    -   Interactive histogram with frequency distribution
    -   Threshold Filter (Adjust the slider to highlight pixels below a certain intensity)
-   **Feature Detection**:
    -   Automated backscatter region identification
    -   High/low intensity region classification
    -   Signal variance calculation for texture-based complexity
    -   Dynamic range assessment
-   **Data Export**:
    -   CSV export of statistical summaries

**Use Cases**: Geological mapping, urban planning, environmental monitoring, military reconnaissance, disaster assessment

**Output Formats**: Statistical reports, feature extractions, intensity distributions

<img width="1583" height="728" alt="image" src="https://github.com/user-attachments/assets/6fcffa78-d479-43f3-a09d-f623c2358026" />
<img width="1584" height="728" alt="image" src="https://github.com/user-attachments/assets/78c64810-97ec-4b68-a8b7-59191c0ad951" />

---

### 5. Drone Audio Detection System (app.py)

![WhatsApp Image 2025-11-01 at 18 32 20_c11ec3ca](https://github.com/user-attachments/assets/35ceb710-8a5a-45e3-a037-ac8ea7402b8e)


![WhatsApp Image 2025-11-01 at 18 28 55_cd6676f9](https://github.com/user-attachments/assets/aec6e2a0-bc22-4126-8cc6-114ab704fd14)

**Purpose**: Real-time acoustic event detection and classification using deep learning models trained on drone sound signatures and acoustic patterns.

**Key Features**:

-   **Audio File Upload**:
    -   Drag-and-drop interface for audio file loading
    -   Support for audio format (WAV)
    -   Automatic format conversion and resampling to 16kHz
-   **Waveform Visualization**:
    -   Interactive time-domain waveform display
    -   Amplitude-time relationship visualization
    -   Real-time audio player with playback controls
-   **Deep Learning Classification**:
    -   HuggingFace transformer models 
    -   Chunk-based processing (2-second windows) for long audio files
    -   Confidence scoring for predictions
    -   Multi-class classification output
-   **Model Information**:
    -   Automatic model download and caching
    -   GPU acceleration support (CUDA)
    -   Lazy loading for efficient resource management
    -   Model state management and threading safety
-   **Acoustic Analysis**:
    -   Frequency-domain analysis
    -   Acoustic event localization
-   **Results Display**:
    -   Top prediction with confidence percentage
    -   All classification scores with probability distributions
    -   Per-chunk analysis results
    -   

![WhatsApp Image 2025-11-01 at 18 28 03_8af6d0a1](https://github.com/user-attachments/assets/f8f931e1-a1ff-47ad-b48f-b8ca22dcb823)
<table>
  <tr>
    <td><img src="https://github.com/user-attachments/assets/19829c13-7bad-4ba7-8961-76fbfced4853" width="500"></td>
    <td><img src="https://github.com/user-attachments/assets/3da24262-ed29-4b75-b62d-83635013c36d" width="500"></td>
  </tr>
</table>


**Model Performance**: Optimized for drone detection with validation on multiple acoustic datasets

**Use Cases**: Drone detection systems, acoustic surveillance, wildlife monitoring, environmental sound classification, security applications

**Output Formats**: Classification predictions, audio waveforms, acoustic metrics, confidence distributions
