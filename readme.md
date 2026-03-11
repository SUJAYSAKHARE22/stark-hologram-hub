🖐️ Stark Hologram Hub v2.1
Gesture Controlled 3D Holographic Shape Visualizer

A real-time hand-gesture controlled hologram simulator built using Python, OpenCV, and MediaPipe.
The system detects hand gestures from a webcam and allows users to create, resize, and change 3D wireframe shapes such as cubes, spheres, and pyramids in real time.

Inspired by Tony Stark's holographic interface, this project demonstrates computer vision, gesture recognition, and basic 3D projection rendering.

🚀 Features
✋ Hand Gesture Controls

The system uses two hands with different roles:

Left Hand – Mode Selector

Controls the type of 3D object.

Fingers Raised	Shape
1 finger	Cube
2 fingers	Sphere
3 fingers	Pyramid
Right Hand – Forge Core

Controls object placement and system actions.

Gesture	Action
Index finger up	Create/Move object
All fingers up	Exit system
📏 Dynamic Object Scaling

When both hands are visible, the distance between them dynamically changes the size of the holographic object.

🔄 Real-Time 3D Rotation

Objects rotate continuously using a 3D projection algorithm, creating a wireframe hologram effect.

🧊 Supported 3D Shapes

Cube

Sphere

Pyramid

All objects are rendered using manual 3D coordinate projection and OpenCV drawing functions.

🛠️ Technologies Used
Technology	Purpose
Python	Core programming language
OpenCV	Video capture and rendering
MediaPipe	Hand landmark detection
NumPy	Mathematical operations
Math Library	3D projection and rotation
📦 Installation
1️⃣ Clone the Repository
git clone https://github.com/SUJAYSAKHARE22/stark-hologram-hub.git
cd stark-hologram-hub
2️⃣ Install Dependencies
pip install opencv-python mediapipe numpy
▶️ Running the Project

Run the Python script:

python hologram.py

The webcam will start and the gesture interface will appear.

🎮 Controls Summary
Gesture	Function
Left hand 1 finger	Cube
Left hand 2 fingers	Sphere
Left hand 3 fingers	Pyramid
Right hand index	Create object
Both hands distance	Resize object
All fingers right hand	Exit
Press C key	Clear object
🧠 How It Works
1️⃣ Hand Detection

MediaPipe detects 21 hand landmarks for each hand.

2️⃣ Gesture Recognition

Finger positions are compared to determine if a finger is up or down.

3️⃣ Object Generation

When the right hand index finger is raised, a 3D object is generated at the fingertip location.

4️⃣ 3D Projection

A simple rotation and perspective projection algorithm converts 3D coordinates into 2D screen coordinates.

5️⃣ Rendering

Shapes are drawn using OpenCV line functions to simulate a holographic wireframe.

📂 Project Structure
stark-hologram-hub
│
├── hologram.py        # Main application script
├── README.md          # Project documentation
🎯 Future Improvements

Possible upgrades:

Gesture based rotation control

Multiple hologram objects

Color selection gestures

AR integration

Hand tracking smoothing

Voice commands

📸 Example Output

The application shows:

Live webcam feed

Hand skeleton tracking

Rotating holographic shapes

System status HUD

⚠️ Requirements

Python 3.8+

Webcam

Good lighting for accurate hand tracking

👨‍💻 Author

Sujay Sakhare

Computer Science Student
AI • Computer Vision • Deep Learning