<script setup>
import { ref, onMounted } from 'vue';
import api from '../api/axios';
import { Award, Briefcase, Zap } from 'lucide-vue-next';

const skills = ref([]);
const loading = ref(true);

// Mock data if API fails or is empty
const mockSkills = [
    { id: 1, skill_name: 'Python Basics', acquired_at: '2023-10-27', category: 'Backend' },
    { id: 2, skill_name: 'Django Framework', acquired_at: '2023-11-05', category: 'Backend' },
    { id: 3, skill_name: 'REST API Design', acquired_at: '2023-11-12', category: 'Backend' },
    { id: 4, skill_name: 'PostgreSQL', acquired_at: '2023-11-20', category: 'Database' },
];

const fetchSkills = async () => {
    try {
        const response = await api.get('/portfolio/skills/');
        skills.value = response.data;
        if (skills.value.length === 0) skills.value = mockSkills; // Fallback for demo
    } catch (error) {
        console.error("Failed to fetch skills", error);
        skills.value = mockSkills; // Fallback
    } finally {
        loading.value = false;
    }
};

onMounted(() => {
    fetchSkills();
});
</script>

<template>
    <div class="min-h-screen p-8 text-white">
        <header class="mb-10">
            <h1 class="text-3xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-purple-400 to-pink-400">
                나의 스킬 포트폴리오
            </h1>
            <p class="text-gray-400 mt-2">학습 여정을 통해 축적된 당신의 자산입니다.</p>
        </header>

        <div v-if="loading" class="text-center py-20">자산 로딩 중...</div>

        <div v-else class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
            <div v-for="skill in skills" :key="skill.id" 
                class="glass-card p-6 relative group hover:-translate-y-1 transition-transform">
                
                <div class="absolute top-4 right-4 text-yellow-500 opacity-50 group-hover:opacity-100 transition-opacity">
                    <Award class="w-6 h-6" />
                </div>

                <div class="mb-4">
                    <span class="text-xs font-semibold px-2 py-1 rounded bg-white/10 text-gray-300">
                        {{ skill.category || 'Skill' }}
                    </span>
                </div>
                
                <h3 class="text-xl font-bold mb-2">{{ skill.skill_name }}</h3>
                <p class="text-sm text-gray-400">획득일: {{ new Date(skill.acquired_at).toLocaleDateString() }}</p>
                
                <div class="mt-4 pt-4 border-t border-white/10 flex justify-between items-center">
                    <span class="text-xs text-green-400 flex items-center gap-1">
                        <Zap class="w-3 h-3" /> 검증됨
                    </span>
                </div>
            </div>
        </div>

        <!-- Career Tools Section -->
        <section class="mt-16">
            <h2 class="text-2xl font-bold mb-6 text-white">커리어 도구</h2>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
                <!-- Resume Builder -->
                <router-link to="/career/resume" class="glass-card p-6 border-blue-500/30 hover:border-blue-500/60 block">
                    <Briefcase class="w-8 h-8 text-blue-400 mb-4" />
                    <h3 class="text-lg font-bold mb-2">이력서 빌더</h3>
                    <p class="text-sm text-gray-400">검증된 스킬 블록을 기반으로 전문 이력서를 생성합니다.</p>
                </router-link>

                <!-- Startup Builder -->
                <router-link to="/career/startup" class="glass-card p-6 border-purple-500/30 hover:border-purple-500/60 block">
                    <Zap class="w-8 h-8 text-purple-400 mb-4" />
                    <h3 class="text-lg font-bold mb-2">실전 창업 가이드</h3>
                    <p class="text-sm text-gray-400">스타트업 아이디어를 위한 비즈니스 모델과 기술 스택을 계획합니다.</p>
                </router-link>

                 <!-- Mock Interview -->
                <router-link to="/career/interview" class="glass-card p-6 border-pink-500/30 hover:border-pink-500/60 block">
                    <Award class="w-8 h-8 text-pink-400 mb-4" />
                    <h3 class="text-lg font-bold mb-2">실전 모의 면접</h3>
                    <p class="text-sm text-gray-400">목표 직무에 맞춘 AI 페르소나와 면접을 연습합니다.</p>
                </router-link>
            </div>
        </section>
    </div>
</template>
