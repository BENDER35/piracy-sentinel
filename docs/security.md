# Seguridad y privacidad

## Modelo de amenazas

| Riesgo | Mitigación |
|---|---|
| Fuga de datos del informe | Guarde los informes en una ubicación cifrada y con permisos mínimos. |
| Lectura del historial sin consentimiento | La subcomanda `history` es explícita y trabaja sobre una copia temporal. |
| Falsos positivos que dañen la reputación | Trate los hallazgos como indicios; revise el contexto antes de actuar. |
| Manipulación de la base de indicadores | Controle los permisos de `data/indicators.json` y verifique su origen. |
| Ejecución de binarios no confiables | Descargue los binarios sólo desde las releases oficiales y compruebe su hash. |
| Rutas maliciosas | No se sigue ningún enlace simbólico roto; se omiten errores de E/S. |

## Buenas prácticas

- Ejecute la herramienta con una cuenta sin privilegios.
- No analice directorios de otros usuarios sin autorización.
- Rote y elimine los informes cuando ya no sean necesarios.
- Registre quién ejecuta la auditoría, cuándo y con qué alcance.
- No publique nombres de personas ni rutas personales en los resultados.

## Verificación de artefactos

Cada release publica un ZIP con el código y los binarios. Para comprobar la
integridad:

```bash
sha256sum piracy-sentinel-1.0.0-release.zip
```

Compare el valor con el publicado en la release de GitHub/GitLab.

## Divulgación de vulnerabilidades

Si encuentra un fallo de seguridad, abra un *issue* privado o contacte con el
mantenedor antes de hacerlo público. No incluya datos personales en el informe.
