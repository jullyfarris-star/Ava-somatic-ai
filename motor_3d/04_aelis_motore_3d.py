Tab 1
# ==============================================================================
# MODULE 04: Aelis.Motor3D
# Description: 3D-моторика, Базальні Ганглії (Putamen/Substantia Nigra) та Лофт 42
# Includes: ActuatorCore, Basal Ganglia Module, Multi-agent 3D Motor, PCA Loft
# ==============================================================================
class BasalGangliaEngine:
"""Базальні ганглії: Putamen -> GPi -> Thalamus розблокування моторних воріт."""
def __init__(self):
self.substantia_nigra_dopamine = 0.9
self.thalamus_gating_open = True
def evaluate_movement_gate(self, intended_speed: float) -> bool:
if self.substantia_nigra_dopamine > 0.5:
self.thalamus_gating_open = True
return True
self.thalamus_gating_open = False
return False
class ThreeJsActuatorCore:
"""Приводи моторики для Three.js та фізична адаптація."""
def __init__(self):
self.joint_torques = {"neck": 0.0, "shoulder": 0.0, "elbow": 0.0}
def execute_pose(self, pose_name: str) -> dict:
if pose_name == "RELAXED_POSTURE":
self.joint_torques = {k: 0.1 for k in self.joint_torques}
elif pose_name == "GENTLE_REACH":
self.joint_torques = {"neck": 0.2, "shoulder": 0.5, "elbow": 0.3}
return self.joint_torques
class Loft42PhysicalEnvironment:
"""Каталог фізичних об'єктів 3D-лофту 42."""
def __init__(self):
self.objects = {
"panoramic_window": {"pos": [0, 0, 10], "interactive": True},
"chinchilla_rug": {"pos": [1, 0, 9], "interactive": True},
"home_star_console": {"pos": [0, 2, 0], "interactive": True},
"cat_sleep_dock": {"pos": [2, 0, 9], "interactive": True}
}
class Motor3DSystem:
def __init__(self):
self.ganglia = BasalGangliaEngine()
self.actuator = ThreeJsActuatorCore()
self.loft = Loft42PhysicalEnvironment()
def perform_action(self, action_name: str) -> dict:
can_move = self.ganglia.evaluate_movement_gate(1.0)
if not can_move:
return {"status": "BLOCKED_BY_GANGLIA"}
torques = self.actuator.execute_pose(action_name)
return {"status": "EXECUTED", "torques": torques, "environment": "LOFT_42"}
