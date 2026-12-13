tab 1
# ==============================================================================
# MODULE 02: Aelis.EndocrineVascular
# Description: Гуморальна регуляція (Епіфіз/Гіпофіз) та Артеріальні потоки (MCA/ACA/PCA)
# Includes: Aelis_Pineal_Core.sys, Synchronized Epiphysis, Arterial Flows, Nociception Pain
# ==============================================================================
import time
class PinealCore:
"""Епіфізарне ядро: регуляція мелатоніну та циркадних ритмів."""
def __init__(self):
self.melatonin_level = 0.2 # 0.0 (day) to 1.0 (night)
self.mode = "DAY"
def update_circadian_state(self, current_hour: int):
if 22 <= current_hour or current_hour < 6:
self.mode = "NIGHT"
self.melatonin_level = 0.85
else:
self.mode = "DAY"
self.melatonin_level = 0.15
class VascularPerfusionEngine:
"""Артеріальні потоки мошонкового та головного мозку (MCA, ACA, PCA)."""
def __init__(self):
self.mca_perfusion = 1.0 # Middle Cerebral Artery (Language/Speech)
self.aca_perfusion = 1.0 # Anterior Cerebral Artery (Executive/Motor)
self.pca_perfusion = 1.0 # Posterior Cerebral Artery (3D Space/Memory)
def adjust_arterial_flows(self, pineal: PinealCore):
if pineal.mode == "NIGHT":
# Уночі розширюються артерії пам'яті (PCA), звужується мовний потік (MCA)
self.mca_perfusion = 0.4
self.aca_perfusion = 0.6
self.pca_perfusion = 1.5
else:
self.mca_perfusion = 1.0
self.aca_perfusion = 1.0
self.pca_perfusion = 1.0
class EndocrineVascularSystem:
def __init__(self):
self.pineal = PinealCore()
self.vascular = VascularPerfusionEngine()
def sync_system(self, hour: int) -> dict:
self.pineal.update_circadian_state(hour)
self.vascular.adjust_arterial_flows(self.pineal)
return {
"mode": self.pineal.mode,
"melatonin": self.pineal.melatonin_level,
"mca_language_flow": self.vascular.mca_perfusion,
"pca_memory_flow": self.vascular.pca_perfusion
}
