# AI_Project — Actividad Formativa: GitHub Copilot

Documentación paso a paso del desarrollo del sistema de recomendación en Python utilizando **GitHub** y **GitHub Copilot** en Visual Studio Code.

---

## 1. Creación de cuenta de estudiante en GitHub
Se creó e inició sesión en GitHub utilizando la cuenta institucional de estudiante para habilitar los beneficios de **GitHub Copilot**.

![Cuenta de estudiante en GitHub](image.png)

---

## 2. Creación del repositorio en GitHub
Se creó el repositorio `AI_Project` en GitHub inicializado con un archivo `README.md`.

![Creación del repositorio AI_Project](<Captura de pantalla 2026-11-30 111238.png>)

---

## 3. Vinculación en Visual Studio Code y clonación
Se inició sesión con la cuenta de GitHub dentro de Visual Studio Code y se clonó el repositorio de forma local mediante la terminal integrada (`git clone`).

![Clonación del repositorio en VS Code](<Captura de pantalla 2026-11-30 111857.png>)

---

## 4. Generación del código con GitHub Copilot
Dentro del proyecto se creó el archivo `recommendation_system.py` y se utilizó **GitHub Copilot** para generar el modelo de clasificación con `KNeighborsClassifier` (`scikit-learn`), `pandas` y `numpy`, además del archivo de prueba `products.csv`.

![Captura del codigo](image-1.png)

---

## 5. Subida de cambios al repositorio remoto
Finalmente, se agregaron los archivos al control de versiones y se subieron a la rama `main` en GitHub mediante los comandos `git add .`, `git commit` y `git push -u origin main`.