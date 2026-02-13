<script setup>
import { ref, onMounted, nextTick } from 'vue';
import api from '../api/axios';
import { Send, Bot, User } from 'lucide-vue-next';

const props = defineProps({
    lectureId: {
        type: Number,
        default: null
    }
});

const messages = ref([]);
const userInput = ref('');
const loading = ref(false);
const chatContainer = ref(null);
const sessionId = ref(null);

const scrollToBottom = () => {
    nextTick(() => {
        if (chatContainer.value) {
            chatContainer.value.scrollTop = chatContainer.value.scrollHeight;
        }
    });
};

const initSession = async () => {
    try {
        // Create or get session (simplified logic: create new for now)
        const response = await api.post('/ai-tutor/sessions/', { lecture: props.lectureId });
        sessionId.value = response.data.id;
        // Mock initial greeting
        messages.value.push({ sender: 'AI', message: 'Hello! I am your AI Tutor. Ask me anything about this lecture.' });
    } catch (error) {
        console.error('Failed to init chat session', error);
    }
};

const sendMessage = async () => {
    if (!userInput.value.trim() || loading.value) return;

    const text = userInput.value;
    userInput.value = '';
    messages.value.push({ sender: 'USER', message: text });
    scrollToBottom();
    loading.value = true;

    try {
        const response = await api.post(`/ai-tutor/sessions/${sessionId.value}/messages/`, { message: text });
        const aiMsg = response.data;
        messages.value.push(aiMsg); // { sender: 'AI', message: '...' }
    } catch (error) {
        messages.value.push({ sender: 'AI', message: 'Sorry, I encountered an error.' });
    } finally {
        loading.value = false;
        scrollToBottom();
    }
};

onMounted(() => {
    initSession();
});
</script>

<template>
    <div class="flex flex-col h-full bg-gray-900/90 backdrop-blur-xl border-l border-white/10">
        <!-- Header -->
        <div class="p-4 border-b border-white/10 flex items-center gap-2">
            <Bot class="w-6 h-6 text-blue-400" />
            <h3 class="font-semibold text-white">AI Tutor</h3>
        </div>

        <!-- Messages -->
        <div ref="chatContainer" class="flex-1 overflow-y-auto p-4 space-y-4">
            <div v-for="(msg, index) in messages" :key="index" 
                class="flex gap-3" 
                :class="msg.sender === 'USER' ? 'flex-row-reverse' : ''">
                
                <div class="w-8 h-8 rounded-full flex items-center justify-center shrink-0"
                    :class="msg.sender === 'USER' ? 'bg-indigo-600' : 'bg-blue-600'">
                    <User v-if="msg.sender === 'USER'" class="w-4 h-4 text-white" />
                    <Bot v-else class="w-4 h-4 text-white" />
                </div>
                
                <div class="max-w-[80%] p-3 rounded-xl text-sm leading-relaxed"
                    :class="msg.sender === 'USER' ? 'bg-indigo-600/50 text-white rounded-tr-none' : 'bg-white/10 text-gray-200 rounded-tl-none'">
                    {{ msg.message }}
                </div>
            </div>
            
            <div v-if="loading" class="flex gap-3">
                 <div class="w-8 h-8 rounded-full bg-blue-600 flex items-center justify-center shrink-0">
                    <Bot class="w-4 h-4 text-white animate-pulse" />
                </div>
                <div class="bg-white/10 p-3 rounded-xl rounded-tl-none text-sm text-gray-400">
                    Thinking...
                </div>
            </div>
        </div>

        <!-- Input -->
        <div class="p-4 border-t border-white/10">
            <div class="relative">
                <input 
                    v-model="userInput" 
                    @keyup.enter="sendMessage"
                    type="text" 
                    placeholder="Ask a question..." 
                    class="w-full bg-white/5 border border-white/10 rounded-xl py-3 pl-4 pr-12 text-white placeholder-gray-500 focus:outline-none focus:border-blue-500/50 transition-colors"
                />
                <button 
                    @click="sendMessage"
                    class="absolute right-2 top-1/2 -translate-y-1/2 p-2 rounded-lg hover:bg-white/10 text-blue-400 transition-colors"
                    :disabled="loading">
                    <Send class="w-4 h-4" />
                </button>
            </div>
        </div>
    </div>
</template>
