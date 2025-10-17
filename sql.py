import threading
import time
import pyautogui
import keyboard
import sys
import os

class StealthAutoClicker:
    def __init__(self):
        self.running = False
        self.delay = 2.0  # 2 seconds interval
        self.click_thread = None

    def start(self):
        if self.running:
            return
        self.running = True
        self.click_thread = threading.Thread(target=self._click_loop, daemon=True)
        self.click_thread.start()

    def stop(self):
        self.running = False
        if self.click_thread:
            self.click_thread.join(timeout=1)

    def _click_loop(self):
        try:
            while self.running:
                pyautogui.click()
                time.sleep(self.delay)
        except Exception as e:
            print(f"Clicker error: {e}")
            self.running = False

def exit_program():
    """Clean exit function"""
    clicker.stop()
    os._exit(0)

def main():
    global clicker
    clicker = StealthAutoClicker()
    
    # Start the auto clicker immediately
    clicker.start()
    
    # Register hotkey to stop (Ctrl+Shift+Q for stealth)
    keyboard.add_hotkey('ctrl+shift+q', exit_program)
    
    print("Stealth AutoClicker started!")
    print("Clicking every 2 seconds...")
    print("Press Ctrl+Shift+Q to stop and exit")
    print("Program runs in background - no GUI visible")
    
    try:
        # Keep the program running
        while True:
            time.sleep(0.1)
    except KeyboardInterrupt:
        exit_program()

if __name__ == "__main__":
    main()
