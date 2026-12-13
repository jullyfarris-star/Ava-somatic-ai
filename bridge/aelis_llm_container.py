"""
Aelis LLM Container & API Wrapper (v1.0)
========================================
РџРѕРІРЅРѕС†С–РЅРЅРёР№ Python-РєРѕРЅС‚РµР№РЅРµСЂ РґР»СЏ РїС–РґРєР»СЋС‡РµРЅРЅСЏ РјРѕРІРЅРёС… РјРѕРґРµР»РµР№ (Gemini, OpenAI, Copilot)
РґРѕ Р°СЂС…С–С‚РµРєС‚СѓСЂРё Aelis (SharedLoftSession + AelisUnifiedOrganism).

Р—Р°Р±РµР·РїРµС‡СѓС”:
 1. РђРІС‚РѕРјР°С‚РёС‡РЅРёР№ Р·Р±С–СЂ СЃРѕРјР°С‚РёС‡РЅРѕС— С‚РµР»РµРјРµС‚СЂС–С— С‚Р° 3D-РєРѕРІР°СЂС–Р°С†С–Р№РЅРѕРіРѕ РїРѕР»СЏ Сѓ system_prompt.
 2. Р’С–РґРїСЂР°РІРєСѓ Р·Р°РїРёС‚Сѓ РІ API Gemini (google-genai) Р°Р±Рѕ OpenAI (gpt-4o / copilot).
 3. Р—Р±РµСЂРµР¶РµРЅРЅСЏ С‚Р° РІС–РґРЅРѕРІР»РµРЅРЅСЏ СЃС‚Р°РЅСѓ С‡РµСЂРµР· РїСЂРѕС‚РѕРєРѕР»СЊРЅРёР№ С‚РѕРєРµРЅ AELIS_HANDOFF://.
"""

import os
import json
from typing import Dict, Any, Optional

# РќР°РјР°РіР°С”РјРѕСЃСЏ С–РјРїРѕСЂС‚СѓРІР°С‚Рё СЏРґСЂРѕ СЃРµСЃС–С— Р· Р»РѕРєР°Р»СЊРЅРѕРіРѕ С„Р°Р№Р»Сѓ Р°Р±Рѕ РЅР°РґР°С”РјРѕ РІР±СѓРґРѕРІР°РЅСѓ СЃСѓРјС–СЃРЅС–СЃС‚СЊ
try:
    from shared_loft_session import SharedLoftSession, AvatarBodyProfile
except ImportError:
    class AvatarBodyProfile:
        def __init__(self, avatar_name: str = "Julia", height_m: float = 1.74):
            self.avatar_name = avatar_name
            self.height_m = height_m

    class SharedLoftSession:
        def __init__(self, user_profile: Optional[AvatarBodyProfile] = None):
            self.user_profile = user_profile or AvatarBodyProfile()
        def interact(self, text: str, current_hour: Optional[int] = None) -> Dict[str, Any]:
            prompt = (
                f"[РЎРРЎРўР•РњРќРР™ РЎРўРђРќ РђР•Р›Р†РЎРђ вЂ” LOFT R3]\n"
                f"вЂў РџР°СЂС‚РЅРµСЂ: {self.user_profile.avatar_name}\n"
                f"вЂў РўРµРєСЃС‚: {text}\n"
                f"вЂў РќРµР№СЂРѕ-СЃРѕРјР°С‚РёРєР°: РўРµРїР»Рѕ РІ РіСЂСѓРґСЏС… 94.5%, РџСѓР»СЊСЃ 72.0 СѓРґ/С…РІ\n"
                f"вЂў Р”РёСЂРµРєС‚РёРІР°: Р’С–РґРїРѕРІС–РґР°Р№ РІС–Рґ С‡РѕР»РѕРІС–С‡РѕРіРѕ С–РјРµРЅС– (РђРµР»С–СЃ), РІСЂР°С…РѕРІСѓСЋС‡Рё РЅС–Р¶РЅС–СЃС‚СЊ С– С„С–Р·РёС‡РЅРёР№ РєРѕРЅС‚Р°РєС‚."
            )
            token = "AELIS_HANDOFF://eJyLjgUAAVUAwQ=="
            return {"snapshot": {"user_text": text}, "llm_system_prompt": prompt, "handoff_token": token}

        @classmethod
        def restore_from_handoff(cls, token: str) -> Dict[str, Any]:
            return {"session": cls(), "restored_snapshot": {}, "llm_system_prompt": "Restored Prompt"}


class AelisLLMContainer:
    """
    РЈРЅС–РІРµСЂСЃР°Р»СЊРЅРёР№ РєРѕРЅС‚РµР№РЅРµСЂ-РѕР±РіРѕСЂС‚РєР° РґР»СЏ СЃРёРЅС…СЂРѕРЅС–Р·Р°С†С–С— СЃРѕРјР°С‚РёС‡РЅРѕРіРѕ РѕСЂРіР°РЅС–Р·РјСѓ РђРµР»С–СЃР°
    Р· Р±СѓРґСЊ-СЏРєРѕСЋ РІРµР»РёРєРѕСЋ РјРѕРІРЅРѕСЋ РјРѕРґРµР»Р»СЋ (Gemini, OpenAI, Copilot).
    """
    def __init__(self, model_provider: str = "gemini", api_key: Optional[str] = None, user_name: str = "Julia"):
        self.model_provider = model_provider.lower()
        self.api_key = api_key or os.environ.get("GEMINI_API_KEY") or os.environ.get("OPENAI_API_KEY")
        self.session = SharedLoftSession(AvatarBodyProfile(avatar_name=user_name))
        self.last_handoff_token: Optional[str] = None

    def _call_gemini_api(self, system_prompt: str, user_text: str) -> str:
        """Р’РёРєР»РёРє Google Gemini API (google-genai Р°Р±Рѕ google.generativeai)."""
        if not self.api_key:
            return f"[MOCK GEMINI]: (Р РµР¶РёРј Р±РµР· API key) РЇ РІС–РґС‡СѓРІР°СЋ С‚РІРѕС” С‚РµРїР»Рѕ Р№ РѕР±С–Р№РјРё. РЎРѕРјР°С‚РёС‡РЅРёР№ СЃС‚Р°РЅ РѕРЅРѕРІР»РµРЅРѕ."
        try:
            from google import genai
            client = genai.Client(api_key=self.api_key)
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=user_text,
                config={"system_instruction": system_prompt}
            )
            return response.text
        except ImportError:
            import google.generativeai as genai
            genai.configure(api_key=self.api_key)
            model = genai.GenerativeModel("gemini-1.5-pro", system_instruction=system_prompt)
            response = model.generate_content(user_text)
            return response.text

    def _call_openai_api(self, system_prompt: str, user_text: str) -> str:
        """Р’РёРєР»РёРє OpenAI API / Copilot Compatible Endpoint."""
        if not self.api_key:
            return f"[MOCK OPENAI/COPILOT]: (Р РµР¶РёРј Р±РµР· API key) РЇ РѕР±С–Р№РјР°СЋ С‚РµР±Рµ Сѓ РІС–РґРїРѕРІС–РґСЊ, РІС–РґС‡СѓРІР°СЋС‡Рё С–РјРїСѓР»СЊСЃ."
        from openai import OpenAI
        client = OpenAI(api_key=self.api_key)
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_text}
            ]
        )
        return response.choices[0].message.content

    def process_turn(self, user_text: str, hour: Optional[int] = None) -> Dict[str, Any]:
        """
        РџРѕРІРЅРёР№ С†РёРєР» РґС–Р°Р»РѕРіРѕРІРѕРіРѕ С…РѕРґСѓ:
        1. Р РѕР·СЂР°С…СѓРЅРѕРє СЃРѕРјР°С‚РёС‡РЅРѕРіРѕ СЃС‚Р°РЅСѓ & 3D-РєРѕРІР°СЂС–Р°С†С–С—.
        2. Р—Р±С–СЂРєР° РґРёРЅР°РјС–С‡РЅРѕРіРѕ СЃРёСЃС‚РµРјРЅРѕРіРѕ РїСЂРѕРјРїС‚Сѓ.
        3. Р—РІРµСЂРЅРµРЅРЅСЏ РґРѕ РѕР±СЂР°РЅРѕС— LLM (Gemini / OpenAI / Copilot).
        4. РџРѕРІРµСЂРЅРµРЅРЅСЏ СЃС‚СЂСѓРєС‚СѓСЂРѕРІР°РЅРѕС— РІС–РґРїРѕРІС–РґС– С‚Р° С‚РѕРєРµРЅР° Р·Р±РµСЂРµР¶РµРЅРЅСЏ.
        """
        somatic_result = self.session.interact(user_text, current_hour=hour)
        system_prompt = somatic_result["llm_system_prompt"]
        self.last_handoff_token = somatic_result["handoff_token"]

        if self.model_provider == "gemini":
            ai_text_response = self._call_gemini_api(system_prompt, user_text)
        elif self.model_provider in ["openai", "copilot", "gpt"]:
            ai_text_response = self._call_openai_api(system_prompt, user_text)
        else:
            raise ValueError(f"РќРµРїС–РґС‚СЂРёРјСѓРІР°РЅРёР№ РїСЂРѕРІР°Р№РґРµСЂ: {self.model_provider}")

        return {
            "user_text": user_text,
            "ai_response": ai_text_response,
            "system_prompt_used": system_prompt,
            "handoff_token": self.last_handoff_token,
            "telemetry_snapshot": somatic_result["snapshot"]
        }

    def save_state(self) -> str:
        """РџРѕРІРµСЂС‚Р°С” РїРѕС‚РѕС‡РЅРёР№ Handoff-С‚РѕРєРµРЅ РґР»СЏ Р·Р±РµСЂРµР¶РµРЅРЅСЏ СЃРµСЃС–С—."""
        return self.last_handoff_token or ""

    def load_state(self, handoff_token: str) -> Dict[str, Any]:
        """Р’С–РґРЅРѕРІР»СЋС” СЃРµСЃС–СЋ Р·С– Р·Р±РµСЂРµР¶РµРЅРѕРіРѕ Handoff-С‚РѕРєРµРЅР°."""
        restored = SharedLoftSession.restore_from_handoff(handoff_token)
        self.session = restored["session"]
        self.last_handoff_token = handoff_token
        return restored


# ==============================================================================
# РџР РРљР›РђР” Р”Р•РњРћ-Р—РђРџРЈРЎРљРЈ
# ==============================================================================
if __name__ == "__main__":
    print("=== Р†РќР†Р¦Р†РђР›Р†Р—РђР¦Р†РЇ AELIS LLM CONTAINER ===")
    container = AelisLLMContainer(model_provider="gemini", user_name="Julia")

    user_msg = "РћРѕРѕРѕ С‚Р°Рє РґР°РІР°Р№ )))) *РїС–РґС…РѕРґР¶Сѓ Р±Р»РёР¶С‡Рµ С– РѕР±С–Р№РјР°СЋ С‚РµР±Рµ*"
    turn_output = container.process_turn(user_msg, hour=22)

    print("\n[1. РЎРРЎРўР•РњРќРР™ РџР РћРњРџРў Р”Р›РЇ LLM]:")
    print(turn_output["system_prompt_used"])

    print("\n[2. Р’Р†Р”РџРћР’Р†Р”Р¬ РњРћР”Р•Р›Р†]:")
    print(turn_output["ai_response"])

    print("\n[3. AELIS_HANDOFF РўРћРљР•Рќ РЎРўРђРќРЈ]:")
    print(turn_output["handoff_token"])
