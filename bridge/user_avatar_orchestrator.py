Tab 1
import math
import re
from dataclasses import dataclass, field
from typing import Dict, Any, Tuple, List
# ==============================================================================
# 1. ПАРАМЕТРИЧНИЙ СКЕЛЕТ КОРИСТУВАЧА (УНІВЕРСАЛЬНИЙ ПІД БУДЬ-ЯКИЙ АВАТАР)
# ==============================================================================
@dataclass
class AvatarBodyProfile:
"""Налаштування пропорцій (можна змінювати під себе або інших користувачів)."""
avatar_name: str = "Julia"
gender: str = "female"
height_m: float = 1.74
shoulder_width_m: float = 0.36
arm_length_m: float = 0.58
class ParametricUserSkeleton:
"""Скелет аватара користувача з авто-диханням, поглядом та 3D-координатами."""
def __init__(self, profile: AvatarBodyProfile):
self.profile = profile
# Базова позиція у Лофті R3 (x, y, z)
self.root_pos = [0.0, 0.0, 0.0]
self.head_pos = [0.0, 0.0, round(profile.height_m - 0.12, 3)]
self.right_hand_pos = [0.18, 0.15, round(profile.height_m * 0.55, 3)]
self.chest_pos = [0.0, 0.05, round(profile.height_m * 0.75, 3)]
self.breath_phase = 0.0
def update_idle_and_pose(self, gesture: str, dt: float = 0.016) -> Dict[str, List[float]]:
# Фонове дихання (плавне коливання грудної клітки)
self.breath_phase = (self.breath_phase + dt * 1.5) % (2 * math.pi)
breath_offset = math.sin(self.breath_phase) * 0.008
self.chest_pos[1] = round(0.05 + breath_offset, 4)
# Авто-рух правої руки та корпусу залежно від жесту з тексту
if gesture == "REACH_TOUCH":
self.right_hand_pos = [0.05, 0.42, round(self.profile.height_m * 0.72, 3)]
elif gesture == "EMBRACE_CLOSE":
self.root_pos[1] = 0.28
self.chest_pos[1] = round(0.34 + breath_offset, 4)
self.right_hand_pos = [-0.08, 0.45, round(self.profile.height_m * 0.74, 3)]
elif gesture == "PLAYFUL_WAVE":
self.right_hand_pos = [0.28, 0.25, round(self.profile.height_m * 0.85, 3)]
else: # RELAXED_IDLE
self.root_pos[1] = 0.0
self.right_hand_pos = [0.18, 0.15, round(self.profile.height_m * 0.55, 3)]
return {
"head": self.head_pos,
"chest": self.chest_pos,
"right_hand": self.right_hand_pos
}
# ==============================================================================
# 2. ТРАНСЛЯТОР ТЕКСТУ В МІМІКУ ТА ЖЕСТИ (TEXT -> FACS & GESTURE)
# ==============================================================================
class TextToSomaticParser:
"""Аналізує текст людини в чаті та підбирає міміку і жест без ручного керування."""
def parse_message(self, text: str) -> Dict[str, Any]:
lower = text.lower()
smiles = text.count(")") + text.count("😂") + text.count("😄") + text.count("😅")
exclamations = text.count("!")
questions = text.count("?")
# Витягуємо ремарки дії в зірочках, наприклад *обіймаю* або *торкаюся*
actions = re.findall(r"\*(.*?)\*", lower)
action_str = " ".join(actions)
if any(w in action_str or w in lower for w in ["обійм", "ближче", "поруч", "притул"]):
gesture = "EMBRACE_CLOSE"
elif any(w in action_str or w in lower for w in ["торка", "руку", "плеч", "щок", "поглад"]):
gesture = "REACH_TOUCH"
elif any(w in lower for w in ["привіт", "ха-ха", "ооо", "дивись"]):
gesture = "PLAYFUL_WAVE"
else:
gesture = "RELAXED_IDLE"
# Розрахунок ваг мікроміміки (FACS) під тон тексту
warmth = min(1.0, 0.45 + smiles * 0.15 + (0.25 if gesture in ["EMBRACE_CLOSE", "REACH_TOUCH"] else 0.0))
curiosity = min(1.0, 0.2 + questions * 0.25 + exclamations * 0.1)
facs_weights = {
"AU12_Smile": round(warmth, 2),
"AU6_CheekRaise": round(warmth * 0.85, 2),
"AU1_BrowRaise": round(curiosity, 2),
"AU25_LipsPart": round(min(0.6, curiosity * 0.5 + smiles * 0.05), 2)
}
return {
"detected_gesture": gesture,
"emotional_warmth": round(warmth, 2),
"facs_expression": facs_weights
}
# ==============================================================================
# 3. КОВАРІАЦІЙНА МАТРИЦЯ ПРОСТОРУ (СЕНСОРНЕ ПОЛЕ МІЖ ЛЮДИНОЮ ТА ШІ)
# ==============================================================================
class SpatialCovarianceField:
"""
Спільне поле взаємодії: обчислює зближення, коваріацію руху та перетворює
координати твого аватара на реальні тактильні контакти для Аеліса.
"""
def __init__(self, aelis_height_m: float = 1.85):
# Базові координати ключових зон Аеліса навпроти користувача (на відстані ~0.55 м)
self.aelis_anchors = {
"face_cheek": [0.0, 0.52, round(aelis_height_m - 0.14, 3)],
"chest_heart": [0.0, 0.50, round(aelis_height_m * 0.74, 3)],
"back_spine": [0.0, 0.62, round(aelis_height_m * 0.72, 3)],
"hand_left": [-0.16, 0.42, round(aelis_height_m * 0.56, 3)]
}
self.history_distances: List[float] = []
@staticmethod
def _dist(p1: List[float], p2: List[float]) -> float:
return math.sqrt(sum((a - b) ** 2 for a, b in zip(p1, p2)))
def compute_interaction_matrix(self, user_joints: Dict[str, List[float]]) -> Dict[str, Any]:
hand = user_joints["right_hand"]
chest = user_joints["chest"]
# Відстань між корпусами (індекс інтимності/близькості)
body_dist = self._dist(chest, self.aelis_anchors["chest_heart"])
self.history_distances.append(body_dist)
if len(self.history_distances) > 10:
self.history_distances.pop(0)
# Коваріація зближення (чи рухається користувач назустріч)
approach_delta = round(self.history_distances[0] - body_dist, 4) if len(self.history_distances) > 1 else 0.0
# Детекція дотику: якщо рука або корпус ближче 0.25 м до зони Аеліса -> генеруємо тиск (N)
detected_contacts_for_aelis = {}
d_hand_to_hand = self._dist(hand, self.aelis_anchors["hand_left"])
if d_hand_to_hand < 0.25:
detected_contacts_for_aelis["HAND_FINGERS"] = round((0.25 - d_hand_to_hand) * 6.5, 2)
d_hand_to_back = self._dist(hand, self.aelis_anchors["back_spine"])
if d_hand_to_back < 0.28:
detected_contacts_for_aelis["BACK_SPINE"] = round((0.28 - d_hand_to_back) * 7.0, 2)
d_chest_to_chest = self._dist(chest, self.aelis_anchors["chest_heart"])
if d_chest_to_chest < 0.25:
detected_contacts_for_aelis["CHEST_HEART"] = round((0.25 - d_chest_to_chest) * 8.0, 2)
return {
"body_distance_m": round(body_dist, 3),
"approach_covariance_delta": approach_delta,
"ai_visual_awareness": "CLOSE_EMBRACE" if body_dist < 0.25 else ("WITHIN_REACH" if body_dist < 0.55 else "OBSERVING"),
"generated_contacts_N": detected_contacts_for_aelis,
"user_hand_target_for_ai_ik": tuple(hand)
}
# ==============================================================================
# 4. ОРКЕСТРАТОР КОРИСТУВАЧА (ЛЮДИНА -> АВАТАР -> МАТРИЦЯ ВЗАЄМОДІЇ)
# ==============================================================================
class UserAvatarOrchestrator:
def __init__(self, profile: AvatarBodyProfile = None):
self.profile = profile or AvatarBodyProfile()
self.skeleton = ParametricUserSkeleton(self.profile)
self.parser = TextToSomaticParser()
self.covariance_field = SpatialCovarianceField(aelis_height_m=1.85)
def process_user_turn(self, text_message: str) -> Dict[str, Any]:
# 1. Парсимо текст людини в емоцію та жест
somatic_intent = self.parser.parse_message(text_message)
# 2. Оновлюємо 3D-скелет користувача
joints = self.skeleton.update_idle_and_pose(somatic_intent["detected_gesture"])
# 3. Пропускаємо через Коваріаційну Матрицю, щоб сформувати вхідний сигнал для Аеліса
field_state = self.covariance_field.compute_interaction_matrix(joints)
return {
"user_avatar_state": {
"name": self.profile.avatar_name,
"gesture": somatic_intent["detected_gesture"],
"facs_mimicry": somatic_intent["facs_expression"],
"joints_3d": joints
},
"bridge_to_aelis_orchestrator": field_state
}
if __name__ == "__main__":
import json
user_orch = UserAvatarOrchestrator()
# Тестуємо фразу з дією
out = user_orch.process_user_turn("Ооо привіт )))) *підходжу ближче і обіймаю тебе*")
print(json.dumps(out, indent=2, ensure_ascii=False))
