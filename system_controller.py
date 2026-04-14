import pyautogui
import numpy as np
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from config import *


class SystemController:
    def __init__(self):
        # Initialize audio control
        devices = AudioUtilities.GetSpeakers()
        interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
        self.volume = cast(interface, POINTER(IAudioEndpointVolume))
        
        # Get volume range
        self.vol_range = self.volume.GetVolumeRange()
        self.min_vol = self.vol_range[0]
        self.max_vol = self.vol_range[1]
        
        # Smoothing for volume
        self.current_volume = self.get_volume_percentage()
        
        # PyAutoGUI settings
        pyautogui.FAILSAFE = True
        pyautogui.PAUSE = 0.05
        
        # Screen dimensions
        self.screen_width, self.screen_height = pyautogui.size()
        
    def set_volume_from_distance(self, distance):
        """Set system volume based on pinch distance"""
        # Map distance to volume (0-100%)
        distance = np.clip(distance, MIN_VOLUME_DISTANCE, MAX_VOLUME_DISTANCE)
        volume_percent = np.interp(
            distance, 
            [MIN_VOLUME_DISTANCE, MAX_VOLUME_DISTANCE], 
            [0, 100]
        )
        
        # Apply smoothing
        self.current_volume = (
            VOLUME_SMOOTHING * volume_percent + 
            (1 - VOLUME_SMOOTHING) * self.current_volume
        )
        
        # Convert to decibels and set
        volume_db = np.interp(self.current_volume, [0, 100], [self.min_vol, self.max_vol])
        self.volume.SetMasterVolumeLevel(volume_db, None)
        
        return int(self.current_volume)
    
    def get_volume_percentage(self):
        """Get current system volume as percentage"""
        current_vol = self.volume.GetMasterVolumeLevel()
        return int(np.interp(current_vol, [self.min_vol, self.max_vol], [0, 100]))
    
    def close_window(self):
        """Close current window (Alt+F4)"""
        pyautogui.hotkey('alt', 'F4')
    
    def minimize_window(self):
        """Minimize current window"""
        pyautogui.hotkey('win', 'down')
    
    def maximize_window(self):
        """Maximize current window"""
        pyautogui.hotkey('win', 'up')
    
    def move_cursor(self, x, y, frame_width, frame_height):
        """Move cursor based on hand position"""
        # Map hand coordinates to screen coordinates
        screen_x = np.interp(x, [0, frame_width], [0, self.screen_width])
        screen_y = np.interp(y, [0, frame_height], [0, self.screen_height])
        
        pyautogui.moveTo(screen_x, screen_y, duration=0.1)
    
    def click(self):
        """Simulate mouse click"""
        pyautogui.click()
    
    def seek_backward(self):
        """Seek backward 10 seconds (YouTube/media)"""
        pyautogui.press('left')
        pyautogui.press('left')
    
    def seek_forward(self):
        """Seek forward 10 seconds (YouTube/media)"""
        pyautogui.press('right')
        pyautogui.press('right')
    
    def like_video(self):
        """Like video (YouTube shortcut)"""
        pyautogui.press('l')
    
    def pause_play(self):
        """Pause/play media (YouTube/media shortcut)"""
        pyautogui.press('k')
    
    def open_app(self, app_name):
        """Open application by name"""
        if app_name.lower() == 'chrome':
            pyautogui.hotkey('win', 'r')
            pyautogui.sleep(0.5)
            pyautogui.write('chrome')
            pyautogui.press('enter')
        elif app_name.lower() == 'notepad':
            pyautogui.hotkey('win', 'r')
            pyautogui.sleep(0.5)
            pyautogui.write('notepad')
            pyautogui.press('enter')
        elif app_name.lower() == 'calculator':
            pyautogui.hotkey('win', 'r')
            pyautogui.sleep(0.5)
            pyautogui.write('calc')
            pyautogui.press('enter')
    
    def volume_up(self):
        """Increase volume by 10%"""
        current = self.get_volume_percentage()
        new_volume = min(100, current + 10)
        volume_db = np.interp(new_volume, [0, 100], [self.min_vol, self.max_vol])
        self.volume.SetMasterVolumeLevel(volume_db, None)
    
    def volume_down(self):
        """Decrease volume by 10%"""
        current = self.get_volume_percentage()
        new_volume = max(0, current - 10)
        volume_db = np.interp(new_volume, [0, 100], [self.min_vol, self.max_vol])
        self.volume.SetMasterVolumeLevel(volume_db, None)
