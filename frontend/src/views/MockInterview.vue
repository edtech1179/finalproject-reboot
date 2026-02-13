<script setup>
import { ref, onMounted, nextTick } from 'vue';
import api from '../api/axios';
import { User, Bot, Send } from 'lucide-vue-next';

const personas = ref([]);
const selectedPersona = ref(null);
const session = ref(null);
const messages = ref([]);
const userInput = ref('');
const loading = ref(false);
const showFeedback = ref(false);
const feedbackData = ref(null);
const chatContainer = ref(null);

const fetchPersonas = async () => {
    const response = await api.get('/interview/personas/');
    personas.value = response.data;
};

const startSession = async (personaId) => {
    try {
        const response = await api.post('/interview/sessions/', { persona: personaId });
        session.value = response.data;
        selectedPersona.value = personas.value.find(p => p.id === personaId);
        messages.value.push({ 
            sender: 'AI', 
            content: `Hello, I'm ${selectedPersona.value.name}. Let's start the interview.` 
        });
    } catch (e) {
        console.error(e);
    }
};

const sendMessage = async () => {
    if (!userInput.value.trim() || loading.value) return;

    const text = userInput.value;
    userInput.value = '';
    messages.value.push({ sender: 'USER', content: text });
    scrollToBottom();
    loading.value = true;

    try {
        const response = await api.post(`/interview/sessions/${session.value.id}/chat/`, { content: text });
        messages.value.push(response.data);
    } catch (e) {
        console.error(e);
    } finally {
        loading.value = false;
        scrollToBottom();
    }
};

const endInterview = async () => {
    if (!session.value) return;
    try {
        const response = await api.post(`/interview/sessions/${session.value.id}/end/`);
        feedbackData.value = response.data.feedback;
        showFeedback.value = true;
    } catch (e) {
        console.error(e);
    }
};

const scrollToBottom = () => {
    nextTick(() => {
        if (chatContainer.value) {
            chatContainer.value.scrollTop = chatContainer.value.scrollHeight;
        }
    });
};

onMounted(() => {
    fetchPersonas();
});
</script>

<template>
    <div class="h-screen flex flex-col bg-gray-900 text-white">
        <!-- Persona Selection -->
        <div v-if="!session" class="flex-1 flex flex-col items-center justify-center p-8">
            <h1 class="text-3xl font-bold mb-8">면접관을 선택하세요</h1>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-6 max-w-5xl w-full">
                <button v-for="persona in personas" :key="persona.id" 
                    @click="startSession(persona.id)"
                    class="glass-card p-6 text-left hover:border-blue-500 transition-colors">
                    <div class="w-12 h-12 rounded-full bg-gray-700/50 mb-4 flex items-center justify-center text-2xl">
                        🤖
                    </div>
                    <h3 class="text-xl font-bold mb-1">{{ persona.name }}</h3>
                    <p class="text-blue-400 text-sm mb-3">{{ persona.role }}</p>
                    <span class="text-xs px-2 py-1 bg-white/10 rounded">{{ persona.style }}</span>
                </button>
            </div>
        </div>

        <!-- Chat Interface -->
        <div v-else-if="!showFeedback" class="flex-1 flex flex-col max-w-4xl mx-auto w-full p-4">
            <header class="flex justify-between items-center bg-gray-800/50 p-4 rounded-lg border border-white/10 mb-4">
                <div class="flex items-center gap-3">
                    <div class="w-10 h-10 rounded-full bg-blue-600 flex items-center justify-center">
                        <Bot class="w-6 h-6" />
                    </div>
                    <div>
                        <h3 class="font-bold">{{ selectedPersona.name }}</h3>
                        <p class="text-xs text-gray-400">{{ selectedPersona.role }}</p>
                    </div>
                </div>
                <button @click="endInterview" class="glass-button bg-red-600/50 hover:bg-red-600 border-none">
                    면접 종료
                </button>
            </header>

            <div ref="chatContainer" class="flex-1 overflow-y-auto space-y-4 p-4 mb-4 glass-panel rounded-xl">
                <div v-for="(msg, idx) in messages" :key="idx" 
                    class="flex gap-3" :class="msg.sender === 'USER' ? 'flex-row-reverse' : ''">
                    <div class="max-w-[80%] p-4 rounded-xl text-sm leading-relaxed"
                        :class="msg.sender === 'USER' ? 'bg-indigo-600 text-white' : 'bg-gray-700 text-gray-200'">
                        {{ msg.content }}
                    </div>
                </div>
            </div>

            <div class="relative">
                <input v-model="userInput" @keyup.enter="sendMessage" type="text" 
                    placeholder="답변을 입력하세요..." 
                    class="glass-input w-full py-4 pl-4 pr-12 text-lg rounded-xl" />
                <button @click="sendMessage" class="absolute right-3 top-1/2 -translate-y-1/2 p-2 hover:bg-white/10 rounded-lg">
                    <Send class="text-blue-400" />
                </button>
            </div>
        </div>

        <!-- Feedback View -->
        <div v-else class="flex-1 flex flex-col items-center justify-center p-8 animate-fade-in-up">
            <div class="max-w-3xl w-full glass-panel p-8">
                <h2 class="text-3xl font-bold mb-6 text-center">면접 피드백</h2>
                <div class="grid grid-cols-1 md:grid-cols-2 gap-8">
                    <div>
                        <h3 class="text-green-400 font-bold mb-2">강점</h3>
                        <p class="text-gray-300 text-sm leading-relaxed">{{ feedbackData.strengths }}</p>
                    </div>
                    <div>
                        <h3 class="text-red-400 font-bold mb-2">약점</h3>
                        <p class="text-gray-300 text-sm leading-relaxed">{{ feedbackData.weaknesses }}</p>
                    </div>
                </div>
                <div class="mt-8 pt-6 border-t border-white/10">
                    <h3 class="text-blue-400 font-bold mb-2">개선 계획</h3>
                    <p class="text-gray-300 text-sm leading-relaxed">{{ feedbackData.improvement_plan }}</p>
                </div>
                <button @click="session = null; showFeedback = false" class="glass-button w-full mt-8">
                    면접관 선택으로 돌아가기
                </button>
            </div>
        </div>
    </div>
</template>
