import React, { useState } from 'react';
import {
  TouchableOpacity,
  StyleSheet,
  Animated,
  View,
} from 'react-native';
import { Ionicons } from '@expo/vector-icons';
import { useAIStore } from '../store/aiStore';
import { voiceService } from '../services/voiceService';

export default function VoiceButton() {
  const { aiState, isRecording } = useAIStore();
  const [pulseAnim] = useState(new Animated.Value(1));

  React.useEffect(() => {
    if (isRecording) {
      Animated.loop(
        Animated.sequence([
          Animated.timing(pulseAnim, {
            toValue: 1.2,
            duration: 800,
            useNativeDriver: true,
          }),
          Animated.timing(pulseAnim, {
            toValue: 1,
            duration: 800,
            useNativeDriver: true,
          }),
        ])
      ).start();
    } else {
      pulseAnim.setValue(1);
    }
  }, [isRecording]);

  const handlePress = async () => {
    if (aiState === 'muted') {
      // Unmute first
      await useAIStore.getState().setAIState('listening');
    }

    if (isRecording) {
      // Stop recording and process
      try {
        await voiceService.stopRecording();
        // In a real implementation, you would:
        // 1. Convert audio to text (STT)
        // 2. Send to API
        // 3. Get response
        // 4. Speak response (TTS)

        // For now, simulate with text input
        const mockText = "Olá, como você está?";
        await voiceService.processVoiceCommand(mockText);
      } catch (error) {
        console.error('Error processing voice:', error);
      }
    } else {
      // Start recording
      try {
        await voiceService.startRecording();
      } catch (error) {
        console.error('Error starting recording:', error);
      }
    }
  };

  const getButtonColor = () => {
    if (aiState === 'offline') return '#ef4444';
    if (aiState === 'muted') return '#f59e0b';
    if (isRecording) return '#10b981';
    if (aiState === 'listening') return '#3b82f6';
    return '#6b7280';
  };

  const getIconName = (): keyof typeof Ionicons.glyphMap => {
    if (aiState === 'muted') return 'mic-off';
    if (isRecording) return 'stop-circle';
    return 'mic';
  };

  return (
    <TouchableOpacity
      style={styles.container}
      onPress={handlePress}
      activeOpacity={0.8}
    >
      <Animated.View
        style={[
          styles.button,
          {
            backgroundColor: getButtonColor(),
            transform: [{ scale: pulseAnim }],
          },
        ]}
      >
        <Ionicons name={getIconName()} size={64} color="#fff" />
      </Animated.View>

      {isRecording && (
        <View style={styles.recordingIndicator}>
          <View style={styles.recordingDot} />
        </View>
      )}
    </TouchableOpacity>
  );
}

const styles = StyleSheet.create({
  container: {
    alignItems: 'center',
    justifyContent: 'center',
  },
  button: {
    width: 120,
    height: 120,
    borderRadius: 60,
    alignItems: 'center',
    justifyContent: 'center',
    shadowColor: '#000',
    shadowOffset: {
      width: 0,
      height: 4,
    },
    shadowOpacity: 0.3,
    shadowRadius: 4.65,
    elevation: 8,
  },
  recordingIndicator: {
    position: 'absolute',
    top: 10,
    right: 10,
  },
  recordingDot: {
    width: 12,
    height: 12,
    borderRadius: 6,
    backgroundColor: '#ef4444',
  },
});
