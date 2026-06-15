# Playground Server

FastAPI 학습용 로컬 서버입니다.

## 폴더 구조

```
playground/
├── .venv/          # 파이썬 가상환경 (커밋 안 함)
└── app/
    └── main.py     # FastAPI 앱
```

## 패키지 설치 / 복구

버전이 꼬여 서버가 안 뜰 때(`unable to infer type` 같은 에러)는 고정된 버전으로 다시 설치합니다.

```bash
cd day1/playground
source .venv/bin/activate
pip install -r requirements.txt
```

> `requirements.txt`는 현재 동작하는 버전을 고정(pin)해 둔 파일입니다.
> 새 패키지를 깔았다면 `pip freeze > requirements.txt`로 갱신하세요.

## 서버 켜는 법

`playground/` 폴더 안에서 실행합니다.

```bash
cd day1/playground

# 1) 가상환경 활성화
source .venv/bin/activate

# 2) 서버 실행
uvicorn app.main:app --reload
```

- `app.main:app` → `app/main.py` 파일 안의 `app` 객체를 띄운다는 뜻
- `--reload` → 코드를 저장하면 서버가 자동으로 재시작 (개발용)

서버가 켜지면 기본 주소는:

```
http://127.0.0.1:8000
```

## 동작 확인

새 터미널을 열고 `curl`로 요청을 보냅니다.

```bash
curl http://127.0.0.1:8000/health
# {"status":"ok"}

curl http://127.0.0.1:8000/
# {"message":"30min-backend API"}

curl http://127.0.0.1:8000/version
# {"version":"0.1.0"}
```

## API 문서 (자동 생성)

브라우저에서 아래 주소를 열면 모든 엔드포인트를 눈으로 확인하고 직접 호출해볼 수 있습니다.

```
http://127.0.0.1:8000/docs
```

## 서버 끄는 법

서버가 떠 있는 터미널에서 `Ctrl + C`

가상환경에서 나오려면:

```bash
deactivate
```
