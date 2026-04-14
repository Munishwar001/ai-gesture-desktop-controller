import cv2
import mediapipe as mp
import numpy as np
import time
from config import *

class GestureDetector:
    def __init__(self):
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            min_detection_confidence=MIN_DETECTION_CONFIDENCE,
            min_tracking_confidence=MIN_TRACKING_CONFIDENCE,
            max_num_hands=1
        )
        self.mp_draw = mp.solutions.drawing_utils
        
        self.prev_index_tip = None
        self.swipe_start_time = None
        self.palm_hold_start = None
        self.current_gesture = "None"
        
    def calculate_distance(self, point1, point2):
        """Calculate Euclidean distance between two points"""
        return np.sqrt((point1.x - point2.x)**2 + (point1.y - point2.y)**2)
    
    def is_finger_extended(self, landmarks, finger_tip_id, finger_pip_id):
        """Check if a finger is extended"""
        tip = landmarks[finger_tip_id]
        pip = landmarks[finger_pip_id]
        return tip.y < pip.y
    
    def detect_pinch(self, landmarks):
        """Detect pinch gesture and return distance"""
        thumb_tip = landmarks[4]
        index_tip = landmarks[8]
        distance = self.calculate_distance(thumb_tip, index_tip)
        
        if distance < PINCH_THRESHOLD:
            return True, distance
        return False, distance
    
    def detect_fist(self, landmarks):
        """Detect closed fist"""
        fingers_extended = 0
        finger_tips = [8, 12, 16, 20]  # Index, middle, ring, pinky
        finger_pips = [6, 10, 14, 18]
        
        for tip, pip in zip(finger_tips, finger_pips):
            if self.is_finger_extended(landmarks, tip, pip):
                fingers_extended += 1
        
        return fingers_extended == 0
    
    def detect_open_palm(self, landmarks):
        """Detect open palm (all fingers extended)"""
        fingers_extended = 0
        finger_tips = [8, 12, 16, 20]
        finger_pips = [6, 10, 14, 18]
        
        for tip, pip in zip(finger_tips, finger_pips):
            if self.is_finger_extended(landmarks, tip, pip):
                fingers_extended += 1
        
        return fingers_extended >= 4
    
    def count_extended_fingers(self, landmarks):
        """Count number of extended fingers"""
        count = 0
        finger_tips = [8, 12, 16, 20]
        finger_pips = [6, 10, 14, 18]
        
        for tip, pip in zip(finger_tips, finger_pips):
            if self.is_finger_extended(landmarks, tip, pip):
                count += 1
        
        # Check thumb separately
        thumb_tip = landmarks[4]
        thumb_ip = landmarks[3]
        if thumb_tip.x < thumb_ip.x:  # Thumb extended (left hand logic)
            count += 1
            
        return count
    
    def detect_swipe(self, landmarks):
        """Detect left/right swipe gesture"""
        index_tip = landmarks[8]
        current_pos = index_tip.x
        
        if self.prev_index_tip is None:
            self.prev_index_tip = current_pos
            return None
        
        delta = current_pos - self.prev_index_tip
        self.prev_index_tip = current_pos
        
        if abs(delta) > SWIPE_THRESHOLD:
            if delta > 0:
                return "swipe_right"
            else:
                return "swipe_left"
        
        return None
    
    def detect_thumbs_up(self, landmarks):
        """Detect thumbs up gesture"""
        thumb_tip = landmarks[4]
        thumb_ip = landmarks[3]
        index_mcp = landmarks[5]
        
        # Thumb pointing up and other fingers closed
        thumb_up = thumb_tip.y < thumb_ip.y < index_mcp.y
        
        fingers_closed = 0
        finger_tips = [8, 12, 16, 20]
        finger_pips = [6, 10, 14, 18]
        
        for tip, pip in zip(finger_tips, finger_pips):
            if not self.is_finger_extended(landmarks, tip, pip):
                fingers_closed += 1
        
        return thumb_up and fingers_closed >= 3
    
    def detect_palm_hold(self, landmarks):
        """Detect palm held open for specified duration"""
        if self.detect_open_palm(landmarks):
            if self.palm_hold_start is None:
                self.palm_hold_start = time.time()
            elif time.time() - self.palm_hold_start >= PALM_HOLD_TIME:
                self.palm_hold_start = None
                return True
        else:
            self.palm_hold_start = None
        
        return False
    
    def process_frame(self, frame):
        """Process frame and detect gestures"""
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(rgb_frame)
        
        gesture_data = {
            'gesture': 'None',
            'landmarks': None,
            'pinch_distance': 0,
            'finger_count': 0,
            'hand_detected': False
        }
        
        if results.multi_hand_landmarks:
            hand_landmarks = results.multi_hand_landmarks[0]
            landmarks = hand_landmarks.landmark
            
            gesture_data['hand_detected'] = True
            gesture_data['landmarks'] = hand_landmarks
            
            # Detect gestures in priority order
            is_pinch, pinch_dist = self.detect_pinch(landmarks)
            gesture_data['pinch_distance'] = pinch_dist
            
            if is_pinch:
                gesture_data['gesture'] = 'pinch'
            elif self.detect_thumbs_up(landmarks):
                gesture_data['gesture'] = 'thumbs_up'
            elif self.detect_palm_hold(landmarks):
                gesture_data['gesture'] = 'palm_hold'
            elif self.detect_open_palm(landmarks):
                gesture_data['gesture'] = 'open_palm'
            elif self.detect_fist(landmarks):
                gesture_data['gesture'] = 'fist'
            else:
                finger_count = self.count_extended_fingers(landmarks)
                gesture_data['finger_count'] = finger_count
                
                if finger_count == 2:
                    gesture_data['gesture'] = 'two_fingers'
                elif finger_count == 3:
                    gesture_data['gesture'] = 'three_fingers'
                elif finger_count == 1:
                    gesture_data['gesture'] = 'point'
                
                # Check for swipe
                swipe = self.detect_swipe(landmarks)
                if swipe:
                    gesture_data['gesture'] = swipe
            
            self.current_gesture = gesture_data['gesture']
        
        return gesture_data
    
    def draw_landmarks(self, frame, landmarks):
        """Draw hand landmarks on frame"""
        if landmarks:
            self.mp_draw.draw_landmarks(
                frame, 
                landmarks, 
                self.mp_hands.HAND_CONNECTIONS,
                self.mp_draw.DrawingSpec(color=COLOR_SECONDARY, thickness=2, circle_radius=2),
                self.mp_draw.DrawingSpec(color=COLOR_PRIMARY, thickness=2)
            )
    
    def cleanup(self):
        """Release resources"""
        self.hands.close()
