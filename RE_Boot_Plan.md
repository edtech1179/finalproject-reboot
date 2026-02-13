# Re:Boot Project Plan

## 1. Overview
**Re:Boot** is an AI-augmented educational platform designed to improve course completion rates and transform learning failures into assets. It shifts the focus from "Content" to "Completion" and ensures "Every Step Counts."

### Core Philosophy
-   **Content → Completion**: Focus on finishing the course.
-   **Invisible Gap**: Bridging the gap between instruction and understanding.
-   **No "All or Nothing"**: Partial completion is recognized as a valid achievement ("Skill Block").

---

## 2. Core Features (Solutions)

### 2.1. Immersive AI Study Assistant
*   **Real-time AI Notes**: Automatically transcribes (STT) and summarizes lectures in real-time. Removes filler words and focuses on key concepts.
*   **Context-Aware AI Tutor**: An AI chatbot that understands the current lecture context. It can answer questions by linking current topics to previous ones (e.g., "How is this different from React which we learned yesterday?").
*   **IP Protection**: Original voice data is not preserved; only the processed/summarized notes are kept.

### 2.2. Data-Driven Dynamic Re-routing
*   **Dynamic Curriculum**: Abandon static schedules.
*   **Compressed Fast Track**: If a student falls behind (e.g., misses 3 days), the system suggests a condensed path to catch up and meet the goals within the remaining time.

### 2.3. Assetization of Learning Experience (Skill Blocks)
*   **Skill Blocks**: Verified achievements of specific modules (e.g., "Python Basics Mastered").
*   **Dual Output Portfolio**:
    *   **Job Seeker Mode**: Generates a data-backed portfolio proving competencies.
    *   **Entrepreneur Mode**: Generates a technical specification and MVP plan based on learned skills.

---

## 3. Technical Stack

### Frontend
-   **Framework**: Vue.js 3
-   **Design**: Glassmorphism UI (for immersion)

### Backend
-   **Framework**: Django REST Framework (DRF)
-   **Architecture**: Scalable and stable for high traffic.

### AI Engine
-   **STT**: OpenAI Whisper
-   **LLM**: GPT-4o
-   **Technique**: RAG (Retrieval-Augmented Generation) for accurate, hallucination-free answers.

### Database
-   **DB**: PostgreSQL
-   **Vector Search**: pgvector (for fast retrieval of relevant lecture content).

---

## 4. User Scenarios (Demo Flow)

1.  **Classroom (Immersion)**:
    -   Student clicks "Start Class".
    -   Real-time notes are generated.
    -   Distractions filtered out.
2.  **Tutoring (Personalization)**:
    -   Student asks context-specific questions.
    -   AI Tutor answers using RAG.
    -   Daily Quiz for verification.
3.  **Management (Re-routing & Assetization)**:
    -   System detects falling behind → Alerts "Route Re-calculation".
    -   Student accepts "Compressed Course".
    -   Skill Blocks accumulate into a Portfolio or MVP Plan.

---

## 5. Value Proposition
-   **B2B/B2G**: Reduced dropout rates, efficient operation.
-   **B2C**: "Fail-safe" career transition. Psychological safety ("It's okay to take a break").
-   **Social**: Creating a healthy education ecosystem where effort is never wasted.
