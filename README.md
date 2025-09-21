# 🌳 Merkle Tree Utility

Простой Python-проект для работы с **Merkle Tree**.

## 🚀 Установка
```bash
git clone https://github.com/YOUR_USERNAME/merkle-tree-utility.git
cd merkle-tree-utility
python -m venv .venv
.venv\Scripts\activate      # для Windows
pip install -r requirements.txt
```

## ▶️ Использование
```python
from merkle.merkle import MerkleTree

data = ["a", "b", "c", "d"]
tree = MerkleTree(data)
print("Merkle Root:", tree.get_root())
```

## ✅ Запуск тестов
```bash
pytest
```

## 📜 Лицензия
MIT
