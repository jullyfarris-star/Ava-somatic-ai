Tab 1
@classmethod
def restore_from_handoff(cls, handoff_token: str) -> Dict[str, Any]:
"""Розпаковує рядок AELIS_HANDOFF:// назад у стан сесії та відновлює контекст."""
prefix = "AELIS_HANDOFF://"
if not handoff_token.startswith(prefix):
raise ValueError("Невірний формат токена: очікується префікс AELIS_HANDOFF://")
encoded_data = handoff_token[len(prefix):]
compressed_bytes = base64.b64decode(encoded_data.encode("ascii"))
json_str = zlib.decompress(compressed_bytes).decode("utf-8")
restored_snapshot = json.loads(json_str)
# Створюємо нову сесію з відновленим профілем та координатами
user_data = restored_snapshot["1_user_avatar"]
session = cls(AvatarBodyProfile(avatar_name=user_data["name"]))
session.user_skeleton.head_pos = list(user_data["joints_3d"]["head"])
session.user_skeleton.chest_pos = list(user_data["joints_3d"]["chest"])
session.user_skeleton.right_hand_pos = list(user_data["joints_3d"]["right_hand"])
restored_prompt = session.build_llm_system_prompt(restored_snapshot)
return {
"session": session,
"restored_snapshot": restored_snapshot,
"llm_system_prompt": restored_prompt
}
Приклад:
# Відновлення сесії зі збереженого токена
restored = SharedLoftSession.restore_from_handoff(saved_token)
session = restored["session"]
print("Відновлений стан для ШІ:")
print(restored["llm_system_prompt"])
# І одразу можна продовжувати діалог з тієї самої точки:
next_turn = session.interact("Я повернулася, продовжуємо ))))")
