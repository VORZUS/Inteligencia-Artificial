import speech_recognition as sr
import pyttsx3
import threading
import queue
import time

class VoiceController:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.tts_engine = pyttsx3.init()
        self.tts_engine.setProperty('rate', 150)
        self.tts_engine.setProperty('volume', 1.0)
        
        self.is_listening = False
        self.listen_thread = None
        self.command_queue = queue.Queue()
        self.wake_word = "jarvis"
        self.wake_detected = False
        
        voices = self.tts_engine.getProperty('voices')
        if voices:
            for voice in voices:
                if 'spanish' in voice.name.lower() or 'es' in voice.id.lower():
                    self.tts_engine.setProperty('voice', voice.id)
                    break
    
    def speak(self, text):
        def _speak():
            try:
                self.tts_engine.say(text)
                self.tts_engine.runAndWait()
            except Exception as e:
                print(f"TTS Error: {e}")
        
        thread = threading.Thread(target=_speak)
        thread.daemon = True
        thread.start()
    
    def speak_sync(self, text):
        try:
            self.tts_engine.say(text)
            self.tts_engine.runAndWait()
        except Exception as e:
            print(f"TTS Error: {e}")
    
    def calibrate_microphone(self):
        print("Calibrando micrófono...")
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=2)
        print("Calibración completada.")
    
    def listen_for_wake_word(self):
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
            print("Esperando palabra de activación...")
            
            while not self.wake_detected:
                try:
                    audio = self.recognizer.listen(source, timeout=3, phrase_time_limit=5)
                    text = self.recognizer.recognize_google(audio, language='es-ES').lower()
                    print(f"Detectado: {text}")
                    
                    if self.wake_word in text:
                        self.wake_detected = True
                        self.speak("Sí, estoy aquí. ¿Qué necesitas?")
                        return True
                        
                except sr.WaitTimeoutError:
                    continue
                except sr.UnknownValueError:
                    continue
                except Exception as e:
                    print(f"Error: {e}")
                    continue
        
        return False
    
    def listen_command(self, timeout=10):
        with self.microphone as source:
            print("Escuchando comando...")
            try:
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=15)
                text = self.recognizer.recognize_google(audio, language='es-ES')
                print(f"Comando: {text}")
                return text
            except sr.TimeoutExceeded:
                return None
            except sr.UnknownValueError:
                self.speak("No entendí, ¿puedes repetir?")
                return None
            except Exception as e:
                print(f"Error en reconocimiento: {e}")
                return None
    
    def continuous_listen(self):
        self.is_listening = True
        
        def _listen():
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                
                while self.is_listening:
                    try:
                        audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
                        text = self.recognizer.recognize_google(audio, language='es-ES')
                        text_lower = text.lower()
                        
                        if self.wake_word in text_lower:
                            self.speak("Sí, te escucho.")
                            continue
                        
                        self.command_queue.put(text)
                        
                    except sr.TimeoutExceeded:
                        continue
                    except sr.UnknownValueError:
                        continue
                    except Exception as e:
                        print(f"Error: {e}")
                        continue
        
        self.listen_thread = threading.Thread(target=_listen)
        self.listen_thread.daemon = True
        self.listen_thread.start()
    
    def stop_listening(self):
        self.is_listening = False
        if self.listen_thread:
            self.listen_thread.join(timeout=2)
    
    def get_command(self, timeout=None):
        try:
            return self.command_queue.get(timeout=timeout)
        except queue.Empty:
            return None
    
    def set_wake_word(self, word):
        self.wake_word = word.lower()
    
    def set_rate(self, rate):
        self.tts_engine.setProperty('rate', rate)
    
    def set_volume(self, volume):
        self.tts_engine.setProperty('volume', min(1.0, max(0.0, volume)))

voice_controller = VoiceController()
