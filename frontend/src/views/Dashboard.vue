<script setup>
import { ref, onMounted, computed } from 'vue';
import { useAuthStore } from '../stores/auth';
import { useRouter } from 'vue-router';
import { BookOpen, Award, TrendingUp, Clock, Calendar, ChevronRight, PlayCircle, ShieldCheck } from 'lucide-vue-next';
import api from '../api/axios';
import logger from '../utils/logger';
import SurveyModal from '../components/research/SurveyModal.vue';

const authStore = useAuthStore();
const router = useRouter();

const attendanceHistory = ref([]);
const todayAttendance = ref(false);
const loadingAttendance = ref(true);

const recordAttendance = async () => {
    try {
        const response = await api.post('/users/attendance/');
        if (response.data.status === 'recorded') {
            todayAttendance.value = true;
            fetchAttendance(); // Refresh list
        }
    } catch (e) {
        console.error("Failed to record attendance", e);
    }
};

const fetchAttendance = async () => {
    try {
        const response = await api.get('/users/attendance/');
        attendanceHistory.value = response.data;
        
        // Check if already attended today (if not caught by post)
        const todayStr = new Date().toISOString().split('T')[0];
        todayAttendance.value = attendanceHistory.value.some(a => a.date === todayStr);
    } catch (e) {
        console.error("Failed to fetch attendance history", e);
    } finally {
        loadingAttendance.value = false;
    }
};

const attendanceRate = computed(() => {
    if (attendanceHistory.value.length === 0) return 0;
    // Simple calculation: Attendance count / 30 * 100 (Mock logic for "Monthly Rate")
    // In reality, should be based on total days since join or active curriculum days.
    // Let's use "Approximated Monthly Rate" capped at 100%
    return Math.min(Math.round((attendanceHistory.value.length / 30) * 100), 100);
});

onMounted(() => {
    authStore.fetchUser();
    recordAttendance();
    logger.log('DASHBOARD_VIEW', { timestamp: new Date().toISOString() });
});

const handleLogout = () => {
    logger.log('LOGOUT_CLICK');
    authStore.logout();
    router.push('/login');
};
</script>

<template>
    <div class="min-h-screen p-8 text-white">
        <!-- Survey Modal Integration -->
        <SurveyModal triggerPoint="DASHBOARD_VIEW" @close="console.log('Survey closed')" />

        <div class="flex justify-between items-center mb-8">
            <div>
                 <!-- ... -->

                <h1 class="text-3xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-teal-400 to-blue-400">
                    안녕하세요, {{ authStore.user?.nickname || authStore.user?.username }}님
                </h1>
                <p class="text-gray-400 mt-2">오늘도 학습을 이어서 진행해보세요.</p>
            </div>
            <div class="flex gap-3">
                <button v-if="authStore.user?.is_staff" @click="$router.push('/instructor/dashboard')" 
                        class="px-4 py-2 bg-red-500/20 text-red-400 border border-red-500/30 rounded-lg hover:bg-red-500/30 transition-all flex items-center gap-2">
                   <ShieldCheck class="w-4 h-4" /> 강사 모드
                </button>
                <button @click="handleLogout" class="px-4 py-2 bg-red-500/10 text-red-400 border border-red-500/20 rounded-lg hover:bg-red-500/20 transition-all">
                    로그아웃
                </button>
            </div>
        </div>
        <main class="grid grid-cols-1 md:grid-cols-3 gap-6">
            <!-- Progress Card -->
            <div class="glass-card p-6">
                <h3 class="text-xl font-semibold mb-4">현재 학습 진행도</h3>
                <div class="w-full bg-gray-700 rounded-full h-2.5 dark:bg-gray-700 mb-4">
                    <div class="bg-blue-500 h-2.5 rounded-full" style="width: 45%"></div>
                </div>
                <p class="text-gray-300">Python 기초 - 4/10강</p>
                <button @click="router.push('/lecture/1')" class="glass-button mt-4 w-full">계속 학습하기</button>
            </div>

             <!-- Attendance Card -->
             <div class="glass-card p-6 relative overflow-hidden">
                <div class="absolute top-0 right-0 p-4 opacity-10">
                    <Calendar class="w-24 h-24 text-teal-400" />
                </div>
                <h3 class="text-xl font-semibold mb-4 flex items-center gap-2">
                    출석 현황
                    <span v-if="todayAttendance" class="text-xs bg-green-500/20 text-green-400 px-2 py-0.5 rounded-full border border-green-500/30">출석 완료</span>
                </h3>
                
                <div class="flex items-end gap-2 mb-2">
                    <span class="text-4xl font-bold text-teal-400">{{ attendanceHistory.length }}</span>
                    <span class="text-sm text-gray-400 mb-1">일째 출석 중</span>
                </div>
                
                <div class="w-full bg-gray-700 rounded-full h-1.5 mb-4">
                    <div class="bg-teal-500 h-1.5 rounded-full" :style="{ width: `${attendanceRate}%` }"></div>
                </div>
                
                <div class="grid grid-cols-7 gap-1 mt-4">
                    <!-- Mini Heatmap Mockup (Last 14 days) -->
                    <div v-for="i in 14" :key="i" 
                         class="h-6 w-full rounded-sm flex items-center justify-center text-[8px]"
                         :class="i > 14 - attendanceHistory.length ? 'bg-teal-500/50 text-white' : 'bg-gray-700/50 text-gray-500'">
                    </div>
                </div>
            </div>

            <!-- AI Tutor Card -->
            <div class="glass-card p-6">
                <h3 class="text-xl font-semibold mb-4">AI 튜터</h3>
                <p class="text-gray-300 mb-4">학습 중 궁금한 점이 있으신가요? AI 튜터에게 물어보세요.</p>
                <button class="glass-button w-full">채팅하기</button>
            </div>

            <!-- Portfolio Card -->
            <div class="glass-card p-6">
                <h3 class="text-xl font-semibold mb-4">스킬 블록</h3>
                <div class="flex flex-wrap gap-2 mb-4">
                    <span class="px-3 py-1 bg-blue-900/50 rounded-full text-xs border border-blue-500/30">Python</span>
                    <span class="px-3 py-1 bg-green-900/50 rounded-full text-xs border border-green-500/30">Django</span>
                </div>
                <p class="text-sm text-gray-400">2개의 검증된 스킬</p>
                <button @click="router.push('/portfolio')" class="glass-button w-full mt-4 bg-purple-600/50 hover:bg-purple-600">포트폴리오 보기</button>
            </div>
        </main>
    </div>
</template>
