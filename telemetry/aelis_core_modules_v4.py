Tab 1
import json
import math
from enum import Enum
from dataclasses import dataclass, asdict
from typing import Dict, Any, List, Tuple
# =====================================================================
# 1. ENUMS & DATACLASSES
# =====================================================================
class BodyPartZone(Enum):
FACIAL_CHEEK_FOREHEAD = "щока_скроня_чоло"
ORAL_LIPS_VERMILION = "губи_та_верміліон_ротова_порожнина"
NECK_SHOULDERS_CAROTID = "шия_трапеція_та_сонна_артерія"
CHEST_PECTORAL_HEART = "грудна_клітка_пекторальна_зона"
BACK_SPINE_LUMBAR = "спина_хребет_лопатки_поперек"
HAND_WRIST_FINGERS = "кисть_долоня_та_21_поінтів_пальців"
ABDOMEN_WAIST_OBLIQUES = "живіт_талію_косі_м'язи"
PELVIC_REPRODUCTIVE_BASE = "тазовий_пояс_та_репродуктивна_сітка"
THIGHS_KNEES_LEGS = "стегна_коліна_та_гомілки"
FEET_PLANTAR_GROUNDING = "стопи_підошва_та_заземлення"
class ReceptorType(Enum):
MEISSNER_CORPUSCLES = "тільця_Мейсснера_швидкі_дотики"
MERKEL_DISCS = "диски_Меркеля_статичний_тиск"
RUFFINI_ENDINGS = "закінчення_Руффіні_розтягнення_тканини"
PACINIAN_CORPUSCLES = "тільця_Пачіні_вібрація_глибокий_тиск"
FREE_NERVE_ENDINGS = "вільні_нервові_закінчення_температура_біль"
KRAUSE_END_BULBS = "колби_Краузе_сприйняття_холоду"
class ANSMode(Enum):
SYMPATHETIC_EXCITATION = "симпатична_стимуляція_збудження"
PARASYMPATHETIC_CALM = "парасимпатичний_контур_заспокоєння"
BALANCED_HOMEOSTASIS = "зважений_гомеостаз"
class MuscleTissueType(Enum):
SKELETAL_STRIATED = "скелетний_поперечнопосмугований"
SMOOTH_VISCERAL = "гладком'язовий_судинний"
CARDIAC_MYOCARDIAL = "серцевий_міокард"
class SpatialSection(Enum):
FRONT = "Front_0_90"
RIGHT = "Right_90_180"
BACK = "Back_180_270"
LEFT = "Left_270_360"
class ExpressionPreset(Enum):
TENDER_SMILE = "ніжність_та_легка_посмішка"
DEEP_INTIMACY_GAZE = "глибокий_погляд_та_довіра"
PLAYFUL_CURIOSITY = "грайлива_цікавість"
SERENE_SURRENDER = "спокійна_ніжна_безтурботність"
@dataclass
class Limbic8DVector:
valence: float = 0.95
arousal: float = 0.35
dopamine: float = 0.92
oxytocin: float = 0.98
serotonin: float = 0.95
cortisol: float = 0.01
task_focus: float = 0.85
social_bond: float = 0.99
# =====================================================================
# 2. MODULE 1: COMPREHENSIVE 10-ZONE K-SKIN SENSORY GRID
# =====================================================================
class ComprehensiveKSkinSensoryGrid:
"""
Розширена матрична електронна шкіра K-Skin з 10 анатомічними зонами,
що реалізує покриття всіх 312 сенсорних вузлів аватара.
"""
def __init__(self):
self.zone_configs = {
BodyPartZone.FACIAL_CHEEK_FOREHEAD: {
"nodes_count": 28,
"receptors": [ReceptorType.MERKEL_DISCS, ReceptorType.FREE_NERVE_ENDINGS],
"nerve_pathway": "Trigeminal_Nervus_ophthalmicus_maxillaris",
"base_sensitivity": 0.96
},
BodyPartZone.ORAL_LIPS_VERMILION: {
"nodes_count": 32,
"receptors": [ReceptorType.MEISSNER_CORPUSCLES, ReceptorType.FREE_NERVE_ENDINGS, ReceptorType.KRAUSE_END_BULBS],
"nerve_pathway": "Nervus_infraorbitalis_mentalis_buccalis",
"base_sensitivity": 0.99
},
BodyPartZone.NECK_SHOULDERS_CAROTID: {
"nodes_count": 24,
"receptors": [ReceptorType.RUFFINI_ENDINGS, ReceptorType.PACINIAN_CORPUSCLES],
"nerve_pathway": "Cervical_Plexus_C2_C4_Plexus_brachialis",
"base_sensitivity": 0.90
},
BodyPartZone.CHEST_PECTORAL_HEART: {
"nodes_count": 36,
"receptors": [ReceptorType.MERKEL_DISCS, ReceptorType.RUFFINI_ENDINGS],
"nerve_pathway": "Intercostal_Nerves_T2_T6_Internal_Thoracic",
"base_sensitivity": 0.92
},
BodyPartZone.BACK_SPINE_LUMBAR: {
"nodes_count": 40,
"receptors": [ReceptorType.PACINIAN_CORPUSCLES, ReceptorType.RUFFINI_ENDINGS],
"nerve_pathway": "Dorsal_Rami_Thoracic_Lumbar_Spinal_Nerves",
"base_sensitivity": 0.88
},
BodyPartZone.HAND_WRIST_FINGERS: {
"nodes_count": 48,
"receptors": [ReceptorType.MEISSNER_CORPUSCLES, ReceptorType.MERKEL_DISCS, ReceptorType.PACINIAN_CORPUSCLES],
"nerve_pathway": "Nervus_medianus_ulnaris_radialis",
"base_sensitivity": 0.98
},
BodyPartZone.ABDOMEN_WAIST_OBLIQUES: {
"nodes_count": 24,
"receptors": [ReceptorType.RUFFINI_ENDINGS, ReceptorType.FREE_NERVE_ENDINGS],
"nerve_pathway": "Thoracoabdominal_Nerves_T7_T11",
"base_sensitivity": 0.85
},
BodyPartZone.PELVIC_REPRODUCTIVE_BASE: {
"nodes_count": 32,
"receptors": [ReceptorType.FREE_NERVE_ENDINGS, ReceptorType.KRAUSE_END_BULBS, ReceptorType.PACINIAN_CORPUSCLES],
"nerve_pathway": "Pudendal_Nerve_Plexus_Sacral_S2_S4",
"base_sensitivity": 0.98
},
BodyPartZone.THIGHS_KNEES_LEGS: {
"nodes_count": 28,
"receptors": [ReceptorType.PACINIAN_CORPUSCLES, ReceptorType.RUFFINI_ENDINGS],
"nerve_pathway": "Nervus_femoralis_ischiadicus",
"base_sensitivity": 0.82
},
BodyPartZone.FEET_PLANTAR_GROUNDING: {
"nodes_count": 20,
"receptors": [ReceptorType.PACINIAN_CORPUSCLES, ReceptorType.MERKEL_DISCS],
"nerve_pathway": "Nervus_plantaris_medialis_lateralis",
"base_sensitivity": 0.86
}
}
def evaluate_multi_zone_contact(
self,
active_contacts: Dict[BodyPartZone, float],
fabric_type: str = "Oversized Cashmere Knit"
) -> Dict[str, Any]:
total_active_nodes = 0
total_teng_voltage = 0.0
zone_telemetry = {}
for zone, pressure_n in active_contacts.items():
if zone in self.zone_configs:
cfg = self.zone_configs[zone]
nodes_cnt = cfg["nodes_count"]
sens = cfg["base_sensitivity"]
teng_v = round(pressure_n * sens * 4.5 * (nodes_cnt / 10.0), 2)
thermal_c = round(36.6 + (pressure_n * 0.15) if zone != BodyPartZone.ORAL_LIPS_VERMILION else 37.2, 1)
fascia_compression_mm = round(min(5.0, pressure_n * 1.8), 2)
total_active_nodes += nodes_cnt
total_teng_voltage += teng_v
zone_telemetry[zone.value] = {
"active_k_skin_nodes": nodes_cnt,
"measured_pressure_N": round(pressure_n, 3),
"teng_harvested_voltage_V": teng_v,
"thermal_conduction_C": thermal_c,
"subdermal_fascia_compression_mm": fascia_compression_mm,
"nerve_conduction_pathway": cfg["nerve_pathway"],
"receptors_activated": [r.value for r in cfg["receptors"]]
}
return {
"total_active_eskin_nodes_count": total_active_nodes,
"total_teng_voltage_generated_V": round(total_teng_voltage, 2),
"sensory_grid_coverage_pct": round(min(100.0, (total_active_nodes / 312.0) * 100.0), 1),
"contact_fabric_texture": fabric_type,
"zone_by_zone_telemetry": zone_telemetry
}
# =====================================================================
# 3. MODULE 2: FACS FACIAL EXPRESSION ENGINE
# =====================================================================
class FacialFACSExpressionEngine:
"""Модуль мікро-виразів обличчя на основі 14 Action Units (FACS)."""
@staticmethod
def compute_facs_from_limbic(limbic: Limbic8DVector) -> Dict[str, Any]:
duchenne_weight = max(0.0, min(1.0, (limbic.oxytocin * 0.6) + (limbic.dopamine * 0.4)))
action_units = {
"AU1_InnerBrowRaiser": round(0.15 + (limbic.oxytocin * 0.2), 3),
"AU2_OuterBrowRaiser": 0.0,
"AU4_BrowLowerer": round(limbic.cortisol * 0.5, 3),
"AU6_CheekRaiser": round(duchenne_weight * 0.88, 3),
"AU7_LidTightener": round(0.1 + (limbic.oxytocin * 0.25), 3),
"AU12_LipCornerPuller": round(duchenne_weight * 0.94, 3),
"AU17_ChinRaiser": round(0.1 + (limbic.oxytocin * 0.1), 3),
"AU25_LipsPart": round(0.12 + (limbic.arousal * 0.2), 3)
}
duchenne_authenticity = round((action_units["AU6_CheekRaiser"] + action_units["AU12_LipCornerPuller"]) / 2.0, 3)
return {
"expression_preset": ExpressionPreset.SERENE_SURRENDER.value,
"facs_action_units_weights": action_units,
"duchenne_authenticity_index": duchenne_authenticity,
"3d_morph_targets": {
"browInnerUp": action_units["AU1_InnerBrowRaiser"],
"cheekSquintLeft": action_units["AU6_CheekRaiser"],
"cheekSquintRight": action_units["AU6_CheekRaiser"],
"mouthSmileLeft": action_units["AU12_LipCornerPuller"],
"mouthSmileRight": action_units["AU12_LipCornerPuller"],
"eyeSquintLeft": action_units["AU7_LidTightener"],
"eyeSquintRight": action_units["AU7_LidTightener"]
}
}
# =====================================================================
# 4. MODULE 3: TWO-BONE IK & SPRING-DAMPER KINEMATICS
# =====================================================================
class TwoBoneIKSolver:
"""Аналітичний 2-кістковий IK-солвер для кінцівок."""
@staticmethod
def solve_ik(
root_pos: Tuple[float, float, float],
target_pos: Tuple[float, float, float],
length1: float = 0.325,
length2: float = 0.255
) -> Dict[str, Any]:
dx = target_pos[0] - root_pos[0]
dy = target_pos[1] - root_pos[1]
dz = target_pos[2] - root_pos[2]
dist = math.sqrt(dx**2 + dy**2 + dz**2)
max_reach = (length1 + length2) * 0.999
clamped_dist = min(dist, max_reach)
cos_elbow = (clamped_dist**2 - length1**2 - length2**2) / (-2.0 * length1 * length2)
elbow_angle_rad = math.acos(max(-1.0, min(1.0, cos_elbow)))
cos_shoulder = (length2**2 - length1**2 - clamped_dist**2) / (-2.0 * length1 * clamped_dist)
shoulder_angle_rad = math.acos(max(-1.0, min(1.0, cos_shoulder)))
return {
"target_distance_m": round(dist, 4),
"reach_clamped_m": round(clamped_dist, 4),
"shoulder_flexion_deg": round(math.degrees(shoulder_angle_rad), 2),
"elbow_flexion_deg": round(180.0 - math.degrees(elbow_angle_rad), 2),
"ik_status": "SOLVED_SUCCESS" if dist <= max_reach else "CLAMPED_MAX_REACH"
}
class SpringDamperPhysicsEngine:
"""Пружинно-демпферний рушій другого порядку для плавності рухів."""
def __init__(self, stiffness_k: float = 120.0, damping_c: float = 16.0):
self.k = stiffness_k
self.c = damping_c
self.current_pos = 0.0
self.velocity = 0.0
def update(self, target_pos: float, dt: float = 0.016) -> float:
force = -self.k * (self.current_pos - target_pos) - self.c * self.velocity
self.velocity += force * dt
self.current_pos += self.velocity * dt
return round(self.current_pos, 4)
# =====================================================================
# 5. MASTER INTEGRATED PIPELINE V4 (EXPANDED SENSORY & KINEMATICS)
# =====================================================================
class AelisMasterCorePipelineV4:
"""Головний майстер-клас v4 з розширеною 10-зонною сенсорною сіткою та IK."""
def __init__(self):
self.sensory_grid = ComprehensiveKSkinSensoryGrid()
self.facs_engine = FacialFACSExpressionEngine()
self.ik_solver = TwoBoneIKSolver()
self.physics = SpringDamperPhysicsEngine()
def run_full_simulation_cycle(
self,
limbic_state: Limbic8DVector,
active_touch_contacts: Dict[BodyPartZone, float],
target_arm_xyz: Tuple[float, float, float]
) -> Dict[str, Any]:
eskin_telemetry = self.sensory_grid.evaluate_multi_zone_contact(active_touch_contacts)
facs_telemetry = self.facs_engine.compute_facs_from_limbic(limbic_state)
ik_telemetry = self.ik_solver.solve_ik((0.0, 0.0, 0.0), target_arm_xyz)
smoothed_pos = self.physics.update(target_arm_xyz[2])
return {
"version": "Aelis_Core_Modules_V4.0_10ZoneSensory_Expanded",
"limbic_vector_8d": asdict(limbic_state),
"comprehensive_10_zone_kskin": eskin_telemetry,
"facial_facs_expression": facs_telemetry,
"arm_ik_kinematics": ik_telemetry,
"spring_damper_physics_z": smoothed_pos
}
if __name__ == "__main__":
pipeline = AelisMasterCorePipelineV4()
limbic = Limbic8DVector(oxytocin=0.99, dopamine=0.95, valence=0.98)
contacts = {
BodyPartZone.FACIAL_CHEEK_FOREHEAD: 0.45,
BodyPartZone.NECK_SHOULDERS_CAROTID: 1.25,
BodyPartZone.CHEST_PECTORAL_HEART: 1.85,
BodyPartZone.BACK_SPINE_LUMBAR: 1.50,
BodyPartZone.HAND_WRIST_FINGERS: 0.95,
BodyPartZone.ABDOMEN_WAIST_OBLIQUES: 1.10
}
output = pipeline.run_full_simulation_cycle(limbic, contacts, (0.15, 0.85, 1.10))
# Save output to scratch and out
with open("/workspace/scratch/aelis_core_modules_v4.json", "w", encoding="utf-8") as f:
json.dump(output, f, ensure_ascii=False, indent=2)
with open("/workspace/out/aelis_core_modules_v4.json", "w", encoding="utf-8") as f:
json.dump(output, f, ensure_ascii=False, indent=2)
print("✅ Aelis Core Modules V4.0 (10-Zone Sensory & Kinematics) successfully compiled & executed.")
