<script setup>
import { ref } from 'vue';
import api from '../api/axios';
import { Briefcase, Loader } from 'lucide-vue-next';

const resumeContent = ref('');
const loading = ref(false);
const generated = ref(false);

const generateResume = async () => {
    loading.value = true;
    try {
        const response = await api.post('/portfolio/resumes/', { title: 'My Generated Resume' });
        resumeContent.value = response.data.content;
        generated.value = true;
    } catch (error) {
        console.error("Failed to generate resume", error);
        alert("Failed to generate resume. Please try again.");
    } finally {
        loading.value = false;
    }
};
</script>

<template>
    <div class="min-h-screen p-8 text-white max-w-4xl mx-auto">
        <header class="mb-10 text-center">
            <h1 class="text-3xl font-bold text-blue-400 flex items-center justify-center gap-3">
                <Briefcase class="w-8 h-8" /> Resume Builder
            </h1>
            <p class="text-gray-400 mt-2">AI-powered resume generation based on your verified skills.</p>
        </header>

        <div v-if="!generated" class="glass-panel p-10 text-center">
            <p class="mb-6 text-lg text-gray-300">
                Ready to turn your skills into a professional resume?
            </p>
            <button @click="generateResume" :disabled="loading" class="glass-button text-lg px-8 py-3">
                <span v-if="!loading">Generate Resume</span>
                <span v-else class="flex items-center gap-2">
                    <Loader class="w-5 h-5 animate-spin" /> Generating...
                </span>
            </button>
        </div>

        <div v-else class="glass-card p-8 animate-fade-in-up">
            <div class="flex justify-between items-center mb-6 border-b border-white/10 pb-4">
                <h2 class="text-xl font-semibold">Generated Resume</h2>
                <button class="glass-button text-xs bg-green-600/50 hover:bg-green-600">Download PDF</button>
            </div>
            <div class="prose prose-invert max-w-none">
                <pre class="whitespace-pre-wrap font-sans text-gray-200">{{ resumeContent }}</pre>
            </div>
        </div>
    </div>
</template>
