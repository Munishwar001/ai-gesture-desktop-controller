import cv2
import numpy as np
import time
from config import *


class HUD:
    def __init__(self, frame_width, frame_height):
        self.width = frame_width
        self.height = frame_height
        self.fps_history = []
        self.last_time = time.time()
        
    def calculate_fps(self):
        """Calculate current FPS"""
        current_time = time.time()
        fps = 1 / (current_time - self.last_time) if (current_time - self.last_time) > 0 else 0
        self.last_time = current_time
        
        self.fps_history.append(fps)
        if len(self.fps_history) > 10:
            self.fps_history.pop(0)
        
        return int(np.mean(self.fps_history))
    
    def draw_text(self, frame, text, position, font_scale=0.7, thickness=2, color=COLOR_TEXT):
        """Draw text with background for better visibility"""
        font = cv2.FONT_HERSHEY_SIMPLEX
        
        # Get text size
        (text_width, text_height), baseline = cv2.getTextSize(text, font, font_scale, thickness)
        
        x, y = position
        
        # Draw background rectangle
        cv2.rectangle(
            frame,
            (x - 5, y - text_height - 5),
            (x + text_width + 5, y + baseline + 5),
            COLOR_BG,
            -1
        )
        
        # Draw text
        cv2.putText(frame, text, (x, y), font, font_scale, color, thickness, cv2.LINE_AA)
    
    def draw_gesture_info(self, frame, gesture_name):
        """Draw current gesture name (top left)"""
        text = f"GESTURE: {gesture_name.upper()}"
        self.draw_text(frame, text, (20, 40), font_scale=0.8, thickness=2, color=COLOR_PRIMARY)
    
    def draw_fps(self, frame):
        """Draw FPS counter (top right)"""
        fps = self.calculate_fps()
        text = f"FPS: {fps}"
        text_size = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, 0.7, 2)[0]
        x = self.width - text_size[0] - 20
        self.draw_text(frame, text, (x, 40), font_scale=0.7, thickness=2, color=COLOR_SECONDARY)
    
    def draw_volume_bar(self, frame, volume_percent):
        """Draw volume bar (right side)"""
        bar_width = 30
        bar_height = 300
        bar_x = self.width - bar_width - 20
        bar_y = 100
        
        # Draw background bar
        cv2.rectangle(
            frame,
            (bar_x, bar_y),
            (bar_x + bar_width, bar_y + bar_height),
            COLOR_BG,
            -1
        )
        
        # Draw border
        cv2.rectangle(
            frame,
            (bar_x, bar_y),
            (bar_x + bar_width, bar_y + bar_height),
            COLOR_PRIMARY,
            2
        )
        
        # Draw volume fill
        fill_height = int((volume_percent / 100) * bar_height)
        if fill_height > 0:
            cv2.rectangle(
                frame,
                (bar_x + 2, bar_y + bar_height - fill_height),
                (bar_x + bar_width - 2, bar_y + bar_height - 2),
                COLOR_SECONDARY,
                -1
            )
        
        # Draw volume percentage
        vol_text = f"{volume_percent}%"
        text_size = cv2.getTextSize(vol_text, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)[0]
        text_x = bar_x + (bar_width - text_size[0]) // 2
        self.draw_text(frame, vol_text, (text_x, bar_y + bar_height + 30), font_scale=0.6, thickness=2)
    
    def draw_mode_indicator(self, frame, mode):
        """Draw active mode indicator (bottom center)"""
        text = f"MODE: {mode.upper()}"
        text_size = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, 0.7, 2)[0]
        x = (self.width - text_size[0]) // 2
        y = self.height - 30
        self.draw_text(frame, text, (x, y), font_scale=0.7, thickness=2, color=COLOR_SECONDARY)
    
    def draw_voice_transcript(self, frame, command, response):
        """Draw voice command and response (bottom left)"""
        y_offset = self.height - 100
        
        if command:
            self.draw_text(frame, f"YOU: {command}", (20, y_offset), font_scale=0.6, thickness=2, color=COLOR_TEXT)
        
        if response:
            self.draw_text(frame, f"JARVIS: {response}", (20, y_offset + 30), font_scale=0.6, thickness=2, color=COLOR_SECONDARY)
    
    def draw_crosshair(self, frame, x, y):
        """Draw crosshair for pointer mode"""
        size = 20
        cv2.line(frame, (x - size, y), (x + size, y), COLOR_PRIMARY, 2)
        cv2.line(frame, (x, y - size), (x, y + size), COLOR_PRIMARY, 2)
        cv2.circle(frame, (x, y), 5, COLOR_SECONDARY, -1)
    
    def draw_startup_animation(self, frame):
        """Draw JARVIS startup screen"""
        overlay = frame.copy()
        
        # Draw semi-transparent background
        cv2.rectangle(overlay, (0, 0), (self.width, self.height), COLOR_BG, -1)
        cv2.addWeighted(overlay, 0.7, frame, 0.3, 0, frame)
        
        # Draw title
        title = "J.A.R.V.I.S."
        subtitle = "Just A Rather Very Intelligent System"
        
        title_size = cv2.getTextSize(title, cv2.FONT_HERSHEY_SIMPLEX, 2.5, 4)[0]
        subtitle_size = cv2.getTextSize(subtitle, cv2.FONT_HERSHEY_SIMPLEX, 0.8, 2)[0]
        
        title_x = (self.width - title_size[0]) // 2
        title_y = (self.height - title_size[1]) // 2
        
        subtitle_x = (self.width - subtitle_size[0]) // 2
        subtitle_y = title_y + 60
        
        cv2.putText(frame, title, (title_x, title_y), cv2.FONT_HERSHEY_SIMPLEX, 2.5, COLOR_PRIMARY, 4, cv2.LINE_AA)
        cv2.putText(frame, subtitle, (subtitle_x, subtitle_y), cv2.FONT_HERSHEY_SIMPLEX, 0.8, COLOR_SECONDARY, 2, cv2.LINE_AA)
        
        # Draw status
        status = "INITIALIZING SYSTEMS..."
        status_size = cv2.getTextSize(status, cv2.FONT_HERSHEY_SIMPLEX, 0.7, 2)[0]
        status_x = (self.width - status_size[0]) // 2
        status_y = subtitle_y + 80
        
        cv2.putText(frame, status, (status_x, status_y), cv2.FONT_HERSHEY_SIMPLEX, 0.7, COLOR_TEXT, 2, cv2.LINE_AA)
    
    def draw_complete_hud(self, frame, gesture_data, volume, mode, voice_command="", voice_response=""):
        """Draw complete HUD overlay"""
        # Draw all HUD elements
        self.draw_gesture_info(frame, gesture_data['gesture'])
        self.draw_fps(frame)
        self.draw_volume_bar(frame, volume)
        self.draw_mode_indicator(frame, mode)
        
        if voice_command or voice_response:
            self.draw_voice_transcript(frame, voice_command, voice_response)
        
        # Draw crosshair in pointer mode
        if gesture_data['gesture'] == 'point' and gesture_data['landmarks']:
            landmarks = gesture_data['landmarks'].landmark
            index_tip = landmarks[8]
            x = int(index_tip.x * self.width)
            y = int(index_tip.y * self.height)
            self.draw_crosshair(frame, x, y)
