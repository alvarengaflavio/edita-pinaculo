#!/bin/bash
# run.sh - Script para executar o Edita Pináculo

# Verifica se o ambiente virtual existe
if [ ! -d "edita_pinaculo_env" ]; then
    echo "❌ Ambiente virtual não encontrado."
    echo "Execute primeiro: ./setup.sh"
    exit 1
fi

# Ativa o ambiente virtual
echo "⚡ Ativando ambiente virtual..."
source ./edita_pinaculo_env/bin/activate

# Verifica se as dependências estão instaladas
if ! python3 -c "import PySide6" 2>/dev/null; then
    echo "📦 Instalando dependências..."
    pip install -r requirements.txt
fi

# Executa o editor
echo "🚀 Iniciando Edita Pináculo..."
python3 main.py

# Desativa o ambiente virtual após execução
deactivate
echo "👋 Ambiente virtual desativado."
