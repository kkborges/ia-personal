import React from 'react';
import {
  View,
  Text,
  StyleSheet,
  FlatList,
} from 'react-native';
import { Ionicons } from '@expo/vector-icons';
import { useAIStore, Conversation } from '../store/aiStore';

export default function ConversationsScreen() {
  const { conversations } = useAIStore();

  const renderConversation = ({ item }: { item: Conversation }) => (
    <View style={[
      styles.messageContainer,
      item.isUser ? styles.userMessage : styles.aiMessage
    ]}>
      <View style={styles.messageHeader}>
        <Ionicons
          name={item.isUser ? 'person' : 'chatbubble-ellipses'}
          size={16}
          color={item.isUser ? '#3b82f6' : '#10b981'}
        />
        <Text style={styles.messageTime}>
          {new Date(item.timestamp).toLocaleTimeString('pt-BR', {
            hour: '2-digit',
            minute: '2-digit'
          })}
        </Text>
      </View>

      <Text style={styles.messageText}>
        {item.isUser ? item.text : item.response}
      </Text>
    </View>
  );

  return (
    <View style={styles.container}>
      {conversations.length > 0 ? (
        <FlatList
          data={[...conversations].reverse()}
          renderItem={renderConversation}
          keyExtractor={(item) => item.id}
          contentContainerStyle={styles.list}
          inverted
        />
      ) : (
        <View style={styles.emptyState}>
          <Ionicons name="chatbubbles-outline" size={64} color="#475569" />
          <Text style={styles.emptyText}>
            Nenhuma conversa ainda
          </Text>
          <Text style={styles.emptySubtext}>
            Comece a falar com a IA na tela inicial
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
  list: {
    padding: 16,
  },
  messageContainer: {
    backgroundColor: '#1e293b',
    borderRadius: 12,
    padding: 12,
    marginBottom: 8,
    maxWidth: '80%',
    borderWidth: 1,
    borderColor: '#334155',
  },
  userMessage: {
    alignSelf: 'flex-end',
    borderColor: '#3b82f6',
  },
  aiMessage: {
    alignSelf: 'flex-start',
    borderColor: '#10b981',
  },
  messageHeader: {
    flexDirection: 'row',
    alignItems: 'center',
    marginBottom: 4,
  },
  messageTime: {
    fontSize: 11,
    color: '#94a3b8',
    marginLeft: 4,
  },
  messageText: {
    fontSize: 14,
    color: '#fff',
    lineHeight: 20,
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
