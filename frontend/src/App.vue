<script setup>
import { onMounted } from 'vue';
import { useAuthStore } from './stores/auth';
import { useRouter } from 'vue-router';

const authStore = useAuthStore();
const router = useRouter();

onMounted(async () => {
  if (authStore.token) {
    await authStore.fetchUser();
    if (!authStore.isAuthenticated) {
      router.push('/login');
    }
  }
});
</script>

<template>
  <router-view></router-view>
</template>

<style>
/* Global styles are in style.css */
</style>
