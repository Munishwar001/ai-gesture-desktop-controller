#!/usr/bin/env python3
"""
J.A.R.V.I.S. - Just A Rather Very Intelligent System
AI Gesture-Controlled Desktop System
"""

import cv2
import time
from gesture_detector import GestureDetector
from system_controller import SystemController
from voice_assistant import VoiceAssistant
from hud import HUD
from config import *


class JARVIS:
    def __init__(self):
        print("Initializing J.A.R.V.I.S...")
        
        # Initialize components
        self.gesture_detector = GestureDetector()
        self.system_controller = SystemController()
        self.hud = HUD(FRAME_WIDTH, FRAME_HEIGHT)
        
        # Initialize voice assistant
        print("Initializing voice assistant...")
        self.voice_assistant = VoiceAssistant(self.system_controller)
        
        # Initialize camera
        self.cap = cv2.VideoCapture(CAMERA_INDEX)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)
        
        # State variables
        self.current_mode = "gesture"
        self.last_gesture = None
        self.gesture_cooldown = 0
        self.running = True
        
        print("J.A.R.V.I.S. initialized successfully!")
    
    def handle_gesture(self, gesture_data):
        """Process detected gesture and execute corresponding action"""
        gesture = gesture_data['gesture']
        
        # Cooldown to prevent rapid repeated actions
        if time.time() < self.gesture_cooldown:
            return
        
        # Volume control with pinch
        if gesture == 'pinch':
            volume = self.system_controller.set_volume_from_distance(
                gesture_data['pinch_distance']
            )
            return
        
        # Prevent same gesture from triggering multiple times
        if gesture == self.last_gesture:
            return
        
        self.last_gesture = gesture
        
        # System controls
        if gesture == 'fist':
            print("Closing window...")
            self.system_controller.close_window()
            self.gesture_cooldown = time.time() + 1.0
        
        elif gesture == 'two_fingers':
            print("Minimizing window...")
            self.system_controller.minimize_window()
            self.gesture_cooldown = time.time() + 1.0
        
        elif gesture == 'three_fingers':
            print("Maximizing window...")
            self.system_controller.maximize_window()
            self.gesture_cooldown = time.time() + 1.0
        
        # Pointer mode
        elif gesture == 'point' and gesture_data['landmarks']:
            landmarks = gesture_data['landmarks'].landmark
            index_tip = landmarks[8]
            x = int(index_tip.x * FRAME_WIDTH)
            y = int(index_tip.y * FRAME_HEIGHT)
            self.system_controller.move_cursor(x, y, FRAME_WIDTH, FRAME_HEIGHT)
        
        # Media controls
        elif gesture == 'swipe_left':
            print("Seeking backward...")
            self.system_controller.seek_backward()
            self.gesture_cooldown = time.time() + 0.5
        
        elif gesture == 'swipe_right':
            print("Seeking forward...")
            self.system_controller.seek_forward()
            self.gesture_cooldown = time.time() + 0.5
        
        elif gesture == 'thumbs_up':
            print("Liking video...")
            self.system_controller.like_video()
            self.gesture_cooldown = time.time() + 1.0
        
        elif gesture == 'palm_hold':
            print("Pause/Play...")
            self.system_controller.pause_play()
            self.gesture_cooldown = time.time() + 1.0
    
    def run(self):
        """Main loop"""
        # Show startup animation
        ret, frame = self.cap.read()
        if ret:
            frame = cv2.flip(frame, 1)
            self.hud.draw_startup_animation(frame)
            cv2.imshow('J.A.R.V.I.S.', frame)
            cv2.waitKey(2000)
        
        # Start voice assistant in background
        print("Starting voice assistant...")
        self.voice_assistant.start_listening_thread()
        print("Say 'Hey Jarvis' to activate voice commands")
        
        print("\nJ.A.R.V.I.S. is now active!")
        print("Press 'q' to quit")
        
        while self.running:
            ret, frame = self.cap.read()
            if not ret:
                print("Failed to grab frame")
                break
            
            # Flip frame horizontally for mirror effect
            frame = cv2.flip(frame, 1)
            
            # Detect gestures
            gesture_data = self.gesture_detector.process_frame(frame)
            
            # Draw hand landmarks
            if gesture_data['landmarks']:
                self.gesture_detector.draw_landmarks(frame, gesture_data['landmarks'])
            
            # Handle gestures
            if gesture_data['hand_detected']:
                self.handle_gesture(gesture_data)
            else:
                self.last_gesture = None
            
            # Get current volume
            current_volume = self.system_controller.get_volume_percentage()
            
            # Draw HUD
            self.hud.draw_complete_hud(
                frame,
                gesture_data,
                current_volume,
                self.current_mode,
                self.voice_assistant.last_command,
                self.voice_assistant.last_response
            )
            
            # Display frame
            cv2.imshow('J.A.R.V.I.S.', frame)
            
            # Handle keyboard input
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                self.running = False
            elif key == ord('v'):
                # Toggle voice mode
                if self.voice_assistant.listening:
                    self.voice_assistant.stop_listening()
                    print("Voice assistant disabled")
                else:
                    self.voice_assistant.start_listening_thread()
                    print("Voice assistant enabled")
        
        self.cleanup()
    
    def cleanup(self):
        """Clean up resources"""
        print("\nShutting down J.A.R.V.I.S...")
        self.voice_assistant.stop_listening()
        self.gesture_detector.cleanup()
        self.cap.release()
        cv2.destroyAllWindows()
        print("J.A.R.V.I.S. shutdown complete")


if __name__ == "__main__":
    try:
        jarvis = JARVIS()
        jarvis.run()
    except KeyboardInterrupt:
        print("\nInterrupted by user")
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
