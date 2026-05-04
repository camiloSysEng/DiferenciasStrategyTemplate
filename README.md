# 🍕 Strategy vs Template Method en Python 🎂

## Demostración Interactiva con Tkinter

Una aplicación gráfica educativa que compara dos patrones de diseño fundamentales: **Strategy** y **Template Method**, usando una simulación de cocción de alimentos.

---

## 📋 Historial Simulado de Iteración

### **Iteración 1: Prototipo Inicial (Falla)**
```
PROMPT: "Crea un ejemplo gráfico con Tkinter para Strategy vs Template Method"

RESPUESTA (incompleta):
- Solo mostré clases, sin GUI
- No había integración con Tkinter
- Faltaban métodos en las subclases

FEEDBACK: "Necesito la GUI funcional y los logs en tiempo real"
```

---

### **Iteración 2: Agregamos Tkinter Básico**
```
PROMPT: "Agrega Tkinter con dos frames. Template Method a la izquierda, 
         Strategy a la derecha"

RESPUESTA:
- Creé estructura de frames
- Agregué botones y áreas de texto
- PROBLEMA: Los logs no se actualizaban en tiempo real
- Las estrategias no se aplicaban correctamente

FEEDBACK: "El log debe mostrar cada paso mientras se ejecuta el 
           método plantilla"
```

---

### **Iteración 3: Implementación de Logs + Refinamiento**
```
PROMPT: "Implementa un sistema de logs que capture cada paso en 
         tiempo real"

RESPUESTA:
- Agregué método log() central en la clase alimento
- Implementé delays pequeños para visualizar el flujo
- Agregué timestamps opcionales
- PROBLEMA: El layout estaba desalineado

FEEDBACK: "Mejora el layout con grillas y colores diferenciados"
```

---

### **Iteración 4: UI Mejorada + Tooltips**
```
PROMPT: "Agrega colores, tooltips explicativos y limpia el layout"

RESPUESTA:
- Colores: azul (#E3F2FD) para Template, verde (#E8F5E9) para Strategy
- Agregué Message widgets con explicaciones
- Combobox funcional para seleccionar estrategias
- Botones "Limpiar log" independientes

RESULTADO FINAL: Todo funciona, es didáctico y visually clear ✅
```

---

## 🚀 Instrucciones de Ejecución

### **Requisitos**
- Python 3.7 o superior
- Tkinter (incluido por defecto en Python)

### **Opción 1: Ejecutar directamente desde terminal**

```bash
# Navega al directorio del proyecto
cd "c:\Users\juanc\Downloads\VisualStudio\Modelos de Programacion"

# Ejecuta el script
python strategy_template_demo.py
```

### **Opción 2: Desde PowerShell (Windows)**

```powershell
cd "c:\Users\juanc\Downloads\VisualStudio\Modelos de Programacion"
python strategy_template_demo.py
```

### **Opción 3: Doble clic en el archivo**
(En Windows, si Python está configurado como default)
- Haz doble clic en `strategy_template_demo.py`

---

## 📊 Qué Observar para Entender las Diferencias

### **Template Method (Panel Izquierdo - Azul)**

| Aspecto | Comportamiento |
|---------|----------------|
| **Estructura** | La clase base fija el orden: `preparar_ingredientes()` → `cocinar()` → `empaquetar()` |
| **Flexibilidad** | Solo puedes personalizar los pasos abstractos en subclases |
| **Uso** | Ideal cuando la estructura es **inmutable** |
| **Herencia** | Usa herencia (es-un): `PizzaTemplate` **es-un** `CoccionTemplate` |
| **Cuándo usarlo** | Procesos con pasos ordenados y específicos (recetas, inicialización de aplicaciones) |

**Ejemplo visual:**
```
Pizza sigue: Preparar → Cocinar → Empaquetar ✓
Pastel sigue: Preparar → Cocinar → Empaquetar ✓
Pan sigue: Preparar → Cocinar → Empaquetar ✓
(El orden nunca cambia)
```

---

### **Strategy (Panel Derecho - Verde)**

| Aspecto | Comportamiento |
|---------|----------------|
| **Estructura** | Intercambia el algoritmo completo en tiempo de ejecución |
| **Flexibilidad** | Puedes cambiar estrategias sin crear subclases |
| **Uso** | Ideal cuando el **algoritmo es intercambiable** |
| **Composición** | Usa composición (tiene-un): `AlimentoContext` **tiene-un** `EstrategiaCoccion` |
| **Cuándo usarlo** | Múltiples formas de hacer lo mismo (pagos, ordenamiento, cocción) |

**Ejemplo visual:**
```
Arroz con Horno: Precalentar → Introducir → Hornear 20 min ✓
Arroz con Sartén: Calentar aceite → Colocar → Freír 8 min ✓
Arroz con Microondas: Colocar → Configurar → Calentar 5 min ✓
(Mismo alimento, diferentes algoritmos)
```

---

## 🎯 Interacción Esperada

### **Panel Template Method (Izquierda):**
1. Presiona **"🍕 Hacer Pizza"** → Verás los pasos ejecutarse en orden fijo
2. Presiona **"🎂 Hacer Pastel"** → Misma estructura, ingredientes diferentes
3. Observa que **empaquetar siempre es igual** (del método concreto)

### **Panel Strategy (Derecha):**
1. Selecciona **"🍳 Sartén"** en el combobox
2. Selecciona **"Pollo"** como alimento
3. Presiona **"▶️ Ejecutar Estrategia"** → Ve la cocción en sartén
4. **Cambia a "⚡ Microondas"** en tiempo real → Presiona de nuevo → Diferente algoritmo

### **Comparación Visual:**
- Template Method te **obliga** a heredar para cambiar comportamiento
- Strategy te permite cambiar en tiempo de ejecución sin modificar clases

---

## 🏗️ Estructura del Código

```
strategy_template_demo.py
│
├── 📌 TEMPLATE METHOD
│   ├── CoccionTemplate (ABC)
│   │   ├── preparar_ingredientes() [abstracto]
│   │   ├── cocinar() [abstracto]
│   │   ├── empaquetar() [concreto]
│   │   └── receta_completa() [plantilla]
│   ├── PizzaTemplate
│   ├── PastelTemplate
│   └── PanTemplate
│
├── 🎯 STRATEGY
│   ├── EstrategiaCoccion (ABC)
│   │   └── ejecutar() [abstracto]
│   ├── CoccionHorno
│   ├── CoccionSarten
│   ├── CoccionMicroondas
│   └── AlimentoContext [aplica la estrategia]
│
└── 🖥️ INTERFAZ GRAFICA
    ├── AppDemoPatrones
    ├── Panel Template (Azul)
    │   ├── Botones (Pizza, Pastel, Pan)
    │   └── Log scrollable
    └── Panel Strategy (Verde)
        ├── Combobox (Seleccionar estrategia)
        ├── Combobox (Seleccionar alimento)
        └── Log scrollable
```

---

## ✅ Comprobación

- ✓ Código funcional sin errores
- ✓ Dos panels con colores diferenciados
- ✓ Logs en tiempo real con timestamps
- ✓ Threading para no bloquear GUI
- ✓ Combobox dinámico en Strategy
- ✓ Explicaciones visuales de ambos patrones
- ✓ Todo en un solo archivo `.py`
- ✓ Cierre seguro sin excepciones
- ✓ Solo usa stdlib (tkinter, abc, threading)

---

## 📚 Concepto Clave: ¿Cuándo usar cada patrón?

### **Usa Template Method cuando:**
- La estructura del algoritmo es **fija**
- Solo varían los pasos específicos
- Quieres garantizar que todos sigan el mismo flujo
- Ejemplo: Recetas de cocina, procesos de instalación

### **Usa Strategy cuando:**
- El algoritmo completo es **intercambiable**
- Quieres flexibilidad en tiempo de ejecución
- Prefieres composición sobre herencia
- Ejemplo: Métodos de pago, algoritmos de ordenamiento, transporte

---

## 💡 Diferencia Visual Rápida

```python
# TEMPLATE METHOD - Define estructura en clase base
class CoccionTemplate(ABC):
    def receta_completa(self):
        self.preparar_ingredientes()  # Abstracto, child implementa
        self.cocinar()                  # Abstracto, child implementa
        self.empaquetar()               # Concreto, todos usan esto

# STRATEGY - Intercambia algoritmo completo
class AlimentoContext:
    def __init__(self, estrategia):
        self.estrategia = estrategia
    
    def cocinar(self):
        return self.estrategia.ejecutar()  # Delega al strategy
```

---

## 🐍 Requisitos del Sistema

- **OS**: Windows 10+, macOS, Linux
- **Python**: 3.7+
- **Memoria**: Mínimo 50 MB
- **Dependencias**: No hay (solo stdlib)

---

## 🚨 Posibles Errores y Soluciones

### **Error: `ModuleNotFoundError: No module named 'tkinter'`**
```bash
# En Ubuntu/Debian:
sudo apt-get install python3-tk

# En macOS (si usas brew):
brew install python-tk

# En Windows: Reinstala Python y asegúrate de marcar "tcl/tk and IDLE"
```

### **La ventana se congela**
- Esto no debe suceder, pero si pasa, presiona Ctrl+C en la terminal

### **Los logs no se actualizan**
- Esto indica un problema de threading. Verifica que Python sea 3.7+

---

## 📖 Referencias Educativas

### Template Method
- Gang of Four - Design Patterns
- Concepto: **Herencia + Método abstracto**
- Patrón: **Comportamiento**

### Strategy
- Gang of Four - Design Patterns
- Concepto: **Composición + Interfaz**
- Patrón: **Comportamiento**

---

## 📝 Notas de Desarrollo

- El código usa threading para evitar bloqueos en la GUI
- Los timestamps se generan con `datetime.now().strftime("%H:%M:%S")`
- Los colores siguen el esquema Material Design
- Todos los métodos están comentados en el código

---

## 🎓 Conclusión

Esta aplicación es una herramienta educativa perfecta para entender:
- Cómo **Template Method** controla el flujo de un algoritmo mediante herencia
- Cómo **Strategy** permite cambiar algoritmos en tiempo de ejecución
- Cuándo y por qué usar cada patrón
- Implementación práctica en Python con interfaz gráfica

**¡Experimenta cambiando entre patrones y observa la diferencia!** 🚀

---

**Autor**: Sistema Educativo de Patrones de Diseño  
**Versión**: 1.0  
**Fecha**: 2026  
**Licencia**: MIT (Educativo)
