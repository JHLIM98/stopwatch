# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 프로젝트 개요

C++ 백엔드 + Python 프론트엔드로 구성된 스톱워치 앱.
C++는 공유 라이브러리(`.so`)로 빌드되고, Python이 `ctypes`로 호출한다.
프론트엔드는 CLI 기반으로, `curses`를 이용해 터미널에 시간을 표시한다. 원격 접속 환경에서도 동작한다.

## 빌드

```bash
cd backend
mkdir -p build && cd build
cmake .. && make
```

`backend/build/libstopwatch.so` 가 생성된다.

## 실행

```bash
cd frontend
python3 app.py
```

`app.py`는 `../backend/build/libstopwatch.so` 경로로 라이브러리를 로드한다. 빌드 없이 실행하면 ctypes 로드 오류가 발생한다.

## C API

`extern "C"` 로 노출되는 함수:

```c
void start();
void stop();
void reset();
long long get_elapsed_ms();
```

## 아키텍처

- `backend/stopwatch.h` / `backend/stopwatch.cpp` — `std::chrono` 기반 타이밍 로직. 내부적으로 `start_time` 과 `running` 상태를 유지하며 `get_elapsed_ms()`는 실행 중일 때도 현재 경과 시간을 반환한다.
- `frontend/app.py` — CLI 스톱워치. `curses`로 터미널 UI를 구성하고 `ctypes.CDLL`로 `libstopwatch.so`를 로드. 키보드 입력으로 제어: `s` 시작/정지, `r` 리셋, `q` 종료.
- `backend/CMakeLists.txt` — 백엔드를 `libstopwatch` shared library로 빌드.
