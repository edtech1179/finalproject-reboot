# Re:Boot 개발 로그

## 2026-02-11 (프로젝트 착수)

### 1. 기획 및 설계
- **기획 분석**: `기획문서.txt` (발표 스크립트)를 분석하여 핵심 기능 및 기술 스택 확정.
- **프로젝트 기획서 작성**: `/Users/kimhyejin/RE_Boot/RE_Boot_Plan.md` 생성.
    - 핵심 솔루션: AI 학습 비서(STT/RAG), 다이내믹 리라우팅, 스킬 블록(포트폴리오).
    - 기술 스택: Frontend(Vue.js), Backend(Django), AI(Whisper+GPT-4o), DB(PostgreSQL).
- **구현 계획 수립**: `implementation_plan.md` 작성 및 승인 완료.

### 4. 데이터베이스 구축 (2026-02-11)
- **Postgres.app 설치**:
    - 시스템 권한 문제로 `/Applications` 대신 프로젝트 폴더 `/Users/kimhyejin/RE_Boot/Postgres.app`에 설치.
    - 버전: 2.9.2 (PostgreSQL 18 포함).
- **로컬 DB 초기화**:
    - 데이터 폴더: `backend/postgres_data` (프로젝트 내장).
    - 사용자: `reboot_user` (superuser).
    - DB명: `reboot_db`.
    - 확장 기능: `pgvector` 활성화 완료.
- **Django 연동**:
    - `settings.py`에 DB 접속 정보 설정 완료.
    - 초기 마이그레이션 (`auth`, `admin` 등) 적용 완료.

### 5. Backend 개발 완료 (2026-02-11 ~ 2026-02-12)
- **User Authentication**: JWT 기반 인증 구현 (`users` 앱).
- **AI Engine Integration**:
    - `ai_tutor` 앱 구현: OpenAI GPT-4o 연동 및 RAG (Retrieval-Augmented Generation) 로직 구현.
    - `pgvector`를 활용한 임베딩 검색 기능 구현.
- **Curriculum & Dynamic Re-routing**:
    - 학습 성취도에 따른 커리큘럼 자동 생성 및 재설정 로직 구현 (`curriculum` 앱).
- **Skill Block System**:
    - 강의 완강 시 스킬 블록 획득 로직 구현 (`portfolio` 앱).

### 6. Frontend 개발 완료 (2026-02-12)
- **Glassmorphism UI**: Tailwind CSS 기반의 다크 모드/글래스모피즘 디자인 시스템 구축.
- **Core Views Implementation**:
    - **Dashboard**: 학습 현황, AI 튜터, 스킬 블록 요약 카드 구현.
    - **Lecture View**: 비디오 플레이어 및 실시간 AI 노트 기능 구현.
    - **Portfolio View**: 획득한 스킬 블록 시각화 카드 구현.
- **Career Mode**:
    - **Resume Builder**: AI 기반 이력서 자동 생성 기능 구현.
    - **Startup Generator**: 창업 아이템 분석 및 Tech Stack 제안 기능 구현.
    - **Mock Interview**: 페르소나 기반 AI 모의 면접 채팅 구현.

## 2026-02-13 (피드백 반영 및 고도화)

### 1. Skill Block 고도화
- **Search & Sort**: 스킬 블록 검색 및 정렬(날짜순, 이름순) 기능 추가.
- **Direct Link**: 스킬 카드에서 관련 강의(`Review Lecture`)로 바로 이동하는 기능 구현.
    - Backend: `GetCurriculumItemByLectureView` API 추가로 강의 ID를 통한 커리큘럼 아이템 조회 지원.

### 2. Lecture Notes 기능 개선
- **User Memo**: `CurriculumItem` 모델에 `user_memo` 필드 추가하여 사용자별 메모 저장 기능 구현.
- **PDF Export**: `html2pdf.js`를 도입하여 강의 요약 및 사용자 메모를 PDF로 다운로드하는 기능 구현.

### 3. 출석 체크 (Attendance) 시스템
- **Backend**: `Attendance` 모델 생성 및 일일 출석 체크 API (`/users/attendance/`) 구현.
- **Frontend**: 대시보드 진입 시 자동 출석 체크 및 잔디 심기(Heatmap) 스타일의 시각화 위젯 구현.

### 4. Admin Dashboard 구축
- **API**: 관리자 전용 통계 API (`/users/admin/stats/`) 구현.
    - 주간 출석 현황, 퀴즈 응시 횟수, 평균 점수, 합격률 집계.
- **UI**: 차트와 요약 카드를 포함한 Admin Dashboard (`/admin/dashboard`) 페이지 구현.

### 5. AI 모의면접 평가 기준 고도화
- **Detailed Scoring**: 면접 종료 시 3가지 상세 항목에 대한 점수(1-10) 및 전문가 조언 제공.
    - Technical Depth (기술적 깊이)
    - Communication Clarity (의사소통 명확성)
    - Problem Solving (문제 해결 능력)
- **Database**: `InterviewFeedback` 모델에 `detailed_scores` JSON 필드 추가 및 데이터 저장 로직 구현.

