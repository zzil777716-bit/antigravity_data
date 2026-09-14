# 🤖 [AI Master Instruction] ANTIGRAVITY 하이브리드 트레이딩 파이프라인 원클릭 구축 및 운영 가이드

> **이 문서는 본 저장소(antigravity_data)를 처음 내려받은 새로운 로컬 환경에서, AI 코딩 어시스턴트(Cursor, Windsurf, Claude Code, Antigravity, ChatGPT 등)가 프로젝트를 단번에 이해하고 사용자의 개입 없이 원클릭으로 완벽히 셋업·검증하도록 작성된 "AI 실행 지시문"입니다.**

---

## 📌 [AI에게 복사해서 붙여넣을 마스터 프롬프트 (Copy & Paste)]

```markdown
당신은 최고의 퀀트 트레이딩 엔지니어이자 시스템 오케스트레이터입니다.
현재 작업 디렉터리는 "ANTIGRAVITY 하이브리드 실시간 트레이딩 인텔리전스 시스템" 저장소입니다.

본 프로젝트의 목표는 사용자의 자산을 철저히 보호하면서, 고도로 검증된 퀀트 데이터와 실시간 초저지연 타점 감시, AI 게이트키퍼 심사를 통해 최고의 매매 타점을 포착하고 텔레그램으로 브리핑 및 모의투자를 자율 수행하는 것입니다.

아래 4단계 절차를 순서대로 자율 실행하여 이 로컬 환경에서 시스템을 즉시 가동 준비 상태로 만들어 주세요:

1. [환경 점검 및 패키지 설치]
   - Python 가상환경을 활성화하고 `pip install -r requirements.txt`를 실행하여 필수 라이브러리(pandas, openpyxl, requests, pydantic 등)를 설치하세요.

2. [환경 설정 파일 초기화]
   - `config/kis.env.example`을 복사하여 `config/kis.env`를 생성하세요.
   - 사용자에게 텔레그램 봇 토큰(TELEGRAM_BOT_TOKEN), 챗 ID(TELEGRAM_CHAT_ID), 한국투자증권(KIS) 모의투자 앱키 및 시크릿이 있는지 묻고, 기입하도록 안내하세요. (미입력 시에도 로컬 인텔리전스 뷰어 모드로 안전하게 100% 실행 가능함을 안내할 것)

3. [E2E 파이프라인 무결성 검증]
   - `python test_realtime_pipeline.py`를 실행하여:
     ① 전일 스크리너 가동
     ② 핫패스(Hot-Path) 0.05ms 잡음 필터링
     ③ 결정적 타점 포착 시 AI 콜드패스(뉴스 RAG + 게이트키퍼 심사) 기동
     ④ 텔레그램 브리핑 메시지 포맷팅 및 출력
     위 파이프라인이 에러 없이 완벽히 동작하는지 최종 확인하세요.

4. [일일 운영 스케줄 안내]
   - 08:10 : `python -m src.pipeline.screener` (당일 8대 타겟 스크리닝)
   - 09:00~15:20 : `python -m src.pipeline.autonomous_trader` (실시간 감시 및 모의 매매)
   - 15:30 : `python -m src.pipeline.closing_reviewer` (정규장 마감 결산 리포트)
   - 매일 위 루프가 안정적으로 작동함을 사용자에게 보고하세요.
```

---

## 🏛️ 시스템 핵심 아키텍처 개요

### 1. 2-티어 하이브리드 관제 구조
- **핫패스 (Hot-Path, <0.1ms)**:
  - 파일: `src/pipeline/hot_path.py`
  - 초당 수만 틱의 체결 잡음을 인메모리 링 버퍼(`deque(maxlen=50)`)와 Z-Score 변동성 엔진으로 0.05ms 내에 순수 메모리 연산으로 필터링.
  - 5분 쿨다운(`cooldown_seconds=300`)을 적용하여 동일 타점 중복 신호 완벽 차단.
- **콜드패스 (Cold-Path, 비동기 AI 게이트키퍼)**:
  - 파일: `src/pipeline/ai_judge.py`, `src/pipeline/intelligence_collector.py`
  - 비동기 큐(`asyncio.Queue`)를 통해 후보 이벤트를 수신한 즉시 실시간 뉴스 크롤링/RAG 엔진 가동.
  - 제미나이 4대 루브릭(체결 건전성, 테마 순도, 수급 응집도, 손익비 정합성) + 고지로 6단계 사이클을 심사하여 80점 이상 확정 타점만 필터링.

### 2. 4대 실전 퀀트 데이터 자산
- 파일: `src/pipeline/external_data_loader.py`
  1. **햄버거 최적 연료 기준치 & 승률**: 대형 주도주 150종목별 3분봉 최적 거래대금 임계치(10억~500억) 및 20MA 눌림목 승률(80%~92%).
  2. **장기이평 윗꼬리 매집봉 누적 마스터**: 112일/120일/224일선 접촉 윗꼬리 매집봉 점수(80점 이상 S급).
  3. **HTS 사용자검증 핵심요약 마스터**: S/A급 38개 주도주 테마 분류 및 시장 주도 테마 뱃지.
  4. **고지로 대순환 6단계 사이클**: 제1단계 정배열, 제6단계 골든셋업, Push & Go 상승역행 타점.

### 3. 마감 결산 및 자가진화 루프
- 파일: `src/pipeline/closing_reviewer.py`, `src/pipeline/autonomous_trader.py`
  - 매일 15:30 정규장 마감 직후 KIS 공식 종가를 대조하여 당일 타점 종목 수익률 결산.
  - 매매일지(`data/journals/journal_YYYYMMDD.json`) 저장 및 노트북LM(NotebookLM) 연계 심층 자가 복기.

---

## 🛡️ 안전 운영 원칙
- **자동 실전 주문 절대 금지**: 실전 자산의 임의 매매는 원천 차단되어 있으며, 순수 인텔리전스 관제 및 텔레그램 브리핑, 모의투자(Paper Trading) 시뮬레이션으로만 안전하게 운용됩니다.
