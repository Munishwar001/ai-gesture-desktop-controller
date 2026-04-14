# J.A.R.V.I.S. - Gesture-Controlled Desktop System

An AI-powered gesture control system inspired by Iron Man's J.A.R.V.I.S. Control your computer using hand gestures detected through your webcam, with voice assistant capabilities.

![Iron Man Theme](https://img.shields.io/badge/Theme-Iron%20Man-red?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python)
![OpenCV](https://img.shields.io/badge/OpenCV-4.9-green?style=for-the-badge&logo=opencv)

## 🎯 Features

### 🤚 Gesture Controls

| Gesture | Action |
|---------|--------|
| **Pinch** (thumb + index) | Control system volume |
| **Closed Fist** | Close current window (Alt+F4) |
| **2 Fingers Up** | Minimize window |
| **3 Fingers Up** | Maximize window |
| **Point** (index finger) | Move mouse cursor |
| **Pinch while pointing** | Click mouse |
| **Swipe Left** | Seek backward 10s / Previous |
| **Swipe Right** | Seek forward 10s / Next |
| **Thumbs Up** | Like video (YouTube) |
| **Open Palm (hold 1s)** | Pause/Play media |

### 🎤 Voice Commands

Activate with **"Hey Jarvis"** then say:

- "Open Chrome" / "Open Notepad" / "Open Calculator"
- "Volume up" / "Volume down"
- "Close window" / "Minimize" / "Maximize"
- "What time is it?" / "What's the date?"

### 🖥️ HUD Display

- Real-time gesture detection indicator
- Live volume bar with percentage
- FPS counter
- Active mode indicator
- Voice command transcript
- Iron Man red/gold color scheme

## 📋 Requirements

- **Python 3.10+**
- **Windows OS** (for pycaw audio control)
- **Webcam**
- **Microphone** (for voice commands)

## 🚀 Installation

### 1. Clone or Download

```bash
git clone <your-repo-url>
cd jarvis-gesture-control
```

### 2. Create Virtual Environment (Recommended)

```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Additional Requirements

For voice recognition, you may need to install PyAudio:

```bash
pip install pipwin
pipwin install pyaudio
```

## 🎮 Usage

### Start J.A.R.V.I.S.

```bash
python main.py
```

### Controls

- **Q** - Quit application
- **V** - Toggle voice assistant on/off

### Tips

1. **Lighting**: Ensure good lighting for better hand detection
2. **Distance**: Keep your hand 1-2 feet from the camera
3. **Background**: Plain backgrounds work best
4. **Calibration**: Adjust sensitivity in `config.py` if needed

## ⚙️ Configuration

Edit `config.py` to customize:

```python
# Gesture sensitivity
PINCH_THRESHOLD = 0.05  # Lower = more sensitive
FIST_THRESHOLD = 0.15
SWIPE_THRESHOLD = 0.15

# Volume control
VOLUME_SMOOTHING = 0.3  # Higher = smoother but slower

# Camera settings
CAMERA_INDEX = 0  # Change if you have multiple cameras
FRAME_WIDTH = 1280
FRAME_HEIGHT = 720

# Voice settings
WAKE_WORD = "hey jarvis"
VOICE_RATE = 150  # Speech speed
```

## 📁 Project Structure

```
jarvis-gesture-control/
├── main.py                 # Entry point
├── gesture_detector.py     # Hand tracking & gesture recognition
├── system_controller.py    # System actions (volume, mouse, keyboard)
├── voice_assistant.py      # Speech recognition & TTS
├── hud.py                  # HUD overlay rendering
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## 🔧 Troubleshooting

### Camera Not Working
- Check `CAMERA_INDEX` in `config.py`
- Try values 0, 1, 2 for different cameras
- Ensure no other app is using the camera

### Voice Commands Not Working
- Check microphone permissions
- Speak clearly and close to microphone
- Adjust ambient noise in quiet environment first

### Gestures Not Detected
- Improve lighting conditions
- Adjust `MIN_DETECTION_CONFIDENCE` in `config.py`
- Keep hand within camera frame
- Try plain background

### Volume Control Not Working
- Run as administrator (Windows UAC)
- Check audio device is set as default
- Restart audio service

### Import Errors
```bash
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

## 🎨 Customization

### Change HUD Colors

Edit `config.py`:

```python
COLOR_PRIMARY = (74, 75, 226)    # Red (BGR)
COLOR_SECONDARY = (39, 159, 239)  # Gold (BGR)
```

### Add Custom Voice Commands

Edit `voice_assistant.py` in the `process_command()` method:

```python
elif 'your command' in command:
    self.speak("Response")
    # Your action here
```

### Add Custom Gestures

Edit `gesture_detector.py` and add detection logic in `process_frame()`.

## 🐛 Known Issues

- Voice recognition requires internet connection (Google Speech API)
- Some gestures may conflict in certain hand positions
- Performance depends on CPU/GPU capabilities

## 🔮 Future Enhancements

- [ ] Multi-hand gesture support
- [ ] Custom gesture training
- [ ] Offline voice recognition
- [ ] Linux/Mac support
- [ ] Gesture macros/sequences
- [ ] Eye tracking integration

## 📝 License

This project is for educational purposes. Feel free to modify and distribute.

## 🙏 Acknowledgments

- **MediaPipe** - Hand tracking
- **OpenCV** - Computer vision
- **pycaw** - Windows audio control
- **Marvel/Iron Man** - Inspiration

## 💡 Contributing

Contributions welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests

---

**Made with ❤️ and inspired by Tony Stark's genius**

*"Sometimes you gotta run before you can walk."* - Tony Stark
