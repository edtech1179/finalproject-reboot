import { createRouter, createWebHistory } from 'vue-router';
import { useAuthStore } from '../stores/auth';
import Dashboard from '../views/Dashboard.vue';
import Login from '../views/Login.vue';

const routes = [
    { path: '/', redirect: '/dashboard' },
    { path: '/login', name: 'Login', component: Login },
    { path: '/signup', name: 'Signup', component: () => import('../views/Signup.vue') },
    { path: '/dashboard', name: 'Dashboard', component: Dashboard, meta: { requiresAuth: true } },
    { path: '/lecture/:id', name: 'Lecture', component: () => import('../views/LectureView.vue'), meta: { requiresAuth: true } },
    { path: '/portfolio', name: 'Portfolio', component: () => import('../views/PortfolioView.vue'), meta: { requiresAuth: true } },
    { path: '/career/resume', name: 'ResumeBuilder', component: () => import('../views/ResumeBuilder.vue'), meta: { requiresAuth: true } },
    { path: '/career/startup', name: 'StartupBuilder', component: () => import('../views/StartupBuilder.vue'), meta: { requiresAuth: true } },
    { path: '/career/interview', name: 'MockInterview', component: () => import('../views/MockInterview.vue'), meta: { requiresAuth: true } },
    { path: '/instructor/dashboard', name: 'InstructorDashboard', component: () => import('../views/InstructorDashboard.vue'), meta: { requiresAuth: true } },
    { path: '/research/dashboard', name: 'ResearcherDashboard', component: () => import('../views/ResearcherDashboard.vue'), meta: { requiresAuth: true, requiresAdmin: true } },
    // Add other routes here
];

const router = createRouter({
    history: createWebHistory(),
    routes,
});

router.beforeEach(async (to, from, next) => {
    const authStore = useAuthStore();
    if (to.meta.requiresAuth && !authStore.isAuthenticated) {
        next('/login');
    } else {
        next();
    }
});

export default router;
