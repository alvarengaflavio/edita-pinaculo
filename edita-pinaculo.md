# RESUMÃO: Ambiente Virtual Python + PySide6

## 1. INSTALAÇÃO DO AMBIENTE VIRTUAL (Debian/Ubuntu)

```bash
# Instalar suporte para ambientes virtuais
sudo apt update
sudo apt install python3.13-venv

# Criar o ambiente virtual
python3 -m venv ~/sts_editor_env

# Ativar o ambiente virtual
source ~/sts_editor_env/bin/activate
```

## 2. INSTALAÇÃO DO PYSIDE6

```bash
# Com o ambiente virtual ATIVADO:
pip install PySide6
```

## 3. CÓDIGO CORRIGIDO (importações para PySide6)

```python
import os, base64, json, sys
from PySide6 import QtCore, QtGui, QtUiTools
from PySide6.QtWidgets import QApplication, QDialog, QTableWidgetItem, QFileDialog
from PySide6.QtCore import QFile, Qt  # Importar Qt aqui!

# Resto do código permanece similar...
```

## 4. EXECUÇÃO DO SCRIPT

```bash
# Sempre com o ambiente virtual ATIVADO:
source ~/sts_editor_env/bin/activate
python3 main.py
```

## 5. COMANDOS ÚTEIS

```bash
# Verificar se o ambiente está ativo (deve mostrar o caminho do venv)
which python3
pip list

# Desativar o ambiente virtual (quando terminar)
deactivate

# Reativar (sempre que for usar)
source ~/sts_editor_env/bin/activate
```

## 6. ESTRUTURA FINAL

```
sts_editor/
├── main.py
├── ui/
│   └── sts.ui
└── sts_editor_env/ (ambiente virtual)
```

## PROBLEMAS RESOLVIDOS:

1. **`ModuleNotFoundError: No module named 'PySide'`** → Usar PySide6
2. **`externally-managed-environment`** → Usar ambiente virtual
3. **`segmentation fault`** → PySide2 antigo, migrar para PySide6
4. **`AttributeError: no attribute 'QDialog'`** → Corrigir imports do PySide6
5. **`NameError: name 'Qt' is not defined`** → Importar Qt explicitamente

## FLUXO DE TRABALHO:

1. **Sempre ativar** o ambiente virtual antes de executar
2. **Manter o PySide6** instalado apenas no ambiente virtual
3. **Usar imports corretos** do PySide6

Pronto! Agora seu editor do Slay the Spire deve funcionar corretamente! 🎮
