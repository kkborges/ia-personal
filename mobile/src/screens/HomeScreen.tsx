import React, { useEffect, useState } from 'react';
import {
  View,
  Text,
  StyleSheet,
  ScrollView,
  RefreshControl,
  TouchableOpacity,
  Alert,
} from 'react-native';
import { Ionicons } from '@expo/vector-icons';
import { useAIStore } from '../store/aiStore';
import { api } from '../services/api';
import VoiceButton from '../components/VoiceButton';
import StatusCard from '../components/StatusCard';

export default function HomeScreen() {
  const { aiState, isOnline, setAIState, setIsOnline } = useAIStore();
  const [refreshing, setRefreshing] = useState(false);
  const [status, setStatus] = useState<any>(null);

  useEffect(() => {
    loadStatus();
    const interval = setInterval(loadStatus, 5000);
    return () => clearInterval(interval);
  }, []);

  const loadStatus = async () => {
    try {
      const data = await api.getStatus();
      setStatus(data);
      setAIState(data.state);
      setIsOnline(true);
    } catch (error) {
      console.error('Error loading status:', error);
      setIsOnline(false);
      setAIState('offline');
    }
  };

  const onRefresh = async () => {
    setRefreshing(true);
    await loadStatus();
    setRefreshing(false);
  };

  const toggleMute = async () => {
    try {
      const newState = aiState === 'muted' ? 'listening' : 'muted';
      await api.changeState(newState);
      setAIState(newState);
    } catch (error) {
      Alert.alert('Erro', 'Não foi possível alterar o estado');
    }
  };

  const getStateColor = () => {
    switch (aiState) {
      case 'listening': return '#10b981';
      case 'muted': return '#f59e0b';
      case 'offline': return '#ef4444';
      case 'processing': return '#3b82f6';
      default: return '#6b7280';
    }
  };

  const getStateText = () => {
    switch (aiState) {
      case 'listening': return 'Ouvindo';
      case 'muted': return 'Mudo';
      case 'offline': return 'Offline';
      case 'processing': return 'Processando';
      default: return 'Ocioso';
    }
  };

  return (
    <ScrollView
      style={styles.container}
      refreshControl={
        <RefreshControl refreshing={refreshing} onRefresh={onRefresh} />
      }
    >
      <View style={styles.content}>
        {/* Status Header */}
        <View style={styles.statusHeader}>
          <View style={[styles.statusDot, { backgroundColor: getStateColor() }]} />
          <Text style={styles.statusText}>{getStateText()}</Text>
        </View>

        {/* Voice Button */}
        <View style={styles.voiceButtonContainer}>
          <VoiceButton />
          <Text style={styles.voiceHint}>
            {aiState === 'muted' ? 'Toque para ativar' : 'Toque para falar'}
          </Text>
        </View>

        {/* Quick Actions */}
        <View style={styles.quickActions}>
          <TouchableOpacity
            style={styles.actionButton}
            onPress={toggleMute}
          >
            <Ionicons
              name={aiState === 'muted' ? 'mic' : 'mic-off'}
              size={24}
              color="#fff"
            />
            <Text style={styles.actionText}>
              {aiState === 'muted' ? 'Ativar' : 'Silenciar'}
            </Text>
          </TouchableOpacity>
        </View>

        {/* Status Cards */}
        <View style={styles.statusCards}>
          <StatusCard
            title="Estado do Sistema"
            value={status?.status || 'Carregando...'}
            icon="analytics"
            iconColor="#3b82f6"
          />

          <StatusCard
            title="Conexão"
            value={isOnline ? 'Online' : 'Offline'}
            icon="wifi"
            iconColor={isOnline ? '#10b981' : '#ef4444'}
          />

          <StatusCard
            title="Modo de Escuta"
            value={status?.is_listening ? 'Ativo' : 'Inativo'}
            icon="ear"
            iconColor={status?.is_listening ? '#10b981' : '#6b7280'}
          />
        </View>

        {/* Offline Warning */}
        {!isOnline && (
          <View style={styles.offlineWarning}>
            <Ionicons name="warning" size={20} color="#f59e0b" />
            <Text style={styles.offlineText}>
              Modo Offline - Funcionalidade Limitada
            </Text>
          </View>
        )}
      </View>
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#0f172a',
  },
  content: {
    padding: 16,
  },
  statusHeader: {
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'center',
    marginVertical: 16,
  },
  statusDot: {
    width: 12,
    height: 12,
    borderRadius: 6,
    marginRight: 8,
  },
  statusText: {
    fontSize: 18,
    fontWeight: 'bold',
    color: '#fff',
    textTransform: 'uppercase',
  },
  voiceButtonContainer: {
    alignItems: 'center',
    marginVertical: 32,
  },
  voiceHint: {
    marginTop: 16,
    fontSize: 14,
    color: '#94a3b8',
  },
  quickActions: {
    flexDirection: 'row',
    justifyContent: 'center',
    marginVertical: 16,
  },
  actionButton: {
    backgroundColor: '#1e293b',
    borderRadius: 12,
    padding: 16,
    marginHorizontal: 8,
    alignItems: 'center',
    minWidth: 120,
    borderWidth: 1,
    borderColor: '#334155',
  },
  actionText: {
    color: '#fff',
    marginTop: 8,
    fontSize: 12,
  },
  statusCards: {
    marginTop: 16,
  },
  offlineWarning: {
    flexDirection: 'row',
    alignItems: 'center',
    backgroundColor: '#78350f',
    borderRadius: 12,
    padding: 16,
    marginTop: 16,
    borderWidth: 1,
    borderColor: '#f59e0b',
  },
  offlineText: {
    color: '#fbbf24',
    marginLeft: 8,
    flex: 1,
  },
});
