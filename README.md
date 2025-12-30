# Gesture Controlled Game Using OpenCV and MediaPipe

This project demonstrates how hand gestures captured through a webcam can be used to control endless-runner games such as Temple Run and Subway Surfers. The system uses computer vision techniques to replace traditional keyboard controls with natural hand movements.

# Camera Setup

The webcam is accessed using OpenCV to capture live video frames. The video is flipped horizontally to provide a mirror-like view, making gesture control easier and more intuitive for the user.

# Hand Detection

MediaPipe’s Hands module is used to detect and track a single hand in real time. Hand landmarks are identified and drawn on the video feed to ensure accurate detection.

# Finger Counting

Finger positions are analyzed by comparing fingertip and joint locations. The thumb is handled separately based on whether the detected hand is left or right, ensuring reliable finger counting.

# Center Line Reference

A vertical line is displayed at the center of the camera feed. This line helps determine left and right hand movement and improves directional accuracy.

# Gesture Mapping

Specific gestures are mapped to game actions:
Open palm triggers jump, closed fist triggers slide, and showing three or four fingers while moving the hand left or right controls side movement.

# Keyboard Control

PyAutoGUI is used to simulate keyboard key presses. These inputs are sent directly to the active game window, allowing the game to be controlled without modifying its code.

# Testing and Gameplay

Gestures can be tested directly on the camera feed before launching a game. Once verified, the script can be run alongside the game to enable real-time gesture-based control.

This project uses Python as the core programming language along with OpenCV for real-time webcam access and image processing. MediaPipe is used for accurate hand detection and landmark tracking, enabling reliable finger counting and gesture recognition. PyAutoGUI is used to simulate keyboard inputs based on detected gestures, allowing the system to control games without modifying their code. Together, these technologies enable real-time, touch-free interaction using computer vision.

# technologies used
This project uses Python as the core programming language along with OpenCV for real-time webcam access and image processing. MediaPipe is used for accurate hand detection and landmark tracking, enabling reliable finger counting and gesture recognition. PyAutoGUI is used to simulate keyboard inputs based on detected gestures, allowing the system to control games without modifying their code. Together, these technologies enable real-time, touch-free interaction using computer vision.

# Conclusion

This project demonstrates a practical application of computer vision for interactive systems and provides a foundation for further development in gesture-based control and human-computer interaction.
