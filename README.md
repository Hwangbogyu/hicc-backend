# HICC 2026 동계 프로젝트 BE 개인과제

뉴스 기사 관리 REST API 서버

## 개발 환경

- Python 3.14
- FastAPI
- Uvicorn
- SQLite

## 실행 방법

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn main:app --port 8080
```

SQLite 데이터베이스는 서버 실행 시 자동으로 생성됩니다.

## API 목록

| Method | Path | 기능 |
|---|---|---|
| GET | /api/articles | 전체 기사 조회 |
| GET | /api/articles/{id} | 특정 기사 조회 |
| POST | /api/articles | 기사 생성 |
| PUT | /api/articles/{id} | 기사 수정 |
| DELETE | /api/articles/{id} | 기사 삭제 |

API 테스트 페이지: http://localhost:8080/docs

## 테스트

서버 실행 후 별도 터미널에서 실행합니다.

```bash
python3 test_api.py
```

- 자동 검증 21개 조건 통과
- 서버 재시작 후 데이터 유지 확인

자동 검증 결과는 test_result.txt에 기록되어 있습니다.
