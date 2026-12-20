# Semana 3: comparación de paradigmas

## Autor

Efrain Yupanqui

## Descripción

Este trabajo resuelve el registro y la presentación de información básica de
mascotas mediante dos enfoques:

- **Programación tradicional:** usa funciones, variables y datos ingresados por
  teclado, sin definir clases.
- **Programación orientada a objetos:** define la clase `Mascota`, cuyos objetos
  guardan nombre, especie y edad, muestran sus datos y hacen un sonido.

## Estructura

```text
programacion_tradicional/
└── tradicional.py

programacion_poo/
├── main.py
└── mascota.py
```

## Ejecución

Desde esta carpeta, ejecute:

```bash
python programacion_tradicional/tradicional.py
python programacion_poo/main.py
```

## Reflexión

En la programación tradicional, los datos se reciben y se pasan entre funciones,
por lo que la solución funciona bien cuando el programa es pequeño. En POO, los
atributos y comportamientos relacionados se agrupan en la clase `Mascota`;
después, cada objeto mantiene su propia información y puede usar los mismos
métodos. Esto facilita representar varias mascotas y extender el sistema sin
repetir la lógica de presentación.
