# Consumidor independiente de VulnMiner

Esta API mínima sirve para verificar la integración reutilizable. No copia el motor, dataset ni modelo. El workflow invoca una revisión inmutable de `Elxicor/VulnMiner` y analiza este repositorio.

```sh
python -m pip install .
uvicorn app:app --port 8000
```
