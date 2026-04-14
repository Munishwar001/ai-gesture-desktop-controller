# Configuration for JARVIS Gesture Control System

# Camera settings
CAMERA_INDEX = 0
FRAME_WIDTH = 1280
FRAME_HEIGHT = 720

# MediaPipe settings
MIN_DETECTION_CONFIDENCE = 0.7
MIN_TRACKING_CONFIDENCE = 0.7

# Gesture sensitivity thresholds
PINCH_THRESHOLD = 0.05  # Distance threshold for pinch detection
FIST_THRESHOLD = 0.15  # Threshold for closed fist detection
SWIPE_THRESHOLD = 0.15  # Minimum distance for swipe detection
PALM_HOLD_TIME = 1.0  # Seconds to hold palm for pause/play

# Volume control
VOLUME_SMOOTHING = 0.3  # Smoothing factor for volume changes
MIN_VOLUME_DISTANCE = 0.02
MAX_VOLUME_DISTANCE = 0.25

# HUD colors (Iron Man theme)
COLOR_PRIMARY = (74, 75, 226)  # Red in BGR: #E24B4A
COLOR_SECONDARY = (39, 159, 239)  # Gold in BGR: #EF9F27
COLOR_TEXT = (255, 255, 255)  # White
COLOR_BG = (0, 0, 0)  # Black
HUD_ALPHA = 0.7

# Voice assistant
WAKE_WORD = "hey jarvis"
VOICE_RATE = 150  # Speech rate
VOICE_VOLUME = 0.9  # TTS volume (0.0 to 1.0)

# FPS settings
TARGET_FPS = 30
