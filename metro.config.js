// Configuração do Metro (o "empacotador" do Expo).
// Mandamos ele ignorar a pasta backend/ (Python, .venv, banco), para não ficar lento.
const path = require('path');
const { getDefaultConfig } = require('expo/metro-config');

const config = getDefaultConfig(__dirname);

const backendDir = path.resolve(__dirname, 'backend').replace(/[\\/]/g, '[\\\\/]');
config.resolver.blockList = [new RegExp(`^${backendDir}[\\\\/].*`)];

module.exports = config;
