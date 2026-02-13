<script setup>
import { ref, onMounted, onUnmounted } from 'vue';
import { useRoute } from 'vue-router';
import { Play, FileText, CheckCircle, Download, Save, CheckSquare, Bot } from 'lucide-vue-next';
import AITutorChat from '../components/AITutorChat.vue';
import api from '../api/axios';
import html2pdf from 'html2pdf.js';

const route = useRoute();
const itemId = route.params.id;
const isPlaying = ref(false);
const showChat = ref(true);
const loading = ref(true);

const curriculumItem = ref(null);
const lecture = ref(null);
const userMemo = ref('');
const isSaving = ref(false);

const checklist = ref({}); // { "Concept A": true, "Concept B": false }
const hasChecklist = ref(false);
const savingChecklist = ref(false);

const fetchData = async () => {
    try {
        const response = await api.get(`/curriculum/items/${itemId}/`);
        curriculumItem.value = response.data;
        lecture.value = response.data.lecture_details;
        userMemo.value = response.data.user_memo || '';
        
        // Fetch User Checklist
        if (lecture.value) {
            fetchChecklist();
        }
    } catch (e) {
        console.error("강의 정보를 가져오는데 실패했습니다.", e);
    } finally {
        loading.value = false;
    }
};

const fetchChecklist = async () => {
    try {
        const response = await api.get(`/lectures/${lecture.value.id}/checklist/`);
        if (Object.keys(response.data).length > 0) {
            checklist.value = response.data;
            hasChecklist.value = true;
        } else {
            // Initialize from lecture notes key_concepts if available
            const concepts = lecture.value.notes?.[0]?.key_concepts || [];
            concepts.forEach(c => {
                 checklist.value[c] = false;
            });
        }
    } catch (e) {
        console.error("체크리스트 로드 실패", e);
    }
};

const saveChecklist = async () => {
    savingChecklist.value = true;
    try {
        await api.post(`/lectures/${lecture.value.id}/checklist/`, {
            checklist_data: checklist.value
        });
        hasChecklist.value = true;
    } catch (e) {
        console.error("체크리스트 저장 실패", e);
    } finally {
        savingChecklist.value = false;
    }
};

const saveMemo = async () => {
    isSaving.value = true;
    try {
        await api.patch(`/curriculum/items/${itemId}/`, {
            user_memo: userMemo.value
        });
    } catch (e) {
        console.error("메모 저장 실패", e);
    } finally {
        isSaving.value = false;
    }
};

const exportPDF = () => {
    const element = document.getElementById('lecture-notes-content');
    const opt = {
        margin: 1,
        filename: `${lecture.value.title}_Notes.pdf`,
        image: { type: 'jpeg', quality: 0.98 },
        html2canvas: { scale: 2 },
        jsPDF: { unit: 'in', format: 'letter', orientation: 'portrait' }
    };
    html2pdf().set(opt).from(element).save();
};

const completeLecture = async () => {
    try {
        await api.post(`/curriculum/items/${itemId}/complete/`);
        curriculumItem.value.is_completed = true;
        alert("강의 수강이 완료되었습니다! 다음 단계로 이동합니다.");
    } catch (e) {
        console.error(e);
    }
};

const togglePlay = () => {
    isPlaying.value = !isPlaying.value;
};

onMounted(() => {
    fetchData();
});
</script>

<template>
    <div class="flex h-screen bg-gray-900 text-white overflow-hidden" v-if="!loading">
        <!-- Main Content (Video & Notes) -->
        <div class="flex-1 flex flex-col transition-all duration-300" :class="showChat ? 'mr-80' : ''">
            <!-- Video Area -->
            <div class="flex-1 bg-black relative flex items-center justify-center min-h-[40%]">
                <div class="absolute inset-0 bg-gradient-to-t from-gray-900 via-transparent to-transparent opacity-50"></div>
                
                <div class="text-center z-10" v-if="lecture">
                    <h2 class="text-2xl font-bold mb-4">{{ lecture.title }}</h2>
                    <button @click="togglePlay" class="glass-button rounded-full w-16 h-16 flex items-center justify-center mx-auto hover:bg-white/20 transition-colors">
                        <Play v-if="!isPlaying" class="w-8 h-8 ml-1" />
                        <span v-else class="text-xl font-bold">||</span>
                    </button>
                    <p class="mt-4 text-gray-400">동영상 플레이어 영역</p>
                </div>
            </div>

            <!-- Notes Area -->
            <div class="h-1/2 bg-gray-800/50 backdrop-blur-md border-t border-white/10 p-6 overflow-y-auto flex flex-col">
                <div class="flex justify-between items-center mb-4">
                    <h3 class="flex items-center gap-2 font-semibold text-lg text-blue-400">
                        <FileText class="w-5 h-5" />
                        스마트 강의 노트
                    </h3>
                    <div class="flex gap-2">
                        <button @click="exportPDF" class="glass-button text-sm px-4 py-1 flex items-center gap-2">
                            <Download class="w-4 h-4" /> PDF 내보내기
                        </button>
                        <button @click="completeLecture" v-if="!curriculumItem.is_completed" class="glass-button text-sm px-4 py-1 flex items-center gap-2 bg-green-600/20 text-green-400 border-green-500/30">
                            <CheckCircle class="w-4 h-4" /> 수강 완료
                        </button>
                    </div>
                </div>
                
                <!-- PDF Export Target -->
                <div id="lecture-notes-content" class="bg-gray-900/50 p-6 rounded-lg border border-white/5 flex-1 flex flex-col gap-6">
                    <!-- AI Summary -->
                    <div>
                        <h4 class="text-sm font-bold text-gray-400 uppercase tracking-wider mb-2">AI 요약</h4>
                        <div class="text-gray-200 leading-relaxed bg-black/20 p-4 rounded-md">
                            {{ lecture?.content_summary || "요약 내용이 없습니다." }}
                        </div>
                    </div>

                    <!-- Concept Checklist -->
                    <div>
                        <div class="flex justify-between items-center mb-2">
                            <h4 class="text-sm font-bold text-gray-400 uppercase tracking-wider flex items-center gap-2">
                                <CheckSquare class="w-4 h-4" /> 핵심 개념 체크리스트
                            </h4>
                            <span v-if="savingChecklist" class="text-xs text-blue-400">저장 중...</span>
                        </div>
                        <div class="bg-black/20 p-4 rounded-md grid grid-cols-1 md:grid-cols-2 gap-3">
                            <div v-if="Object.keys(checklist).length === 0" class="text-gray-500 italic col-span-2">
                                등록된 핵심 개념이 없습니다.
                            </div>
                            <label v-for="(checked, concept) in checklist" :key="concept" 
                                   class="flex items-center gap-3 p-2 rounded cursor-pointer transition-colors"
                                   :class="checked ? 'bg-blue-500/10 border border-blue-500/30' : 'hover:bg-gray-700/50'">
                                <input type="checkbox" v-model="checklist[concept]" @change="saveChecklist" class="w-4 h-4 rounded border-gray-600 text-blue-500 focus:ring-blue-500 focus:ring-offset-gray-900 bg-gray-800">
                                <span :class="checked ? 'text-blue-300' : 'text-gray-300'">{{ concept }}</span>
                            </label>
                        </div>
                    </div>

                    <!-- User Memo -->
                    <div class="flex-1 flex flex-col">
                        <div class="flex justify-between items-center mb-2">
                            <h4 class="text-sm font-bold text-gray-400 uppercase tracking-wider">내 메모</h4>
                            <button @click="saveMemo" :disabled="isSaving" class="text-xs text-blue-400 hover:text-blue-300 flex items-center gap-1">
                                <Save class="w-3 h-3" /> {{ isSaving ? '저장 중...' : '저장' }}
                            </button>
                        </div>
                        <textarea v-model="userMemo" 
                            class="w-full h-32 bg-black/20 border border-white/10 rounded-md p-4 text-gray-200 focus:outline-none focus:border-blue-500/50 transition-colors resize-none"
                            placeholder="강의 내용을 메모하세요..."></textarea>
                    </div>
                </div>
            </div>
        </div>

        <!-- Right Panel (AI Tutor) -->
        <div class="fixed right-0 top-0 bottom-0 w-80 shadow-2xl z-20 transform transition-transform duration-300 bg-gray-900 border-l border-white/10"
             :class="showChat ? 'translate-x-0' : 'translate-x-full'">
            <AITutorChat :lecture-id="Number(lecture?.id)" />
            
            <button @click="showChat = !showChat" 
                class="absolute left-0 top-4 -translate-x-full bg-gray-800 text-white p-2 rounded-l-lg border-y border-l border-white/10 hover:bg-gray-700">
                <Bot v-if="!showChat" class="w-5 h-5" />
                <span v-else>→</span>
            </button>
        </div>
    </div>
    <div v-else class="min-h-screen flex items-center justify-center text-white">
        로딩 중...
    </div>
</template>

<style>
/* PDF Export Styles */
#lecture-notes-content {
    color: #000 !important; /* Force black text for PDF if needed, though html2canvas typically captures styles */
}
.dark #lecture-notes-content {
    color: #fff;
}
</style>
