import React, { useEffect, useState } from 'react';
import {
  View,
  Text,
  StyleSheet,
  FlatList,
  RefreshControl,
} from 'react-native';
import { Ionicons } from '@expo/vector-icons';
import { useAIStore, Routine } from '../store/aiStore';
import { api } from '../services/api';

export default function RoutinesScreen() {
  const { routines, setRoutines } = useAIStore();
  const [refreshing, setRefreshing] = useState(false);

  useEffect(() => {
    loadRoutines();
  }, []);

  const loadRoutines = async () => {
    try {
      const data = await api.getRoutines();
      setRoutines(data);
    } catch (error) {
      console.error('Error loading routines:', error);
    }
  };

  const onRefresh = async () => {
    setRefreshing(true);
    await loadRoutines();
    setRefreshing(false);
  };

  const renderRoutine = ({ item }: { item: Routine }) => (
    <View style={styles.routineCard}>
      <View style={styles.routineHeader}>
        <Ionicons name="calendar" size={20} color="#3b82f6" />
        <Text style={styles.routineDescription}>{item.description}</Text>
      </View>

      <View style={styles.routineStats}>
        <View style={styles.stat}>
          <Text style={styles.statLabel}>Confiança</Text>
          <Text style={styles.statValue}>
            {(item.confidence * 100).toFixed(0)}%
          </Text>
        </View>

        <View style={styles.stat}>
          <Text style={styles.statLabel}>Ocorrências</Text>
          <Text style={styles.statValue}>{item.occurrences}</Text>
        </View>
      </View>

      <View style={styles.progressBar}>
        <View
          style={[
            styles.progressFill,
            { width: `${item.confidence * 100}%` }
          ]}
        />
      </View>
    </View>
  );

  return (
    <View style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.title}>Rotinas Aprendidas</Text>
        <Text style={styles.subtitle}>
          Padrões detectados automaticamente
        </Text>
      </View>

      {routines.length > 0 ? (
        <FlatList
          data={routines}
          renderItem={renderRoutine}
          keyExtractor={(item) => item.id.toString()}
          refreshControl={
            <RefreshControl refreshing={refreshing} onRefresh={onRefresh} />
          }
          contentContainerStyle={styles.list}
        />
      ) : (
        <View style={styles.emptyState}>
          <Ionicons name="calendar-outline" size={64} color="#475569" />
          <Text style={styles.emptyText}>
            Nenhuma rotina detectada ainda
          </Text>
          <Text style={styles.emptySubtext}>
            Continue usando a IA e ela aprenderá seus padrões
          </Text>
        </View>
      )}
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#0f172a',
  },
  header: {
    padding: 16,
    borderBottomWidth: 1,
    borderBottomColor: '#334155',
  },
  title: {
    fontSize: 24,
    fontWeight: 'bold',
    color: '#fff',
  },
  subtitle: {
    fontSize: 14,
    color: '#94a3b8',
    marginTop: 4,
  },
  list: {
    padding: 16,
  },
  routineCard: {
    backgroundColor: '#1e293b',
    borderRadius: 12,
    padding: 16,
    marginBottom: 12,
    borderWidth: 1,
    borderColor: '#334155',
  },
  routineHeader: {
    flexDirection: 'row',
    alignItems: 'center',
    marginBottom: 12,
  },
  routineDescription: {
    fontSize: 16,
    color: '#fff',
    marginLeft: 8,
    flex: 1,
  },
  routineStats: {
    flexDirection: 'row',
    justifyContent: 'space-around',
    marginBottom: 12,
  },
  stat: {
    alignItems: 'center',
  },
  statLabel: {
    fontSize: 12,
    color: '#94a3b8',
    marginBottom: 4,
  },
  statValue: {
    fontSize: 18,
    fontWeight: 'bold',
    color: '#fff',
  },
  progressBar: {
    height: 4,
    backgroundColor: '#334155',
    borderRadius: 2,
    overflow: 'hidden',
  },
  progressFill: {
    height: '100%',
    backgroundColor: '#3b82f6',
  },
  emptyState: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
    padding: 32,
  },
  emptyText: {
    fontSize: 18,
    fontWeight: 'bold',
    color: '#fff',
    marginTop: 16,
    textAlign: 'center',
  },
  emptySubtext: {
    fontSize: 14,
    color: '#94a3b8',
    marginTop: 8,
    textAlign: 'center',
  },
});
