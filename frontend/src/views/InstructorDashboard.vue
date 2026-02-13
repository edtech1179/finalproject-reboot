<script setup>
import { ref, onMounted } from 'vue';
import api from '../api/axios';
import { Users, BookOpen, AlertCircle, BarChart2, CheckSquare, Search } from 'lucide-vue-next';

const stats = ref(null);
const loading = ref(true);
const error = ref(null);
const activeTab = ref('overview'); // overview, students, concepts
const selectedStudent = ref(null);
const loadingStudent = ref(false);
const conceptStats = ref([]);

// Fetch Overview Data
const fetchDashboardData = async () => {
    loading.value = true;
    try {
        const response = await api.get('/users/instructor/dashboard/');
        stats.value = response.data;
        
        // Also fetch concept stats
        const conceptResponse = await api.get('/lectures/instructor/concepts/');
        conceptStats.value = conceptResponse.data;
    } catch (e) {
        console.error("Failed to fetch dashboard", e);
        error.value = "데이터를 불러오는데 실패했습니다. 강사 권한을 확인해주세요.";
    } finally {
        loading.value = false;
    }
};

// Fetch Student Detail
const openStudentDetail = async (studentId) => {
    loadingStudent.value = true;
    selectedStudent.value = null;
    try {
        const response = await api.get(`/users/instructor/student/${studentId}/`);
        selectedStudent.value = response.data;
    } catch (e) {
        alert("학생 상세 정보를 가져오는데 실패했습니다.");
    } finally {
        loadingStudent.value = false;
    }
};

onMounted(() => {
    fetchDashboardData();
});
</script>

<template>
    <div class="min-h-screen p-8 text-white">
        <header class="mb-8 flex justify-between items-center">
            <div>
                <h1 class="text-3xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-teal-400 to-blue-400">
                    강사 대시보드
                </h1>
                <p class="text-gray-400 mt-2">수업 관리 및 학생 성취도 분석</p>
            </div>
            <button @click="$router.push('/dashboard')" class="text-sm text-gray-400 hover:text-white">
                &larr; 학습 대시보드로 돌아가기
            </button>
        </header>

        <div v-if="loading" class="text-center py-20">데이터를 불러오는 중입니다...</div>
        <div v-else-if="error" class="text-center py-20 text-red-500">{{ error }}</div>

        <div v-else>
            <!-- Tabs -->
            <div class="flex gap-4 mb-6 border-b border-gray-700 pb-2">
                <button @click="activeTab = 'overview'" 
                    class="px-4 py-2 rounded-t-lg transition-colors"
                    :class="activeTab === 'overview' ? 'bg-blue-500/20 text-blue-400 border-b-2 border-blue-400' : 'text-gray-400 hover:text-white'">
                    종합 현황
                </button>
                <button @click="activeTab = 'students'" 
                    class="px-4 py-2 rounded-t-lg transition-colors"
                    :class="activeTab === 'students' ? 'bg-green-500/20 text-green-400 border-b-2 border-green-400' : 'text-gray-400 hover:text-white'">
                    학생 관리
                </button>
                <button @click="activeTab = 'concepts'" 
                    class="px-4 py-2 rounded-t-lg transition-colors"
                    :class="activeTab === 'concepts' ? 'bg-purple-500/20 text-purple-400 border-b-2 border-purple-400' : 'text-gray-400 hover:text-white'">
                    취약 개념 분석
                </button>
            </div>

            <!-- Tab: Overview -->
            <div v-if="activeTab === 'overview'" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                <!-- Course Cards -->
                <div v-for="course in stats.courses" :key="course.id" class="glass-card p-6 border-teal-500/30">
                    <h3 class="text-xl font-bold mb-2">{{ course.title }}</h3>
                    <div class="flex items-center gap-2 text-gray-400">
                        <Users class="w-4 h-4" />
                        <span>수강생 {{ course.student_count }}명</span>
                    </div>
                </div>
            </div>

            <!-- Tab: Students -->
            <div v-if="activeTab === 'students'" class="flex gap-6 h-[600px]">
                <!-- Student List -->
                <div class="w-1/3 glass-card p-4 overflow-y-auto">
                    <h3 class="text-lg font-bold mb-4 sticky top-0 bg-[#0f172a] py-2 z-10 w-full border-b border-gray-700">학생 목록</h3>
                    <ul>
                        <li v-for="student in stats.students" :key="student.id" 
                            @click="openStudentDetail(student.id)"
                            class="p-3 mb-2 rounded cursor-pointer hover:bg-gray-700/50 transition-colors flex justify-between items-center"
                            :class="selectedStudent?.student.id === student.id ? 'bg-blue-500/20 border border-blue-500/30' : 'bg-gray-800/30'">
                            <div>
                                <div class="font-bold">{{ student.nickname || student.username }}</div>
                                <div class="text-xs text-gray-500">{{ student.email }}</div>
                            </div>
                            <CheckSquare class="w-4 h-4 text-gray-600" />
                        </li>
                    </ul>
                </div>

                <!-- Student Detail Panel -->
                <div class="w-2/3 glass-card p-6 overflow-y-auto">
                    <div v-if="loadingStudent" class="text-center py-20">학생 정보를 불러오는 중...</div>
                    <div v-else-if="selectedStudent">
                        <div class="flex justify-between items-start mb-6">
                            <div>
                                <h2 class="text-2xl font-bold text-blue-400">{{ selectedStudent.student.nickname }}</h2>
                                <p class="text-gray-400">ID: {{ selectedStudent.student.username }}</p>
                            </div>
                            <!-- Mock Attendance Rate -->
                            <div class="text-right">
                                <p class="text-sm text-gray-400">총 출석일</p>
                                <p class="text-xl font-bold">{{ selectedStudent.attendance.length }}일</p>
                            </div>
                        </div>

                        <!-- Quiz Section -->
                        <div class="mb-8">
                            <h3 class="text-lg font-bold mb-4 flex items-center gap-2">
                                <BarChart2 class="w-5 h-5 text-green-400" /> 퀴즈 성취도
                            </h3>
                            <div v-if="selectedStudent.quiz_results.length === 0" class="text-gray-500">아직 응시한 퀴즈가 없습니다.</div>
                            <div v-else class="space-y-3">
                                <div v-for="(quiz, idx) in selectedStudent.quiz_results" :key="idx" 
                                     class="flex justify-between items-center p-3 rounded bg-gray-800/50 border border-gray-700">
                                    <span>{{ quiz.quiz__lecture__title }}</span>
                                    <div class="flex items-center gap-4">
                                        <span class="font-mono text-lg" :class="quiz.passed ? 'text-green-400' : 'text-red-400'">
                                            {{ quiz.score }}점
                                        </span>
                                        <span class="text-xs px-2 py-1 rounded" :class="quiz.passed ? 'bg-green-500/20 text-green-400' : 'bg-red-500/20 text-red-400'">
                                            {{ quiz.passed ? 'PASS' : 'FAIL' }}
                                        </span>
                                    </div>
                                </div>
                            </div>
                        </div>

                        <!-- Weak Concepts Section -->
                        <div>
                            <h3 class="text-lg font-bold mb-4 flex items-center gap-2">
                                <AlertCircle class="w-5 h-5 text-red-400" /> 취약 개념 (체크리스트 기반)
                            </h3>
                            <div v-if="selectedStudent.weak_concepts.length === 0" class="text-gray-500">발견된 취약 개념이 없습니다.</div>
                            <div v-else class="flex flex-wrap gap-2">
                                <span v-for="(item, idx) in selectedStudent.weak_concepts" :key="idx"
                                      class="px-3 py-1 bg-red-500/10 border border-red-500/20 text-red-300 rounded-full text-sm">
                                    {{ item.concept }} ({{ item.lecture }})
                                </span>
                            </div>
                        </div>
                    </div>
                    <div v-else class="text-center py-20 text-gray-500">
                        좌측 목록에서 학생을 선택하여 상세 정보를 확인하세요.
                    </div>
                </div>
            </div>

            <!-- Tab: Concepts -->
            <div v-if="activeTab === 'concepts'">
                <h3 class="text-xl font-bold mb-6">강의별 취약 개념 분석 (실패율 30% 이상)</h3>
                <div v-if="conceptStats.length === 0" class="text-gray-500">데이터가 충분하지 않습니다.</div>
                <div v-else class="grid grid-cols-1 md:grid-cols-2 gap-6">
                    <div v-for="(stat, idx) in conceptStats" :key="idx" class="glass-card p-6 border-red-500/30">
                        <h4 class="font-bold text-lg mb-4 text-blue-300">{{ stat.lecture }}</h4>
                        <div class="space-y-3">
                            <div v-for="concept in stat.weak_concepts" :key="concept.name">
                                <div class="flex justify-between text-sm mb-1">
                                    <span class="text-white">{{ concept.name }}</span>
                                    <span class="text-red-400">{{ concept.fail_rate }}% 실패 ({{ concept.failed_count }}명)</span>
                                </div>
                                <div class="w-full bg-gray-700 rounded-full h-2">
                                    <div class="bg-red-500 h-2 rounded-full" :style="{ width: `${concept.fail_rate}%` }"></div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>
</template>
