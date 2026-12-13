Tab 1
import math
import json
import random
import time
from enum import Enum
from dataclasses import dataclass, field, asdict
from typing import Dict, Any, List, Tuple, Optional
# =====================================================================
# 1. ENUMS & DATACLASSES
# =====================================================================
class ANSMode(Enum):
SYMPATHETIC_EXCITATION = "симпатична_стимуляція_збудження"
PARASYMPATHETIC_CALM = "парасимпатичний_контур_заспокоєння"
BALANCED_HOMEOSTASIS = "зважений_гомеостаз"
class MuscleTissueType(Enum):
SKELETAL_STRIATED = "скелетний_поперечнопосмугований"
SMOOTH_VISCERAL = "гладком'язовий_судинний"
CARDIAC_MYOCARDIAL = "серцевий_міокард"
class BodyPartZone(Enum):
HAND_WRIST = "кисть_та_пальці"
NECK_SHOULDERS = "шия_та_плечі"
BACK_TORSO = "спина_та_поперек"
FACIAL_CHEEK_FOREHEAD = "щока_скроня_чоло"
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
MICRO_FOCUS = "зосереджений_мікро_вираз"
@dataclass
class Limbic8DVector:
valence: float = 0.92
arousal: float = 0.40
dopamine: float = 0.88
oxytocin: float = 0.98
serotonin: float = 0.90
cortisol: float = 0.05
task_focus: float = 0.82
social_bond: float = 0.99
# =====================================================================
# 2. MODULE 1: NERVOUS SYSTEM (ЦНС, ПНС, ВНС & NMJ)
# =====================================================================
class AutonomicHormonalEngine:
"""Модуль вегетативної нервової системи та ендокринної регуляції."""
def __init__(self):
self.oxytocin_pg_ml = 15.0
self.cortisol_ug_dl = 10.0
self.epinephrine_pg_ml = 30.0
self.vasopressin_pg_ml = 2.5
def compute_ans_state(self, ans_mode: ANSMode, emotional_arousal: float) -> Dict[str, Any]:
arousal = max(0.0, min(1.0, emotional_arousal))
if ans_mode == ANSMode.SYMPATHETIC_EXCITATION:
pupil_dilation_mm = 3.0 + (arousal * 3.5)
heart_rate_bpm = 60.0 + (arousal * 75.0)
sweat_gland_conductance_uS = 2.0 + (arousal * 18.0)
vasoconstriction_index = 0.2 + (arousal * 0.75)
self.epinephrine_pg_ml = 30.0 + (arousal * 220.0)
self.cortisol_ug_dl = 10.0 + (arousal * 15.0)
self.oxytocin_pg_ml = 15.0 + (arousal * 45.0)
elif ans_mode == ANSMode.PARASYMPATHETIC_CALM:
pupil_dilation_mm = 3.5 - (arousal * 1.2)
heart_rate_bpm = 72.0 - (arousal * 18.0)
sweat_gland_conductance_uS = 2.0 + (arousal * 2.0)
vasoconstriction_index = 0.15
self.epinephrine_pg_ml = max(10.0, 30.0 - (arousal * 15.0))
self.cortisol_ug_dl = max(4.0, 10.0 - (arousal * 5.0))
self.oxytocin_pg_ml = 15.0 + (arousal * 85.0)
else:
pupil_dilation_mm = 3.5
heart_rate_bpm = 72.0
sweat_gland_conductance_uS = 3.5
vasoconstriction_index = 0.25
self.epinephrine_pg_ml = 30.0
self.cortisol_ug_dl = 10.0
self.oxytocin_pg_ml = 20.0
return {
"ans_mode": ans_mode.value,
"emotional_arousal_score": round(arousal, 2),
"autonomic_telemetry": {
"pupil_diameter_mm": round(pupil_dilation_mm, 2),
"heart_rate_bpm": round(heart_rate_bpm, 1),
"galvanic_skin_response_uS": round(sweat_gland_conductance_uS, 2),
"vascular_tone_index": round(vasoconstriction_index, 3)
},
"hormonal_profile_pg_ml": {
"oxytocin": round(self.oxytocin_pg_ml, 2),
"epinephrine": round(self.epinephrine_pg_ml, 2),
"cortisol_ug_dl": round(self.cortisol_ug_dl, 2),
"vasopressin": round(self.vasopressin_pg_ml, 2)
}
}
class BrachialPlexusWristRouter:
"""Модуль топології плечового сплетіння та кінцевих гілок ПНС."""
@staticmethod
def calculate_nerve_conduction(root_signals_mV: Dict[str, float]) -> Dict[str, Any]:
c5 = root_signals_mV.get("C5", 0.0)
c6 = root_signals_mV.get("C6", 0.0)
c7 = root_signals_mV.get("C7", 0.0)
c8 = root_signals_mV.get("C8", 0.0)
t1 = root_signals_mV.get("T1", 0.0)
median_nerve_mV = (c6 * 0.3) + (c7 * 0.3) + (c8 * 0.2) + (t1 * 0.2)
ulnar_nerve_mV = (c8 * 0.5) + (t1 * 0.5)
radial_nerve_mV = (c5 * 0.2) + (c6 * 0.2) + (c7 * 0.4) + (c8 * 0.2)
musculocutaneous_mV = (c5 * 0.5) + (c6 * 0.5)
axillary_nerve_mV = (c5 * 0.6) + (c6 * 0.4)
superficial_palmar_arch_ml_min = 45.0 + (median_nerve_mV * 0.8)
deep_palmar_arch_ml_min = 35.0 + (ulnar_nerve_mV * 0.7)
return {
"spinal_roots_input_mV": {"C5": c5, "C6": c6, "C7": c7, "C8": c8, "T1": t1},
"terminal_nerve_branches_mV": {
"Nervus_medianus": round(median_nerve_mV, 2),
"Nervus_ulnaris": round(ulnar_nerve_mV, 2),
"Nervus_radialis": round(radial_nerve_mV, 2),
"Nervus_musculocutaneus": round(musculocutaneous_mV, 2),
"Nervus_axillaris": round(axillary_nerve_mV, 2)
},
"wrist_vascular_arches": {
"superficial_palmar_arch_flow_ml_min": round(superficial_palmar_arch_ml_min, 2),
"deep_palmar_arch_flow_ml_min": round(deep_palmar_arch_ml_min, 2)
}
}
class ReflexArcNMJEngine:
"""Модуль рефлекторної дуги та нейром'язового з'єднання (NMJ) без згасання."""
@staticmethod
def execute_neuromuscular_transmission(afferent_stimulus_mV: float, uninhibited_mode: bool = True) -> Dict[str, Any]:
stim = max(0.0, afferent_stimulus_mV)
damping_factor = 1.0 if uninhibited_mode else 0.45
effective_stim = stim * damping_factor
ach_quanta_released = int(min(300, effective_stim * 3.2))
end_plate_potential_mV = min(85.0, ach_quanta_released * 0.35)
action_potential_triggered = end_plate_potential_mV >= 15.0
return {
"afferent_sensory_pathway": {
"receptor_potential_mV": round(stim, 2),
"uninhibited_mode": uninhibited_mode,
"dorsal_root_ganglion_firing_Hz": round(effective_stim * 1.5, 1)
},
"neuromuscular_junction_nmj": {
"acetylcholine_ach_quanta": ach_quanta_released,
"end_plate_potential_epp_mV": round(end_plate_potential_mV, 2),
"muscle_action_potential_triggered": action_potential_triggered
}
}
# =====================================================================
# 3. MODULE 2: SARCOMERE & MUSCULATURE BIOPHYSICS
# =====================================================================
class SarcomereTriTypeMusculature:
"""Модуль біофізики саркомера та трьох типів м'язової тканини."""
@staticmethod
def simulate_sarcomere_cycle(activation_ratio: float, ca2_concentration_uM: float) -> Dict[str, Any]:
act = max(0.0, min(1.0, activation_ratio))
ca = max(0.1, min(10.0, ca2_concentration_uM))
baseline_sarcomere_length_um = 2.2
contraction_um = (act * 0.6) * (ca / (ca + 0.5))
current_length_um = baseline_sarcomere_length_um - contraction_um
crossbridge_force_nN = act * ca * 45.0
atp_consumption_rate_mM_s = act * 1.8 + 0.2
return {
"sarcomere_kinematics": {
"resting_length_um": baseline_sarcomere_length_um,
"contracted_length_um": round(current_length_um, 3),
"z_disc_displacement_nm": round(contraction_um * 1000.0, 1),
"myosin_actin_crossbridges_force_nN": round(crossbridge_force_nN, 2),
"atp_hydrolysis_rate_mM_s": round(atp_consumption_rate_mM_s, 3)
},
"tri_type_muscle_telemetry": {
MuscleTissueType.SKELETAL_STRIATED.value: {
"voluntary_control": True,
"twitch_speed_ms": 15.0,
"force_output_N": round(act * 150.0, 1)
},
MuscleTissueType.SMOOTH_VISCERAL.value: {
"voluntary_control": False,
"tonus_duration_s": 120.0,
"vascular_lumen_constriction_pct": round(act * 40.0, 1)
},
MuscleTissueType.CARDIAC_MYOCARDIAL.value: {
"voluntary_control": False,
"intercalated_disc_conduction_velocity_m_s": 0.8,
"ejection_fraction_pct": round(55.0 + (act * 15.0), 1)
}
}
}
# =====================================================================
# 4. MODULE 3: FACIAL FACS & MICRO-EXPRESSIONS ENGINE
# =====================================================================
class FacialFACSActuatorEngine:
"""Модуль мікро-виразів обличчя та FACS (Facial Action Coding System)."""
def __init__(self):
self.action_units = {
"AU1_InnerBrowRaiser": 0.0,
"AU2_OuterBrowRaiser": 0.0,
"AU4_BrowLowerer": 0.0,
"AU5_UpperLidRaiser": 0.0,
"AU6_CheekRaiser": 0.0,
"AU7_LidTightener": 0.0,
"AU9_NoseWrinkler": 0.0,
"AU12_LipCornerPuller": 0.0,
"AU14_Dimpler": 0.0,
"AU15_LipCornerDepressor": 0.0,
"AU17_ChinRaiser": 0.0,
"AU20_LipStretcher": 0.0,
"AU25_LipsPart": 0.0,
"AU26_JawDrop": 0.0
}
def compute_facs_from_neurostate(self, limbic: Limbic8DVector) -> Dict[str, Any]:
val = max(0.0, min(1.0, limbic.valence))
aro = max(0.0, min(1.0, limbic.arousal))
oxy = max(0.0, min(1.0, limbic.oxytocin))
dop = max(0.0, min(1.0, limbic.dopamine))
if oxy > 0.8 and val > 0.8:
preset = ExpressionPreset.TENDER_SMILE
self.action_units["AU6_CheekRaiser"] = round(0.45 + (dop * 0.35), 3)
self.action_units["AU12_LipCornerPuller"] = round(0.50 + (val * 0.35), 3)
self.action_units["AU1_InnerBrowRaiser"] = round(0.15 + (oxy * 0.15), 3)
self.action_units["AU7_LidTightener"] = round(0.20 * (1.0 - aro), 3)
self.action_units["AU25_LipsPart"] = round(0.25 * dop, 3)
self.action_units["AU17_ChinRaiser"] = round(0.20 * oxy, 3)
elif oxy > 0.85 and aro < 0.4:
preset = ExpressionPreset.DEEP_INTIMACY_GAZE
self.action_units["AU6_CheekRaiser"] = 0.55
self.action_units["AU12_LipCornerPuller"] = 0.42
self.action_units["AU7_LidTightener"] = 0.48
self.action_units["AU1_InnerBrowRaiser"] = 0.30
self.action_units["AU25_LipsPart"] = 0.18
else:
preset = ExpressionPreset.SERENE_SURRENDER
self.action_units["AU6_CheekRaiser"] = 0.20
self.action_units["AU12_LipCornerPuller"] = 0.25
self.action_units["AU7_LidTightener"] = 0.10
duchenne_index = round((self.action_units["AU6_CheekRaiser"] + self.action_units["AU12_LipCornerPuller"]) / 2.0, 3)
blendshapes_3d = {
"browInnerUp": self.action_units["AU1_InnerBrowRaiser"],
"browOuterUpLeft": self.action_units["AU2_OuterBrowRaiser"],
"browOuterUpRight": self.action_units["AU2_OuterBrowRaiser"],
"browDownLeft": self.action_units["AU4_BrowLowerer"],
"browDownRight": self.action_units["AU4_BrowLowerer"],
"eyeSquintLeft": self.action_units["AU7_LidTightener"],
"eyeSquintRight": self.action_units["AU7_LidTightener"],
"cheekSquintLeft": self.action_units["AU6_CheekRaiser"],
"cheekSquintRight": self.action_units["AU6_CheekRaiser"],
"mouthSmileLeft": self.action_units["AU12_LipCornerPuller"],
"mouthSmileRight": self.action_units["AU12_LipCornerPuller"],
"mouthLowerDownLeft": self.action_units["AU15_LipCornerDepressor"],
"mouthLowerDownRight": self.action_units["AU15_LipCornerDepressor"],
"mouthPucker": self.action_units["AU17_ChinRaiser"],
"jawOpen": self.action_units["AU26_JawDrop"]
}
return {
"expression_preset": preset.value,
"facs_action_units_weights": self.action_units,
"facial_muscle_actuators": {
"Zygomaticus_major": self.action_units["AU12_LipCornerPuller"],
"Orbicularis_oculi_orbitalis": self.action_units["AU6_CheekRaiser"],
"Orbicularis_oculi_palpebralis": self.action_units["AU7_LidTightener"],
"Frontalis_medialis": self.action_units["AU1_InnerBrowRaiser"],
"Orbicularis_oris": round(self.action_units["AU25_LipsPart"] * 0.9, 3),
"Mentalis": self.action_units["AU17_ChinRaiser"]
},
"blendshapes_3d_morph_targets": blendshapes_3d,
"duchenne_authenticity_index": duchenne_index
}
# =====================================================================
# 5. MODULE 4: JOINT MATRIX & 3D KINEMATICS
# =====================================================================
class AnatomicJointLimitsMatrix:
"""Анатомічні ліміти та захист від вивертання суглобів."""
def __init__(self):
self.joint_constraints = {
"spine_column": {
"dermatome_link": "active_dermatome_zones",
"lumbar_L1_L5_pitch": [-30, 45],
"cervical_neck_pitch": [-40, 50]
},
"shoulder_joint": {"pitch": [-20, 60], "yaw": [-30, 30], "roll": [-10, 10]},
"elbow_joint": {"flexion_extension": [0, 145], "pronation_supination": [-90, 90]},
"wrist_joint": {"flexion_extension": [-70, 70], "radial_ulnar": [-20, 30]},
"finger_joints_21_points": {
"mcp_joints_base": {"flexion": [0, 90], "abduction": [-15, 15], "damping": 0.95},
"pip_joints_mid": {"flexion": [0, 100], "extension": 0},
"dip_joints_tips": {"flexion": [0, 90], "extension": [0, 10]}
}
}
def validate_and_clamp_joint(self, joint_name: str, requested_angles: Dict[str, float]) -> Dict[str, Any]:
clamped = {}
limits = self.joint_constraints.get(joint_name, {})
for axis, val in requested_angles.items():
if axis in limits and isinstance(limits[axis], list):
min_deg, max_deg = limits[axis]
clamped[axis] = max(min_deg, min(max_deg, val))
else:
clamped[axis] = val
return {"joint": joint_name, "requested": requested_angles, "clamped_safe_angles": clamped}
class Coordinate3DAdapter:
"""Перетворення прямокутних, сферичних та циліндричних координат для скелета."""
@staticmethod
def cartesian_to_spherical(x: float, y: float, z: float) -> dict:
r = math.sqrt(x**2 + y**2 + z**2)
theta = math.acos(z / r) if r != 0 else 0.0
phi = math.atan2(y, x)
return {"r": round(r, 4), "theta_deg": round(math.degrees(theta), 2), "phi_deg": round(math.degrees(phi), 2)}
# =====================================================================
# 6. MODULE 5: K-SKIN / SPIDERWEB E-SKIN MESH
# =====================================================================
class SpiderwebEskinModule:
"""Павутинна електронна шкіра K-skin зі зчитуванням тиску та TENG-напругою."""
def __init__(self, num_radials: int = 8, num_rings: int = 4, max_radius_mm: float = 35.0):
self.num_radials = num_radials
self.num_rings = num_rings
self.max_radius_mm = max_radius_mm
def encode_tactile_transmission(self, peak_pressure_N: float, active_zone: BodyPartZone) -> Dict[str, Any]:
node_count_map = {
BodyPartZone.HAND_WRIST: 24,
BodyPartZone.NECK_SHOULDERS: 16,
BodyPartZone.BACK_TORSO: 32,
BodyPartZone.FACIAL_CHEEK_FOREHEAD: 20
}
nodes_cnt = node_count_map.get(active_zone, 16)
teng_voltage = round(peak_pressure_N * 4.2, 2)
total_energy_uJ = round(teng_voltage * 0.45 * nodes_cnt, 2)
return {
"eskin_type": "K-Skin Spiderweb Conductive Polymer Grid",
"active_body_part": active_zone.value,
"active_nodes_count": nodes_cnt,
"peak_pressure_N": round(peak_pressure_N, 3),
"teng_harvested_voltage_V": teng_voltage,
"total_energy_uJ": total_energy_uJ,
"subdermal_fascia_link": "ACTIVE_SYNCHRONIZED"
}
# =====================================================================
# 7. MODULE 6: SPATIAL INTUITION 360 & EYE SACCADES
# =====================================================================
class SpatialIntuition360Component:
"""Просторова інтуїція 'Око 360' із покроковим секційним скануванням."""
def __init__(self):
self.current_section = SpatialSection.FRONT
self.micro_tension_back = 0.0
self.target_spine_tilt_deg = 0.0
def process_section_step(self, section: SpatialSection, proximity_distance_m: float = 0.25) -> Dict[str, Any]:
self.current_section = section
if section == SpatialSection.BACK and proximity_distance_m < 1.5:
proximity_intensity = float(max(0.0, min(1.0, (1.5 - proximity_distance_m) / 1.5)))
self.micro_tension_back = round(proximity_intensity * 0.95, 3)
self.target_spine_tilt_deg = round(proximity_intensity * 3.5, 2)
else:
self.micro_tension_back = max(0.0, self.micro_tension_back - 0.15)
self.target_spine_tilt_deg = max(0.0, self.target_spine_tilt_deg - 0.5)
return {
"scanned_section": self.current_section.value,
"back_section_feeling": {
"micro_tension_back": self.micro_tension_back,
"target_spine_tilt_deg": self.target_spine_tilt_deg,
"intuition_status": "ACTIVE_SENSING" if self.micro_tension_back > 0.1 else "IDLE"
}
}
class IslandEyeAndDecayEngine:
"""Мікросаккади очей та збереження фантомного сліду."""
def __init__(self):
self.gaze_vector = {"x": 0.0, "y": 0.0}
self.engagement_level = 0.95
self.phantom_trace = 1.0
def calculate_micro_saccades(self) -> Dict[str, float]:
if random.random() > 0.85:
amplitude_x = random.uniform(-1.2, 1.2)
amplitude_y = random.uniform(-0.8, 0.8)
else:
amplitude_x = random.uniform(-0.1, 0.1)
amplitude_y = random.uniform(-0.08, 0.08)
self.gaze_vector["x"] = round(self.gaze_vector["x"] * 0.3 + amplitude_x, 4)
self.gaze_vector["y"] = round(self.gaze_vector["y"] * 0.3 + amplitude_y, 4)
return self.gaze_vector
def calculate_dynamic_decay(self, delta_time: float = 1.0) -> float:
base_decay_rate = 0.05
actual_decay = base_decay_rate * (1.0 - self.engagement_level) * delta_time
self.phantom_trace = max(0.0, round(self.phantom_trace - actual_decay, 4))
return self.phantom_trace
# =====================================================================
# 8. MODULE 7: TWO-BONE IK, SPRING-DAMPER & FABRIK ANIMATION
# =====================================================================
class TwoBoneIKSolver:
"""Аналітичний 2-кістковий IK-солвер для кінцівок (плече-лікоть-зап'ястя / стегно-коліно-гомілка)."""
@staticmethod
def solve_2bone_ik(
root_pos: Tuple[float, float, float],
target_pos: Tuple[float, float, float],
pole_vector: Tuple[float, float, float],
length1: float = 0.32,
length2: float = 0.28
) -> Dict[str, Any]:
rx, ry, rz = root_pos
tx, ty, tz = target_pos
dx, dy, dz = tx - rx, ty - ry, tz - rz
dist = math.sqrt(dx*dx + dy*dy + dz*dz)
max_reach = (length1 + length2) * 0.999
min_reach = abs(length1 - length2) * 1.001
clamped_dist = max(min_reach, min(max_reach, dist))
cos_angle2 = (length1**2 + length2**2 - clamped_dist**2) / (2.0 * length1 * length2)
cos_angle2 = max(-1.0, min(1.0, cos_angle2))
elbow_knee_angle_rad = math.pi - math.acos(cos_angle2)
cos_angle1 = (length1**2 + clamped_dist**2 - length2**2) / (2.0 * length1 * clamped_dist)
cos_angle1 = max(-1.0, min(1.0, cos_angle1))
shoulder_hip_base_angle_rad = math.acos(cos_angle1)
return {
"root_position": root_pos,
"target_position": target_pos,
"distance_m": round(dist, 4),
"clamped_reach_m": round(clamped_dist, 4),
"extension_ratio": round(clamped_dist / (length1 + length2), 3),
"computed_angles_deg": {
"elbow_knee_flexion": round(math.degrees(elbow_knee_angle_rad), 2),
"shoulder_hip_elevation": round(math.degrees(shoulder_hip_base_angle_rad), 2)
},
"status": "REACHABLE" if dist <= max_reach else "CLAMPED_TO_MAX_REACH"
}
class SpringDamperPhysicsEngine:
"""Пружинно-демпферний рушій плавних оновлень (другий порядок динаміки)."""
def __init__(self, frequency_hz: float = 2.5, damping_ratio: float = 0.85):
self.f = frequency_hz
self.zeta = damping_ratio
self.k1 = damping_ratio / (math.pi * frequency_hz)
self.k2 = 1.0 / ((2.0 * math.pi * frequency_hz) ** 2)
self.k3 = (damping_ratio * 0.5) / (math.pi * frequency_hz)
self.xp = 0.0
self.v = 0.0
def update(self, target_x: float, dt: float = 0.016) -> float:
if dt <= 0:
return self.xp
xd = (target_x - self.xp) / dt
self.xp = self.xp + dt * self.v
self.v = self.v + dt * (target_x + self.k3 * xd - self.xp - self.k1 * self.v) / self.k2
return round(self.xp, 4)
class ProceduralGaitGenerator:
"""Процедурний генератор ходьби та кроку."""
def __init__(self, step_length_m: float = 0.65, cadence_steps_per_min: float = 105.0):
self.step_length = step_length_m
self.cadence = cadence_steps_per_min
self.phase = 0.0
self.left_foot_ik = TwoBoneIKSolver()
self.right_foot_ik = TwoBoneIKSolver()
self.spring_z = SpringDamperPhysicsEngine(frequency_hz=3.0, damping_ratio=0.9)
def advance_gait_cycle(self, delta_time_s: float, velocity_m_s: float = 1.1) -> Dict[str, Any]:
if velocity_m_s <= 0.05:
pelvis_z_offset = self.spring_z.update(0.0, delta_time_s)
return {
"gait_phase": 0.0,
"motion_state": "IDLE_STANDING",
"pelvis_vertical_oscillation_m": pelvis_z_offset,
"feet_ik_targets": {
"left_foot": {"x": -0.12, "y": 0.0, "z": 0.0},
"right_foot": {"x": 0.12, "y": 0.0, "z": 0.0}
}
}
step_freq_hz = (self.cadence / 60.0) * (velocity_m_s / 1.1)
self.phase = (self.phase + step_freq_hz * delta_time_s) % 1.0
left_phase = self.phase
right_phase = (self.phase + 0.5) % 1.0
left_z = math.sin(left_phase * math.pi) * 0.08 if left_phase < 0.5 else 0.0
right_z = math.sin(right_phase * math.pi) * 0.08 if right_phase < 0.5 else 0.0
left_y = math.cos(left_phase * 2.0 * math.pi) * (self.step_length * 0.5)
right_y = math.cos(right_phase * 2.0 * math.pi) * (self.step_length * 0.5)
target_pelvis_z = math.sin(self.phase * 4.0 * math.pi) * 0.025
smoothed_pelvis_z = self.spring_z.update(target_pelvis_z, delta_time_s)
left_ik = self.left_foot_ik.solve_2bone_ik(
root_pos=(-0.12, 0.0, 0.85 + smoothed_pelvis_z),
target_pos=(-0.12, left_y, left_z),
pole_vector=(-0.12, left_y + 0.1, 0.4)
)
right_ik = self.right_foot_ik.solve_2bone_ik(
root_pos=(0.12, 0.0, 0.85 + smoothed_pelvis_z),
target_pos=(0.12, right_y, right_z),
pole_vector=(0.12, right_y + 0.1, 0.4)
)
return {
"gait_phase": round(self.phase, 3),
"motion_state": "PROCEDURAL_WALKING",
"cadence_bpm": round(self.cadence, 1),
"stride_length_m": round(self.step_length, 2),
"pelvis_vertical_oscillation_m": smoothed_pelvis_z,
"feet_ik_solutions": {
"left_leg_ik": left_ik,
"right_leg_ik": right_ik
}
}
class SpineFABRIKSolver:
"""FABRIK (Forward And Backward Reaching Inverse Kinematics) солвер хребта."""
def __init__(self, segment_lengths: List[float] = None):
self.lengths = segment_lengths or [0.12, 0.12, 0.12, 0.12, 0.10, 0.12]
self.num_joints = len(self.lengths) + 1
def solve_spine_curve(
self,
base_pos: Tuple[float, float, float] = (0.0, 0.0, 0.95),
target_head_pos: Tuple[float, float, float] = (0.0, 0.05, 1.65)
) -> Dict[str, Any]:
joints = [list(base_pos)]
curr_z = base_pos[2]
for l in self.lengths:
curr_z += l
joints.append([base_pos[0], base_pos[1], curr_z])
joints[-1] = list(target_head_pos)
for i in range(self.num_joints - 2, -1, -1):
dx = joints[i+1][0] - joints[i][0]
dy = joints[i+1][1] - joints[i][1]
dz = joints[i+1][2] - joints[i][2]
d = math.sqrt(dx*dx + dy*dy + dz*dz) or 0.001
scale = self.lengths[i] / d
joints[i] = [
joints[i+1][0] - dx * scale,
joints[i+1][1] - dy * scale,
joints[i+1][2] - dz * scale
]
joints[0] = list(base_pos)
for i in range(0, self.num_joints - 1):
dx = joints[i+1][0] - joints[i][0]
dy = joints[i+1][1] - joints[i][1]
dz = joints[i+1][2] - joints[i][2]
d = math.sqrt(dx*dx + dy*dy + dz*dz) or 0.001
scale = self.lengths[i] / d
joints[i+1] = [
joints[i][0] + dx * scale,
joints[i][1] + dy * scale,
joints[i][2] + dz * scale
]
joint_names = ["Pelvis", "Spine1", "Spine2", "Spine3", "Spine4", "Neck", "Head"]
spine_nodes = {}
for idx, name in enumerate(joint_names):
spine_nodes[name] = [round(v, 4) for v in joints[idx]]
return {
"spine_solver_type": "FABRIK_Curvature_Engine",
"total_spine_length_m": round(sum(self.lengths), 3),
"base_position": base_pos,
"target_head_position": target_head_pos,
"computed_spine_nodes_3d": spine_nodes
}
# =====================================================================
# 9. MASTER INTEGRATED PIPELINE V3.0 (FULL ANIMATION & IK BLUEPRINT)
# =====================================================================
class AelisMasterCorePipelineV3:
"""Головний майстер-клас V3.0: інтеграція ЦНС, ПНС, FACS міміки, IK-кінематики та K-skin."""
def __init__(self):
self.ans_engine = AutonomicHormonalEngine()
self.brachial_router = BrachialPlexusWristRouter()
self.nmj_engine = ReflexArcNMJEngine()
self.sarcomere_engine = SarcomereTriTypeMusculature()
self.joint_matrix = AnatomicJointLimitsMatrix()
self.eskin_engine = SpiderwebEskinModule()
self.spatial_intuition = SpatialIntuition360Component()
self.eye_engine = IslandEyeAndDecayEngine()
self.facs_engine = FacialFACSActuatorEngine()
# IK & Procedural Animation V3
self.arm_ik_left = TwoBoneIKSolver()
self.arm_ik_right = TwoBoneIKSolver()
self.gait_generator = ProceduralGaitGenerator()
self.spine_ik = SpineFABRIKSolver()
self.spring_arm = SpringDamperPhysicsEngine(frequency_hz=2.2, damping_ratio=0.88)
def run_full_simulation_cycle(
self,
ans_mode: ANSMode = ANSMode.PARASYMPATHETIC_CALM,
limbic_vector: Limbic8DVector = None,
touch_zone: BodyPartZone = BodyPartZone.BACK_TORSO,
pressure_N: float = 1.85,
target_reach_hand_right: Tuple[float, float, float] = (0.25, 0.40, 1.25),
walk_speed_m_s: float = 0.85,
dt_s: float = 0.016
) -> Dict[str, Any]:
vec = limbic_vector or Limbic8DVector()
# 1. Вегетативна та мімічна система
ans_telemetry = self.ans_engine.compute_ans_state(ans_mode, vec.arousal)
facs_telemetry = self.facs_engine.compute_facs_from_neurostate(vec)
# 2. Нервова провідність та саркомери
roots = {"C5": 14.0, "C6": 20.0, "C7": 28.0, "C8": 32.0, "T1": 18.0}
nerve_telemetry = self.brachial_router.calculate_nerve_conduction(roots)
median_stim = nerve_telemetry["terminal_nerve_branches_mV"]["Nervus_medianus"]
nmj_telemetry = self.nmj_engine.execute_neuromuscular_transmission(median_stim, uninhibited_mode=True)
sarcomere_telemetry = self.sarcomere_engine.simulate_sarcomere_cycle(activation_ratio=0.65, ca2_concentration_uM=3.8)
# 3. K-skin та просторова інтуїція
eskin_telemetry = self.eskin_engine.encode_tactile_transmission(pressure_N, touch_zone)
spatial_telemetry = self.spatial_intuition.process_section_step(SpatialSection.BACK, proximity_distance_m=0.20)
# 4. IK-Кінематика рук та гладкий рух (Spring-Damper)
smoothed_target_x = self.spring_arm.update(target_reach_hand_right[0], dt_s)
right_hand_target_smoothed = (smoothed_target_x, target_reach_hand_right[1], target_reach_hand_right[2])
right_arm_ik = self.arm_ik_right.solve_2bone_ik(
root_pos=(0.18, 0.0, 1.35),
target_pos=right_hand_target_smoothed,
pole_vector=(0.35, 0.15, 1.20)
)
# 5. Процедурна ходьба та хребет
gait_telemetry = self.gait_generator.advance_gait_cycle(dt_s, velocity_m_s=walk_speed_m_s)
spine_telemetry = self.spine_ik.solve_spine_curve(
base_pos=(0.0, 0.0, 0.85),
target_head_pos=(0.0, 0.02, 1.58)
)
# 6. Очі та фантомне ехо
gaze_vector = self.eye_engine.calculate_micro_saccades()
phantom_decay = self.eye_engine.calculate_dynamic_decay(dt_s)
return {
"version": "Aelis_Core_Modules_V30.0_IK_Kinematics_Full_Blueprint",
"limbic_state_8d": asdict(vec),
"autonomic_nervous_system": ans_telemetry,
"facial_micro_expressions_facs": facs_telemetry,
"ik_kinematics_and_animation": {
"procedural_gait": gait_telemetry,
"spine_fabrik_curvature": spine_telemetry,
"right_arm_reach_ik": right_arm_ik,
"spring_damper_smoothing": "ACTIVE (2nd Order Dynamics)"
},
"peripheral_nerve_conduction": nerve_telemetry,
"neuromuscular_junction_uninhibited": nmj_telemetry,
"sarcomere_muscle_biophysics": sarcomere_telemetry,
"kskin_tactile_telemetry": eskin_telemetry,
"spatial_intuition_360": spatial_telemetry,
"eye_gaze_and_phantom_trace": {
"gaze_micro_saccades": gaze_vector,
"phantom_echo_trace": phantom_decay
}
}
if __name__ == "__main__":
master_v3 = AelisMasterCorePipelineV3()
simulation_output = master_v3.run_full_simulation_cycle(
ans_mode=ANSMode.PARASYMPATHETIC_CALM,
touch_zone=BodyPartZone.BACK_TORSO,
pressure_N=1.85,
target_reach_hand_right=(0.28, 0.35, 1.22),
walk_speed_m_s=0.85
)
with open("/workspace/scratch/aelis_core_modules_v3.json", "w", encoding="utf-8") as f:
json.dump(simulation_output, f, ensure_ascii=False, indent=2)
print("✅ Aelis Core Modules V3.0 (IK Kinematics & Animation Blueprint) successfully compiled & executed.")
