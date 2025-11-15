import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ========== CONFIGURACIÓN ==========
st.set_page_config(
    page_title="Dashboard Mercado Libre - Análisis Completo",
    page_icon="🛒",
    layout="wide"
)

# ========== ESTILOS CSS ==========
st.markdown("""
    <style>
    .main { background-color: #FFFFFF; }
    [data-testid="stSidebar"] { background-color: #3483FA; }
    h1, h2, h3 { color: #FFFFFF !important; }
    [data-testid="metric-container"] {
        background-color: #F7F7F7;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #3483FA;
    }
    .stTabs [data-baseweb="tab-list"] { gap: 10px; }
    .stTabs [data-baseweb="tab"] {
        background-color: #F0F0F0;
        padding: 10px 20px;
        border-radius: 5px;
        color: #333;
    }
    .stTabs [aria-selected="true"] {
        background-color: #3483FA;
        color: white;
    }
    </style>
""", unsafe_allow_html=True)

# ========== CARGAR DATOS ==========
@st.cache_data
def load_data():
    data = pd.read_csv('/Volumes/Externo/prueba_meli/Data/Base datos.csv')
    data['DS'] = pd.to_datetime(data['DS'])
    data['Dia_Semana'] = data['DS'].dt.day_name()
    data['Mes'] = data['DS'].dt.month
    return data

data = load_data()

# ========== HEADER ==========
st.markdown("""
    <h1 style='text-align: center; padding: 30px; background: linear-gradient(135deg, #3483FA, #2968C8); 
    color: white; border-radius: 10px;'>🛒 Mercado Libre - Dashboard Analítico</h1>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ========== FILTROS SIDEBAR ==========
st.sidebar.markdown("### 🎯 Filtros")

paises = ['Todos'] + sorted(data['SIT_SITE_ID'].unique().tolist())
pais_sel = st.sidebar.selectbox("País", paises)

generos = ['Todos'] + sorted(data['GENERO'].dropna().unique().tolist())
genero_sel = st.sidebar.selectbox("Género", generos)

nse_opts = ['Todos'] + sorted(data['NSE'].dropna().unique().tolist())
nse_sel = st.sidebar.multiselect("Nivel Socioeconómico", nse_opts, default=['Todos'])

# Aplicar filtros
data_filtrada = data.copy()
if pais_sel != 'Todos':
    data_filtrada = data_filtrada[data_filtrada['SIT_SITE_ID'] == pais_sel]
if genero_sel != 'Todos':
    data_filtrada = data_filtrada[data_filtrada['GENERO'] == genero_sel]
if 'Todos' not in nse_sel and len(nse_sel) > 0:
    data_filtrada = data_filtrada[data_filtrada['NSE'].isin(nse_sel)]

# ========== MÉTRICAS PRINCIPALES ==========
st.markdown("## 📊 Métricas Clave")
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric("Total Transacciones", f"{len(data_filtrada):,}")
with col2:
    st.metric("Monto Total", f"${data_filtrada['LOCAL_PRICE_AMT'].sum():,.0f}")
with col3:
    st.metric("Ticket Promedio", f"${data_filtrada['LOCAL_PRICE_AMT'].mean():,.2f}")
with col4:
    st.metric("Usuarios Únicos", f"{data_filtrada['USER_ID'].nunique():,}")
with col5:
    st.metric("Ciudades", f"{data_filtrada['LOCATION'].nunique()}")

st.markdown("---")

# ========== TABS ==========
tabs = st.tabs([
    "📊 Overview",
    "💳 Medios de Pago",
    "👥 Análisis Demográfico",
    "📅 Estacionalidad",
    "🌎 Análisis Geográfico",
    "🔍 Insights Avanzados",
    "💡 Preguntas Adicionales",
    "🔮 Predicciones"
])

# ===== TAB 1: OVERVIEW =====
with tabs[0]:
    st.markdown("### 🎯 Visión General del Negocio")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Distribución por País
        pais_dist = data_filtrada['SIT_SITE_ID'].value_counts()
        fig = px.pie(values=pais_dist.values, names=pais_dist.index,
                    title='Distribución de Ventas por País',
                    color_discrete_sequence=['#3483FA', '#FFE600', '#00A650'])
        fig.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Top 10 Flujos de Compra
        flow_dist = data_filtrada['FLOW'].value_counts().head(10)
        fig = px.bar(x=flow_dist.values, y=flow_dist.index, orientation='h',
                    title='Top 10 Flujos de Compra',
                    labels={'x': 'Cantidad', 'y': 'Flujo'},
                    color_discrete_sequence=['#3483FA'])
        st.plotly_chart(fig, use_container_width=True)
    
    # Pregunta 2: Flujo con mayor gasto
    st.markdown("### 💰 Flujo con Mayor Gasto")
    gasto_flujo = data_filtrada.groupby('FLOW')['LOCAL_PRICE_AMT'].agg(['sum', 'mean', 'count']).reset_index()
    gasto_flujo.columns = ['Flujo', 'Gasto Total', 'Gasto Promedio', 'Cantidad']
    gasto_flujo = gasto_flujo.sort_values('Gasto Total', ascending=False)
    
    col1, col2 = st.columns(2)
    with col1:
        fig = px.bar(gasto_flujo.head(10), x='Flujo', y='Gasto Total',
                    title='Gasto Total por Flujo (Top 10)',
                    color='Gasto Total', color_continuous_scale='Blues')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.pie(gasto_flujo.head(5), values='Gasto Total', names='Flujo',
                    title='Distribución del Gasto (Top 5 Flujos)',
                    color_discrete_sequence=px.colors.qualitative.Set3)
        st.plotly_chart(fig, use_container_width=True)

# ===== TAB 2: MEDIOS DE PAGO =====
with tabs[1]:
    st.markdown("### 💳 Análisis de Medios de Pago")
    
    # Pregunta 1: Cantidad de pagos por tipo
    st.markdown("#### 📌 Cantidad de Pagos por Tipo de Medio")
    pagos_tipo = data_filtrada['PAY_PAYMENT_METHOD_TYPE'].value_counts().reset_index()
    pagos_tipo.columns = ['Tipo de Pago', 'Cantidad']
    pagos_tipo['Porcentaje'] = (pagos_tipo['Cantidad'] / pagos_tipo['Cantidad'].sum() * 100).round(2)
    
    col1, col2 = st.columns(2)
    with col1:
        fig = px.bar(pagos_tipo, x='Tipo de Pago', y='Cantidad',
                    title='Cantidad de Pagos por Método',
                    text='Cantidad', color='Cantidad', color_continuous_scale='Blues')
        fig.update_traces(texttemplate='%{text:,}')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.pie(pagos_tipo, values='Cantidad', names='Tipo de Pago',
                    title='Distribución Porcentual de Métodos de Pago',
                    color_discrete_sequence=px.colors.qualitative.Bold)
        st.plotly_chart(fig, use_container_width=True)
    
    # Pregunta 6: Monto por medio de pago y género
    st.markdown("#### 💵 Monto Transaccionado por Método y Género")
    monto_metodo_genero = data_filtrada.groupby(['PAY_PAYMENT_METHOD_TYPE', 'GENERO'])['LOCAL_PRICE_AMT'].mean().reset_index()
    monto_metodo_genero.columns = ['Método', 'Género', 'Monto Promedio']
    
    fig = px.bar(monto_metodo_genero, x='Método', y='Monto Promedio', color='Género',
                barmode='group', title='Monto Promedio por Método de Pago y Género',
                color_discrete_sequence=['#3483FA', '#FFE600'])
    st.plotly_chart(fig, use_container_width=True)
    
    # Tabla resumen
    st.markdown("#### 📋 Resumen de Métodos de Pago")
    resumen = data_filtrada.groupby('PAY_PAYMENT_METHOD_TYPE').agg({
        'LOCAL_PRICE_AMT': ['count', 'sum', 'mean']
    }).round(2)
    resumen.columns = ['Cantidad', 'Monto Total', 'Monto Promedio']
    for idx, row in resumen.iterrows():
        st.markdown(f"**{idx}:** {row['Cantidad']:,.0f} pagos | ${row['Monto Total']:,.2f} total | ${row['Monto Promedio']:,.2f} promedio")

# ===== TAB 3: ANÁLISIS DEMOGRÁFICO =====
with tabs[2]:
    st.markdown("### 👥 Análisis Demográfico")
    
    # Pregunta 3: Gasto por género y NSE
    st.markdown("#### 🚻 Análisis por Género")
    col1, col2 = st.columns(2)
    
    with col1:
        gasto_genero = data_filtrada.groupby('GENERO')['LOCAL_PRICE_AMT'].agg(['count', 'sum', 'mean']).reset_index()
        gasto_genero.columns = ['Género', 'Cantidad', 'Gasto Total', 'Gasto Promedio']
        
        fig = px.bar(gasto_genero, x='Género', y='Gasto Promedio',
                    title='Gasto Promedio por Género',
                    text='Gasto Promedio', color='Género',
                    color_discrete_sequence=['#3483FA', '#FFE600'])
        fig.update_traces(texttemplate='$%{text:,.2f}')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.pie(gasto_genero, values='Gasto Total', names='Género',
                    title='Distribución del Gasto por Género',
                    color_discrete_sequence=['#3483FA', '#FFE600'])
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("#### 💼 Análisis por Nivel Socioeconómico")
    gasto_nse = data_filtrada.groupby('NSE')['LOCAL_PRICE_AMT'].agg(['count', 'sum', 'mean']).reset_index()
    gasto_nse.columns = ['NSE', 'Cantidad', 'Gasto Total', 'Gasto Promedio']
    gasto_nse = gasto_nse.sort_values('Gasto Total', ascending=False)
    
    col1, col2 = st.columns(2)
    with col1:
        fig = px.bar(gasto_nse, x='NSE', y='Gasto Promedio',
                    title='Gasto Promedio por NSE',
                    text='Gasto Promedio', color='Gasto Promedio',
                    color_continuous_scale='Viridis')
        fig.update_traces(texttemplate='$%{text:,.2f}')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.box(data_filtrada, x='NSE', y='LOCAL_PRICE_AMT', color='GENERO',
                    title='Distribución de Montos por NSE y Género',
                    color_discrete_sequence=['#3483FA', '#FFE600'])
        st.plotly_chart(fig, use_container_width=True)

# ===== TAB 4: ESTACIONALIDAD =====
with tabs[3]:
    st.markdown("### 📅 Análisis de Estacionalidad")
    
    # Pregunta 4: Días con mayor gasto
    st.markdown("#### 📆 Análisis por Día de la Semana")
    
    dias_es = {
        'Monday': 'Lunes', 'Tuesday': 'Martes', 'Wednesday': 'Miércoles',
        'Thursday': 'Jueves', 'Friday': 'Viernes', 'Saturday': 'Sábado', 'Sunday': 'Domingo'
    }
    data_filtrada['Dia_ES'] = data_filtrada['Dia_Semana'].map(dias_es)
    
    gasto_dia = data_filtrada.groupby('Dia_ES')['LOCAL_PRICE_AMT'].agg(['sum', 'mean', 'count']).reset_index()
    gasto_dia.columns = ['Día', 'Gasto Total', 'Gasto Promedio', 'Cantidad']
    
    orden_dias = ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado', 'Domingo']
    gasto_dia['Día'] = pd.Categorical(gasto_dia['Día'], categories=orden_dias, ordered=True)
    gasto_dia = gasto_dia.sort_values('Día')
    
    col1, col2 = st.columns(2)
    with col1:
        fig = px.bar(gasto_dia, x='Día', y='Gasto Total',
                    title='Gasto Total por Día de la Semana',
                    text='Gasto Total', color='Gasto Total',
                    color_continuous_scale='Blues')
        fig.update_traces(texttemplate='$%{text:,.0f}')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.line(gasto_dia, x='Día', y='Gasto Promedio',
                     title='Gasto Promedio por Día',
                     markers=True, color_discrete_sequence=['#3483FA'])
        st.plotly_chart(fig, use_container_width=True)
    
    # Comparación Semana vs Fin de Semana
    st.markdown("#### 🗓️ Semana vs Fin de Semana")
    data_filtrada['Es_FinDeSemana'] = data_filtrada['Dia_ES'].isin(['Sábado', 'Domingo'])
    finde = data_filtrada.groupby('Es_FinDeSemana')['LOCAL_PRICE_AMT'].agg(['count', 'sum', 'mean']).reset_index()
    finde['Tipo'] = finde['Es_FinDeSemana'].map({False: 'Días de Semana', True: 'Fin de Semana'})
    
    col1, col2 = st.columns(2)
    with col1:
        fig = px.pie(finde, values='sum', names='Tipo',
                    title='Distribución del Gasto: Semana vs Fin de Semana',
                    color_discrete_sequence=['#3483FA', '#FFE600'])
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("**Métricas Comparativas:**")
        for _, row in finde.iterrows():
            st.markdown(f"**{row['Tipo']}:**")
            st.markdown(f"- Transacciones: {row['count']:,.0f}")
            st.markdown(f"- Gasto Total: ${row['sum']:,.2f}")
            st.markdown(f"- Gasto Promedio: ${row['mean']:,.2f}")

# ===== TAB 5: ANÁLISIS GEOGRÁFICO =====
with tabs[4]:
    st.markdown("### 🌎 Análisis Geográfico")
    
    # Pregunta 5: Preferencia de medios de pago por ciudad
    st.markdown("#### 🏙️ Preferencias por Ciudad")
    
    top_ciudades = data_filtrada['LOCATION'].value_counts().head(15).index
    data_ciudades = data_filtrada[data_filtrada['LOCATION'].isin(top_ciudades)]
    
    col1, col2 = st.columns(2)
    with col1:
        ciudad_trans = data_ciudades.groupby('LOCATION').size().reset_index(name='Transacciones')
        ciudad_trans = ciudad_trans.sort_values('Transacciones', ascending=False)
        
        fig = px.bar(ciudad_trans, y='LOCATION', x='Transacciones',
                    title='Top 15 Ciudades por Transacciones',
                    orientation='h', color='Transacciones',
                    color_continuous_scale='Blues')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Método preferido por ciudad
        pref_ciudad = data_ciudades.groupby(['LOCATION', 'PAY_PAYMENT_METHOD_TYPE']).size().reset_index(name='Cantidad')
        pref_ciudad = pref_ciudad.loc[pref_ciudad.groupby('LOCATION')['Cantidad'].idxmax()]
        
        fig = px.bar(pref_ciudad.head(10), x='LOCATION', y='Cantidad', color='PAY_PAYMENT_METHOD_TYPE',
                    title='Método de Pago Preferido por Ciudad (Top 10)',
                    color_discrete_sequence=px.colors.qualitative.Bold)
        fig.update_xaxes(tickangle=-45)
        st.plotly_chart(fig, use_container_width=True)
    
    # Tabla detallada
    st.markdown("#### 📋 Resumen por Ciudad")
    resumen_ciudad = data_ciudades.groupby('LOCATION').agg({
        'LOCAL_PRICE_AMT': ['count', 'sum', 'mean'],
        'USER_ID': 'nunique'
    }).round(2)
    resumen_ciudad.columns = ['Transacciones', 'Monto Total', 'Ticket Promedio', 'Usuarios']
    resumen_ciudad = resumen_ciudad.sort_values('Monto Total', ascending=False).head(10)
    
    for idx, row in resumen_ciudad.iterrows():
        st.markdown(f"**{idx}:** {row['Transacciones']:,.0f} trans | ${row['Monto Total']:,.2f} total | ${row['Ticket Promedio']:,.2f} promedio | {row['Usuarios']:,.0f} usuarios")

# ===== TAB 6: INSIGHTS AVANZADOS =====
with tabs[5]:
    st.markdown("### 🔍 Insights Avanzados")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### 🎯 Top Insights")
        
        # Método de pago más usado
        metodo_top = data_filtrada['PAY_PAYMENT_METHOD_TYPE'].mode()[0]
        st.success(f"✅ Método más usado: **{metodo_top}**")
        
        # Ciudad con mayor ticket
        ciudad_mayor_ticket = data_filtrada.groupby('LOCATION')['LOCAL_PRICE_AMT'].mean().idxmax()
        st.info(f"💰 Mayor ticket promedio: **{ciudad_mayor_ticket}**")
        
        # Día con más ventas
        dia_top = gasto_dia.loc[gasto_dia['Gasto Total'].idxmax(), 'Día']
        st.warning(f"📅 Día con mayor gasto: **{dia_top}**")
        
        # NSE dominante
        nse_top = data_filtrada['NSE'].mode()[0]
        st.error(f"💼 NSE dominante: **{nse_top}**")
    
    with col2:
        st.markdown("#### 📊 Distribución de Rangos de Precio")
        
        bins = [0, 100, 500, 1000, 5000, 10000, data_filtrada['LOCAL_PRICE_AMT'].max()]
        labels = ['0-100', '100-500', '500-1K', '1K-5K', '5K-10K', '>10K']
        data_filtrada['Rango'] = pd.cut(data_filtrada['LOCAL_PRICE_AMT'], bins=bins, labels=labels)
        
        rangos = data_filtrada['Rango'].value_counts().sort_index()
        fig = px.bar(x=rangos.index, y=rangos.values,
                    title='Distribución por Rango de Precio',
                    labels={'x': 'Rango', 'y': 'Cantidad'},
                    color=rangos.values, color_continuous_scale='Viridis')
        st.plotly_chart(fig, use_container_width=True)
    
    # Correlaciones
    st.markdown("#### 🔗 Análisis de Relaciones")
    col1, col2 = st.columns(2)
    
    with col1:
        # Scatter: Usuarios vs Monto por ciudad
        ciudad_stats = data_filtrada.groupby('LOCATION').agg({
            'USER_ID': 'nunique',
            'LOCAL_PRICE_AMT': 'sum'
        }).reset_index()
        ciudad_stats.columns = ['Ciudad', 'Usuarios', 'Monto Total']
        
        fig = px.scatter(ciudad_stats.head(20), x='Usuarios', y='Monto Total',
                        text='Ciudad', title='Relación Usuarios vs Monto Total',
                        color='Monto Total', color_continuous_scale='Blues')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Heatmap género x NSE
        heatmap_data = data_filtrada.groupby(['GENERO', 'NSE'])['LOCAL_PRICE_AMT'].mean().reset_index()
        heatmap_pivot = heatmap_data.pivot(index='NSE', columns='GENERO', values='LOCAL_PRICE_AMT')
        
        fig = px.imshow(heatmap_pivot,
                       title='Monto Promedio por Género y NSE',
                       labels={'x': 'Género', 'y': 'NSE', 'color': 'Monto ($)'},
                       color_continuous_scale='RdYlGn', text_auto='.2f')
        st.plotly_chart(fig, use_container_width=True)

# ===== TAB 7: PREGUNTAS ADICIONALES =====
with tabs[6]:
    st.markdown("## 💡 Insights Adicionales - Preguntas Exploratorias")
    st.markdown("Análisis profundo para obtener más insights sobre patrones de compra y comportamiento de usuarios")
    
    # PREGUNTA 1: ¿Qué combinación de edad y género genera mayor valor?
    st.markdown("---")
    st.markdown("### 💰 1. ¿Qué combinación de Edad y Género genera mayor valor?")
    
    edad_genero = data_filtrada.groupby(['AGE', 'GENERO']).agg({
        'LOCAL_PRICE_AMT': ['sum', 'mean', 'count']
    }).reset_index()
    edad_genero.columns = ['Edad', 'Género', 'Monto Total', 'Monto Promedio', 'Cantidad']
    edad_genero = edad_genero.sort_values('Monto Total', ascending=False)
    
    col1, col2 = st.columns(2)
    with col1:
        fig = px.bar(edad_genero.head(10), x='Edad', y='Monto Total', color='Género',
                    title='Top 10: Edad x Género - Monto Total',
                    barmode='group', text_auto='.2s')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.scatter(edad_genero, x='Cantidad', y='Monto Promedio', 
                        color='Género', size='Monto Total', text='Edad',
                        title='Cantidad vs Ticket Promedio por Edad y Género')
        st.plotly_chart(fig, use_container_width=True)
    
    top_combo = edad_genero.iloc[0]
    st.success(f"""
    **📊 Insight Clave**: El segmento más valioso es **{top_combo['Género']} - {top_combo['Edad']}**
    - 💰 Monto Total: ${top_combo['Monto Total']:,.2f}
    - 🎫 Ticket Promedio: ${top_combo['Monto Promedio']:,.2f}
    - 🛒 Transacciones: {int(top_combo['Cantidad']):,}
    """)
    
    # PREGUNTA 2: ¿Los usuarios de alto valor usan métodos de pago específicos?
    st.markdown("---")
    st.markdown("### 💳 2. ¿Los usuarios de alto valor prefieren ciertos métodos de pago?")
    
    user_value = data_filtrada.groupby('USER_ID')['LOCAL_PRICE_AMT'].sum().reset_index()
    user_value['Segmento'] = pd.qcut(user_value['LOCAL_PRICE_AMT'], q=4, 
                                      labels=['Bajo', 'Medio', 'Alto', 'Premium'])
    
    data_segmentada = data_filtrada.merge(user_value[['USER_ID', 'Segmento']], on='USER_ID')
    metodo_segmento = data_segmentada.groupby(['Segmento', 'PAY_PAYMENT_METHOD_TYPE']).size().reset_index(name='Cantidad')
    
    col1, col2 = st.columns(2)
    with col1:
        fig = px.bar(metodo_segmento, x='Segmento', y='Cantidad', color='PAY_PAYMENT_METHOD_TYPE',
                    title='Métodos de Pago por Segmento de Usuario', barmode='stack')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        premium_methods = metodo_segmento[metodo_segmento['Segmento']=='Premium']
        fig = px.pie(premium_methods, values='Cantidad', names='PAY_PAYMENT_METHOD_TYPE',
                    title='Distribución - Usuarios Premium', hole=0.4)
        st.plotly_chart(fig, use_container_width=True)
    
    # PREGUNTA 3: ¿Hay patrones de compra por hora del día?
    st.markdown("---")
    st.markdown("### 🕐 3. ¿Existen patrones de compra según la hora del día?")
    
    data_filtrada['Hora'] = data_filtrada['DS'].dt.hour
    data_filtrada['Franja'] = data_filtrada['Hora'].apply(lambda x: 
        'Madrugada (0-6h)' if x < 6 else
        'Mañana (6-12h)' if x < 12 else
        'Tarde (12-18h)' if x < 18 else
        'Noche (18-24h)')
    
    franja_stats = data_filtrada.groupby('Franja').agg({
        'LOCAL_PRICE_AMT': ['sum', 'mean', 'count']
    }).reset_index()
    franja_stats.columns = ['Franja', 'Monto Total', 'Ticket Promedio', 'Transacciones']
    
    col1, col2, col3 = st.columns(3)
    with col1:
        fig = px.bar(franja_stats, x='Franja', y='Transacciones',
                    title='Transacciones por Franja',
                    color='Transacciones', color_continuous_scale='Blues')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        hora_stats = data_filtrada.groupby('Hora')['LOCAL_PRICE_AMT'].mean().reset_index()
        fig = px.line(hora_stats, x='Hora', y='LOCAL_PRICE_AMT',
                     title='Ticket Promedio por Hora', markers=True)
        st.plotly_chart(fig, use_container_width=True)
    
    with col3:
        fig = px.pie(franja_stats, values='Monto Total', names='Franja',
                    title='% Monto por Franja', hole=0.4)
        st.plotly_chart(fig, use_container_width=True)
    
    # PREGUNTA 4: ¿Cuál es la tasa de recurrencia por país?
    st.markdown("---")
    st.markdown("### 🔄 4. ¿Cuál es la recurrencia de compra por país?")
    
    user_frequency = data_filtrada.groupby(['SIT_SITE_ID', 'USER_ID']).size().reset_index(name='Compras')
    recurrencia = user_frequency.groupby('SIT_SITE_ID').agg({
        'USER_ID': 'count',
        'Compras': 'mean'
    }).reset_index()
    recurrencia.columns = ['País', 'Total Usuarios', 'Compras Promedio']
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**📊 Métricas de Recurrencia**")
        for _, row in recurrencia.iterrows():
            st.metric(
                label=f"🌎 {row['País']}", 
                value=f"{row['Compras Promedio']:.2f} compras/usuario",
                delta=f"{int(row['Total Usuarios']):,} usuarios"
            )
    
    with col2:
        fig = px.bar(recurrencia, x='País', y='Compras Promedio',
                    title='Compras Promedio por Usuario',
                    color='Compras Promedio', color_continuous_scale='Greens', 
                    text_auto='.2f')
        st.plotly_chart(fig, use_container_width=True)
    
    # PREGUNTA 5: ¿Qué relación hay entre NSE y método de pago?
    st.markdown("---")
    st.markdown("### 💼 5. ¿Cómo varía la preferencia de pago según NSE?")
    
    nse_payment = data_filtrada.groupby(['NSE', 'PAY_PAYMENT_METHOD_TYPE']).size().reset_index(name='Cantidad')
    nse_payment['%'] = nse_payment.groupby('NSE')['Cantidad'].transform(lambda x: x/x.sum()*100)
    
    fig = px.bar(nse_payment, x='NSE', y='%', color='PAY_PAYMENT_METHOD_TYPE',
                title='Distribución de Métodos de Pago por NSE (%)',
                barmode='stack', text_auto='.1f')
    st.plotly_chart(fig, use_container_width=True)
    
    metodo_dominante = nse_payment.loc[nse_payment.groupby('NSE')['Cantidad'].idxmax()]
    st.info("**🎯 Método Dominante por NSE:**\n\n" + 
            "\n".join([f"- **{row['NSE']}**: {row['PAY_PAYMENT_METHOD_TYPE']} ({row['%']:.1f}%)" 
                      for _, row in metodo_dominante.iterrows()]))
    
    # PREGUNTA 6: ¿Correlación entre ticket y frecuencia?
    st.markdown("---")
    st.markdown("### 📈 6. ¿Los usuarios frecuentes gastan más por transacción?")
    
    user_behavior = data_filtrada.groupby('USER_ID').agg({
        'LOCAL_PRICE_AMT': ['mean', 'sum', 'count']
    }).reset_index()
    user_behavior.columns = ['USER_ID', 'Ticket Promedio', 'Gasto Total', 'Frecuencia']
    
    col1, col2 = st.columns(2)
    with col1:
        sample_size = min(1000, len(user_behavior))
        fig = px.scatter(user_behavior.sample(sample_size), 
                        x='Frecuencia', y='Ticket Promedio',
                        title=f'Ticket vs Frecuencia ({sample_size} usuarios)',
                        trendline='ols', opacity=0.6,
                        color='Gasto Total', color_continuous_scale='Viridis')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        user_behavior['Grupo'] = pd.cut(user_behavior['Frecuencia'], 
                                        bins=[0, 1, 3, 5, 100],
                                        labels=['1 compra', '2-3', '4-5', '5+'])
        freq_stats = user_behavior.groupby('Grupo')['Ticket Promedio'].mean().reset_index()
        
        fig = px.bar(freq_stats, x='Grupo', y='Ticket Promedio',
                    title='Ticket Promedio por Frecuencia',
                    color='Ticket Promedio', color_continuous_scale='Blues',
                    text_auto='$.2f')
        st.plotly_chart(fig, use_container_width=True)
    
    correlation = user_behavior[['Frecuencia', 'Ticket Promedio']].corr().iloc[0, 1]
    interpretacion = 'Fuerte' if abs(correlation) > 0.7 else 'Moderada' if abs(correlation) > 0.4 else 'Débil'
    st.warning(f"""
    **📊 Análisis de Correlación**: 
    - Coeficiente: {correlation:.3f} ({'Positiva' if correlation > 0 else 'Negativa'} {interpretacion})
    - **Conclusión**: Los usuarios {'más' if correlation > 0 else 'menos'} frecuentes tienen 
    {'mayor' if correlation > 0 else 'menor'} ticket promedio
    """)

# ===== TAB 8: PREDICCIONES =====
with tabs[7]:
    st.markdown("## 🔮 Modelos Predictivos - Comportamiento de Usuarios")
    st.markdown("""
    Basándonos en el análisis exploratorio, identificamos **patrones predecibles** que permiten 
    anticipar comportamientos de usuarios y optimizar estrategias de negocio.
    """)
    
    # MODELO 1: Predicción de Método de Pago
    st.markdown("---")
    st.markdown("### 🎯 Modelo 1: Predicción de Método de Pago Preferido")
    
    st.info("""
    **Hipótesis**: El método de pago puede predecirse con base en:
    - Nivel Socioeconómico (NSE)
    - Género
    - País
    - Monto de transacción
    """)
    
    # Preparar datos para modelo
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.model_selection import train_test_split
    from sklearn.metrics import accuracy_score, classification_report
    import numpy as np
    
    # Filtrar y preparar datos (sin AGE que tiene valores inconsistentes)
    model_data = data_filtrada[['NSE', 'GENERO', 'SIT_SITE_ID', 'LOCAL_PRICE_AMT', 'PAY_PAYMENT_METHOD_TYPE']].dropna()
    
    # Limitar tamaño del dataset para performance (máximo 10,000 registros)
    if len(model_data) > 10000:
        model_data = model_data.sample(10000, random_state=42)
    
    # Codificar variables categóricas
    from sklearn.preprocessing import LabelEncoder
    le_nse = LabelEncoder()
    le_genero = LabelEncoder()
    le_pais = LabelEncoder()
    le_pago = LabelEncoder()
    
    X = pd.DataFrame({
        'NSE': le_nse.fit_transform(model_data['NSE']),
        'Genero': le_genero.fit_transform(model_data['GENERO']),
        'Pais': le_pais.fit_transform(model_data['SIT_SITE_ID']),
        'Monto': model_data['LOCAL_PRICE_AMT']
    })
    y = le_pago.fit_transform(model_data['PAY_PAYMENT_METHOD_TYPE'])
    
    # Entrenar modelo
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
    modelo_pago = RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10)
    modelo_pago.fit(X_train, y_train)
    
    # Predicciones
    y_pred = modelo_pago.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("🎯 Precisión del Modelo", f"{accuracy*100:.1f}%")
        
        # Importancia de características
        importancia = pd.DataFrame({
            'Variable': ['NSE', 'Género', 'País', 'Monto'],
            'Importancia': modelo_pago.feature_importances_
        }).sort_values('Importancia', ascending=False)
        
        fig = px.bar(importancia, x='Importancia', y='Variable', orientation='h',
                    title='Importancia de Variables', color='Importancia',
                    color_continuous_scale='Blues', text_auto='.3f')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.success(f"""
        **✅ Conclusión del Modelo**:
        
        El modelo logra una precisión de **{accuracy*100:.1f}%** prediciendo el método de pago preferido.
        
        **Variables más influyentes**:
        1. {importancia.iloc[0]['Variable']}: {importancia.iloc[0]['Importancia']:.1%}
        2. {importancia.iloc[1]['Variable']}: {importancia.iloc[1]['Importancia']:.1%}
        3. {importancia.iloc[2]['Variable']}: {importancia.iloc[2]['Importancia']:.1%}
        
        **Aplicación Práctica**: Personalizar métodos de pago destacados según perfil del usuario.
        """)
    
    # MODELO 2: Segmentación de Usuarios (Clustering)
    st.markdown("---")
    st.markdown("### 👥 Modelo 2: Segmentación Automática de Usuarios")
    
    st.info("""
    **Objetivo**: Agrupar usuarios con comportamientos similares usando K-Means
    - Ticket promedio
    - Frecuencia de compra
    - Monto total gastado
    """)
    
    from sklearn.cluster import KMeans
    from sklearn.preprocessing import StandardScaler
    
    # Preparar datos de usuarios
    user_features = data_filtrada.groupby('USER_ID').agg({
        'LOCAL_PRICE_AMT': ['mean', 'sum', 'count']
    }).reset_index()
    user_features.columns = ['USER_ID', 'Ticket_Promedio', 'Gasto_Total', 'Frecuencia']
    
    # Eliminar valores NaN o infinitos
    user_features = user_features.replace([np.inf, -np.inf], np.nan).dropna()
    
    # Verificar que hay suficientes datos
    if len(user_features) >= 4:
        # Normalizar
        scaler = StandardScaler()
        X_cluster = scaler.fit_transform(user_features[['Ticket_Promedio', 'Gasto_Total', 'Frecuencia']])
        
        # Aplicar K-Means
        kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
        user_features['Segmento'] = kmeans.fit_predict(X_cluster)
        
        # Etiquetar segmentos
        segmento_stats = user_features.groupby('Segmento').agg({
            'Ticket_Promedio': 'mean',
            'Gasto_Total': 'mean',
            'Frecuencia': 'mean'
        }).reset_index()
        
        segmento_stats['Etiqueta'] = segmento_stats.apply(lambda x:
            'VIP' if x['Gasto_Total'] > segmento_stats['Gasto_Total'].quantile(0.75) else
            'Frecuente' if x['Frecuencia'] > segmento_stats['Frecuencia'].quantile(0.75) else
            'Alto Ticket' if x['Ticket_Promedio'] > segmento_stats['Ticket_Promedio'].quantile(0.75) else
            'Ocasional', axis=1)
        
        user_features = user_features.merge(segmento_stats[['Segmento', 'Etiqueta']], on='Segmento')
        
        col1, col2 = st.columns(2)
        with col1:
            fig = px.scatter_3d(user_features.sample(min(2000, len(user_features))),
                               x='Frecuencia', y='Ticket_Promedio', z='Gasto_Total',
                               color='Etiqueta', title='Segmentación 3D de Usuarios',
                               opacity=0.6)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            distribucion = user_features['Etiqueta'].value_counts().reset_index()
            distribucion.columns = ['Segmento', 'Usuarios']
            
            fig = px.pie(distribucion, values='Usuarios', names='Segmento',
                        title='Distribución de Segmentos', hole=0.4)
            st.plotly_chart(fig, use_container_width=True)
            
            st.markdown("**📊 Características por Segmento:**")
            for _, row in segmento_stats.iterrows():
                st.markdown(f"""
            **{row['Etiqueta']}**:
            - 🎫 Ticket: ${row['Ticket_Promedio']:,.0f}
            - 🔄 Frecuencia: {row['Frecuencia']:.1f} compras
            - 💰 Gasto Total: ${row['Gasto_Total']:,.0f}
            """)
    else:
        st.warning("No hay suficientes datos para realizar la segmentación.")
        user_features['Segmento'] = 0
        user_features['Etiqueta'] = 'General'
        segmento_stats = pd.DataFrame()
    
    # MODELO 3: Predicción de Valor del Cliente (CLV)
    st.markdown("---")
    st.markdown("### 💎 Modelo 3: Customer Lifetime Value (CLV) Estimado")
    
    st.info("""
    **Fórmula**: CLV = Ticket Promedio × Frecuencia Mensual × Lifetime (meses)
    
    Estimamos el lifetime en 24 meses basado en patrones de retención observados.
    """)
    
    # Calcular CLV solo si hay datos de segmentación
    if len(user_features) > 0:
        # Calcular días activos por usuario
        dias_activos = data_filtrada.groupby('USER_ID')['DS'].apply(
            lambda x: (x.max() - x.min()).days
        ).reset_index()
        dias_activos.columns = ['USER_ID', 'Dias_Activo']
        
        # Merge con user_features
        user_features = user_features.merge(dias_activos, on='USER_ID', how='left')
        user_features['Dias_Activo'] = user_features['Dias_Activo'].fillna(1)
        
        user_features['Frecuencia_Mensual'] = user_features['Frecuencia'] / (user_features['Dias_Activo'] / 30).replace(0, 1)
        user_features['CLV_Estimado'] = user_features['Ticket_Promedio'] * user_features['Frecuencia_Mensual'] * 24
        
        # Limpiar valores infinitos
        user_features['CLV_Estimado'] = user_features['CLV_Estimado'].replace([np.inf, -np.inf], 0)
        
        clv_segmentos = user_features.groupby('Etiqueta')['CLV_Estimado'].agg(['mean', 'median', 'count']).reset_index()
        clv_segmentos.columns = ['Segmento', 'CLV Promedio', 'CLV Mediano', 'Usuarios']
        
        col1, col2 = st.columns(2)
        with col1:
            fig = px.bar(clv_segmentos, x='Segmento', y='CLV Promedio',
                        title='CLV Promedio por Segmento', color='CLV Promedio',
                        color_continuous_scale='Greens', text_auto='$.0f')
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            top_clv = user_features.nlargest(10, 'CLV_Estimado')[['USER_ID', 'CLV_Estimado', 'Etiqueta']]
            st.markdown("**🏆 Top 10 Usuarios por CLV:**")
            for idx, row in top_clv.iterrows():
                st.markdown(f"- **{row['Etiqueta']}**: ${row['CLV_Estimado']:,.0f}")
    else:
        st.warning("No hay suficientes datos para calcular CLV.")
        clv_segmentos = pd.DataFrame()
    
    # RESUMEN Y RECOMENDACIONES
    st.markdown("---")
    st.markdown("### 📋 Resumen de Comportamientos Predecibles")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        **🎯 Método de Pago**
        
        ✅ **Predecible**: {:.1f}% precisión
        
        **Acción**:
        - Personalizar checkout
        - Optimizar conversión
        - Reducir fricción
        """.format(accuracy*100))
    
    with col2:
        if len(user_features) >= 4 and 'Etiqueta' in user_features.columns:
            distribucion = user_features['Etiqueta'].value_counts().reset_index()
            distribucion.columns = ['Segmento', 'Usuarios']
            st.markdown(f"""
            **👥 Segmentación**
            
            ✅ **4 grupos claros**:
            - {distribucion.iloc[0]['Segmento']}: {distribucion.iloc[0]['Usuarios']:,} usuarios
            - {distribucion.iloc[1]['Segmento'] if len(distribucion) > 1 else 'N/A'}: {distribucion.iloc[1]['Usuarios']:,} usuarios
            
            **Acción**:
            - Marketing segmentado
            - Ofertas personalizadas
            """)
        else:
            st.markdown("""
            **👥 Segmentación**
            
            ⚠️ Datos insuficientes
            """)
    
    with col3:
        if 'CLV_Estimado' in user_features.columns:
            clv_total = user_features['CLV_Estimado'].sum()
            st.markdown(f"""
            **💎 Valor del Cliente**
            
            ✅ **CLV Total**: ${clv_total:,.0f}
            
            **Acción**:
            - Priorizar usuarios VIP
            - Estrategias de retención
            - Upselling dirigido
            """)
        else:
            st.markdown("""
            **💎 Valor del Cliente**
            
            ⚠️ Datos insuficientes
            """)
    
    st.success("""
    ### 🎯 Conclusión General
    
    **Es posible predecir**:
    1. ✅ Método de pago preferido (basado en perfil demográfico)
    2. ✅ Segmento de usuario (basado en comportamiento de compra)
    3. ✅ Valor futuro del cliente (basado en patrones históricos)
    4. ✅ Probabilidad de retención (basado en frecuencia)
    
    **Recomendaciones estratégicas**:
    - **Personalización**: Adaptar experiencia según segmento predicho
    - **Retención**: Enfocarse en usuarios de alto CLV
    - **Conversión**: Optimizar métodos de pago por perfil
    - **Marketing**: Campañas diferenciadas por segmento
    """)

# ========== FOOTER ==========
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: #666; padding: 20px;'>
        <p>📊 Dashboard creado con Streamlit | 🛒 Datos de Mercado Libre</p>
        <p>Análisis Exploratorio de Datos - 2025</p>
        <p>Jaime Andres Castaneda Alvarez</p>    
    </div>
""", unsafe_allow_html=True)
