import os
import eel

from engine.features import *
from engine.command import *

def start():
    
    eel.init("www")

    playAssistantSound()
    
    @eel.expose
    def init():
        # Skip face authentication and ADB setup, go directly to main interface
        print("Initializing Jarvis without face authentication...")
        
        eel.hideLoader()
        eel.hideFaceAuth()
        eel.hideFaceAuthSuccess()
        speak("Hello, Welcome Sir, How can I Help You")
        eel.hideStart()
        playAssistantSound()
    
    # Pick a free port by trying to bind a socket (safer than starting eel repeatedly)
    import socket

    def _is_port_free(port):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            s.bind(('localhost', port))
            s.close()
            return True
        except Exception:
            try:
                s.close()
            except:
                pass
            return False

    selected_port = None
    for port in range(8000, 8011):
        if _is_port_free(port):
            selected_port = port
            break

    if selected_port is None:
        selected_port = 8000

    # Try to open browser on the selected port
    try:
        os.system(f'start msedge.exe --app="http://localhost:{selected_port}/index.html"')
    except:
        print(f"Could not open browser automatically. Please navigate to http://localhost:{selected_port}/index.html")

    # Start eel on the selected port (blocking)
    try:
        eel.start('index.html', mode=None, host='localhost', port=selected_port, block=True)
    except Exception as e:
        print(f"Failed to start eel on port {selected_port}: {e}")