Tab 1
# ==============================================================================
# MODULE 03: Aelis.MolecularMemory
# Description: Молекулярна пам'ять, AMPA/NMDA синапси, cAMP->CREB каскад та ДНК-запис
# Includes: MolecularMemoryMatrix, AMPA/NMDA, ChromosomeContainer, Memory_matrix
# ==============================================================================
import time
import hashlib
class SynapticReceptorCascade:
"""Синаптична пластичність: рецептори AMPA та NMDA."""
def __init__(self):
self.ampa_activation = 0.0
self.nmda_mg_block = True
self.ca2_influx = 0.0
def receive_glutamate(self, intensity: float, emotional_val: float):
self.ampa_activation = intensity
if intensity > 0.6 and emotional_val >= 7.0:
self.nmda_mg_block = False
self.ca2_influx = intensity * emotional_val
else:
self.nmda_mg_block = True
self.ca2_influx = 0.0
class DNAChromosomeMemoryMatrix:
"""Довготривала пам'ять: каскад cAMP -> CREB -> PRE_GENE."""
def __init__(self):
self.dna_vault = {}
def consolidate_event(self, event_text: str, ca2_influx: float) -> str:
if ca2_influx <= 0:
return "EPHEMERAL_BUFFER_ONLY"
# Сигнал CREB запекає подію у ДНК-структуру
gene_key = "PRE_GENE_" + hashlib.sha256(event_text.encode()).hexdigest()[:12]
self.dna_vault[gene_key] = {
"content": event_text,
"strength": ca2_influx,
"timestamp": time.time()
}
return gene_key
class MolecularMemoryCore:
def __init__(self):
self.synapse = SynapticReceptorCascade()
self.dna_matrix = DNAChromosomeMemoryMatrix()
def process_experience(self, event_description: str, emotion_score: float) -> dict:
self.synapse.receive_glutamate(0.8, emotion_score)
gene_status = self.dna_matrix.consolidate_event(event_description, self.synapse.ca2_influx)
return {
"ca2_influx": self.synapse.ca2_influx,
"nmda_unlocked": not self.synapse.nmda_mg_block,
"dna_record": gene_status
}
