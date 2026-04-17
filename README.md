# 🕺 3D Motion Capture & Pose Tracking
This project is an advanced application for posture and body movement tracking (Pose Detection) using a webcam,
created as a **high school project**. 
The program captures video from a webcam, recognizes body joints and the user's skeleton, 
and then renders it in a 3D space using OpenGL. Additionally, the application allows you to record and play back your own movements!

## ✨ Key Features
* **Real-time motion tracking:** Utilizes the `cvzone` (MediaPipe) library to detect body landmarks.
* **3D Environment (OpenGL):** Renders the user's skeleton live in a 3D window powered by `pygame`.
* **Action Detection (Clapping):** The algorithm detects when the user claps their hands
* (3 claps change the color of the rendered skeleton).
* **Motion Capture (Recording):** Ability to save the spatial coordinates (X, Y, Z) of your movements to
* a text file with a unique timestamp.
* **Playback from file:** A feature to load and play back previously recorded animations from `.txt` files.
* **Video Intros:** Plays short intro videos before launching specific modules of the application.

## 🎮 3D Camera Controls
While the 3D view is active (either live from the camera or during playback), you can move the camera using your keyboard:
* **W / S** - Zoom in / Zoom out (Z-axis)
* **A / D** - Move left / right (X-axis)
* **R / E** - Alternative zoom in / zoom out
* **P** - Pause (available during file playback)

## 🛠️ Requirements & Installation
Below is a list of the libraries used. Because this project was created a while ago, 
it is highly recommended to install older versions of certain libraries (especially `cvzone` and `mediapipe`) 
to ensure full compatibility.

### Used Libraries:
* `opencv-python` (cv2) `4.5.5.64`
* `cvzone` `~1.5.6` (requires `mediapipe 0.8.9.1`)
* `pygame` `2.1.2`
* `PyOpenGL` `3.1. `
* `ffpyplayer` `4.3.5`
* `keyboard` `0.13.5`
* `easygui` `0.98.3`
* `numpy` `1.23.5`

To install the dependencies, you can use the following command:
```bash
pip install opencv-python cvzone mediapipe pygame PyOpenGL ffpyplayer keyboard easygui numpy
