<script setup>
import { ref } from 'vue';
import api from '../api/axios';
import { Zap, Loader } from 'lucide-vue-next';

const title = ref('');
const result = ref(null);
const loading = ref(false);

const generateStartupPlan = async () => {
    if (!title.value) return;
    loading.value = true;
    try {
        const response = await api.post('/portfolio/startup-items/', { title: title.value });
        result.value = response.data;
    } catch (error) {
        console.error("Failed to generate startup plan", error);
    } finally {
        loading.value = false;
    }
};
</script>

<template>
    <div class="min-h-screen p-8 text-white max-w-5xl mx-auto">
        <header class="mb-10 text-center">
            <h1 class="text-3xl font-bold text-purple-400 flex items-center justify-center gap-3">
                <Zap class="w-8 h-8" /> Startup Builder
            </h1>
            <p class="text-gray-400 mt-2">Turn your skills into a viable business model.</p>
        </header>

        <div class="glass-panel p-8 mb-8">
            <label class="block text-gray-300 mb-2">What is your startup idea?</label>
            <div class="flex gap-4">
                <input v-model="title" type="text" placeholder="e.g. AI-powered Plant Doctor" 
                    class="glass-input flex-1" />
                <button @click="generateStartupPlan" :disabled="loading || !title" class="glass-button">
                    <span v-if="!loading">Analyze & Plan</span>
                    <span v-else>Analyzing...</span>
                </button>
            </div>
        </div>

        <div v-if="result" class="grid grid-cols-1 md:grid-cols-2 gap-8 animate-fade-in-up">
            <!-- Business Model Canvas -->
            <div class="glass-card p-6">
                <h3 class="text-xl font-bold mb-4 text-purple-300 border-b border-white/10 pb-2">Business Model</h3>
                <div class="space-y-4">
                    <div v-for="(val, key) in result.business_model_canvas" :key="key">
                        <h4 class="text-sm font-semibold text-gray-400 uppercase">{{ key.replace('_', ' ') }}</h4>
                        <p class="text-gray-200 text-sm">{{ val }}</p>
                    </div>
                </div>
            </div>

            <!-- Tech Stack -->
            <div class="glass-card p-6">
                <h3 class="text-xl font-bold mb-4 text-blue-300 border-b border-white/10 pb-2">Tech Stack Plan</h3>
                <div class="prose prose-invert prose-sm">
                    <pre class="whitespace-pre-wrap font-sans text-gray-200">{{ result.tech_stack_plan }}</pre>
                </div>
            </div>
        </div>
    </div>
</template>
