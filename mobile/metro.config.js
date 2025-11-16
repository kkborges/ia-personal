/**
 * Metro configuration for React Native
 * https://github.com/facebook/react-native
 */

const { getDefaultConfig } = require('expo/metro-config');

const config = getDefaultConfig(__dirname);

// Adicionar extensões customizadas se necessário
config.resolver.assetExts.push(
  // Assets de áudio
  'mp3',
  'wav',
  'aac',
  'ogg',
  'm4a',
  // Assets de modelo ML (se necessário)
  'tflite',
  'pb'
);

// Configurações de transformação
config.transformer = {
  ...config.transformer,
  babelTransformerPath: require.resolve('metro-react-native-babel-transformer'),
  minifierPath: 'metro-minify-terser',
  minifierConfig: {
    ecma: 8,
    keep_classnames: true,
    keep_fnames: true,
    module: true,
    mangle: {
      module: true,
      keep_classnames: true,
      keep_fnames: true,
    },
  },
};

// Configurações de servidor
config.server = {
  ...config.server,
  port: 8081,
};

module.exports = config;
