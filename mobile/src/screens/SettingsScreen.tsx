import React, { useState } from 'react';
import {
  View,
  Text,
  StyleSheet,
  TextInput,
  TouchableOpacity,
  ScrollView,
  Alert,
} from 'react-native';
import { Ionicons } from '@expo/vector-icons';
import { useAIStore } from '../store/aiStore';

export default function SettingsScreen() {
  const { apiUrl, setApiUrl } = useAIStore();
  const [tempUrl, setTempUrl] = useState(apiUrl);

  const handleSave = async () => {
    if (!tempUrl.startsWith('http://') && !tempUrl.startsWith('https://')) {
      Alert.alert('Erro', 'URL deve começar com http:// ou https://');
      return;
    }

    setApiUrl(tempUrl);
    Alert.alert('Sucesso', 'Configurações salvas!');
  };

  const handleReset = () => {
    setTempUrl('http://192.168.1.100:8000');
  };

  return (
    <ScrollView style={styles.container}>
      <View style={styles.content}>
        {/* API Configuration */}
        <View style={styles.section}>
          <View style={styles.sectionHeader}>
            <Ionicons name="server" size={24} color="#3b82f6" />
            <Text style={styles.sectionTitle}>Servidor API</Text>
          </View>

          <Text style={styles.label}>URL do Backend</Text>
          <TextInput
            style={styles.input}
            value={tempUrl}
            onChangeText={setTempUrl}
            placeholder="http://192.168.1.100:8000"
            placeholderTextColor="#475569"
            autoCapitalize="none"
            autoCorrect={false}
            keyboardType="url"
          />

          <Text style={styles.hint}>
            Altere para o endereço IP do seu servidor local
          </Text>

          <View style={styles.buttonGroup}>
            <TouchableOpacity
              style={[styles.button, styles.resetButton]}
              onPress={handleReset}
            >
              <Ionicons name="refresh" size={20} color="#fff" />
              <Text style={styles.buttonText}>Resetar</Text>
            </TouchableOpacity>

            <TouchableOpacity
              style={[styles.button, styles.saveButton]}
              onPress={handleSave}
            >
              <Ionicons name="save" size={20} color="#fff" />
              <Text style={styles.buttonText}>Salvar</Text>
            </TouchableOpacity>
          </View>
        </View>

        {/* Voice Settings */}
        <View style={styles.section}>
          <View style={styles.sectionHeader}>
            <Ionicons name="mic" size={24} color="#10b981" />
            <Text style={styles.sectionTitle}>Voz</Text>
          </View>

          <View style={styles.settingRow}>
            <Text style={styles.settingLabel}>Idioma</Text>
            <Text style={styles.settingValue}>Português (BR)</Text>
          </View>

          <View style={styles.settingRow}>
            <Text style={styles.settingLabel}>Velocidade de Fala</Text>
            <Text style={styles.settingValue}>Normal</Text>
          </View>
        </View>

        {/* About */}
        <View style={styles.section}>
          <View style={styles.sectionHeader}>
            <Ionicons name="information-circle" size={24} color="#8b5cf6" />
            <Text style={styles.sectionTitle}>Sobre</Text>
          </View>

          <View style={styles.settingRow}>
            <Text style={styles.settingLabel}>Versão</Text>
            <Text style={styles.settingValue}>1.0.0</Text>
          </View>

          <View style={styles.settingRow}>
            <Text style={styles.settingLabel}>Desenvolvido por</Text>
            <Text style={styles.settingValue}>Kleber Borges</Text>
          </View>
        </View>

        {/* Info Card */}
        <View style={styles.infoCard}>
          <Ionicons name="bulb" size={20} color="#f59e0b" />
          <Text style={styles.infoText}>
            Configure o endereço IP do servidor backend para conectar.
            Use o IP da sua máquina na rede local (ex: 192.168.1.100).
          </Text>
        </View>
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
  section: {
    backgroundColor: '#1e293b',
    borderRadius: 12,
    padding: 16,
    marginBottom: 16,
    borderWidth: 1,
    borderColor: '#334155',
  },
  sectionHeader: {
    flexDirection: 'row',
    alignItems: 'center',
    marginBottom: 16,
  },
  sectionTitle: {
    fontSize: 18,
    fontWeight: 'bold',
    color: '#fff',
    marginLeft: 8,
  },
  label: {
    fontSize: 14,
    color: '#94a3b8',
    marginBottom: 8,
  },
  input: {
    backgroundColor: '#0f172a',
    borderWidth: 1,
    borderColor: '#334155',
    borderRadius: 8,
    padding: 12,
    color: '#fff',
    fontSize: 14,
  },
  hint: {
    fontSize: 12,
    color: '#64748b',
    marginTop: 8,
  },
  buttonGroup: {
    flexDirection: 'row',
    marginTop: 16,
    gap: 8,
  },
  button: {
    flex: 1,
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'center',
    padding: 12,
    borderRadius: 8,
    gap: 8,
  },
  resetButton: {
    backgroundColor: '#475569',
  },
  saveButton: {
    backgroundColor: '#3b82f6',
  },
  buttonText: {
    color: '#fff',
    fontSize: 14,
    fontWeight: '600',
  },
  settingRow: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    paddingVertical: 12,
    borderBottomWidth: 1,
    borderBottomColor: '#334155',
  },
  settingLabel: {
    fontSize: 14,
    color: '#94a3b8',
  },
  settingValue: {
    fontSize: 14,
    color: '#fff',
    fontWeight: '500',
  },
  infoCard: {
    flexDirection: 'row',
    backgroundColor: '#78350f',
    borderRadius: 12,
    padding: 16,
    borderWidth: 1,
    borderColor: '#f59e0b',
    gap: 12,
  },
  infoText: {
    flex: 1,
    fontSize: 13,
    color: '#fbbf24',
    lineHeight: 18,
  },
});
