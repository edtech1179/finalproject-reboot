<script setup>
import { ref, onMounted } from 'vue';
import api from '../../api/axios';
import { BarChart2, Users, FileText, Activity } from 'lucide-vue-next';

const stats = ref({
    total_logs: 0,
    total_surveys: 0,
    recent_logs: []
});
const loading = ref(true);

const fetchStats = async () => {
    try {
        const response = await api.get('/research/dashboard/overview/');
        stats.value = response.data;
    } catch (e) {
        console.error("Failed to fetch research stats", e);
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
        <h1 class="text-3xl font-bold mb-8 flex items-center gap-3">
            <Activity class="text-purple-400" />
            Researcher Dashboard
        </h1>

        <div v-if="loading" class="text-center py-20">
            <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-purple-500 mx-auto"></div>
            <p class="mt-4 text-gray-400">Loading research data...</p>
        </div>

        <div v-else class="space-y-8">
            <!-- KPIs -->
            <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
                <div class="glass-card p-6 flex items-center gap-4">
                    <div class="p-4 bg-blue-500/20 rounded-full text-blue-400">
                        <FileText class="w-8 h-8" />
                    </div>
                    <div>
                        <p class="text-gray-400 text-sm">Total Logs</p>
                        <p class="text-3xl font-bold">{{ stats.total_logs }}</p>
                    </div>
                </div>

                <div class="glass-card p-6 flex items-center gap-4">
                    <div class="p-4 bg-green-500/20 rounded-full text-green-400">
                        <Users class="w-8 h-8" />
                    </div>
                    <div>
                        <p class="text-gray-400 text-sm">Survey Responses</p>
                        <p class="text-3xl font-bold">{{ stats.total_surveys }}</p>
                    </div>
                </div>

                <div class="glass-card p-6 flex items-center gap-4">
                    <div class="p-4 bg-purple-500/20 rounded-full text-purple-400">
                        <BarChart2 class="w-8 h-8" />
                    </div>
                    <div>
                        <p class="text-gray-400 text-sm">Active Students (Mock)</p>
                        <p class="text-3xl font-bold">12</p>
                    </div>
                </div>
            </div>

            <!-- Recent Logs Table -->
            <div class="glass-card p-6">
                <h3 class="text-xl font-semibold mb-6">Recent Activity Logs</h3>
                <div class="overflow-x-auto">
                    <table class="w-full text-left border-collapse">
                        <thead>
                            <tr class="text-gray-400 border-b border-gray-700">
                                <th class="p-3">Time</th>
                                <th class="p-3">User</th>
                                <th class="p-3">Event Type</th>
                                <th class="p-3">Details</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr v-for="log in stats.recent_logs" :key="log.id" class="border-b border-gray-800 hover:bg-white/5 transition-colors">
                                <td class="p-3 text-sm text-gray-400">{{ new Date(log.timestamp).toLocaleString() }}</td>
                                <td class="p-3 text-purple-300">{{ log.user }}</td>
                                <td class="p-3 font-medium text-blue-300">
                                    <span class="px-2 py-1 bg-blue-900/30 rounded border border-blue-500/20">
                                        {{ log.event_type }}
                                    </span>
                                </td>
                                <td class="p-3 text-sm text-gray-400 font-mono">{{ log.event_data }}</td>
                            </tr>
                            <tr v-if="stats.recent_logs.length === 0">
                                <td colspan="4" class="p-8 text-center text-gray-500">No logs found.</td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>
            
            <!-- Placeholder for Advanced Analytics -->
            <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
                <div class="glass-card p-6 h-64 flex items-center justify-center border-dashed border-2 border-gray-700">
                    <p class="text-gray-500">Retention Chart (Future Work)</p>
                </div>
                <div class="glass-card p-6 h-64 flex items-center justify-center border-dashed border-2 border-gray-700">
                    <p class="text-gray-500">Survey Sentiment Analysis (Future Work)</p>
                </div>
            </div>

        </div>
    </div>
</template>
