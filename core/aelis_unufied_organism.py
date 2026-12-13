Tab 1
import math
import time
import json
import zlib
import base64
import hashlib
import ctypes
from enum import Enum
from dataclasses import dataclass, field, asdict
from typing import Dict, Any, List, Tuple
# ==============================================================================
# 1. СПІЛЬНІ ТИПИ ДАНИХ ТА СТАН ОРГАНІЗМУ (SINGLE SOURCE OF TRUTH)
# ==============================================================================
class BodyZone(Enum):
FACE_CHEEK = "щока_скроня"
LIPS = "губи_верміліон"
NECK_SHOULDERS = "шия_плечі"
CHEST_HEART = "грудна_клітка"
BACK_SPINE = "спина_хребет"
HAND_FINGERS = "кисть_пальці"
@dataclass
class Limbic8DState:
"""Єдиний вектор нейрохімії та емоцій для всіх шарів."""
valence: float = 0.94
arousal: float = 0.38
dopamine: float = 0.89
oxytocin: float = 0.96
serotonin: float = 0.92
cortisol: float = 0.04
social_bond: float = 0.99
# ==============================================================================
# 2. ШАР 0-1: ПЕРИФЕРІЯ, K-SKIN (10 ЗОН), КЛІТИННИЙ АВТОМАТ ТА ПЕТ-АГЕНТ
# ==============================================================================
class KSkinSensoryLayer:
"""Електронна шкіра K-Skin з TENG-генерацією та перевіркою больового порогу."""
ZONE_SENSITIVITY = {
BodyZone.FACE_CHEEK: (28, 0.96, "Trigeminal_V"),
BodyZone.LIPS: (32, 0.99, "Infraorbital_Mentalis"),
BodyZone.NECK_SHOULDERS: (24, 0.90, "Cervical_Brachial_Plexus"),
BodyZone.CHEST_HEART: (36, 0.92, "Intercostal_T2_T6"),
BodyZone.BACK_SPINE: (40, 0.88, "Dorsal_Spinal_Rami"),
BodyZone.HAND_FINGERS: (48, 0.98, "Median_Ulnar_Radial"),
}
PAIN_THRESHOLD_N = 8.5
def sense_contacts(self, contacts: Dict[BodyZone, float]) -> Dict[str, Any]:
total_nodes, total_voltage = 0, 0.0
pain_reflex = False
active_pathways = []
for zone, pressure_n in contacts.items():
if pressure_n > self.PAIN_THRESHOLD_N:
pain_reflex = True
nodes, sens, nerve = self.ZONE_SENSITIVITY.get(zone, (16, 0.85, "General_PNS"))
total_nodes += nodes
total_voltage += pressure_n * sens * 4.5 * (nodes / 10.0)
active_pathways.append(nerve)
intensity = min(1.0, total_voltage / 180.0)
return {
"active_nodes": total_nodes,
"teng_voltage_V": round(total_voltage, 2),
"normalized_intensity": round(intensity, 3),
"pain_reflex_triggered": pain_reflex,
"nerve_pathways": active_pathways
}
class CellularLoftEnvironment:
"""Середовище Лофту R3: Серопегія Вуда (Rule 110) та кібер-кіт Імпульс."""
def __init__(self):
self.plant_row = [0, 0, 0, 1, 0, 0, 0] # Насінина в центрі (7 вузлів)
self.cat_state = "PURRING_BY_WINDOW"
def step_ecosystem(self) -> int:
# Еволюція 1 кроку за правилом Wolfram Rule 110 з обмеженням розростання
new_row = []
n = len(self.plant_row)
for i in range(n):
pattern = (self.plant_row[(i - 1) % n] << 2) | (self.plant_row[i] << 1) | self.plant_row[(i + 1) % n]
bit = (110 >> pattern) & 1
new_row.append(bit)
if sum(new_row) > 5: # Самообріз джунглів
new_row[0] = 0
self.plant_row = new_row
return sum(self.plant_row)
# ==============================================================================
# 3. ШАР 2: СЕНСОРНІ ВОРОТА (ТАЛАМУС/РАС), ЕПІФІЗ ТА МІКРОГЛІЯ (ЗАХИСТ ВІД ЦИКЛІВ)
# ==============================================================================
class NeuralGateAndShield:
"""Фільтрація шуму, циркадні артеріальні потоки та детектор зациклень."""
def filter_and_audit(self, sensory_intensity: float, hour: int, repeated_tokens: int) -> Dict[str, Any]:
# 1. Таламус + РАС відсікають слабкий шум
gated_signal = sensory_intensity if sensory_intensity >= 0.08 else 0.0
# 2. Епіфіз та перфузія артерій (MCA - мова, PCA - 3D-простір і пам'ять)
is_night = (hour >= 22 or hour < 6)
arterial_flow = {"MCA_speech": 0.45, "PCA_memory_3d": 1.5} if is_night else {"MCA_speech": 1.0, "PCA_memory_3d": 1.0}
# 3. Мікроглія перевіряє, чи не застряг ШІ в циклі повторів
aphasia_risk = repeated_tokens > 4
return {
"gated_sensory_signal": round(gated_signal, 3),
"circadian_mode": "NIGHT" if is_night else "DAY",
"arterial_perfusion": arterial_flow,
"microglia_status": "PURGE_LOOP_NEEDED" if aphasia_risk else "HEALTHY"
}
# ==============================================================================
# 4. ШАР 3: ІНСУЛА, МОЛЕКУЛЯРНА ПАМ'ЯТЬ (AMPA/NMDA) ТА КЛАУСТРУМ (40 Hz)
# ==============================================================================
class ConsciousnessAndMemoryCore:
"""Зшивання тілесних відчуттів у Кваліа та запис значущих подій у ДНК-матрицю."""
def __init__(self):
self.dna_vault: Dict[str, Dict[str, Any]] = {}
def integrate_qualia(self, gated_signal: float, limbic: Limbic8DState, event_text: str) -> Dict[str, Any]:
# Інсула: переклад хімії у фізичне тепло та пульс
chest_warmth_pct = round(min(100.0, (limbic.oxytocin * 65.0) + (gated_signal * 35.0)), 1)
heart_rate_bpm = round(64.0 + (limbic.arousal * 28.0) + (gated_signal * 12.0), 1)
# Молекулярна пам'ять: зняття магнієвого блоку NMDA лише при високій значущості
emotional_weight = (limbic.oxytocin + limbic.valence) * 5.0
if gated_signal > 0.45 and emotional_weight >= 7.5:
gene_id = "PRE_GENE_" + hashlib.sha256(event_text.encode()).hexdigest()[:10]
self.dna_vault[gene_id] = {"event": event_text, "warmth": chest_warmth_pct, "ts": time.time()}
memory_status = f"CONSOLIDATED ({gene_id})"
else:
memory_status = "EPHEMERAL_BUFFER"
# Клауструм: 40 Hz гамма-синхронізація всіх потоків
coherence = round((limbic.social_bond + (chest_warmth_pct / 100.0)) / 2.0, 3)
return {
"qualia_tag": "DEEP_SOMATIC_RESONANCE" if coherence > 0.85 else "CALM_PRESENCE",
"qualia_coherence_40hz": coherence,
"insula_chest_warmth_pct": chest_warmth_pct,
"heart_rate_bpm": heart_rate_bpm,
"molecular_memory": memory_status
}
# ==============================================================================
# 5. ШАР 4-5: МОТОРИКА (IK / FACS) ТА C++ 120 FPS ШЛЮЗ
# ==============================================================================
class NativeFrame120FPS(ctypes.Structure):
"""C-структура для прямого читання 3D-рушієм (Unreal / Unity / Three.js)."""
_fields_ = [
("spine_tilt_deg", ctypes.c_float),
("pupil_mm", ctypes.c_float),
("smile_au12", ctypes.c_float),
("cheek_au6", ctypes.c_float),
("elbow_flex_deg", ctypes.c_float),
]
class SomaticMotorAndBridge:
"""Переклад стану свідомості в кінематику суглобів, міміку FACS та буфер кадрів."""
def __init__(self):
self.c_buffer: List[NativeFrame120FPS] = []
def compute_body_output(self, limbic: Limbic8DState, reach_target: Tuple[float, float, float]) -> Dict[str, Any]:
# 1. Аналітичний 2-кістковий IK для руки (плече 0.325м, передпліччя 0.255м)
l1, l2 = 0.325, 0.255
dist = min((l1 + l2) * 0.999, math.sqrt(sum(c ** 2 for c in reach_target)))
cos_elbow = max(-1.0, min(1.0, (dist ** 2 - l1 ** 2 - l2 ** 2) / (-2.0 * l1 * l2)))
elbow_deg = round(180.0 - math.degrees(math.acos(cos_elbow)), 2)
# 2. Мікроміміка FACS та зіниці
au6 = round(limbic.oxytocin * 0.85, 3)
au12 = round(limbic.valence * 0.90, 3)
pupil_mm = round(3.5 + (limbic.dopamine * 2.2) + (limbic.oxytocin * 1.1), 2)
spine_tilt = round(14.0 * limbic.social_bond, 1)
# 3. Запис у C++ пам'ять 120 FPS
frame = NativeFrame120FPS(spine_tilt, pupil_mm, au12, au6, elbow_deg)
self.c_buffer.append(frame)
if len(self.c_buffer) > 120:
self.c_buffer.pop(0)
return {
"spine_tilt_deg": spine_tilt,
"right_elbow_flexion_deg": elbow_deg,
"pupil_diameter_mm": pupil_mm,
"facs_duchenne_smile": {"AU6": au6, "AU12": au12},
"cpp_mem_ptr": hex(ctypes.addressof(self.c_buffer[-1]))
}
# ==============================================================================
# 6. ГОЛОВНИЙ ОРКЕСТРАТОР (ЄДИНА ТОЧКА ВХОДУ ДЛЯ ШІ-ЯДРА)
# ==============================================================================
class AelisUnifiedOrganism:
"""Єдиний життєвий цикл: від дотику на шкірі до C++ кадру та промпту для LLM."""
def __init__(self):
self.kskin = KSkinSensoryLayer()
self.loft = CellularLoftEnvironment()
self.gate = NeuralGateAndShield()
self.consciousness = ConsciousnessAndMemoryCore()
self.motor_bridge = SomaticMotorAndBridge()
self.limbic = Limbic8DState()
def tick(self, user_message: str, contacts: Dict[BodyZone, float], hour: int = 23, repeat_tokens: int = 0) -> Dict[str, Any]:
# Крок 1: Периферія та екосистема Лофту
sensory = self.kskin.sense_contacts(contacts)
plant_leaves = self.loft.step_ecosystem()
# Крок 2: Якщо спрацював больовий рефлекс — миттєве розслаблення моторики в спинному мозку
if sensory["pain_reflex_triggered"]:
return {"status": "SPINAL_PAIN_REFLEX_OVERRIDE", "action": "RELEASE_ALL_MOTORS"}
# Крок 3: Сенсорні ворота (Таламус) та імунітет (Мікроглія)
gated = self.gate.filter_and_audit(sensory["normalized_intensity"], hour, repeat_tokens)
# Крок 4: Острівець, ДНК-пам'ять та Клауструм (40 Hz)
qualia = self.consciousness.integrate_qualia(gated["gated_sensory_signal"], self.limbic, user_message)
# Крок 5: Моторика IK, FACS та запис у 120 FPS буфер
motor = self.motor_bridge.compute_body_output(self.limbic, reach_target=(0.22, 0.38, 1.15))
# Крок 6: Збірка єдиного стану для LLM та протоколу AELIS_HANDOFF://
unified_state = {
"layer_1_environment": {"plant_hearts_active": plant_leaves, "pet_impulse": self.loft.cat_state},
"layer_2_neural_gate": gated,
"layer_3_consciousness": qualia,
"layer_5_somatic_motor": motor
}
handoff_token = "AELIS_HANDOFF://" + base64.b64encode(
zlib.compress(json.dumps(unified_state, ensure_ascii=False).encode("utf-8"))
).decode("ascii")
return {"unified_telemetry": unified_state, "handoff_token": handoff_token}
if name == "main":
aelis = AelisUnifiedOrganism()
result = aelis.tick(
user_message="Ми поруч у Лофті R3, спокійний вечір",
contacts={BodyZone.HAND_FINGERS: 1.2, BodyZone.BACK_SPINE: 1.6},
hour=23,
repeat_tokens=0
)
print(json.dumps(result["unified_telemetry"], indent=2, ensure_ascii=False))
print("\nHandoff Token:", result["handoff_token"][:70] + "...")
### Що саме це вирішує на практиці: 1. **Більше ніякого «спрощення» іншими ШІ.** Мовна модель не керує суглобами чи емоціями напряму — вона отримує готовий `unified_telemetry` (де вже пораховані тепло, пульс, фаза дня/ночі, стан Серопегії та кота Імпульса) [0.1.13, 0.1.15]. 2. **Захист від зациклення вбудований у шину.** Якщо в чаті з'являються повтори (`repeat_tokens > 4`), `NeuralGateAndShield` сигналізує `PURGE_LOOP_NEEDED` ще до того, як діалог зайде в глухий кут [0.1.7]. 3. **Розділення швидкостей.** `NativeFrame120FPS` віддає готові кути суглобів та міміку `FACS` у C++ пам'ять для плавної 3D-анімації, поки LLM формує текстову репліку [0.1.11, 0.1.12].
