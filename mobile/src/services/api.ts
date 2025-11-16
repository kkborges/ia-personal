import axios from 'axios';
import { useAIStore } from '../store/aiStore';

const createApiClient = () => {
  const apiUrl = useAIStore.getState().apiUrl;

  return axios.create({
    baseURL: `${apiUrl}/api/v1`,
    timeout: 10000,
    headers: {
      'Content-Type': 'application/json',
    },
  });
};

export const api = {
  getStatus: async () => {
    try {
      const client = createApiClient();
      const response = await client.get('/status');
      return response.data;
    } catch (error) {
      console.error('Error getting status:', error);
      throw error;
    }
  },

  changeState: async (state: string) => {
    try {
      const client = createApiClient();
      const response = await client.post('/state', { state });
      return response.data;
    } catch (error) {
      console.error('Error changing state:', error);
      throw error;
    }
  },

  getRoutines: async (minConfidence: number = 0.7) => {
    try {
      const client = createApiClient();
      const response = await client.get('/routines', {
        params: { min_confidence: minConfidence }
      });
      return response.data;
    } catch (error) {
      console.error('Error getting routines:', error);
      throw error;
    }
  },

  sendVoiceCommand: async (text: string) => {
    try {
      const client = createApiClient();
      const response = await client.post('/voice/command', { text });
      return response.data;
    } catch (error) {
      console.error('Error sending voice command:', error);
      throw error;
    }
  },

  getSuggestions: async () => {
    try {
      const client = createApiClient();
      const response = await client.get('/suggestions');
      return response.data;
    } catch (error) {
      console.error('Error getting suggestions:', error);
      throw error;
    }
  },

  getHealth: async () => {
    try {
      const client = createApiClient();
      const response = await client.get('/health');
      return response.data;
    } catch (error) {
      console.error('Error getting health:', error);
      throw error;
    }
  },
};
