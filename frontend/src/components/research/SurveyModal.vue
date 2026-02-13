<script setup>
import { ref, onMounted } from 'vue';
import api from '../../api/axios';
import { X, CheckCircle } from 'lucide-vue-next';

const props = defineProps({
    triggerPoint: {
        type: String,
        required: true
    }
});

const emit = defineEmits(['close', 'submitted']);

const survey = ref(null);
const answers = ref({});
const isOpen = ref(false);
const submitted = ref(false);

const fetchSurvey = async () => {
    try {
        const response = await api.get('/research/surveys/');
        // Find a survey matching the trigger point
        // In a real app, backend filters this better
        const matchingSurvey = response.data.results.find(s => s.trigger_point === props.triggerPoint && s.is_active);
        
        if (matchingSurvey) {
            survey.value = matchingSurvey;
            // check if user already responded? (Backend should handle or we check local storage/API)
            // For now, let's assume if survey exists, show it.
            isOpen.value = true;
        }
    } catch (e) {
        console.error("Failed to fetch survey", e);
    }
};

const submitSurvey = async () => {
    if (!survey.value) return;

    try {
        await api.post(`/research/surveys/${survey.value.id}/submit/`, {
            answers: answers.value
        });
        submitted.value = true;
        setTimeout(() => {
            isOpen.value = false;
            emit('submitted');
            emit('close');
        }, 2000);
    } catch (e) {
        console.error("Failed to submit survey", e);
        alert("제출에 실패했습니다. 다시 시도해주세요.");
    }
};

onMounted(() => {
    fetchSurvey();
});
</script>

<template>
    <div v-if="isOpen" class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/70 backdrop-blur-sm">
        <div class="glass-card max-w-lg w-full p-6 relative animate-fade-in-up">
            <button @click="isOpen = false" class="absolute top-4 right-4 text-gray-400 hover:text-white">
                <X class="w-5 h-5" />
            </button>

            <div v-if="!submitted">
                <h2 class="text-2xl font-bold mb-2 text-transparent bg-clip-text bg-gradient-to-r from-teal-400 to-blue-400">
                    {{ survey?.title }}
                </h2>
                <p class="text-gray-300 mb-6">{{ survey?.description }}</p>

                <div class="space-y-6 max-h-[60vh] overflow-y-auto pr-2 custom-scrollbar">
                    <div v-for="(question, index) in survey?.questions" :key="index" class="space-y-2">
                        <label class="block text-sm font-medium text-gray-200">
                            {{ index + 1 }}. {{ question.text }}
                        </label>
                        
                        <!-- Text Input -->
                        <textarea v-if="question.type === 'text'" 
                                  v-model="answers[question.id]"
                                  class="w-full bg-gray-800/50 border border-gray-700 rounded-lg p-3 text-white focus:ring-2 focus:ring-teal-500 outline-none"
                                  rows="3">
                        </textarea>

                        <!-- Radio/Select -->
                        <div v-if="question.type === 'choice'" class="space-y-2">
                            <label v-for="option in question.options" :key="option" class="flex items-center space-x-2 cursor-pointer p-2 rounded hover:bg-white/5">
                                <input type="radio" :name="`q-${question.id}`" :value="option" v-model="answers[question.id]" class="text-teal-500 focus:ring-teal-500 bg-gray-700 border-gray-600">
                                <span class="text-gray-300">{{ option }}</span>
                            </label>
                        </div>
                        
                         <!-- Rating 1-5 -->
                         <div v-if="question.type === 'rating'" class="flex gap-4">
                            <label v-for="n in 5" :key="n" class="cursor-pointer">
                                <input type="radio" :name="`q-${question.id}`" :value="n" v-model="answers[question.id]" class="peer sr-only">
                                <div class="w-10 h-10 rounded-full flex items-center justify-center border border-gray-600 bg-gray-800/50 peer-checked:bg-teal-500 peer-checked:text-white peer-checked:border-teal-400 transition-all">
                                    {{ n }}
                                </div>
                            </label>
                        </div>
                    </div>
                </div>

                <button @click="submitSurvey" class="w-full mt-8 glass-button bg-teal-600/20 hover:bg-teal-600/40 text-teal-300 border-teal-500/50">
                    제출하기
                </button>
            </div>

            <div v-else class="text-center py-10">
                <CheckCircle class="w-16 h-16 text-green-400 mx-auto mb-4 animate-bounce" />
                <h3 class="text-xl font-bold text-white">감사합니다!</h3>
                <p class="text-gray-400 mt-2">소중한 의견이 연구에 큰 도움이 됩니다.</p>
            </div>
        </div>
    </div>
</template>

<style scoped>
.custom-scrollbar::-webkit-scrollbar {
    width: 6px;
}
.custom-scrollbar::-webkit-scrollbar-track {
    background: rgba(255, 255, 255, 0.05); 
}
.custom-scrollbar::-webkit-scrollbar-thumb {
    background: rgba(255, 255, 255, 0.2); 
    border-radius: 3px;
}
.custom-scrollbar::-webkit-scrollbar-thumb:hover {
    background: rgba(255, 255, 255, 0.3); 
}
</style>
