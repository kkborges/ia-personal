# Dockerfile para build do app mobile React Native
FROM node:18-alpine

# Instalar dependências do sistema
RUN apk add --no-cache \
    git \
    bash \
    curl \
    python3 \
    make \
    g++

# Criar diretório de trabalho
WORKDIR /app

# Copiar package files
COPY package.json ./
COPY package-lock.json* ./

# Instalar dependências
RUN npm ci --legacy-peer-deps

# Copiar código fonte
COPY . .

# Expor porta do Metro bundler
EXPOSE 8081

# Comando padrão
CMD ["npm", "start"]
