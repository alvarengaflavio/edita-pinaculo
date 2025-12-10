#!/bin/bash
# setup.sh - Script de instalação do Edita Pináculo

echo "🚀 Configurando o Edita Pináculo..."

# Verifica se o Python 3 está instalado
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 não encontrado. Instale com: sudo apt install python3"
    exit 1
fi

# Verifica se pip está instalado
if ! command -v pip3 &> /dev/null; then
    echo "📦 Instalando pip3..."
    sudo apt install python3-pip -y
fi

# Instala pacote para ambientes virtuais
echo "📦 Verificando python3-venv..."
if ! dpkg -l | grep -q python3-venv; then
    sudo apt install python3-venv -y
fi

# Cria ambiente virtual
echo "🔧 Criando ambiente virtual..."
python3 -m venv ./edita_pinaculo_env

# Ativa ambiente virtual
echo "⚡ Ativando ambiente virtual..."
source ./edita_pinaculo_env/bin/activate

# Instala dependências
echo "📦 Instalando dependências..."
pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "✅ Configuração concluída!"
echo ""
echo "📝 Para usar o editor:"
echo "   1. Ative o ambiente: source edita_pinaculo_env/bin/activate"
echo "   2. Execute: python3 main.py"
echo "   3. Desative com: deactivate"
echo ""