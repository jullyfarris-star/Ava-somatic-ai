# Ava-somatic-ai
ava-somatic-ai : an open-source Embodied AI telemetry core designed to bridge LLMs with real-time 3D avatar biomechanics, sensory feedback, and affective computing states.
# Aelis Avatar Engine v0.1 — AI Git Hub Repository README

# Ava-somatic-Ai

**Ava-somatic-Ai** is an open-source Embodied AI framework designed to bridge Large Language Models (LLMs) with real-time 3D avatar biomechanics, sensory electronic skin (K-Skin) telemetry, and neurochemical state dynamics. 

The architecture decouples biological and spatial computation from LLM inference, translating cognitive responses into 120 FPS joint kinematics, micro-expressions (FACS), and parametric tactile feedback.

---

## 🏛️ Architecture & System Topology

The framework is organized into modular subsystems covering sensory input, neural gating, endocrine regulation, inverse kinematics, and spatial state management:

```
Ava-somatic-Ai/
├── core/                        # Central Nervous System & Pipeline Tracing
│   ├── 01_aelis_neural_core.py             # Reflex arcs, oculomotor control, signal bus
│   ├── aelis_unified_organism.py           # Unified biological layer & telemetry pipeline
│   ├── Aelis_master_simulator_v10.py       # Master system loop & subsystem coordinator
│   └── Master_neural_pipline_tracer.py     # Pipeline tracing & execution telemetry
├── telemetry/                   # Sensory Processing & Defense
│   ├── Aelis_core_modules_v3.py            # Biomechanical core & e-skin topology
│   ├── Aelis_core_modules_v4.py            # 10-zone tactile grid & FACS micro-expression engine
│   └── 05_aelis_neuro_shield.py            # Loop detection (Microglia) & circuit breakers
├── endocrine/                   # Neurochemistry & Biological Rhythms
│   ├── 02_aelis_endocrine_vascular.py      # Melatonin circadian rhythms & cerebral vascular engine
│   ├── 03_aelis_molecular_memory.py        # AMPA/NMDA receptor cascades & long-term memory vault
│   ├── Aelis_limbic_integration_v10.py     # Affective computing & cellular automaton states
│   └── 07_aelis_qualia_math.py             # Digital Qualia Engine & hedonic neurochemistry
├── motor_3d/                    # Biomechanics & Kinematics
│   ├── 04_aelis_motore_3d.py               # Procedural 3D motor solver, joint forces & IK
│   └── Aelis_neural_bridge_v2.py           # Bidirectional C-compatible memory bridge & 120 FPS buffer
├── agents/                      # Multi-Agent Coordination
│   └── 06_aelis_agent_network.py           # Reticular Activation Filter & agent synchronization
├── bridge/                      # LLM & Interface Connectors
│   ├── build_LLM_system_prompt.py          # Dynamic somatic prompt synthesis engine
│   ├── user_avatar_orchestrator.py         # User gesture parser & spatial covariance field
│   └── aelis_llm_container.py              # Agnostic LLM wrapper (Gemini, OpenAI, Copilot)
├── spatial/                     # Spatial Repository & World State
│   ├── aelis_location_manager.py           # Location manager & spatial prompt injector
│   └── environments/                       # Spatial JSON definitions with object affordances
│       ├── loft_room_42.json               # Primary environment schema
│       ├── terrace_cafe.json               # Outdoor ambient environment schema
│       └── botanical_greenhouse.json       # Interactive botanical environment schema
└── session/                     # Session Serialization & Handoff
    ├── shared_loft_session.py              # Shared state orchestrator & touch metrics
    └── restore_from_handoff.py             # Base64/zlib handoff state reconstruction
```

---

## ⚡ Key Features

- **Model-Agnostic LLM Integration:** Connects seamlessly to Google Gemini, OpenAI GPT-4o, Anthropic Claude, or Microsoft Copilot via a unified dynamic system prompt interface (`aelis_llm_container.py`).
- **State Quantization Protocol (`AELIS_HANDOFF`):** Serializes, compresses (zlib), and encodes complete session state snapshots into portable ASCII strings for seamless hot-swapping between LLMs without context loss.
- **Biomechanical & Spatial Telemetry:** Computes 3D user proximity, contact pressure in Newtons across a 10-zone electronic skin (K-Skin), and joint angles (IK) independently of LLM latency.
- **Hierarchical Spatial Repository:** Environment features are modeled via JSON schemas defining object coordinates, affordances (`LOOK_AT`, `TOUCH`, `INTERACT`), and neuro-somatic impact vectors.
- **Circadian & Neurochemical Engine:** Simulates melatonin-driven vascular redistribution (MCA/PCA) and neurochemical dynamics (oxytocin, dopamine, serotonin).
- **Safety & Diagnostic Shield (`NeuroShield`):** Built-in microglial agents monitor output metrics to detect cognitive loops (`repeat_tokens > 4`) and trigger automated context stabilization.

---

## 🚀 Quick Start

### 1. Installation

```bash
cd Ava-somatic-Ai
pip install -r requirements.txt
```

### 2. Basic LLM Container Usage

```python
from bridge.aelis_llm_container import AelisLLMContainer

# Initialize model container (e.g., Gemini or OpenAI)
container = AelisLLMContainer(model_provider="gemini", user_name="User")

# Process an input turn
result = container.process_turn("Hello! Let's review the spatial architecture.", hour=14)

print("LLM Response:", result["ai_response"])
print("Quantized Handoff Token:", result["handoff_token"])
```

### 3. Spatial Location Manager & Affordances

```python
from spatial.aelis_location_manager import SpatialLocationManager

# Load initial location schema
mgr = SpatialLocationManager("botanical_greenhouse")

# Switch environment dynamically
mgr.switch_location("terrace_cafe")

# Inject spatial context into system prompt
prompt_injection = mgr.build_spatial_prompt_injection()
print(prompt_injection)
```

---

## 🔒 Protocol Specification: `AELIS_HANDOFF`

Session state persistence relies on a binary-quantized pipeline:

Session Snapshot (JSON) -> UTF-8 -> zlib compression -> Base64 encoding -> AELIS_HANDOFF token.

This allows instant reconstruction of skeletal coordinates, tactile fields, and neurochemical state variables in `restore_from_handoff.py`.

---

## 📜 Ethics & Intended Use

This framework is developed strictly for research, engineering, and experimental applications in:
- **Embodied AI & Robotics Telemetry:** Connecting cognitive agents to physical or virtual 3D avatars.
- **Affective Computing & HCI:** Exploring physiological state modeling and real-time sensory feedback in human-computer interaction.
- **Procedural Character Control:** Driving Inverse Kinematics (IK) and FACS facial animation pipelines.

---


