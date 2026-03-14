# Gabriel - AI 개인 비서

## 프로젝트 개요
Gabriel은 뉴스 요약, 주식 현황, 일정 관리 등을 제공하는 AI 개인 비서 서비스입니다.

## 기술 스택
- **Language**: Python 3.12+
- **Framework**: FastAPI
- **AI**: Claude API (Anthropic SDK)
- **Database**: SQLite (초기) → PostgreSQL (확장 시)
- **Task Queue**: 추후 필요 시 Celery
- **패키지 관리**: uv

## 핵심 기능
1. **뉴스 요약** - 주요 뉴스를 수집하고 AI로 요약
2. **주식 현황** - 실시간 주식 데이터 조회 및 요약 리포트
3. **일정 관리** - 일정 등록/조회/알림
4. **문서 요약** - 문서를 업로드하면 핵심 내용 요약
5. **챗봇** - 자연어 대화 인터페이스

## 프로젝트 구조
```
gabriel/
├── app/
│   ├── main.py              # FastAPI 앱 엔트리포인트
│   ├── config.py             # 설정 관리
│   ├── api/
│   │   └── routes/           # API 라우터
│   ├── services/             # 비즈니스 로직
│   ├── models/               # 데이터 모델
│   └── utils/                # 유틸리티
├── tests/
├── .env                      # 환경변수 (git 제외)
├── .gitignore
├── pyproject.toml
└── CLAUDE.md
```

## 개발 컨벤션
- 언어: 코드는 영어, 주석/문서는 한국어
- API 응답 형식: JSON
- 비동기(async) 우선
- 환경변수로 설정 관리 (.env)
- 테스트: pytest

## 실행 방법
```bash
# 의존성 설치
uv sync

# 개발 서버 실행
uv run fastapi dev app/main.py

# 테스트
uv run pytest
```
