# Changelog

## [1.0.0] — 2026-12-08

### Añadido
- Motor de detección de indicios de piratería (nombres, texto, URLs, P2P).
- Base de indicadores editable en `data/indicators.json`.
- Comandos `scan`, `url`, `history` y `self-test`.
- Salidas en texto, JSON y CSV; códigos de salida para CI.
- Documentación y guía didáctica en español, inglés, bable, catalán y andaluz.
- Compilación para Linux, Windows y macOS; paquete multiplataforma `.pyz`.
- Espejo bidireccional GitHub ↔ GitLab y automatización cada 10 minutos.

### Seguridad
- Sin telemetría ni llamadas de red.
- El historial se analiza sobre una copia temporal y sólo si se solicita.
- No borra, mueve ni modifica archivos del usuario.

### Verificado
- 14 pruebas unitarias y autocomprobación integrada.
- Binario Linux y binario Windows (bajo Wine) ejecutan `self-test` correctamente.
- Binario macOS arm64 compilado y probado en GitHub Actions.
- Sincronización GitHub → GitLab y GitLab → GitHub comprobada.
