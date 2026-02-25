import random

# 1. OPTION DATA SET (ENUM & KOREAN NAME)
# 모든 명칭은 요청하신 대로 영어 대문자로 강조합니다.
OPTIONS_DATA = {
    "WEAPON": [
        ("ATTACKVARY", "ATTACK POWER", 50),
        ("ATTACKVARYPER", "ATTACK INCREASE(%)", 30),
        ("ATKSPEEDVARYPER", "ATTACK SPEED", 20),
        ("DAMAGEUPVARYPER", "DAMAGE INCREASE", 10),
        ("PVEDAMAGEUPVARYPER", "PVE DAMAGE UP", 25),
    ],
    "ARMOR": [
        ("DEFENSEVARY", "DEFENSE", 50),
        ("DEFENSEVARYPER", "DEFENSE INCREASE(%)", 30),
        ("MAXHPVARYPER", "MAX HP INCREASE(%)", 25),
        ("DAMAGEDOWNVARYPER", "DAMAGE REDUCTION", 10),
        ("PVEDAMAGEDOWNVARYPER", "PVE DAMAGE REDUCTION", 25),
    ],
    "ACC_OFF": [
        ("CRIVARYPER", "CRITICAL CHANCE", 20),
        ("CRIDAMAGEVARYPER", "CRITICAL DAMAGE", 20),
        ("DAMAGEUPVARYPER", "DAMAGE INCREASE", 10),
        ("SKILLCOOLDOWNACCVARY", "SKILL ACCELERATION", 25),
        ("PVPDAMAGEUPVARYPER", "PVP DAMAGE UP", 15),
    ],
    "ACC_DEF": [
        ("RECOVERYREGAINVARYPER", "POTION RECOVERY RATE", 40),
        ("SCNEGATIVERECOVERYVARY", "STATUS RESISTANCE", 20),
        ("MOVESPEEDVARYPER", "MOVE SPEED", 30),
        ("DODGEVARYPER", "DODGE", 25),
        ("PVPDAMAGEDOWNVARYPER", "PVP DAMAGE REDUCTION", 15),
    ]
}

class RefinementSim:
    def __init__(self):
        # 1, 3, 5, 7, 9 단계에서 슬롯이 열리는 로직
        self.slot_unlock_levels = [1, 3, 5, 7, 9]

    def get_open_slots(self, level):
        """강화 레벨에 따른 슬롯 개수 계산"""
        count = 0
        for lvl in self.slot_unlock_levels:
            if level >= lvl:
                count += 1
        return count

    def roll(self, eq_type, level):
        """세공(REFINEMENT) 실행 로직"""
        eq_type = eq_type.upper()
        open_slots = self.get_open_slots(level)
        
        if open_slots == 0:
            return ["ERROR: NO SLOTS OPEN. NEED ENHANCEMENT!"]

        available_options = OPTIONS_DATA.get(eq_type, [])
        if not available_options:
            return ["ERROR: INVALID EQUIPMENT TYPE!"]

        enums = [opt[0] for opt in available_options]
        weights = [opt[2] for opt in available_options]

        results = []
        for i in range(open_slots):
            # 확률(WEIGHTS) 기반 랜덤 선택
            picked = random.choices(enums, weights=weights, k=1)[0]
            results.append(f"SLOT {i+1}: {picked}")
        
        return results

# --- 여기서부터 실제로 실행되는 부분입니다 ---
if __name__ == "__main__":
    sim = RefinementSim()

    print("--- STARTING SIMULATION ---")
    
    # +9 무기 세공 결과 출력
    print("\n[RESULT: +9 WEAPON]")
    for res in sim.roll("WEAPON", 9):
        print(res)

    # +5 방어구 세공 결과 출력
    print("\n[RESULT: +5 ARMOR]")
    for res in sim.roll("ARMOR", 5):
        print(res)