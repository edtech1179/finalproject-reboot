<script setup>
import { ref } from 'vue';
import { useAuthStore } from '../stores/auth';
import { useRouter } from 'vue-router';

const email = ref(''); // Should be username based on backend, but let's assume username=email for simplicity or just use username
const username = ref('');
const password = ref('');
const authStore = useAuthStore();
const router = useRouter();

const handleLogin = async () => {
    const success = await authStore.login(username.value, password.value);
    if (success) {
        router.push('/dashboard');
    } else {
        alert('Login failed');
    }
};
</script>

<template>
    <div class="min-h-screen flex items-center justify-center bg-gray-900">
        <div class="glass-panel p-8 rounded-xl w-full max-w-md">
            <h2 class="text-3xl font-bold text-white mb-6 text-center">Re:Boot 로그인</h2>
            <form @submit.prevent="handleLogin" class="space-y-4">
                <div>
                    <label class="block text-gray-400 mb-1">아이디</label>
                    <input v-model="username" type="text" class="glass-input w-full" required />
                </div>
                <div>
                    <label class="block text-gray-400 mb-1">비밀번호</label>
                    <input v-model="password" type="password" class="glass-input w-full" required />
                </div>
                <button type="submit" class="glass-button w-full mt-4">
                    로그인
                </button>
            </form>
            <p class="mt-4 text-center text-gray-400 text-sm">
                계정이 없으신가요? 
                <router-link to="/signup" class="text-blue-400 hover:text-blue-300">회원가입</router-link>
            </p>
        </div>
    </div>
</template>
