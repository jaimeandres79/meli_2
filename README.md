# 📊 Análisis Exploratorio de Datos - Mercado Libre

Dashboard interactivo desarrollado con **Streamlit** para el análisis de datos transaccionales de Mercado Libre, incluyendo análisis descriptivo, exploratorio y modelos predictivos.

## 🎯 Características

### 8 Módulos de Análisis:

1. **📊 Overview** - KPIs principales y métricas generales
2. **💳 Medios de Pago** - Análisis de métodos de pago y distribución
3. **👥 Análisis Demográfico** - Segmentación por género y NSE
4. **📅 Estacionalidad** - Patrones temporales y tendencias
5. **🌎 Análisis Geográfico** - Comportamiento por país y ciudad
6. **🔍 Insights Avanzados** - Correlaciones y análisis estadísticos
7. **💡 Preguntas Adicionales** - 6 análisis profundos del comportamiento de usuarios
8. **🔮 Predicciones** - Modelos de Machine Learning para predecir comportamientos

## 🛠️ Requisitos Previos

### Python
- **Versión requerida**: Python 3.10 o superior (probado en Python 3.14)
- Verificar versión instalada:
  ```bash
  python3 --version
  ```

### Sistema Operativo
- ✅ macOS
- ✅ Linux
- ✅ Windows (usar PowerShell o WSL)

## 📦 Instalación

### 1. Obtener el proyecto

**Opción A: Si recibes el proyecto comprimido (.zip)**
```bash
# Descomprimir el archivo
unzip prueba_meli.zip
cd prueba_meli
```

**Opción B: Si tienes acceso al repositorio**
```bash
git clone <url-del-repositorio>
cd prueba_meli
```

**Opción C: Copiar archivos manualmente**
```bash
# Navega a la carpeta donde copiaste los archivos
cd ruta/a/prueba_meli
```

### 2. Crear entorno virtual

```bash
# Crear entorno virtual
python3 -m venv .venv

# Activar entorno virtual

# En macOS/Linux:
source .venv/bin/activate

# En Windows (PowerShell):
.venv\Scripts\Activate.ps1

# En Windows (CMD):
.venv\Scripts\activate.bat
```

### 3. Instalar dependencias

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Verificar instalación

```bash
pip list
```

Deberías ver las siguientes librerías instaladas:
- streamlit
- pandas
- plotly
- statsmodels
- scipy
- numpy
- scikit-learn

## 🚀 Ejecución

### Ejecutar el Dashboard

```bash
streamlit run dashboard_completo.py
```

El dashboard se abrirá automáticamente en tu navegador en:
- URL local: `http://localhost:8501`

Si el puerto 8501 está ocupado, puedes especificar otro:
```bash
streamlit run dashboard_completo.py --server.port 8503
```

### Ejecutar el Notebook Jupyter (Opcional)

Si deseas revisar el análisis en Jupyter:

```bash
# Instalar Jupyter (si no está instalado)
pip install jupyter

# Ejecutar Jupyter
jupyter notebook analisis_eda_meli.ipynb
```

## 📁 Estructura del Proyecto

```
prueba_meli/
├── README.md                      # Este archivo
├── requirements.txt               # Dependencias del proyecto
├── dashboard_completo.py          # Dashboard principal de Streamlit
├── analisis_eda_meli.ipynb       # Notebook Jupyter con análisis EDA
├── Data/
│   └── Base datos.csv            # Dataset de transacciones
└── .venv/                        # Entorno virtual (se crea al instalar)
```

## 📊 Datos

### Archivo de datos
- **Ubicación**: `Data/Base datos.csv`
- **Registros**: ~50,000 transacciones
- **Columnas**: 12 variables (DS, SIT_SITE_ID, FLOW, PAY_PAYMENT_METHOD_ID, etc.)

### Países incluidos
- 🇦🇷 Argentina (MLA)
- 🇧🇷 Brasil (MLB)
- 🇲🇽 México (MLM)

## 🎨 Funcionalidades del Dashboard

### Filtros Interactivos (Sidebar)
- 🌎 **País**: Filtrar por Argentina, Brasil o México
- 👤 **Género**: M, F, unknown
- 💼 **NSE**: high, mid high, mid, mid low, low, unknown
- 📅 **Rango de Fechas**: Selector de fechas personalizado

### Visualizaciones
- Gráficos de barras, líneas, scatter, heatmaps
- Mapas de correlación
- Visualizaciones 3D para segmentación
- Tablas interactivas con métricas calculadas

### Modelos Predictivos
1. **Predicción de Método de Pago**: Random Forest (~precisión reportada)
2. **Segmentación de Usuarios**: K-Means (4 clusters)
3. **Customer Lifetime Value**: Estimación CLV a 24 meses

## 🔧 Solución de Problemas

### Error: "ModuleNotFoundError"
```bash
# Asegúrate de tener el entorno virtual activado
source .venv/bin/activate  # macOS/Linux
.venv\Scripts\Activate.ps1  # Windows

# Reinstala las dependencias
pip install -r requirements.txt
```

### Error: "No module named 'pyarrow'"
Este proyecto NO requiere pyarrow. Si ves este error, es de una versión anterior. Usa `dashboard_completo.py` que no lo necesita.

### El dashboard no carga los datos
Verifica que el archivo `Data/Base datos.csv` existe y está en la ubicación correcta.

### Puerto ocupado
```bash
# Usar un puerto diferente
streamlit run dashboard_completo.py --server.port 8502
```

## 📝 Dependencias Detalladas

| Librería | Versión | Uso |
|----------|---------|-----|
| streamlit | 1.29.0 | Framework del dashboard |
| pandas | 2.1.4 | Manipulación de datos |
| plotly | 5.18.0 | Visualizaciones interactivas |
| statsmodels | 0.14.0 | Análisis estadísticos y tendencias |
| scipy | latest | Pruebas estadísticas |
| numpy | latest | Operaciones numéricas |
| scikit-learn | latest | Modelos de Machine Learning |

## 🎓 Preguntas Respondidas

### Análisis Principal (Tabs 1-6)
1. ✅ Cantidad de pagos por tipo de método
2. ✅ Monto gastado por flow
3. ✅ Comparación de género y NSE
4. ✅ Estacionalidad semanal
5. ✅ Preferencias de pago por ciudad
6. ✅ Variación de monto por método y género

### Insights Adicionales (Tab 7)
1. ✅ Combinación edad-género de mayor valor
2. ✅ Métodos de pago de usuarios alto valor
3. ✅ Patrones de compra por hora
4. ✅ Tasa de recurrencia por país
5. ✅ Preferencia de pago según NSE
6. ✅ Correlación frecuencia vs ticket

### Predicciones (Tab 8)
1. ✅ Método de pago predecible por perfil demográfico
2. ✅ Segmentación automática de usuarios
3. ✅ Estimación de CLV por segmento
4. ✅ Recomendaciones estratégicas basadas en datos

## 👤 Autor

Análisis desarrollado como parte de la prueba técnica para Mercado Libre.

---

## � Entrega del Proyecto

### Archivos a Entregar

Asegúrate de incluir todos estos archivos:

```
prueba_meli/
├── README.md                      ✅ Instrucciones completas
├── requirements.txt               ✅ Dependencias
├── dashboard_completo.py          ✅ Dashboard principal
├── analisis_eda_meli.ipynb       ✅ Notebook con análisis
└── Data/
    └── Base datos.csv            ✅ Dataset
```

### Opciones de Entrega

**Opción 1: Archivo ZIP**
```bash
# Comprimir el proyecto (excluir .venv)
zip -r prueba_meli.zip . -x ".venv/*" "*.pyc" "__pycache__/*"
```

**Opción 2: Repositorio GitHub**
1. Crear repositorio en GitHub
2. Subir archivos:
```bash
git init
git add README.md requirements.txt dashboard_completo.py analisis_eda_meli.ipynb Data/
git commit -m "Análisis EDA Mercado Libre"
git branch -M main
git remote add origin <tu-url-repo>
git push -u origin main
```

**Opción 3: Google Drive / OneDrive**
- Comprimir la carpeta
- Subir a drive
- Compartir link con permisos de visualización

---

## �📞 Soporte

Si tienes problemas durante la instalación o ejecución:

1. Verifica que tu versión de Python sea 3.10+
2. Asegúrate de tener el entorno virtual activado
3. Reinstala las dependencias: `pip install -r requirements.txt --force-reinstall`
4. Revisa que el archivo de datos esté en `Data/Base datos.csv`

---

**Última actualización**: Noviembre 2025

**Tecnologías**: Python, Streamlit, Pandas, Plotly, Scikit-learn
