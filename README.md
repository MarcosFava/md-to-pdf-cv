# md-to-pdf-cv

Convierte un CV (o cualquier documento) escrito en **Markdown** a un **PDF limpio y compatible con sistemas ATS** (los filtros automáticos que usan las empresas para leer currículums).

Escribís tu CV una sola vez en texto plano y generás un PDF prolijo con un comando, sin pelearte con Word ni con plantillas.

## Por qué

- Mantener el CV en Markdown lo hace fácil de versionar con Git y de editar.
- El PDF resultante usa fuentes estándar y texto seleccionable, ideal para que los ATS lo lean correctamente.
- Sin dependencias pesadas: solo [`reportlab`](https://pypi.org/project/reportlab/).

## Instalación

```bash
pip install -r requirements.txt
```

## Uso

```bash
# Genera cv.pdf a partir de cv.md
python md_to_pdf.py cv.md

# Especificando la salida
python md_to_pdf.py cv.md -o Marcos_Fava_CV.pdf
```

## Formato soportado

| Markdown      | Resultado en el PDF                |
| ------------- | ---------------------------------- |
| `# Título`    | Encabezado principal (mayúsculas)  |
| `## Sección`  | Subtítulo de sección (mayúsculas)  |
| `### Subtítulo` | Subtítulo en negrita             |
| `- item`      | Ítem de lista                      |
| Texto normal  | Párrafo                            |

Ver [`ejemplo_cv.md`](ejemplo_cv.md) para un modelo completo.

## Stack

- Python 3.9+
- reportlab

## Licencia

[MIT](LICENSE)
