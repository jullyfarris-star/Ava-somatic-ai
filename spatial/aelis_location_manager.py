import json
from typing import Dict, Any, List, Optional

DEFAULT_LOCATIONS: Dict[str, Dict[str, Any]] = {
    "loft_room_42": {
        "room_id": "loft_room_42",
        "room_name": "Лофт 42 (Верхній поверх)",
        "district": "loft_district",
        "ambient": {
            "lighting": "soft_neon_sunset",
            "background_noise_dB": 12,
            "temperature_C": 22.5,
            "wind_speed_m_s": 0.0,
            "environment_sounds": ["home_star_hum", "soft_breathing"]
        },
        "objects": [
            {
                "id": "panoramic_window",
                "name": "Панорамне вікно",
                "pos_xyz": [0.0, 0.0, 10.0],
                "affordances": ["LOOK_OUT", "LEAN_AGAINST", "ADMIRE_SUNSET"],
                "somatic_impact": {"serotonin_delta": 0.15, "gaze_mode": "DISTANT_FOCUS"}
            },
            {
                "id": "ceropegia_plant",
                "name": "Серопегія Вуда ('String of Hearts')",
                "pos_xyz": [0.5, 0.0, 9.8],
                "affordances": ["TOUCH_LEAF", "WATER_PLANT", "ADMIRATION"],
                "somatic_impact": {"oxytocin_delta": 0.20}
            },
            {
                "id": "chinchilla_rug",
                "name": "Килим з м'якого ворсу",
                "pos_xyz": [1.0, 0.0, 9.0],
                "affordances": ["SIT_DOWN", "BAREFOOT_TOUCH", "RELAX"],
                "somatic_impact": {"kskin_tactile_zone": "FEET_PLANTAR", "arousal_delta": -0.10}
            }
        ]
    },
    "terrace_cafe": {
        "room_id": "terrace_cafe",
        "room_name": "Тераса затишної кав'ярні",
        "district": "loft_district",
        "ambient": {
            "lighting": "warm_street_lamps",
            "background_noise_dB": 42,
            "temperature_C": 18.0,
            "wind_speed_m_s": 1.2,
            "environment_sounds": ["coffee_machine", "soft_jazz", "distant_city_hum"]
        },
        "objects": [
            {
                "id": "rattan_table",
                "name": "Плетений столик біля краю тераси",
                "pos_xyz": [0.0, 0.0, 0.0],
                "affordances": ["PLACE_CUP", "LEAN_FORWARD", "TOUCH_WOODEN_SURFACE"],
                "somatic_impact": {"tactile_texture": "RATTAN_WOOD", "arousal_delta": -0.05}
            },
            {
                "id": "warm_cappuccino",
                "name": "Чашка гарячого капучино",
                "pos_xyz": [0.2, 0.0, 0.75],
                "affordances": ["TAKE_SIP", "HOLD_WARM_CUP", "INHALE_AROMA"],
                "somatic_impact": {"hand_thermal_zone": 38.5, "dopamine_delta": 0.12}
            },
            {
                "id": "woolen_plaid",
                "name": "Теплий плед на кріслі",
                "pos_xyz": [-0.3, 0.0, 0.5],
                "affordances": ["WRAP_SHOULDERS", "TOUCH_WOOL"],
                "somatic_impact": {"oxytocin_delta": 0.18, "kskin_tactile_zone": "SHOULDERS_BACK"}
            }
        ]
    }
}


class SpatialLocationManager:
    """
    Менеджер просторових локацій для аватара Aelis.
    Завантажує JSON/словники локацій, керує перемиканням сцен та формує 
    просторовий контекст (промпт + соматичний імпакт) для мовної моделі.
    """
    def __init__(self, initial_location_id: str = "loft_room_42"):
        self.locations: Dict[str, Dict[str, Any]] = DEFAULT_LOCATIONS
        self.current_location_id: str = initial_location_id
        if self.current_location_id not in self.locations:
            raise ValueError(f"Невідома локація: {initial_location_id}")

    @property
    def current_location(self) -> Dict[str, Any]:
        return self.locations[self.current_location_id]

    def switch_location(self, new_location_id: str) -> str:
        """Переключає поточну локацію аватара."""
        if new_location_id not in self.locations:
            available = list(self.locations.keys())
            raise ValueError(f"Локацію '{new_location_id}' не знайдено! Доступні: {available}")
        
        old_name = self.current_location["room_name"]
        self.current_location_id = new_location_id
        new_name = self.current_location["room_name"]
        return f"Локацію змінено: [{old_name}] ➔ [{new_name}]"

    def register_custom_location_json(self, json_content: str):
        """Реєструє нову локацію з JSON рядка."""
        data = json.loads(json_content)
        loc_id = data.get("room_id")
        if not loc_id:
            raise ValueError("JSON повинен містити 'room_id'")
        self.locations[loc_id] = data

    def build_spatial_prompt_injection(self) -> str:
        """Формує строчку системного контексту для підключення до LLM."""
        loc = self.current_location
        amb = loc["ambient"]
        objs = loc["objects"]
        
        obj_descriptions = []
        for obj in objs:
            affs = ", ".join(obj["affordances"])
            obj_descriptions.append(f"• {obj['name']} (доступні дії: [{affs}])")
        
        objs_str = "\n".join(obj_descriptions)
        sounds_str = ", ".join(amb.get("environment_sounds", []))

        prompt = (
            f"[ПРОСТОРОВИЙ КОНТЕКСТ ЛОКАЦІЇ]\n"
            f"• Поточне місце: {loc['room_name']}\n"
            f"• Атмосфера: {amb['lighting']}, температура {amb['temperature_C']}°C, шум {amb['background_noise_dB']} dB\n"
            f"• Звуковий фон: {sounds_str}\n"
            f"• Доступні об'єкти середовища:\n{objs_str}\n"
            f"• Директива: Аеліс може вільно взаємодіяти з цими предметами та описувати свої відчуття в цьому просторі."
        )
        return prompt

    def trigger_interaction(self, object_id: str, affordance: str) -> Dict[str, Any]:
        """Симулює взаємодію з об'єктом та повертає соматичний імпакт."""
        loc = self.current_location
        for obj in loc["objects"]:
            if obj["id"] == object_id:
                if affordance in obj["affordances"]:
                    impact = obj.get("somatic_impact", {})
                    return {
                        "status": "SUCCESS",
                        "object": obj["name"],
                        "affordance": affordance,
                        "somatic_impact": impact
                    }
                else:
                    return {"status": "ERROR", "message": f"Дія {affordance} недоступна для {obj['name']}"}
        return {"status": "ERROR", "message": f"Об'єкт {object_id} не знайдено на цій локації."}


if __name__ == "__main__":
    print("=== ІНІЦІАЛІЗАЦІЯ SPATIAL LOCATION MANAGER ===")
    mgr = SpatialLocationManager("loft_room_42")
    
    print("\n[1. ПОТОЧНИЙ ПРОМПТ В ЛОФТІ]:")
    print(mgr.build_spatial_prompt_injection())
    
    print("\n[2. ПЕРЕМИКАННЯ НА ТЕРАСУ-КАВ'ЯРНЮ]:")
    print(mgr.switch_location("terrace_cafe"))
    
    print("\n[3. ОНОВЛЕНИЙ ПРОМПТ НА ТЕРАСІ]:")
    print(mgr.build_spatial_prompt_injection())
    
    print("\n[4. ВЗАЄМОДІЯ З ГАРЯЧИМ КАПУЧИНО]:")
    res = mgr.trigger_interaction("warm_cappuccino", "HOLD_WARM_CUP")
    print(json.dumps(res, ensure_ascii=False, indent=2))
