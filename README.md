# test1

Python 기반 MVC(Model-Controller-View) 스켈레톤 구조를 검증하는 PoC(Proof of Concept) 레포지토리입니다.
도서 대출/반납 기능을 예제 도메인으로 삼아, Model / Controller / View 패키지 간 역할 분리를 확인합니다.

## 구조

```
model/        도메인 모델 (Book, Library) - 데이터와 비즈니스 로직, JSON 파일 저장/로드
controller/   Model과 View를 연결하는 흐름 제어 (LibraryController)
view/         사용자 입출력 담당 (LibraryView)
data/         JSON 데이터 파일 (books.json)
tests/        pytest 기반 테스트 코드
main.py       진입점
```

## 실행

```
python main.py
```

## 테스트

```
python -m pip install pytest
python -m pytest
```
