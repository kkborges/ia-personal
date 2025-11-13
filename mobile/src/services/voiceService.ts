import { Audio } from 'expo-av';
import * as Speech from 'expo-speech';
import { useAIStore } from '../store/aiStore';
import { api } from './api';

class VoiceService {
  private recording: Audio.Recording | null = null;
  private sound: Audio.Sound | null = null;

  async requestPermissions() {
    try {
      const { status } = await Audio.requestPermissionsAsync();
      return status === 'granted';
    } catch (error) {
      console.error('Error requesting permissions:', error);
      return false;
    }
  }

  async startRecording() {
    try {
      const hasPermission = await this.requestPermissions();
      if (!hasPermission) {
        throw new Error('Microphone permission not granted');
      }

      await Audio.setAudioModeAsync({
        allowsRecordingIOS: true,
        playsInSilentModeIOS: true,
      });

      const { recording } = await Audio.Recording.createAsync(
        Audio.RecordingOptionsPresets.HIGH_QUALITY
      );

      this.recording = recording;
      useAIStore.getState().setIsRecording(true);
      console.log('Recording started');
    } catch (error) {
      console.error('Failed to start recording:', error);
      throw error;
    }
  }

  async stopRecording() {
    try {
      if (!this.recording) {
        throw new Error('No recording in progress');
      }

      await this.recording.stopAndUnloadAsync();
      const uri = this.recording.getURI();
      this.recording = null;
      useAIStore.getState().setIsRecording(false);

      console.log('Recording stopped:', uri);
      return uri;
    } catch (error) {
      console.error('Failed to stop recording:', error);
      throw error;
    }
  }

  async processVoiceCommand(text: string) {
    try {
      // Add user message to conversations
      useAIStore.getState().addConversation({
        id: Date.now().toString(),
        text,
        response: '',
        timestamp: new Date().toISOString(),
        isUser: true,
      });

      // Send to API
      const response = await api.sendVoiceCommand(text);

      // Add AI response to conversations
      useAIStore.getState().addConversation({
        id: Date.now().toString() + '_response',
        text: '',
        response: response.response,
        timestamp: new Date().toISOString(),
        isUser: false,
      });

      // Speak response
      await this.speak(response.response);

      return response;
    } catch (error) {
      console.error('Error processing voice command:', error);

      // Offline fallback
      const fallbackResponse = this.getOfflineResponse(text);
      await this.speak(fallbackResponse);

      return { response: fallbackResponse };
    }
  }

  async speak(text: string) {
    try {
      await Speech.speak(text, {
        language: 'pt-BR',
        pitch: 1.0,
        rate: 1.0,
      });
    } catch (error) {
      console.error('Error speaking:', error);
    }
  }

  stop() {
    Speech.stop();
  }

  // Simple offline responses
  private getOfflineResponse(text: string): string {
    const lowerText = text.toLowerCase();

    if (lowerText.includes('olá') || lowerText.includes('oi')) {
      return 'Olá! Como posso ajudar?';
    }

    if (lowerText.includes('como você está') || lowerText.includes('tudo bem')) {
      return 'Estou bem, obrigada! Mas estou em modo offline no momento.';
    }

    if (lowerText.includes('que horas')) {
      const now = new Date();
      return `São ${now.getHours()} horas e ${now.getMinutes()} minutos.`;
    }

    if (lowerText.includes('tchau') || lowerText.includes('até logo')) {
      return 'Até logo! Foi um prazer ajudar.';
    }

    return 'Estou em modo offline. Funcionalidade limitada disponível.';
  }
}

export const voiceService = new VoiceService();
