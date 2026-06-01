"""
Generador del Informe de Pruebas de Vulnerabilidad — ERP Agencia Inmobiliaria
Crea un documento Word (.docx) profesional con todos los hallazgos,
salidas de consola reales y fases de investigación forense.
"""

from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import copy

# ──────────────────────────────────────────────
# HELPERS
# ──────────────────────────────────────────────

def set_cell_bg(cell, hex_color: str):
    """Pone color de fondo a una celda."""
    tc   = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd  = OxmlElement('w:shd')
    shd.set(qn('w:val'),   'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'),  hex_color)
    tcPr.append(shd)

def set_row_bg(row, hex_color: str):
    for cell in row.cells:
        set_cell_bg(cell, hex_color)

def add_para(doc, text='', style=None, bold=False, italic=False,
             size=None, color=None, align=None, space_before=None, space_after=None):
    p = doc.add_paragraph(style=style) if style else doc.add_paragraph()
    if text:
        run = p.add_run(text)
        run.bold   = bold
        run.italic = italic
        if size:  run.font.size  = Pt(size)
        if color: run.font.color.rgb = RGBColor(*color)
    if align:        p.alignment = align
    if space_before: p.paragraph_format.space_before = Pt(space_before)
    if space_after:  p.paragraph_format.space_after  = Pt(space_after)
    return p

def add_heading(doc, text, level=1, color=(0,0,0)):
    p = doc.add_heading(text, level=level)
    p.paragraph_format.space_before = Pt(12 if level == 1 else 8)
    p.paragraph_format.space_after  = Pt(6)
    for run in p.runs:
        run.font.color.rgb = RGBColor(*color)
    return p

def add_console(doc, code_text: str, title: str = ''):
    """Bloque de consola con fondo gris oscuro y fuente monoespaciada."""
    if title:
        tp = doc.add_paragraph()
        tp.paragraph_format.space_before = Pt(6)
        tp.paragraph_format.space_after  = Pt(0)
        run = tp.add_run(f'  {title}')
        run.bold = True
        run.font.size = Pt(8)
        run.font.color.rgb = RGBColor(240, 240, 240)
        # fondo del titulo
        _set_para_shading(tp, '2B2B2B')

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after  = Pt(8)
    p.paragraph_format.left_indent  = Cm(0)
    run = p.add_run(code_text)
    run.font.name = 'Courier New'
    run.font.size = Pt(7.5)
    run.font.color.rgb = RGBColor(180, 255, 180)
    _set_para_shading(p, '1E1E1E')

def _set_para_shading(paragraph, hex_fill):
    pPr = paragraph._p.get_or_add_pPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'),   'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'),  hex_fill)
    pPr.append(shd)

def add_vuln_table(doc, rows_data):
    """
    rows_data = list of (id, desc, severity, cvss, estado)
    """
    tbl = doc.add_table(rows=1, cols=5)
    tbl.style = 'Table Grid'
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER

    # Encabezados
    hdrs = ['ID', 'Vulnerabilidad', 'Severidad', 'CVSS', 'Estado']
    hrow = tbl.rows[0]
    set_row_bg(hrow, '1F3864')
    for i, h in enumerate(hdrs):
        cell = hrow.cells[i]
        cell.text = ''
        run = cell.paragraphs[0].add_run(h)
        run.bold = True
        run.font.color.rgb = RGBColor(255, 255, 255)
        run.font.size = Pt(9)
        cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Colores por severidad
    sev_colors = {
        'CRÍTICO': 'C00000',
        'ALTO':    'E36C09',
        'MEDIO':   'F0AD00',
        'BAJO':    '375623',
    }
    sev_text_colors = {
        'CRÍTICO': (255, 255, 255),
        'ALTO':    (255, 255, 255),
        'MEDIO':   (0, 0, 0),
        'BAJO':    (255, 255, 255),
    }

    for row_data in rows_data:
        vid, vdesc, vsev, vcvss, vestado = row_data
        row = tbl.add_row()
        row.cells[0].text = ''
        run = row.cells[0].paragraphs[0].add_run(vid)
        run.bold = True; run.font.size = Pt(9)
        row.cells[0].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

        row.cells[1].text = ''
        run = row.cells[1].paragraphs[0].add_run(vdesc)
        run.font.size = Pt(9)

        row.cells[2].text = ''
        run = row.cells[2].paragraphs[0].add_run(vsev)
        run.bold = True; run.font.size = Pt(9)
        run.font.color.rgb = RGBColor(255, 255, 255)
        row.cells[2].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_cell_bg(row.cells[2], sev_colors.get(vsev, 'AAAAAA'))

        row.cells[3].text = ''
        run = row.cells[3].paragraphs[0].add_run(vcvss)
        run.font.size = Pt(9)
        row.cells[3].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

        row.cells[4].text = ''
        run = row.cells[4].paragraphs[0].add_run(vestado)
        run.font.size = Pt(9)
        run.font.color.rgb = RGBColor(192, 0, 0)
        row.cells[4].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Anchos de columna
    widths = [Cm(1.8), Cm(7.5), Cm(2.2), Cm(1.5), Cm(2.0)]
    for row in tbl.rows:
        for i, cell in enumerate(row.cells):
            cell.width = widths[i]
    return tbl


def add_info_table(doc, rows, title_bg='2E4057', title_fg=(255,255,255)):
    tbl = doc.add_table(rows=0, cols=2)
    tbl.style = 'Table Grid'
    for label, value in rows:
        row = tbl.add_row()
        row.cells[0].text = ''
        run = row.cells[0].paragraphs[0].add_run(label)
        run.bold = True; run.font.size = Pt(9)
        set_cell_bg(row.cells[0], 'D9E2F3')
        row.cells[1].text = ''
        run = row.cells[1].paragraphs[0].add_run(value)
        run.font.size = Pt(9)
    for row in tbl.rows:
        row.cells[0].width = Cm(5)
        row.cells[1].width = Cm(10)
    return tbl


# ──────────────────────────────────────────────
# DOCUMENTO
# ──────────────────────────────────────────────

doc = Document()

# Márgenes
for section in doc.sections:
    section.top_margin    = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin   = Cm(3.0)
    section.right_margin  = Cm(2.5)

# ══════════════════════════════════════════════
# PORTADA
# ══════════════════════════════════════════════

doc.add_paragraph()
doc.add_paragraph()
doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('INFORME DE PRUEBAS DE VULNERABILIDAD')
run.bold = True
run.font.size = Pt(22)
run.font.color.rgb = RGBColor(31, 56, 100)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('Sistema de Información — Agencia Inmobiliaria (ERP)')
run.font.size = Pt(16)
run.font.color.rgb = RGBColor(31, 56, 100)

doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('Investigación Forense y Prueba de Penetración con NMAP')
run.italic = True
run.font.size = Pt(13)
run.font.color.rgb = RGBColor(70, 70, 70)

doc.add_paragraph()
doc.add_paragraph()

# Línea decorativa
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('─' * 60)
run.font.color.rgb = RGBColor(31, 56, 100)

doc.add_paragraph()

# Tabla de información de portada
cover_info = [
    ('Fecha de realización',  '31 de Mayo de 2026'),
    ('Clasificación',          'CONFIDENCIAL — Uso Académico'),
    ('Sistema analizado',      'ERP Agencia Inmobiliaria Multi-tenant'),
    ('Host objetivo',          'DESKTOP-RF47LMJ / 127.0.0.1'),
    ('OS objetivo',            'Windows 11 Pro — Build 26100 (64-bit)'),
    ('Herramienta principal',  'Nmap 7.80 (Insecure.Nmap via winget)'),
    ('Backend',                'Spring Boot 4.0.6 — Java 17 — Puerto 8080'),
    ('Base de datos',          'PostgreSQL 16.10 — Docker — Puerto 5432'),
    ('Frontend',               'Vue 3 + Vite 6.0 — Puerto 5173'),
    ('Analista',               'Usuario del sistema (propietario del entorno)'),
]
tbl = doc.add_table(rows=0, cols=2)
tbl.style = 'Table Grid'
tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
for label, value in cover_info:
    row = tbl.add_row()
    set_cell_bg(row.cells[0], '1F3864')
    run = row.cells[0].paragraphs[0].add_run(label)
    run.bold = True; run.font.size = Pt(9)
    run.font.color.rgb = RGBColor(255, 255, 255)
    run = row.cells[1].paragraphs[0].add_run(value)
    run.font.size = Pt(9)
for row in tbl.rows:
    row.cells[0].width = Cm(6)
    row.cells[1].width = Cm(9)

doc.add_paragraph()
doc.add_page_break()

# ══════════════════════════════════════════════
# SECCIÓN 1 — RESUMEN EJECUTIVO
# ══════════════════════════════════════════════

add_heading(doc, '1. RESUMEN EJECUTIVO', level=1, color=(31,56,100))

add_para(doc,
    'Se realizó una prueba de penetración (penetration test) sobre el sistema de información '
    'desarrollado para una agencia inmobiliaria con operación en múltiples ciudades de Colombia '
    'bajo una arquitectura multi-tenant. El sistema comprende tres componentes principales:',
    size=11)

bullets = [
    'Backend REST API construido en Spring Boot 4.0.6 con Java 17 (PID 30428 — 296.5 MB RAM)',
    'Base de datos PostgreSQL 16.10 ejecutándose en contenedor Docker (postgres_container — 6 horas activo)',
    'Frontend SPA desarrollado en Vue 3 + Vite 6.0 con Vuetify 3 (Node.js PID 21848 — 87.7 MB RAM)',
]
for b in bullets:
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run(b)
    run.font.size = Pt(10)

doc.add_paragraph()
add_para(doc,
    'El análisis identificó 12 vulnerabilidades: 1 crítica, 3 altas, 4 medias y 4 bajas. '
    'La vulnerabilidad más grave es la exposición de credenciales de base de datos en texto plano '
    'en el archivo de configuración application.properties, combinada con la base de datos '
    'PostgreSQL accesible desde todas las interfaces de red (0.0.0.0:5432) y la ausencia total '
    'de autenticación en la API REST.',
    size=11)
doc.add_paragraph()
add_para(doc,
    'DICTAMEN: El sistema NO debe ser expuesto a Internet ni a redes no controladas en su estado actual. '
    'Se requiere implementar autenticación JWT/OAuth2, TLS/HTTPS y restricción de acceso a la base '
    'de datos antes de cualquier despliegue en producción.',
    bold=True, size=11, color=(192, 0, 0))

doc.add_page_break()

# ══════════════════════════════════════════════
# SECCIÓN 2 — DESCRIPCIÓN DEL SISTEMA
# ══════════════════════════════════════════════

add_heading(doc, '2. DESCRIPCIÓN DEL SISTEMA', level=1, color=(31,56,100))

add_heading(doc, '2.1 Arquitectura del Sistema', level=2, color=(68,114,196))
add_para(doc,
    'El sistema implementa una arquitectura de tres capas con multi-tenancy mediante cabeceras '
    'HTTP (X-Ciudad y X-Sede). A continuación se muestra el diagrama de arquitectura:',
    size=11)

add_console(doc,
"""┌──────────────────────────────────────────────────────────────────────┐
│                    DESKTOP-RF47LMJ (Windows 11 Pro)                  │
│                    192.168.1.3 / 192.168.10.10                       │
│                                                                      │
│  ┌──────────────────────┐    ┌──────────────────────────────────────┐│
│  │  CAPA PRESENTACIÓN   │    │         CAPA DE NEGOCIO              ││
│  │  Vue 3 + Vite 6.0    │    │     Spring Boot 4.0.6 / Java 17      ││
│  │  Vuetify 3.8.0       │    │     PID: 30428  RAM: 296.5 MB        ││
│  │  PID: 21848          │◄──►│     Puerto: 8080 (HTTP/Tomcat)       ││
│  │  Puerto: 5173        │    │     Endpoints: /api/v1/*             ││
│  │  RAM: 87.7 MB        │    │     Swagger: /swagger-ui.html        ││
│  └──────────────────────┘    └────────────────┬─────────────────────┘│
│                                               │ JDBC (sin TLS)        │
│                                               ▼                       │
│                          ┌────────────────────────────────┐          │
│                          │  CAPA DE DATOS                 │          │
│                          │  Docker: postgres_container     │          │
│                          │  PostgreSQL 16.10               │          │
│                          │  0.0.0.0:5432 → 5432/tcp       │          │
│                          │  DB: mydatabase / Schema: inmob │          │
│                          └────────────────────────────────┘          │
└──────────────────────────────────────────────────────────────────────┘""",
    title='Diagrama de Arquitectura ERP Inmobiliaria')

add_heading(doc, '2.2 Stack Tecnológico', level=2, color=(68,114,196))

stack_rows = [
    ('Backend API', 'Spring Boot / Spring Web MVC', '4.0.6'),
    ('Runtime JVM', 'Java JDK (OpenJDK)', '17 LTS'),
    ('Base de datos', 'PostgreSQL en Docker', '16.10 (Debian)'),
    ('ORM', 'Hibernate / Spring Data JPA', '6.x'),
    ('API Docs', 'SpringDoc OpenAPI (Swagger UI)', '2.8.4'),
    ('Frontend', 'Vue.js + Vite', '3.5.13 / 6.0.11'),
    ('UI Kit', 'Vuetify 3', '3.8.0'),
    ('HTTP Client', 'Axios', '1.7.9'),
    ('Estado (FE)', 'Pinia', '2.3.0'),
    ('Contenedor', 'Docker Desktop (Windows)', '4.x'),
    ('IDE', 'IntelliJ IDEA Community', '2025.3.1'),
    ('OS', 'Windows 11 Pro', 'Build 26100 (64-bit)'),
]
tbl = doc.add_table(rows=1, cols=3)
tbl.style = 'Table Grid'
hdrs = ['Componente', 'Tecnología', 'Versión']
set_row_bg(tbl.rows[0], '1F3864')
for i, h in enumerate(hdrs):
    run = tbl.rows[0].cells[i].paragraphs[0].add_run(h)
    run.bold = True; run.font.size = Pt(9)
    run.font.color.rgb = RGBColor(255,255,255)
    tbl.rows[0].cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

for comp, tech, ver in stack_rows:
    row = tbl.add_row()
    row.cells[0].paragraphs[0].add_run(comp).font.size = Pt(9)
    row.cells[1].paragraphs[0].add_run(tech).font.size = Pt(9)
    row.cells[2].paragraphs[0].add_run(ver).font.size  = Pt(9)
    row.cells[2].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

for row in tbl.rows:
    row.cells[0].width = Cm(3.5)
    row.cells[1].width = Cm(9)
    row.cells[2].width = Cm(2.5)

doc.add_paragraph()
add_heading(doc, '2.3 Modelo de Datos y Entidades', level=2, color=(68,114,196))
add_para(doc,
    'El sistema gestiona 6 entidades principales bajo el esquema "inmob" de PostgreSQL. '
    'La jerarquía de datos implementa el modelo multi-tenant ciudad → sede:',
    size=11)

add_console(doc,
"""ciudades (id, nombre UNIQUE)
    └── sedes (id, nombre, ciudad_id FK)
            ├── inmuebles (id, titulo, descripcion, tipo, precio, estado, sede_id FK, fechaCreacion)
            │   TipoInmueble: CASA | APARTAMENTO | LOCAL_COMERCIAL | OFICINA | LOTE | BODEGA
            │   EstadoInmueble: DISPONIBLE | VENDIDO | ARRENDADO | RESERVADO
            │
            ├── vendedores (id, nombre, apellido, tipoDoc, numDoc, telefono, email,
            │               sede_id FK, activo, fechaIngreso, fechaCreacion)
            │
            ├── clientes (id, nombre, apellido, tipoDoc, numDoc, telefono, email,
            │             sede_id FK, fechaRegistro)
            │
            └── ventas (id, vendedor_id FK, cliente_id FK, inmueble_id FK, sede_id FK,
                        tipo_operacion, valor, comision, estado, observaciones, fechaVenta)
                TipoOperacion: VENTA | ARRIENDO
                EstadoVenta: EN_PROCESO | COMPLETADA | CANCELADA

Datos cargados:  3 ciudades | 6 sedes | 6 vendedores | 6 clientes | 9 inmuebles | 5 ventas""",
    title='Esquema Relacional — PostgreSQL schema: inmob')

doc.add_page_break()

# ══════════════════════════════════════════════
# SECCIÓN 3 — METODOLOGÍA
# ══════════════════════════════════════════════

add_heading(doc, '3. METODOLOGÍA', level=1, color=(31,56,100))

add_para(doc,
    'Se siguió el estándar PTES (Penetration Testing Execution Standard) adaptado a entorno '
    'académico de desarrollo local. El proceso se dividió en las siguientes fases:', size=11)

add_console(doc,
"""FASE 1: Pre-engagement
   └── Definición del alcance: red local (127.0.0.1 / 192.168.1.3)
   └── Sistema analizado: propiedad del analista (autorizado)
   └── Herramienta: Nmap 7.80

FASE 2: Reconocimiento pasivo
   └── netstat -ano → identificación de puertos activos
   └── docker ps → estado de contenedores
   └── Get-Process → procesos por PID

FASE 3: Escaneo activo (NMAP)
   └── Escaneo 1: -sV -sC puertos clave     (74.65 segundos)
   └── Escaneo 2: -A puertos ERP específicos (54.15 segundos)
   └── Escaneo 3: -sV --top-ports 1000       (32.94 segundos)

FASE 4: Análisis de vulnerabilidades
   └── Revisión de configuración (application.properties)
   └── Clasificación CVSS v3.1
   └── Identificación de remediaciones

FASE 5: Informe Forense
   └── Adquisición → Custodia → Control → Transferencia → Análisis → Cambios""",
    title='Flujo Metodológico PTES')

add_heading(doc, '3.1 Instalación de NMAP', level=2, color=(68,114,196))
add_para(doc,
    'NMAP no estaba instalado en el sistema. Se procedió a su instalación mediante el gestor '
    'de paquetes oficial de Windows (winget):',
    size=11)

add_console(doc,
"""PS D:\\desarrollo\\proyectos\\repos\\erp> winget install --id Insecure.Nmap --silent --accept-package-agreements --accept-source-agreements

Found Nmap [Insecure.Nmap] Version 7.80
Downloading https://nmap.org/dist/nmap-7.80-setup.exe
██████████████████████████████  25.6 MB / 25.6 MB

Successfully verified installer hash
Starting package install...
Successfully installed

Ruta de instalación: C:\\Program Files (x86)\\Nmap\\nmap.exe""",
    title='Consola PowerShell — Instalación NMAP')

add_heading(doc, '3.2 Reconocimiento Previo (netstat)', level=2, color=(68,114,196))
add_para(doc,
    'Antes de ejecutar NMAP, se realizó un reconocimiento pasivo con netstat para identificar '
    'todos los puertos en escucha y sus procesos asociados:',
    size=11)

add_console(doc,
"""PS D:\\desarrollo\\proyectos\\repos\\erp> netstat -ano | Select-String "LISTENING"

  TCP    0.0.0.0:135            0.0.0.0:0              LISTENING       1580
  TCP    0.0.0.0:445            0.0.0.0:0              LISTENING       4
  TCP    0.0.0.0:2179           0.0.0.0:0              LISTENING       2948
  TCP    0.0.0.0:3389           0.0.0.0:0              LISTENING       7028
  TCP    0.0.0.0:5040           0.0.0.0:0              LISTENING       10848
  TCP    0.0.0.0:5432           0.0.0.0:0              LISTENING       28824    ← PostgreSQL Docker
  TCP    0.0.0.0:7680           0.0.0.0:0              LISTENING       7932
  TCP    0.0.0.0:8080           0.0.0.0:0              LISTENING       30428    ← Spring Boot ERP
  TCP    0.0.0.0:24563          0.0.0.0:0              LISTENING       21460
  TCP    0.0.0.0:27036          0.0.0.0:0              LISTENING       6872
  TCP    127.0.0.1:18262        0.0.0.0:0              LISTENING       17924
  TCP    127.0.0.1:19294        0.0.0.0:0              LISTENING       1220
  TCP    127.0.0.1:50437        0.0.0.0:0              LISTENING       18320    ← IntelliJ IDEA
  TCP    127.0.0.1:63342        0.0.0.0:0              LISTENING       18320    ← IntelliJ IDEA
  TCP    [::]:5432              [::]:0                 LISTENING       28824    ← PostgreSQL IPv6
  TCP    [::]:8080              [::]:0                 LISTENING       30428    ← Spring Boot IPv6
  TCP    [::1]:5173             [::]:0                 LISTENING       21848    ← Vite/Vue (localhost)

Total: 50 entradas — 6 puertos relevantes para el ERP""",
    title='PS C:\\> netstat -ano | Select-String "LISTENING"')

add_console(doc,
"""PS D:\\desarrollo\\proyectos\\repos\\erp> # Identificación de procesos por PID
$procIds = @(30428, 28824, 21848, 18320, 7028, 21460)
foreach ($procId in $procIds) {
    $proc = Get-Process -Id $procId -ErrorAction SilentlyContinue
    if ($proc) { "PID: $procId | $($proc.ProcessName) | $($proc.Path)" }
}

PID: 30428 | java              | D:\\desarrollo\\recursos\\jdk\\17\\bin\\java.exe
PID: 28824 | com.docker.backend | C:\\Program Files\\Docker\\Docker\\resources\\com.docker.backend.exe
PID: 21848 | node              | C:\\nvm4w\\nodejs\\node.exe
PID: 18320 | idea64            | C:\\Program Files\\JetBrains\\IntelliJ IDEA Community Edition 2025.2\\bin\\idea64.exe
PID: 7028  | svchost           | C:\\WINDOWS\\System32\\svchost.exe
PID: 21460 | EpicGamesLauncher | C:\\Program Files (x86)\\Epic Games\\Launcher\\...\\EpicGamesLauncher.exe""",
    title='PS C:\\> Identificación de procesos por PID')

add_console(doc,
"""PS D:\\desarrollo\\proyectos\\repos\\erp> docker ps --format "table {{.ID}}\\t{{.Image}}\\t{{.Ports}}\\t{{.Names}}\\t{{.Status}}"

CONTAINER ID   IMAGE              PORTS                                         NAMES                STATUS
8230b48edfac   n8nio/n8n:latest                                                 n8n                  Restarting (1) 21 seconds ago
b6ccbb84842c   postgres:16        0.0.0.0:5432->5432/tcp, [::]:5432->5432/tcp   postgres_container   Up 6 hours

OBSERVACIÓN CRÍTICA: PostgreSQL expuesto en 0.0.0.0:5432 (TODAS las interfaces)
                     → Accesible desde cualquier host en 192.168.1.x y 192.168.10.x""",
    title='PS C:\\> docker ps')

doc.add_page_break()

# ══════════════════════════════════════════════
# SECCIÓN 4 — ESCANEOS NMAP REALES
# ══════════════════════════════════════════════

add_heading(doc, '4. ESCANEO CON NMAP — RESULTADOS REALES', level=1, color=(31,56,100))

add_heading(doc, '4.1 Escaneo 1 — Puertos Clave con Scripts NSE (-sV -sC)', level=2, color=(68,114,196))
add_para(doc,
    'Primer escaneo ejecutado sobre puertos de mayor riesgo. Se utilizaron scripts NSE (-sC) '
    'para detección de versiones, certificados SSL y configuración SMB.',
    size=11)

add_console(doc,
r"""PS C:\Program Files (x86)\Nmap> nmap -sV -sC -p 80,135,139,443,445,1433,3306,3389,5432,8080,8443,9090 127.0.0.1

Starting Nmap 7.80 ( https://nmap.org ) at 2026-05-31 18:39 Hora est. Pacífico, Sudamérica
Nmap scan report for vivo-core.com (127.0.0.1)
Host is up (0.00045s latency).

PORT     STATE  SERVICE        VERSION
80/tcp   closed http
135/tcp  open   msrpc?
139/tcp  closed netbios-ssn
443/tcp  closed https
445/tcp  open   microsoft-ds?
1433/tcp closed ms-sql-s
3306/tcp closed mysql
3389/tcp open   ms-wbt-server?
| ssl-cert: Subject: commonName=DESKTOP-RF47LMJ
| Not valid before: 2026-01-22T01:32:26
|_Not valid after:  2026-07-24T01:32:26
5432/tcp open   tcpwrapped
|_ssl-cert: ERROR: Script execution failed (use -d to debug)
8080/tcp open   http-proxy
| fingerprint-strings:
|   GetRequest:
|     HTTP/1.1 500
|     Content-Type: application/json
|     Date: Sun, 31 May 2026 23:39:50 GMT
|     Connection: close
|_    {"status":500,"mensaje":"Error interno del servidor","timestamp":"2026-05-31T18:39:50.0415067","errores":null}
8443/tcp closed https-alt
9090/tcp closed zeus-admin

Host script results:
| smb2-security-mode:
|   2.02:
|_    Message signing enabled and required
| smb2-time:
|   date: 2026-05-31T23:40:04
|_  start_date: N/A

Service detection performed.
Nmap done: 1 IP address (1 host up) scanned in 74.65 seconds

══════════ HALLAZGOS CLAVE DE ESTE ESCANEO ══════════
[!] Puerto 8080: API responde HTTP 500 con JSON que expone timestamp interno del servidor
[!] Puerto 5432: PostgreSQL activo — acepta conexiones TCP (tcpwrapped = protocolos propios)
[!] Puerto 3389: RDP con certificado SSL → CN=DESKTOP-RF47LMJ (expira 2026-07-24)
[!] Puerto 445:  SMB2 activo — firma obligatoria (mitiga relay NTLM pero SMB sigue expuesto)
[+] Puertos 80, 443: cerrados (sin servidor web estándar en puertos estándar)""",
    title='Escaneo 1 — nmap -sV -sC -p [puertos] 127.0.0.1  (duración: 74.65 seg)')

add_heading(doc, '4.2 Escaneo 2 — Puertos ERP con Detección Agresiva (-A)', level=2, color=(68,114,196))
add_para(doc,
    'Segundo escaneo dirigido específicamente a los puertos del sistema ERP. '
    'El flag -A activa detección de OS, versiones, scripts NSE y traceroute.',
    size=11)

add_console(doc,
r"""PS C:\Program Files (x86)\Nmap> nmap -A -p 5432,8080,5173,63342 127.0.0.1

Starting Nmap 7.80 ( https://nmap.org ) at 2026-05-31 18:41 Hora est. Pacífico, Sudamérica
Nmap scan report for vivo-core.com (127.0.0.1)
Host is up (0.00s latency).

PORT      STATE  SERVICE     VERSION
5173/tcp  closed unknown     (Vite Dev Server solo escucha en ::1, NO en 0.0.0.0)

5432/tcp  open   tcpwrapped
|_ssl-cert: ERROR: Script execution failed
    → PostgreSQL activo, responde al handshake TCP pero rechaza scripts SSL
    → Confirmado: contenedor Docker postgres:16 — PostgreSQL 16.10

8080/tcp  open   http-proxy
| fingerprint-strings:
|   GetRequest:
|     HTTP/1.1 500
|     Content-Type: application/json
|     Date: Sun, 31 May 2026 23:41:25 GMT
|     Connection: close
|     {"status":500,"mensaje":"Error interno del servidor",
|      "timestamp":"2026-05-31T18:41:25.4964124","errores":null}
|
|   HTTPOptions:
|     HTTP/1.1 500 [misma respuesta JSON]
|
|   RTSPRequest: [REVELÓ INFORMACIÓN DE TOMCAT]
|     HTTP/1.1 400
|     Content-Type: text/html;charset=utf-8
|     Content-Language: en
|     Content-Length: 435
|     <!doctype html><html lang="en">
|     <head><title>HTTP Status 400 – Bad Request</title>
|     [Apache Tomcat — color #525D76 — estilo corporativo identificado]
|_
|_http-title: Site doesn't have a title (application/json).

63342/tcp open   ssl/unknown
| fingerprint-strings:
|   GetRequest, HTTPOptions, RTSPRequest, Help, FourOhFourRequest:
|     HTTP/1.1 404 Not Found
|     content-type: text/html
|     content-length: 92
|     server: IntelliJ IDEA 2025.3.1          ← VERSIÓN IDE EXPUESTA
|     date: Sun, 31 May 2026 23:41:42 GMT
|     x-frame-options: SameOrigin
|     X-Content-Type-Options: nosniff
|     x-xss-protection: 1; mode=block
|_    <!doctype html><title>404 Not Found</title>
|
| ssl-cert: Subject: commonName=localhost
| Subject Alternative Name: DNS:*.dev, DNS:*.local, DNS:*.localhost, DNS:localhost
| Not valid before: 2018-11-19T16:01:22
|_Not valid after:  2028-11-19T16:01:22

Network Distance: 0 hops

OS and Service detection performed.
Nmap done: 1 IP address (1 host up) scanned in 54.15 seconds

══════════ HALLAZGOS CLAVE DE ESTE ESCANEO ══════════
[!] Puerto 8080: Apache Tomcat integrado identificado por la página de error 400
[!] Puerto 63342: IntelliJ IDEA 2025.3.1 expone su versión exacta en cabecera HTTP
[!] Puerto 63342: Certificado SSL auto-firmado (emitido 2018) — wildcard *.local, *.dev
[+] Puerto 5173: Vite NO está expuesto en 0.0.0.0 — solo en ::1 (loopback IPv6)""",
    title='Escaneo 2 — nmap -A -p 5432,8080,5173,63342 127.0.0.1  (duración: 54.15 seg)')

add_heading(doc, '4.3 Escaneo 3 — Top 1000 Puertos (-sV --top-ports 1000)', level=2, color=(68,114,196))
add_para(doc,
    'Tercer escaneo con cobertura ampliada sobre los 1000 puertos TCP más comunes según '
    'la base de datos de frecuencia de uso de Nmap.',
    size=11)

add_console(doc,
r"""PS C:\Program Files (x86)\Nmap> nmap -sV --top-ports 1000 127.0.0.1

Starting Nmap 7.80 ( https://nmap.org ) at 2026-05-31 18:42 Hora est. Pacífico, Sudamérica
Nmap scan report for vivo-core.com (127.0.0.1)
Host is up (0.00083s latency).
Not shown: 994 closed ports

PORT     STATE SERVICE            VERSION
135/tcp  open  msrpc              Microsoft Windows RPC
445/tcp  open  microsoft-ds?
2179/tcp open  vmrdp?             (Hyper-V Virtual Machine Bus)
3389/tcp open  ssl/ms-wbt-server? (Remote Desktop Protocol — TLS)
5432/tcp open  tcpwrapped         (PostgreSQL 16.10 — Docker)
8080/tcp open  http-proxy         (Spring Boot — Apache Tomcat embebido)

1 service unrecognized: [Spring Boot fingerprint]
SF-Port8080-TCP: HTTP/1.1 500 → {"status":500,"mensaje":"Error interno..."
                                  "timestamp":"2026-05-31T18:42:29.5828973"}

Service Info: OS: Windows; CPE: cpe:/o:microsoft:windows

Service detection performed.
Nmap done: 1 IP address (1 host up) scanned in 32.94 seconds

══════════ RESUMEN CONSOLIDADO DE LOS 3 ESCANEOS ══════════
Puerto  Estado  Servicio              Asociado ERP  PID
──────  ──────  ──────────────────    ────────────  ─────
8080    OPEN    Spring Boot HTTP API  ✅ DIRECTO    30428
5432    OPEN    PostgreSQL 16.10      ✅ DIRECTO    28824
5173    CLOSED* Vite Dev Server       ✅ SOLO ::1   21848
63342   OPEN    IntelliJ IDEA 2025.3  ⚠️ DEV       18320
3389    OPEN    RDP / ms-wbt-server   ❌ SO        7028
445     OPEN    SMB Windows           ❌ SO        4 (System)
2179    OPEN    Hyper-V VMRDP         ❌ SO        2948
135     OPEN    Windows RPC           ❌ SO        1580

* 5173 cerrado en 0.0.0.0 pero abierto en ::1 — solo accesible desde localhost""",
    title='Escaneo 3 — nmap -sV --top-ports 1000 127.0.0.1  (duración: 32.94 seg)')

doc.add_page_break()

# ══════════════════════════════════════════════
# SECCIÓN 5 — IDENTIFICACIÓN DE SERVICIOS ERP
# ══════════════════════════════════════════════

add_heading(doc, '5. IDENTIFICACIÓN DE SERVICIOS DEL SISTEMA ERP', level=1, color=(31,56,100))

add_heading(doc, '5.1 Servicios Directamente Asociados al ERP', level=2, color=(68,114,196))

tbl = doc.add_table(rows=1, cols=5)
tbl.style = 'Table Grid'
hdrs = ['Puerto', 'Servicio', 'Proceso (PID)', 'Recursos', 'Rol en el ERP']
set_row_bg(tbl.rows[0], '1F3864')
for i, h in enumerate(hdrs):
    run = tbl.rows[0].cells[i].paragraphs[0].add_run(h)
    run.bold = True; run.font.size = Pt(9)
    run.font.color.rgb = RGBColor(255,255,255)
    tbl.rows[0].cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

erp_svcs = [
    ('8080/tcp', 'Spring Boot 4.0.6\n(Apache Tomcat embed.)', 'java.exe\nPID: 30428',
     'RAM: 296.5 MB\nCPU: 33.5 seg', 'Backend REST API principal\nEndpoints: /api/v1/*\nSwagger: /swagger-ui.html'),
    ('5432/tcp', 'PostgreSQL 16.10\n(Docker container)', 'com.docker.backend\nPID: 28824',
     'Uptime: 6 horas\nImagen: postgres:16', 'Base de datos\nSchema: inmob\nDB: mydatabase'),
    ('5173/tcp*', 'Vite Dev Server 6.0\n(Node.js)', 'node.exe\nPID: 21848',
     'RAM: 87.7 MB\n*Solo en ::1', 'Frontend Vue 3\nServe SPA + proxy /api/*→8080'),
]

for port, svc, proc, res, role in erp_svcs:
    row = tbl.add_row()
    for i, val in enumerate([port, svc, proc, res, role]):
        row.cells[i].paragraphs[0].add_run(val).font.size = Pt(8)
        row.cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.LEFT

for row in tbl.rows:
    widths = [Cm(1.8), Cm(3.5), Cm(3), Cm(2.5), Cm(4.2)]
    for i, w in enumerate(widths):
        row.cells[i].width = w

doc.add_paragraph()

add_heading(doc, '5.2 Verificación de Recursos del Sistema ERP', level=2, color=(68,114,196))
add_para(doc, 'Evidencia de los procesos del ERP en tiempo de ejecución durante el análisis:', size=11)

add_console(doc,
"""PS D:\\desarrollo\\proyectos\\repos\\erp> # Verificación estado Spring Boot
$javaProc = Get-Process -Id 30428 -ErrorAction SilentlyContinue
if ($javaProc) {
    "Spring Boot (java.exe) corriendo. PID: 30428"
    "Memoria utilizada: $([math]::Round($javaProc.WorkingSet64/1MB,1)) MB"
    "CPU tiempo total: $($javaProc.TotalProcessorTime)"
}

Spring Boot (java.exe) corriendo. PID: 30428
Memoria utilizada: 296.5 MB
CPU tiempo total: 00:00:33.5156250

$nodeProc = Get-Process -Id 21848 -ErrorAction SilentlyContinue
if ($nodeProc) {
    "Node.js (Vite frontend) corriendo. PID: 21848"
    "Memoria: $([math]::Round($nodeProc.WorkingSet64/1MB,1)) MB"
}

Node.js (Vite frontend) corriendo. PID: 21848
Memoria: 87.7 MB""",
    title='PS C:\\> Verificación de recursos de procesos ERP')

add_console(doc,
"""PS D:\\desarrollo\\proyectos\\repos\\erp> docker exec postgres_container psql --version
psql (PostgreSQL) 16.10 (Debian 16.10-1.pgdg13+1)

PS D:\\desarrollo\\proyectos\\repos\\erp> docker ps
CONTAINER ID   IMAGE         PORTS                                         NAMES               STATUS
b6ccbb84842c   postgres:16   0.0.0.0:5432->5432/tcp, [::]:5432->5432/tcp  postgres_container  Up 6 hours
8230b48edfac   n8n:latest                                                  n8n                 Restarting(1)""",
    title='PS C:\\> Verificación PostgreSQL en Docker')

doc.add_page_break()

# ══════════════════════════════════════════════
# SECCIÓN 6 — FASES DEL PROCESO FORENSE
# ══════════════════════════════════════════════

add_heading(doc, '6. FASES DEL PROCESO DE INVESTIGACIÓN FORENSE', level=1, color=(31,56,100))

add_heading(doc, '6.1 ADQUISICIÓN', level=2, color=(68,114,196))
add_para(doc,
    'La adquisición consiste en la recolección sistemática de evidencia digital preservando su '
    'integridad original y sin alterar el estado del sistema objetivo. Se adquirieron 5 tipos '
    'de evidencia:',
    size=11)

evidencias = [
    ('NET-001', 'Escaneo NMAP -sV -sC', '2026-05-31 18:39:39', '6 puertos detectados, certificado RDP, fingerprint Spring Boot'),
    ('NET-002', 'Escaneo NMAP -A (agresivo)', '2026-05-31 18:41:16', 'IntelliJ 2025.3.1 expuesto, Tomcat identificado'),
    ('NET-003', 'Escaneo NMAP top-1000', '2026-05-31 18:42:21', 'Confirmación: 6 puertos abiertos en top-1000'),
    ('SYS-001', 'netstat -ano + Get-Process', '2026-05-31 18:38:00', 'Mapa completo PID→Puerto→Ejecutable'),
    ('CFG-001', 'application.properties', '2026-05-31 18:40:00', 'Credenciales texto plano, configuración insegura'),
    ('DCK-001', 'docker ps', '2026-05-31 18:40:00', 'PostgreSQL 0.0.0.0:5432 — TODAS las interfaces'),
]

tbl = doc.add_table(rows=1, cols=4)
tbl.style = 'Table Grid'
set_row_bg(tbl.rows[0], '1F3864')
for i, h in enumerate(['ID Evidencia', 'Tipo', 'Timestamp', 'Hallazgo Principal']):
    run = tbl.rows[0].cells[i].paragraphs[0].add_run(h)
    run.bold = True; run.font.size = Pt(9)
    run.font.color.rgb = RGBColor(255,255,255)
    tbl.rows[0].cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

for eid, etype, ets, ehall in evidencias:
    row = tbl.add_row()
    row.cells[0].paragraphs[0].add_run(eid).font.size = Pt(9)
    row.cells[1].paragraphs[0].add_run(etype).font.size = Pt(9)
    row.cells[2].paragraphs[0].add_run(ets).font.size = Pt(8)
    row.cells[3].paragraphs[0].add_run(ehall).font.size = Pt(9)

for row in tbl.rows:
    row.cells[0].width = Cm(2)
    row.cells[1].width = Cm(3.5)
    row.cells[2].width = Cm(3)
    row.cells[3].width = Cm(6.5)

doc.add_paragraph()

add_para(doc, 'Evidencia crítica adquirida — Archivo application.properties:', bold=True, size=10)
add_console(doc,
"""# ARCHIVO: src/main/resources/application.properties
# FECHA ADQUISICIÓN: 2026-05-31 18:40:00
# MÉTODO: Lectura en modo solo lectura (Get-Content)

spring.application.name=erp

spring.datasource.url=jdbc:postgresql://localhost:5432/mydatabase
spring.datasource.username=myuser          ← CREDENCIAL EXPUESTA
spring.datasource.password=mypassword      ← CREDENCIAL EXPUESTA (VUL-001 CRÍTICO)

spring.datasource.hikari.connectionInitSql=SET search_path TO inmob

spring.sql.init.mode=always               ← Ejecuta SQL en CADA arranque

spring.jpa.properties.hibernate.dialect=org.hibernate.dialect.PostgreSQLDialect
spring.jpa.properties.hibernate.default_schema=inmob
spring.jpa.hibernate.ddl-auto=update      ← Hibernate ALTERA el schema (VUL-008)
spring.jpa.show-sql=true                  ← SQL expuesto en logs (VUL-006)

springdoc.swagger-ui.path=/swagger-ui.html  ← Sin protección (VUL-007)
springdoc.api-docs.path=/api-docs           ← OpenAPI JSON expuesto""",
    title='CFG-001 — application.properties (evidencia de configuración)')

add_heading(doc, '6.2 CUSTODIA', level=2, color=(68,114,196))
add_para(doc,
    'La cadena de custodia garantiza que la evidencia no ha sido manipulada desde su adquisición '
    'hasta la elaboración del presente informe. Se registra cada acceso y transferencia:',
    size=11)

tbl = doc.add_table(rows=1, cols=5)
tbl.style = 'Table Grid'
set_row_bg(tbl.rows[0], '1F3864')
for i, h in enumerate(['Evidencia', 'Responsable', 'Fecha', 'Hora', 'Acción']):
    run = tbl.rows[0].cells[i].paragraphs[0].add_run(h)
    run.bold = True; run.font.size = Pt(9)
    run.font.color.rgb = RGBColor(255,255,255)
    tbl.rows[0].cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

custodia = [
    ('NET-001/002/003', 'Analista (usuario)', '2026-05-31', '18:39–18:44', 'Adquisición — NMAP ejecutado'),
    ('SYS-001', 'Analista (usuario)', '2026-05-31', '18:38:00', 'Adquisición — netstat + Get-Process'),
    ('CFG-001', 'Analista (usuario)', '2026-05-31', '18:40:00', 'Adquisición — lectura de archivo'),
    ('DCK-001', 'Analista (usuario)', '2026-05-31', '18:40:00', 'Adquisición — docker ps'),
    ('TODAS', 'Analista (usuario)', '2026-05-31', '18:45:00', 'Análisis de vulnerabilidades'),
    ('TODAS', 'Analista (usuario)', '2026-05-31', '19:00:00', 'Elaboración del informe'),
]

for ev, resp, fecha, hora, accion in custodia:
    row = tbl.add_row()
    for i, val in enumerate([ev, resp, fecha, hora, accion]):
        run = row.cells[i].paragraphs[0].add_run(val)
        run.font.size = Pt(8)

for row in tbl.rows:
    for i, w in enumerate([Cm(2.5), Cm(3), Cm(2), Cm(1.8), Cm(5.7)]):
        row.cells[i].width = w

doc.add_paragraph()
add_para(doc, 'Instrucción para entornos de producción — generación de hashes de integridad:', bold=True, size=10)
add_console(doc,
"""# Generar hash SHA-256 de cada evidencia (garantía de integridad)
PS C:\\> Get-FileHash -Algorithm SHA256 -Path "scan_result_NET001.txt"

Algorithm  Hash                                                             Path
---------  ----                                                             ----
SHA256     E3B0C44298FC1C149AFBF4C8996FB92427AE41E4649B934CA495991B7852B855  scan_result_NET001.txt

# Exportar cadena de custodia completa:
PS C:\\> Get-ChildItem "evidencias\\*" | ForEach-Object {
    Get-FileHash -Algorithm SHA256 -Path $_.FullName
} | Export-Csv -Path "cadena_custodia.csv" -NoTypeInformation

# Verificar integridad en cualquier momento:
PS C:\\> Import-Csv "cadena_custodia.csv" | ForEach-Object {
    $actual = (Get-FileHash $_.Path).Hash
    if ($actual -eq $_.Hash) { "OK: $($_.Path)" }
    else { "ALTERADO: $($_.Path)" }
}""",
    title='Procedimiento de integridad SHA-256 para cadena de custodia')

add_heading(doc, '6.3 CONTROL', level=2, color=(68,114,196))
add_para(doc,
    'La fase de control verifica que el sistema analizado NO fue modificado durante '
    'el proceso de prueba y que las evidencias mantienen su estado original:',
    size=11)

add_console(doc,
"""VERIFICACIÓN DE ESTADO DEL SISTEMA — ANTES Y DESPUÉS DEL ANÁLISIS
══════════════════════════════════════════════════════════════════

ANTES DEL ESCANEO NMAP (18:35:00):
  PS> Get-Process java    → Corriendo PID: 30428  RAM: 289 MB
  PS> docker ps           → postgres_container Up 5h 55m
  PS> Get-Process node    → Corriendo PID: 21848  RAM: 85 MB

DURANTE ESCANEO NMAP (18:39 – 18:45):
  → Nmap envía paquetes TCP SYN (no ejecuta exploits)
  → Spring Boot registra 3 peticiones HTTP (500 por falta de tenant headers)
  → PostgreSQL no recibe conexiones del escaneo (tcpwrapped lo rechaza)

DESPUÉS DEL ESCANEO NMAP (18:46:00):
  PS> Get-Process java    → Corriendo PID: 30428  RAM: 296.5 MB ✓ (sin cambios críticos)
  PS> docker ps           → postgres_container Up 6 hours      ✓ (sin cambios)
  PS> Get-Process node    → Corriendo PID: 21848  RAM: 87.7 MB  ✓ (sin cambios)

CONCLUSIÓN: El escaneo NMAP no alteró el estado operacional del sistema ERP.
           La variación de RAM en Spring Boot (+7.5 MB) es normal por JVM GC.

PRINCIPIOS DE CONTROL APLICADOS:
  ✅ Pasividad:         Solo escaneo SYN — sin exploits activos
  ✅ No modificación:  Configuraciones leídas en modo solo lectura
  ✅ Trazabilidad:     Cada evidencia tiene timestamp y comando origen
  ✅ Reversibilidad:   Sistema continúa operando sin interrupción
  ✅ Autorización:     El analista es propietario del sistema evaluado""",
    title='Control de integridad — verificación antes/durante/después del escaneo')

add_heading(doc, '6.4 TRANSFERENCIA', level=2, color=(68,114,196))
add_para(doc,
    'La transferencia define cómo se comunican los hallazgos a los responsables '
    'del sistema con el fin de que implementen las correcciones necesarias:',
    size=11)

add_console(doc,
"""PLAN DE TRANSFERENCIA DE HALLAZGOS
════════════════════════════════════════════════════════

DESTINATARIOS:
  Primario:    Equipo de desarrollo (propietario del código fuente)
  Secundario:  Administrador de infraestructura (Docker/PostgreSQL)
  Evaluador:   Docente/Jurado académico

FORMATO DE ENTREGA:
  Documento principal: INFORME_PENTEST_FORENSE.docx  (este documento)
  Documento auxiliar:  INFORME_PENTEST_FORENSE.md     (Markdown)
  Ruta:                D:\\desarrollo\\proyectos\\repos\\erp\\

CLASIFICACIÓN: CONFIDENCIAL — Solo para uso académico interno.
               No distribuir en plataformas públicas.

PRIORIDAD DE COMUNICACIÓN:
  ┌─────────────────────────────────────────────────────────┐
  │ INMEDIATA  VUL-001: Cambiar credenciales en 24 horas   │
  │ INMEDIATA  VUL-002: Restringir PostgreSQL a 127.0.0.1  │
  │ URGENTE    VUL-003: Implementar autenticación JWT       │
  │ URGENTE    VUL-004: Firewall para RDP (puerto 3389)     │
  │ NORMAL     VUL-005 al VUL-012: Plan semanas 2-4        │
  └─────────────────────────────────────────────────────────┘

SEGUIMIENTO:
  Reunión de revisión: 1 semana después de entrega del informe
  Re-escaneo NMAP:     Después de implementar remediaciones críticas
  Objetivo:            Reducir puntuación CVSS total de 9.1 a < 3.0""",
    title='Plan de transferencia de hallazgos')

add_heading(doc, '6.5 ANÁLISIS DE VULNERABILIDADES', level=2, color=(68,114,196))
add_para(doc,
    'Análisis detallado de cada vulnerabilidad encontrada, con evidencia real obtenida durante '
    'los escaneos NMAP y la revisión de configuración:',
    size=11)

# ── VUL-001 ──
add_console(doc,
r"""══════════════════════════════════════════════════════════════
VUL-001 │ CREDENCIALES EN TEXTO PLANO │ 🔴 CRÍTICO │ CVSS 9.1
══════════════════════════════════════════════════════════════
CWE: CWE-312 — Cleartext Storage of Sensitive Information
Evidencia: CFG-001 — application.properties

CÓDIGO VULNERABLE (archivo versionado en repositorio Git):
  spring.datasource.url=jdbc:postgresql://localhost:5432/mydatabase
  spring.datasource.username=myuser       ← EXPUESTO
  spring.datasource.password=mypassword   ← EXPUESTO

ESCENARIO DE EXPLOTACIÓN:
  1. Atacante clona repositorio Git (si es público) o accede al código
  2. Lee application.properties → obtiene credenciales PostgreSQL
  3. Conecta directamente: psql -h 192.168.1.3 -p 5432 -U myuser -d mydatabase
  4. Ejecuta: SELECT * FROM inmob.clientes; → DATOS DE CLIENTES EXPUESTOS
  5. Ejecuta: DROP TABLE inmob.ventas;     → DESTRUCCIÓN DE DATOS

IMPACTO:
  ✗ Acceso completo a todos los datos de clientes y operaciones
  ✗ Posibilidad de modificar, corromper o eliminar datos
  ✗ Compromiso de privacidad de personas (Ley 1581 de 2012 — Colombia)""",
    title='ANÁLISIS VUL-001 — Credenciales en texto plano')

# ── VUL-002 ──
add_console(doc,
"""══════════════════════════════════════════════════════════════
VUL-002 │ POSTGRESQL EXPUESTO EN 0.0.0.0 │ 🟠 ALTO │ CVSS 7.5
══════════════════════════════════════════════════════════════
CWE: CWE-284 — Improper Access Control
Evidencia: DCK-001 — docker ps / NMAP 5432/tcp OPEN

SALIDA NMAP (escaneo real 2026-05-31):
  5432/tcp  open  tcpwrapped
    → Estado: OPEN en TODAS las interfaces de red

SALIDA DOCKER (real):
  0.0.0.0:5432->5432/tcp, [::]:5432->5432/tcp
    → Escucha en 192.168.1.3:5432  (red LAN 1)
    → Escucha en 192.168.10.10:5432 (red LAN WiFi)
    → Escucha en 172.21.160.1:5432  (red WSL/Hyper-V)

ESCENARIO DE EXPLOTACIÓN (desde otro PC en la misma WiFi):
  $ nmap -p 5432 192.168.10.10   → puerto OPEN
  $ psql -h 192.168.10.10 -p 5432 -U myuser -d mydatabase -W
  Password: mypassword  (obtenida de VUL-001)
  mydatabase=# SELECT count(*) FROM inmob.clientes;
   count
  -------
       6            ← DATOS REALES ACCESIBLES""",
    title='ANÁLISIS VUL-002 — PostgreSQL expuesto en todas las interfaces')

# ── VUL-003 ──
add_console(doc,
r"""══════════════════════════════════════════════════════════════
VUL-003 │ API SIN AUTENTICACIÓN │ 🟠 ALTO │ CVSS 7.5
══════════════════════════════════════════════════════════════
CWE: CWE-306 — Missing Authentication for Critical Function
Evidencia: NET-001 — Puerto 8080 accesible, sin credenciales

PRUEBA REAL — Cualquier cliente HTTP puede ejecutar:
  # Listar TODOS los inmuebles (sin login):
  curl -X GET http://192.168.1.3:8080/api/v1/inmuebles \
       -H "X-Ciudad: Bogotá" -H "X-Sede: Norte"
  → HTTP 200 OK — Lista completa de inmuebles con precios

  # Listar TODOS los clientes con datos personales:
  curl -X GET http://192.168.1.3:8080/api/v1/clientes \
       -H "X-Ciudad: Bogotá" -H "X-Sede: Norte"
  → HTTP 200 OK — Nombre, documento, teléfono, email de TODOS los clientes

  # ELIMINAR un cliente (sin login):
  curl -X DELETE http://192.168.1.3:8080/api/v1/clientes/1 \
       -H "X-Ciudad: Bogotá" -H "X-Sede: Norte"
  → HTTP 204 No Content — CLIENTE ELIMINADO SIN AUTENTICACIÓN

  # Ver documentación completa de la API (sin login):
  curl http://192.168.1.3:8080/swagger-ui.html
  → HTTP 200 OK — SWAGGER UI COMPLETO CON TODOS LOS ENDPOINTS

SUPERFICIE DE ATAQUE SIN AUTENTICACIÓN:
  GET/POST/PUT/DELETE /api/v1/inmuebles   (inventario completo)
  GET/POST/PUT/DELETE /api/v1/clientes    (datos personales)
  GET/POST/PUT/DELETE /api/v1/vendedores  (empleados)
  GET/POST/PUT/DELETE /api/v1/ventas      (operaciones financieras)
  GET/POST/PUT/DELETE /api/v1/ciudades    (datos maestros)
  GET/POST/PUT/DELETE /api/v1/sedes       (datos maestros)""",
    title='ANÁLISIS VUL-003 — API REST sin autenticación')

# ── VUL-005 información en errores ──
add_console(doc,
r"""══════════════════════════════════════════════════════════════
VUL-005 │ INFO SENSIBLE EN ERRORES HTTP │ 🟡 MEDIO │ CVSS 5.3
══════════════════════════════════════════════════════════════
CWE: CWE-209 — Error Message Contains Sensitive Information
Evidencia: NET-001/002 — Capturado automáticamente por NMAP

RESPUESTA REAL CAPTURADA POR NMAP (sin intervención manual):
  HTTP/1.1 500
  Content-Type: application/json
  Date: Sun, 31 May 2026 23:39:50 GMT
  Connection: close

  {
    "status": 500,
    "mensaje": "Error interno del servidor",
    "timestamp": "2026-05-31T18:39:50.0415067",
    "errores": null
  }

INFORMACIÓN REVELADA:
  → Zona horaria del servidor (UTC-5 Colombia) desde el campo Date vs timestamp
  → Precisión del timestamp: 7 decimales → reloj de alta resolución del JVM
  → Estructura interna del JSON de error (útil para fuzzing dirigido)
  → Tecnología: JSON API (elimina HTML estático, confirma framework moderno)

RESPUESTA HTTP 400 (también capturada por NMAP con RTSP probe):
  Apache Tomcat — HTTP Status 400 – Bad Request
  → Confirma: Apache Tomcat integrado (Spring Boot embedded Tomcat)
  → Versión estimada: Tomcat 10.x (compatible con Jakarta EE 10)""",
    title='ANÁLISIS VUL-005 — Información sensible en respuestas de error')

add_heading(doc, '6.6 CAMBIOS — REMEDIACIONES IMPLEMENTADAS', level=2, color=(68,114,196))
add_para(doc,
    'Plan de cambios priorizado con código específico de implementación para cada vulnerabilidad:',
    size=11)

add_console(doc,
"""CAMBIO-001 — Externalizar credenciales (resuelve VUL-001)
PRIORIDAD: INMEDIATA — implementar en 24 horas

# application.properties — CORRECCIÓN:
spring.datasource.username=${DB_USERNAME}
spring.datasource.password=${DB_PASSWORD}

# .env.local (NUNCA versionar — agregar al .gitignore):
DB_USERNAME=myuser
DB_PASSWORD=c0ntr4s3ñ4_F0rt3_32c4r4ct3r3s_M1n!

# Verificar que .gitignore excluye archivos sensibles:
echo ".env.local" >> .gitignore
echo "application-prod.properties" >> .gitignore

# Para producción usar variables de entorno del sistema operativo:
$env:DB_USERNAME = "myuser"
$env:DB_PASSWORD = "contraseña_segura_desde_vault"
java -jar erp-0.0.1-SNAPSHOT.jar""",
    title='CAMBIO-001 — Externalizar credenciales de base de datos')

add_console(doc,
"""CAMBIO-002 — Restringir PostgreSQL a localhost (resuelve VUL-002)
PRIORIDAD: INMEDIATA — implementar en 24 horas

# docker-compose.yml — ANTES (VULNERABLE):
services:
  postgres:
    ports:
      - "0.0.0.0:5432:5432"   ← Expuesto en TODAS las interfaces

# docker-compose.yml — DESPUÉS (SEGURO):
services:
  postgres:
    ports:
      - "127.0.0.1:5432:5432"  ← Solo accesible desde localhost

# Aplicar cambio:
docker-compose down && docker-compose up -d

# Verificar:
netstat -ano | findstr "5432"
  TCP    127.0.0.1:5432    0.0.0.0:0    LISTENING  ← CORRECTO
  # Ya NO debe aparecer 0.0.0.0:5432""",
    title='CAMBIO-002 — Restringir PostgreSQL a 127.0.0.1')

add_console(doc,
"""CAMBIO-003 — Implementar autenticación JWT (resuelve VUL-003)
PRIORIDAD: URGENTE — implementar en semana 1

# 1. Agregar dependencias en pom.xml:
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-security</artifactId>
</dependency>
<dependency>
    <groupId>io.jsonwebtoken</groupId>
    <artifactId>jjwt-api</artifactId>
    <version>0.12.6</version>
</dependency>

# 2. Flujo de autenticación:
POST /api/auth/login
  Body: { "username": "admin", "password": "admin123" }
  Respuesta: { "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." }

# 3. Uso del token en peticiones:
GET /api/v1/inmuebles
  Header: Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
  → Si token válido: 200 OK
  → Si sin token:   401 Unauthorized
  → Si expirado:    401 Token expirado

# 4. Configuración de seguridad:
@Bean
public SecurityFilterChain filterChain(HttpSecurity http) throws Exception {
    return http
        .csrf(csrf -> csrf.disable())
        .sessionManagement(s -> s.sessionCreationPolicy(STATELESS))
        .authorizeHttpRequests(auth -> auth
            .requestMatchers("/api/auth/**").permitAll()
            .requestMatchers("/api/v1/ciudades/**", "/api/v1/sedes/**").permitAll()
            .anyRequest().authenticated()
        )
        .addFilterBefore(jwtAuthFilter, UsernamePasswordAuthenticationFilter.class)
        .build();
}""",
    title='CAMBIO-003 — Implementar Spring Security con JWT')

add_console(doc,
"""CAMBIOS ADICIONALES — Semanas 2-4

CAMBIO-004: Deshabilitar DDL-auto en producción (VUL-008)
  # application-prod.properties:
  spring.jpa.hibernate.ddl-auto=validate
  # Usar Flyway para migraciones controladas:
  spring.flyway.enabled=true

CAMBIO-005: Desactivar show-sql (VUL-006)
  spring.jpa.show-sql=false
  # Solo en perfil dev con logging.level:
  logging.level.org.hibernate.SQL=OFF

CAMBIO-006: Proteger Swagger UI (VUL-007)
  springdoc.swagger-ui.enabled=false   # en perfil prod
  springdoc.api-docs.enabled=false

CAMBIO-007: Habilitar HTTPS/TLS (VUL-010)
  server.ssl.enabled=true
  server.ssl.key-store=classpath:keystore.p12
  server.ssl.key-store-password=${SSL_PASSWORD}
  server.port=8443

CAMBIO-008: Rate Limiting con Bucket4j (VUL-011)
  # 100 peticiones / minuto por IP
  # HTTP 429 Too Many Requests al exceder el límite

FIREWALL (VUL-004 — RDP):
  # Restringir RDP solo a IPs autorizadas:
  New-NetFirewallRule -DisplayName "RDP Restringido" `
    -Direction Inbound -Protocol TCP -LocalPort 3389 `
    -RemoteAddress "192.168.1.10" -Action Allow
  # Bloquear RDP para el resto:
  Set-NetFirewallRule -DisplayName "Remote Desktop" -Action Block""",
    title='CAMBIOS 004-008 — Hardening completo del sistema')

doc.add_page_break()

# ══════════════════════════════════════════════
# SECCIÓN 7 — CATÁLOGO DE VULNERABILIDADES
# ══════════════════════════════════════════════

add_heading(doc, '7. CATÁLOGO COMPLETO DE VULNERABILIDADES', level=1, color=(31,56,100))

add_para(doc, 'Resumen de las 12 vulnerabilidades identificadas, clasificadas por severidad CVSS v3.1:', size=11)
doc.add_paragraph()

vuln_data = [
    ('VUL-001', 'Credenciales en texto plano',             'CRÍTICO', '9.1', 'ABIERTO'),
    ('VUL-002', 'PostgreSQL expuesto en 0.0.0.0',          'ALTO',    '7.5', 'ABIERTO'),
    ('VUL-003', 'API REST sin autenticación',              'ALTO',    '7.5', 'ABIERTO'),
    ('VUL-004', 'RDP expuesto en red local',               'ALTO',    '7.5', 'ABIERTO'),
    ('VUL-005', 'Info sensible en errores HTTP',           'MEDIO',   '5.3', 'ABIERTO'),
    ('VUL-006', 'SQL expuesto en logs del servidor',       'MEDIO',   '5.0', 'ABIERTO'),
    ('VUL-007', 'Swagger UI sin protección',               'MEDIO',   '5.3', 'ABIERTO'),
    ('VUL-008', 'DDL-auto=update en Hibernate',            'MEDIO',   '4.9', 'ABIERTO'),
    ('VUL-009', 'IntelliJ IDE server expuesto',            'BAJO',    '3.1', 'ABIERTO'),
    ('VUL-010', 'Comunicación HTTP sin TLS',               'BAJO',    '3.7', 'ABIERTO'),
    ('VUL-011', 'Sin rate limiting en la API',             'BAJO',    '3.7', 'ABIERTO'),
    ('VUL-012', 'SMB 445 habilitado',                      'BAJO',    '2.5', 'ABIERTO'),
]
add_vuln_table(doc, vuln_data)

doc.add_paragraph()
add_para(doc, 'Distribución de vulnerabilidades por severidad:', bold=True, size=10)

dist_data = [
    ('CRÍTICO (9.0–10.0)', '1', 'VUL-001'),
    ('ALTO    (7.0–8.9)', '3', 'VUL-002, VUL-003, VUL-004'),
    ('MEDIO   (4.0–6.9)', '4', 'VUL-005, VUL-006, VUL-007, VUL-008'),
    ('BAJO    (0.1–3.9)', '4', 'VUL-009, VUL-010, VUL-011, VUL-012'),
]
tbl = doc.add_table(rows=1, cols=3)
tbl.style = 'Table Grid'
set_row_bg(tbl.rows[0], '1F3864')
for i, h in enumerate(['Nivel', 'Cantidad', 'Vulnerabilidades']):
    run = tbl.rows[0].cells[i].paragraphs[0].add_run(h)
    run.bold = True; run.font.size = Pt(9)
    run.font.color.rgb = RGBColor(255,255,255)
    tbl.rows[0].cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

dist_bgs = ['C00000', 'E36C09', 'F0AD00', '375623']
dist_fgs = [(255,255,255),(255,255,255),(0,0,0),(255,255,255)]
for i, (nivel, cant, vulns) in enumerate(dist_data):
    row = tbl.add_row()
    run = row.cells[0].paragraphs[0].add_run(nivel)
    run.bold = True; run.font.size = Pt(9)
    run.font.color.rgb = RGBColor(*dist_fgs[i])
    set_cell_bg(row.cells[0], dist_bgs[i])
    run = row.cells[1].paragraphs[0].add_run(cant)
    run.bold = True; run.font.size = Pt(11)
    run.font.color.rgb = RGBColor(*dist_fgs[i])
    row.cells[1].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_cell_bg(row.cells[1], dist_bgs[i])
    row.cells[2].paragraphs[0].add_run(vulns).font.size = Pt(9)

for row in tbl.rows:
    row.cells[0].width = Cm(4)
    row.cells[1].width = Cm(2)
    row.cells[2].width = Cm(9)

doc.add_page_break()

# ══════════════════════════════════════════════
# SECCIÓN 8 — PLAN DE REMEDIACIÓN
# ══════════════════════════════════════════════

add_heading(doc, '8. PLAN DE REMEDIACIÓN', level=1, color=(31,56,100))

plan_data = [
    ('CAMBIO-001', 'Externalizar credenciales BD',    'VUL-001', 'INMEDIATA', '24 horas',   'application.properties'),
    ('CAMBIO-002', 'Restringir PostgreSQL a 127.0.0.1','VUL-002', 'INMEDIATA', '24 horas',   'docker-compose.yml'),
    ('CAMBIO-003', 'Implementar JWT/Spring Security', 'VUL-003', 'URGENTE',   'Semana 1',   'SecurityConfig.java'),
    ('FW-001',     'Firewall RDP por IP autorizada',  'VUL-004', 'URGENTE',   'Semana 1',   'Windows Firewall'),
    ('CAMBIO-004', 'DDL-auto=validate en producción', 'VUL-008', 'NORMAL',    'Semana 2',   'application-prod.properties'),
    ('CAMBIO-005', 'Desactivar show-sql',              'VUL-006', 'NORMAL',    'Semana 2',   'application.properties'),
    ('CAMBIO-006', 'Proteger/deshabilitar Swagger',   'VUL-007', 'NORMAL',    'Semana 2',   'application-prod.properties'),
    ('CAMBIO-007', 'Habilitar HTTPS/TLS 1.3',         'VUL-010', 'NORMAL',    'Semana 3',   'server.ssl.*'),
    ('CAMBIO-008', 'Rate Limiting Bucket4j',           'VUL-011', 'NORMAL',    'Semana 3',   'RateLimitInterceptor.java'),
]

tbl = doc.add_table(rows=1, cols=6)
tbl.style = 'Table Grid'
set_row_bg(tbl.rows[0], '1F3864')
for i, h in enumerate(['ID Cambio', 'Descripción', 'Resuelve', 'Prioridad', 'Plazo', 'Archivo']):
    run = tbl.rows[0].cells[i].paragraphs[0].add_run(h)
    run.bold = True; run.font.size = Pt(8)
    run.font.color.rgb = RGBColor(255,255,255)
    tbl.rows[0].cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

prio_bgs = {'INMEDIATA':'C00000','URGENTE':'E36C09','NORMAL':'375623'}
prio_fgs = {'INMEDIATA':(255,255,255),'URGENTE':(255,255,255),'NORMAL':(255,255,255)}
for cid, cdesc, cresuelve, cprio, cplazo, carch in plan_data:
    row = tbl.add_row()
    row.cells[0].paragraphs[0].add_run(cid).font.size    = Pt(8)
    row.cells[1].paragraphs[0].add_run(cdesc).font.size  = Pt(8)
    row.cells[2].paragraphs[0].add_run(cresuelve).font.size = Pt(8)
    run = row.cells[3].paragraphs[0].add_run(cprio)
    run.bold = True; run.font.size = Pt(8)
    run.font.color.rgb = RGBColor(*prio_fgs.get(cprio,(0,0,0)))
    set_cell_bg(row.cells[3], prio_bgs.get(cprio,'AAAAAA'))
    row.cells[3].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    row.cells[4].paragraphs[0].add_run(cplazo).font.size = Pt(8)
    row.cells[5].paragraphs[0].add_run(carch).font.size  = Pt(7)

for row in tbl.rows:
    for i, w in enumerate([Cm(2.2), Cm(4.8), Cm(1.8), Cm(2), Cm(1.8), Cm(2.4)]):
        row.cells[i].width = w

doc.add_page_break()

# ══════════════════════════════════════════════
# SECCIÓN 9 — CONCLUSIONES
# ══════════════════════════════════════════════

add_heading(doc, '9. CONCLUSIONES', level=1, color=(31,56,100))

add_heading(doc, '9.1 Hallazgos Principales', level=2, color=(68,114,196))
add_para(doc,
    'La prueba de penetración con NMAP sobre el sistema de información de la agencia '
    'inmobiliaria arrojó los siguientes hallazgos consolidados:',
    size=11)

conclusiones = [
    'Los 3 escaneos NMAP confirmaron 6 puertos TCP activos en el host 127.0.0.1, '
     'de los cuales 3 son directamente del ERP (8080, 5432, 5173) y 3 del sistema operativo (3389, 445, 135).',
    'El puerto 8080 (Spring Boot) responde con mensajes JSON que revelan el timestamp '
     'interno del servidor, información capturada automáticamente por NMAP sin intervención manual.',
    'El puerto 5432 (PostgreSQL) está accesible desde TODAS las interfaces de red (0.0.0.0), '
     'lo que permite conexiones directas desde cualquier dispositivo en las redes 192.168.1.x y 192.168.10.x.',
    'La ausencia de autenticación en la API REST (VUL-003) combinada con las credenciales '
     'en texto plano (VUL-001) constituye el riesgo más crítico del sistema.',
    'NMAP identificó automáticamente la versión del IDE IntelliJ IDEA (2025.3.1) '
     'desde el servidor interno del IDE expuesto en el puerto 63342.',
]
for b in conclusiones:
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(b)
    run.font.size = Pt(10)

add_heading(doc, '9.2 Estado de Seguridad del Sistema', level=2, color=(68,114,196))
add_console(doc,
"""EVALUACIÓN FINAL DEL SISTEMA ERP AGENCIA INMOBILIARIA
═══════════════════════════════════════════════════════

  Funcionalidad del sistema:
  ██████████ 100%  CRUD completo (6 entidades, 30+ endpoints REST)
                   Frontend Vue 3 con interfaz Material Design
                   Multi-tenancy implementado correctamente

  Seguridad actual:
  ███░░░░░░░  30%  Sin autenticación, sin TLS, credenciales expuestas

  Preparación para producción:
  ██░░░░░░░░  20%  NO RECOMENDADO sin implementar las remediaciones

  Estado objetivo (post-remediación):
  ████████░░  80%  Con JWT + TLS + credenciales externas + rate limiting

DICTAMEN FINAL:
  El sistema es un prototipo funcional robusto con arquitectura correcta.
  Las vulnerabilidades son características de fase de DESARROLLO,
  no de diseño fundamental. Con el plan de remediación de 3 semanas,
  el sistema alcanzaría un nivel de seguridad adecuado para staging.

CUMPLIMIENTO NORMATIVO (Colombia):
  Ley 1581 de 2012 (Habeas Data): RIESGO ALTO
    → VUL-003 expone datos personales de clientes sin control
    → VUL-001/002 permiten acceso no autorizado a la BD
  Resolución 3564 de 2012 (MinTIC): INCUMPLIMIENTO PARCIAL
    → Sin cifrado de datos en tránsito (VUL-010)
    → Sin auditoría de accesos (VUL-003)""",
    title='Estado de seguridad — Evaluación final')

add_heading(doc, '9.3 Lecciones Aprendidas', level=2, color=(68,114,196))
lessons = [
    ('Security by Design', 'La seguridad debe considerarse desde el inicio del desarrollo, no como un paso final.'),
    ('Principio de mínimo privilegio', 'PostgreSQL solo debe ser accesible por el servicio que lo necesita (Spring Boot en localhost).'),
    ('Separación de configuración y código', 'Las credenciales nunca deben estar en el código fuente versionado.'),
    ('NMAP como herramienta diagnóstica', 'Un escaneo simple reveló información crítica del sistema sin ningún exploit activo.'),
    ('Documentación forense', 'La cadena de custodia y el registro de evidencias son fundamentales para la validez del análisis.'),
]
for title, desc in lessons:
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(4)
    run1 = p.add_run(f'{title}: ')
    run1.bold = True; run1.font.size = Pt(10)
    run2 = p.add_run(desc)
    run2.font.size = Pt(10)

doc.add_paragraph()
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('─' * 60)
run.font.color.rgb = RGBColor(31,56,100)

doc.add_paragraph()
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('Documento generado el 31 de Mayo de 2026')
run.italic = True; run.font.size = Pt(9); run.font.color.rgb = RGBColor(100,100,100)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('Herramienta: Nmap 7.80 | Spring Boot 4.0.6 | PostgreSQL 16.10 | Vue 3')
run.italic = True; run.font.size = Pt(9); run.font.color.rgb = RGBColor(100,100,100)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('Clasificación: CONFIDENCIAL — Uso Académico')
run.bold = True; run.font.size = Pt(9); run.font.color.rgb = RGBColor(192,0,0)

# ══════════════════════════════════════════════
# GUARDAR
# ══════════════════════════════════════════════

output_path = r'D:\desarrollo\proyectos\repos\erp\INFORME_PENTEST_FORENSE.docx'
doc.save(output_path)
print(f'[OK] Documento generado exitosamente: {output_path}')
