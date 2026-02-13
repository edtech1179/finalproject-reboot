import api from '../api/axios';

/**
 * Re:Boot Research Logger
 * Sends user behavior events to the backend for analysis.
 */
const logger = {
    /**
     * Log a specific event
     * @param {string} eventType - The type of event (e.g., 'VIDEO_PAUSE', 'QUIZ_SUBMIT')
     * @param {object} eventData - Additional context (e.g., { videoId: 1, timestamp: 120 })
     */
    log: async (eventType, eventData = {}) => {
        try {
            await api.post('/research/logs/', {
                event_type: eventType,
                event_data: eventData
            });
        } catch (error) {
            // Silently fail to not disrupt user experience
            console.warn('[ResearchLog] Failed to send log:', error);
        }
    },

    /**
     * Batch log events (Optional for high-frequency events)
     * @param {Array} logs - Array of { event_type, event_data }
     */
    batchLog: async (logs) => {
        if (!logs || logs.length === 0) return;
        try {
            await api.post('/research/logs/batch_log/', { logs });
        } catch (error) {
            console.warn('[ResearchLog] Failed to send batch logs:', error);
        }
    }
};

export default logger;
