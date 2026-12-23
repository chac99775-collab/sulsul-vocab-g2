# 초2 핵심 어휘 60일 완성 · 복습 퀴즈

초등 2학년 핵심 어휘 60일(300개 항목 · 본문 375개 + 비슷 배지 50개)을 복습하는 웹 퀴즈입니다.
하루 5항목 플래시카드(뜻 · 예문 · 비슷/반대 배지)와
초2 전용 **3지선다(①②③) 2문항 + O/X 1문항**(총 180문항) 퀴즈, 오답 노트,
틀린 문제만 다시 풀기, 처음부터 다시 풀기(확인 모달)를 담고 있습니다.

- 배포 예정 주소: https://chac99775-collab.github.io/sulsul-vocab-g2/
  (2026-12-23 기준 `chac99775-collab/sulsul-vocab-g2` 저장소는 아직 없어 로컬 빌드·검증만 완료)
- 학습 기록은 브라우저 `localStorage`의 `sulsul_vocab_g2_state_v1` 키 하나에만 저장됩니다.
  (같은 github.io 주소에 다른 학년 페이지가 올라가도 기록이 섞이지 않습니다.)
- 만든 곳: 엄마표 학습 자료실 · 술술 풀리는 한자
- 빌드: `web_vocab_g2/build_web.py`가 `web_src.html` + `vocab_book_g2/book_data.py`(3지선다)로 `index.html`을 만듭니다.
- 홈 하단의 `📖 인쇄용 84쪽 PDF 교재 보러 가기` 버튼은 `build_web.py`의 `BOOK_URL`(현재 https://blog.naver.com/narcoticsh)로 연결됩니다.
- 테스트: `python3 test_web.py` (Playwright · Chromium, 128개 항목 통과, `test_result.txt` 저장)
  - 이 환경에서는 `LD_LIBRARY_PATH=/workspace/.tmp/sysroot/usr/lib/x86_64-linux-gnu`를 앞에 붙여 실행합니다.
