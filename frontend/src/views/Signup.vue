<script setup>
import { ref } from 'vue';
import { useAuthStore } from '../stores/auth';
import { useRouter } from 'vue-router';

const username = ref('');
const email = ref('');
const password = ref('');
const nickname = ref('');
const careerGoal = ref('JOB_SEEKER');
const loading = ref(false);

const authStore = useAuthStore();
const router = useRouter();

const handleSignup = async () => {
    loading.value = true;
    const userData = {
        username: username.value,
        email: email.value,
        password: password.value,
        nickname: nickname.value,
        career_goal: careerGoal.value
    };

    const success = await authStore.signup(userData);
    loading.value = false;

    if (success) {
        router.push('/dashboard');
    } else {
        alert('Signup failed. Please try again.');
    }
};
</script>

<template>
    <div class="min-h-screen flex items-center justify-center bg-gray-900 p-4">
        <div class="glass-panel p-8 rounded-xl w-full max-w-md">
            <h2 class="text-3xl font-bold text-white mb-6 text-center">Re:Boot 회원가입</h2>
            <form @submit.prevent="handleSignup" class="space-y-4">
                <div>
                    <label class="block text-gray-400 mb-1">아이디</label>
                    <input v-model="username" type="text" class="glass-input w-full" required />
                </div>
                <div>
                    <label class="block text-gray-400 mb-1">이메일</label>
                    <input v-model="email" type="email" class="glass-input w-full" required />
                </div>
                <div>
                    <label class="block text-gray-400 mb-1">닉네임</label>
                    <input v-model="nickname" type="text" class="glass-input w-full" required />
                </div>
                <div>
                    <label class="block text-gray-400 mb-1">비밀번호</label>
                    <input v-model="password" type="password" class="glass-input w-full" required />
                </div>
                <div>
                    <label class="block text-gray-400 mb-1">경력 목표</label>
                    <select v-model="careerGoal" class="glass-input w-full appearance-none">
                        <option value="JOB_SEEKER" class="text-black">취업 준비 (구직자)</option>
                        <option value="ENTREPRENEUR" class="text-black">창업 준비 (예비 창업가)</option>
                    </select>
                </div>
                
                <button type="submit" :disabled="loading" class="glass-button w-full mt-4">
                    <span v-if="!loading">가입하기</span>
                    <span v-else>계정 생성 중...</span>
                </button>
            </form>
            <p class="mt-4 text-center text-gray-400 text-sm">
                이미 계정이 있으신가요? 
                <router-link to="/login" class="text-blue-400 hover:text-blue-300">로그인</router-link>
            </p>
        </div>
    </div>
</template>
