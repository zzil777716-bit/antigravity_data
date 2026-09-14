"""
절륜 기준봉 & 박스권 5규칙선 계산기 (Jeolryun Box & Reference Candle Calculator)
유튜브 채널 @절륜 (https://youtu.be/JPRLDqR9Pl8 7분 35초) 차트 독해 원리 공식 구현체
"""

def calculate_jeolryun_lines(high: float, low: float) -> dict:
    """
    기준봉/박스권 최고가(High)와 최저가(Low)를 바탕으로 절륜 5규칙선 및 1순위선을 산출합니다.
    """
    if high <= low:
        raise ValueError("최고가(High)는 최저가(Low)보다 커야 합니다.")
        
    rng = high - low
    
    return {
        "천장선_100%": high,
        "돌파선_75%": low + rng * 0.75,
        "1순위선_3_68.75%": low + rng * 0.6875,
        "1순위선_2_62.50%": low + rng * 0.6250, # 핵심 세력선
        "1순위선_1_56.25%": low + rng * 0.5625,
        "평가선_50%": (high + low) / 2.0,      # 최우선 매수 타점
        "적정가선_25%": low + rng * 0.25,
        "바닥선_0%": low,
        "변동폭_Range": rng
    }

def print_jeolryun_report(name: str, high: float, low: float):
    res = calculate_jeolryun_lines(high, low)
    print("\n" + "=" * 65)
    print(f"📊 [절륜 차트 독해 리포트] {name}")
    print(f"• 고가(천장): {high:,.0f}원 | 저가(바닥): {low:,.0f}원 | 변동폭: {res['변동폭_Range']:,.0f}원")
    print("=" * 65)
    print(f"🔴 [100% 천장선]  : {res['천장선_100%']:>10,.0f}원 (기존 박스 전고점 / 전량 익절선)")
    print(f"🟠 [ 75% 돌파선]  : {res['돌파선_75%']:>10,.0f}원 (매물 진공 가속 구간 / 1차 50% 분할 익절)")
    print(f"🔹 [68.75% 순위선③]: {res['1순위선_3_68.75%']:>10,.0f}원 (급등주 얕은 1차 지지선)")
    print(f"🔹 [62.50% 순위선②]: {res['1순위선_2_62.50%']:>10,.0f}원 (대형주/주도주 핵심 세력 반등선)")
    print(f"🔹 [56.25% 순위선①]: {res['1순위선_1_56.25%']:>10,.0f}원 (평가선 진입 직전 숨고르기)")
    print(f"⭐ [ 50% 평가선]  : {res['평가선_50%']:>10,.0f}원 ★ 최우선 진성 매수 타점 (싸다의 기준)")
    print(f"🟢 [ 25% 적정가]  : {res['적정가선_25%']:>10,.0f}원 (패닉셀 시 2차 분할 매수선)")
    print(f"🔵 [  0% 바닥선]  : {res['바닥선_0%']:>10,.0f}원 (절대 손절선)")
    print("=" * 65)

if __name__ == "__main__":
    # 영상 7분 35초 원본 검증 (두산퓨얼셀)
    print_jeolryun_report("두산퓨얼셀 (영상 7분 35초 원본)", 46300, 25400)
    # 절륜 빈출 종목 검증 (흥구석유)
    print_jeolryun_report("흥구석유 (절륜 채널 주도주)", 15710, 9600)
    # 주도 대형주 검증 (삼성전자)
    print_jeolryun_report("삼성전자 (우량주 회귀 지지)", 169400, 136800)
