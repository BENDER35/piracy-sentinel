# Notas de diseño

## Principios

1. **Defensivo por diseño.** No implementa descargas, clientes P2P ni evasión
   de protecciones. Sólo lectura y análisis.
2. **Local primero.** Sin telemetría ni llamadas de red.
3. **Indicios, no veredictos.** Cada hallazgo incluye categoría, severidad,
   evidencia y una recomendación.
4. **Configurable.** La base de indicadores es JSON y se puede sustituir o
   ampliar.
5. **Seguro por defecto.** No borra, no mueve y no modifica archivos del
   usuario; el historial se copia a un temporal.

## Arquitectura

```
CLI (argparse)
   └── Sentinel
        ├── analyze_name(path)      nombre + extensión + grupos
        ├── analyze_text(text)      enlaces P2P, dominios, palabras clave
        ├── analyze_url(url)        dominio, esquema, extensión, ruta
        └── _keep(findings)         filtro por severidad
   └── Report (dataclass) -> text | json | csv
```

- `load_indicators()` fusiona una base parcial del usuario con la integrada.
- `_iter_files()` recorre sin seguir enlaces simbólicos y omite directorios
  ruidosos (`.git`, `node_modules`, etc.).
- `analyze_file()` limita la lectura a `--max-content-bytes` y evita binarios.

## Decisiones

- **Sin dependencias**: facilita auditar el código y compilar en cualquier SO.
- **Salida JSON estable**: pensada para integrarse en SIEM o scripts.
- **Código de salida 2** cuando hay hallazgos: permite usarlo en CI.
- **Umbral de severidad** para controlar falsos positivos.
- **Historial opcional**: la privacidad manda; no se analiza por defecto.

## Extensiones futuras

- Exportación SARIF para integración con revisores de código.
- Firma de la base de indicadores (por ejemplo, con `minisign`).
- Modo servidor para inventarios agregados (con consentimiento explícito).
- Listas de hashes de muestras proporcionadas por el propio usuario.
