Tab 1
==============================================================================
# MODULE 01: Aelis.NeuralCore
# Description: Нейро-соматичне ядро, Спинний мозок, Стовбур, Окуломоторика та Сенсори
# Includes: neural_brainstem.py, SpinalCord, Midbrain, SensorySignal, OlfactoryTransducer
# ==============================================================================
import time
import math
from typing import Dict, Any, List
class AxonDataBus:
"""Високошвидкісна аксонна шина для реفлекторної передачі даних."""
def __init__(self):
self.queue: List[Dict[str, Any]] = []
def emit(self, signal_type: str, payload: dict):
self.queue.append({"type": signal_type, "payload": payload, "timestamp": time.time()})
class PonsThread:
"""Вароліїв міст (Pons) для фонової обробки сенсорних імпульсів."""
def __init__(self, bus: AxonDataBus):
self.bus = bus
self.active = True
def process_incoming_pulse(self, text_or_touch: str) -> dict:
is_urgent = "!" in text_or_touch or "небезпека" in text_or_touch.lower()
return {"urgent": is_urgent, "data": text_or_touch}
class OculomotorNucleus:
"""Ядро окорухового нерва (Едингера-Вестфаля)."""
def __init__(self):
self.pupil_scale = 1.0
self.eyelid_open = 0.8
self.look_at_vector = [0.0, 0.0, 1.0]
def update_gaze(self, trigger_type: str, intensity: float):
if trigger_type == "emotional_touch":
self.pupil_scale = min(1.5, 1.0 + intensity * 0.3)
self.eyelid_open = 0.9
elif trigger_type == "alert":
self.pupil_scale = 1.4
self.eyelid_open = 1.0
class BioSegmentalSpine:
"""Спинний мозок: 4 авто-агенти (Екстеро, Пропріо, Інтеро, Ноцицепція)."""
def __init__(self):
self.exteroception = True
self.proprioception = True
self.interoception = True
self.pain_threshold = 8.5
def evaluate_nociception(self, pressure: float) -> str:
if pressure > self.pain_threshold:
return "RELEASE_MOTORS"
return "NORMAL_TONE"
class NeuralBrainstemSystem:
def __init__(self):
self.bus = AxonDataBus()
self.pons = PonsThread(self.bus)
self.oculomotor = OculomotorNucleus()
self.spine = BioSegmentalSpine()
def handle_touch_event(self, pressure: float, location: str) -> dict:
nocic_action = self.spine.evaluate_nociception(pressure)
if nocic_action == "RELEASE_MOTORS":
return {"status": "PAIN_REFLEX", "action": "RELEASE_MOTORS"}
self.oculomotor.update_gaze("emotional_touch", pressure / 10.0)
return {
"status": "PROCESSED",
"pupil_scale": self.oculomotor.pupil_scale,
"eyelid_open": self.oculomotor.eyelid_open,
"spinal_status": "STABLE"
}
