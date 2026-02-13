<script setup>
import { ref, onMounted } from 'vue';
import api from '../api/axios';
import { Users, BookOpen, AlertCircle, BarChart2 } from 'lucide-vue-next';

const stats = ref(null);
const loading = ref(true);
const error = ref(null);

const fetchStats = async () => {
    try {
        const response = await api.get('/users/admin/stats/');
        stats.value = response.data;
    } catch (e) {
        console.error("Failed to fetch admin stats", e);
        error.value = "Failed to load statistics. Ensure you have admin privileges.";
    } finally {
        loading.value = false;
    }
};

onMounted(() => {
    fetchStats();
});
</script>

<template>
    <div class="min-h-screen p-8 text-white">
        <header class="mb-10">
            <h1 class="text-3xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-red-400 to-orange-400">
                Admin Dashboard
            </h1>
            <p class="text-gray-400 mt-2">Platform Statistics & Monitoring</p>
        </header>

        <div v-if="loading" class="text-center py-20">Loading statistics...</div>
        <div v-else-if="error" class="text-center py-20 text-red-500">{{ error }}</div>

        <div v-else class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-10">
            <!-- Summary Type 1: Attendance Today (Mocked or from stats if available) -->
            <!-- We only have 7 days history, let's take the last one -->
            <div class="glass-card p-6 border-blue-500/30">
                <div class="flex justify-between items-start mb-4">
                    <div>
                        <p class="text-sm text-gray-400">Latest Attendance</p>
                        <h3 class="text-2xl font-bold text-blue-400">
                            {{ stats.attendance_7_days[stats.attendance_7_days.length - 1]?.count || 0 }}
                        </h3>
                    </div>
                    <Users class="w-6 h-6 text-blue-400" />
                </div>
                <div class="text-xs text-gray-500">
                    {{ stats.attendance_7_days[stats.attendance_7_days.length - 1]?.date || 'Today' }}
                </div>
            </div>

            <!-- Quiz Attempts -->
            <div class="glass-card p-6 border-green-500/30">
                 <div class="flex justify-between items-start mb-4">
                    <div>
                        <p class="text-sm text-gray-400">Total Quiz Attempts</p>
                        <h3 class="text-2xl font-bold text-green-400">
                            {{ stats.quiz_stats.total_attempts }}
                        </h3>
                    </div>
                    <BookOpen class="w-6 h-6 text-green-400" />
                </div>
            </div>

             <!-- Pass Rate -->
            <div class="glass-card p-6 border-purple-500/30">
                 <div class="flex justify-between items-start mb-4">
                    <div>
                        <p class="text-sm text-gray-400">Avg. Pass Rate</p>
                        <h3 class="text-2xl font-bold text-purple-400">
                            {{ stats.quiz_stats.pass_rate }}%
                        </h3>
                    </div>
                    <BarChart2 class="w-6 h-6 text-purple-400" />
                </div>
            </div>

            <!-- Avg Score -->
            <div class="glass-card p-6 border-yellow-500/30">
                 <div class="flex justify-between items-start mb-4">
                    <div>
                        <p class="text-sm text-gray-400">Average Score</p>
                        <h3 class="text-2xl font-bold text-yellow-400">
                            {{ stats.quiz_stats.avg_score }}
                        </h3>
                    </div>
                    <AlertCircle class="w-6 h-6 text-yellow-400" />
                </div>
            </div>
        </div>

        <!-- Attendance Chart (Simple Bar) -->
        <section class="glass-card p-6 mb-10" v-if="stats && stats.attendance_7_days.length > 0">
            <h3 class="text-xl font-bold mb-6">Attendance Trend (Last 7 Days)</h3>
            <div class="flex items-end gap-4 h-64 border-b border-gray-700 pb-4">
                <div v-for="day in stats.attendance_7_days" :key="day.date" class="flex-1 flex flex-col items-center gap-2 group">
                    <div class="w-full bg-blue-500/20 hover:bg-blue-500/50 rounded-t-md transition-all relative group-hover:shadow-[0_0_10px_rgba(59,130,246,0.5)]"
                         :style="{ height: `${Math.max(day.count * 10, 5)}%` }"> <!-- Mock scaling: count * 10% -->
                         <div class="absolute -top-8 left-1/2 -translate-x-1/2 bg-gray-800 text-xs px-2 py-1 rounded opacity-0 group-hover:opacity-100 transition-opacity">
                            {{ day.count }} users
                         </div>
                    </div>
                    <span class="text-xs text-gray-400 rotate-45 mt-2 origin-left">{{ day.date }}</span>
                </div>
            </div>
        </section>
    </div>
</template>
