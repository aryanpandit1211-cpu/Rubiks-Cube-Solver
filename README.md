# 🧩 Rubik's Cube Solver

A web-based **3×3 Rubik's Cube Solver** built using Python, FastAPI, OpenCV, and JavaScript. The application allows users to capture all six faces of a Rubik's Cube using a camera, detect sticker colours, and generate a solution using the Kociemba algorithm.

## 🚀 Features

- **Camera-Based Scanning:** Capture all six faces of a 3×3 Rubik's Cube using your camera.
- **Colour Detection:** Use OpenCV and NumPy to analyse captured images and identify sticker colours.
- **Manual Colour Input:** Enter or correct cube colours manually.
- **Cube Validation:** Validate sticker counts and centre colours.
- **Solution Generation:** Generate cube-solving moves using the Kociemba algorithm.
- **Web Interface:** Simple interface built with HTML, CSS, and JavaScript.
- **REST API:** Backend powered by FastAPI.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| OpenCV | Image processing and colour detection |
| NumPy | Numerical operations and colour analysis |
| Kociemba | Rubik's Cube solving algorithm |
| HTML | Webpage structure |
| CSS | User interface styling |
| JavaScript | Frontend functionality |

## 📂 Project Structure

```text
Rubiks-Cube-Solver/
│
├── backend/
│   └── main.py
│
├── frontend/
│   └── index.html
│
├── .gitignore
│
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/aryanpandit1211-cpu/Rubiks-Cube-Solver.git
```

### 2. Navigate to the project directory

```bash
cd Rubiks-Cube-Solver
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install fastapi uvicorn kociemba opencv-python numpy
```

## ▶️ Running the Application

Start the FastAPI server from the project root directory:

```bash
python -m uvicorn backend.main:app --reload
```

Open your browser and visit:

**Application:**
http://127.0.0.1:8000

**API Documentation:**
http://127.0.0.1:8000/docs

## 🔄 How It Works

1. Start the application and open the web interface.
2. Allow camera access.
3. Capture all six faces of the Rubik's Cube.
4. Run colour detection to identify the stickers.
5. Review the detected colours and correct them if necessary.
6. Submit the cube configuration.
7. The backend validates the cube configuration.
8. The Kociemba algorithm generates a sequence of moves.
9. Follow the generated moves to solve the cube.

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Serves the frontend application |
| GET | `/health` | Checks backend availability |
| POST | `/detect` | Detects sticker colours from six captured face images |
| POST | `/solve` | Validates the cube and generates a solution |

## 🧠 Algorithm

This project uses the **Kociemba Two-Phase Algorithm** to generate Rubik's Cube solutions.

The algorithm divides the solving process into two phases:

- **Phase 1:** Transform the cube into a subgroup with specific properties.
- **Phase 2:** Solve the remaining cube while preserving those properties.

The implementation uses the Python `kociemba` library.

## ⚠️ Current Limitations

- Colour detection depends on lighting and camera quality.
- Cube positioning and face orientation can affect detection accuracy.
- Incorrectly captured faces can produce invalid cube configurations.
- Camera-based detection is a basic prototype and may require manual correction.

## 🔮 Future Improvements

- Improve colour detection accuracy under different lighting conditions.
- Add automatic face alignment and rotation correction.
- Implement perspective correction for camera-based scanning.
- Add step-by-step visual move demonstrations.
- Improve the interface with a real-time 3D Rubik's Cube.
- Optimize scanning and solving performance.

## 👨‍💻 Author

**Aryan Pandit**

GitHub: [@aryanpandit1211-cpu](https://github.com/aryanpandit1211-cpu)

---

⭐ If you find this project interesting, consider giving the repository a star!

**Repository:** [Rubiks-Cube-Solver](https://github.com/aryanpandit1211-cpu/Rubiks-Cube-Solver)
