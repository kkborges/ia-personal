import { create } from 'zustand';
import AsyncStorage from '@react-native-async-storage/async-storage';

export type AIState = 'listening' | 'muted' | 'offline' | 'processing' | 'idle';

export interface Routine {
  id: number;
  description: string;
  confidence: number;
  occurrences: number;
  pattern: any;
}

export interface Conversation {
  id: string;
  text: string;
  response: string;
  timestamp: string;
  isUser: boolean;
}

interface AIStore {
  // State
  aiState: AIState;
  isOnline: boolean;
  isRecording: boolean;
  routines: Routine[];
  conversations: Conversation[];
  apiUrl: string;

  // Actions
  setAIState: (state: AIState) => void;
  setIsOnline: (online: boolean) => void;
  setIsRecording: (recording: boolean) => void;
  setRoutines: (routines: Routine[]) => void;
  addConversation: (conversation: Conversation) => void;
  setApiUrl: (url: string) => void;
  loadSettings: () => Promise<void>;
  saveSettings: () => Promise<void>;
}

export const useAIStore = create<AIStore>((set, get) => ({
  // Initial state
  aiState: 'idle',
  isOnline: true,
  isRecording: false,
  routines: [],
  conversations: [],
  apiUrl: 'http://192.168.1.100:8000', // Alterar para o IP do seu servidor

  // Actions
  setAIState: (state) => set({ aiState: state }),

  setIsOnline: (online) => set({ isOnline: online }),

  setIsRecording: (recording) => set({ isRecording: recording }),

  setRoutines: (routines) => set({ routines }),

  addConversation: (conversation) =>
    set((state) => ({
      conversations: [...state.conversations, conversation].slice(-50) // Keep last 50
    })),

  setApiUrl: (url) => {
    set({ apiUrl: url });
    get().saveSettings();
  },

  loadSettings: async () => {
    try {
      const apiUrl = await AsyncStorage.getItem('apiUrl');
      if (apiUrl) {
        set({ apiUrl });
      }
    } catch (error) {
      console.error('Error loading settings:', error);
    }
  },

  saveSettings: async () => {
    try {
      const { apiUrl } = get();
      await AsyncStorage.setItem('apiUrl', apiUrl);
    } catch (error) {
      console.error('Error saving settings:', error);
    }
  },
}));
