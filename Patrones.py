"""
Demostración interactiva: Strategy vs Template Method
Simulación de cocción de alimentos con interfaz gráfica Tkinter
"""

import tkinter as tk
from tkinter import scrolledtext, ttk, messagebox
from abc import ABC, abstractmethod
from typing import List
from datetime import datetime
from threading import Thread
import time


# ============================================================================
# PATRON: TEMPLATE METHOD
# ============================================================================

class CoccionTemplate(ABC):
    """
    Clase abstracta que define el esqueleto del algoritmo.
    Las subclases implementan pasos específicos, pero el flujo es fijo.
    """

    def __init__(self, log_callback=None):
        self.log_callback = log_callback
        self.pasos_ejecutados: List[str] = []

    def log(self, mensaje: str):
        """Registra un paso en el log"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        msg_formateado = f"[{timestamp}] {mensaje}"
        self.pasos_ejecutados.append(msg_formateado)
        if self.log_callback:
            self.log_callback(msg_formateado)
        print(msg_formateado)  # Consola también

    @abstractmethod
    def preparar_ingredientes(self):
        """Paso 1: Abstracto - cada subclase implementa"""
        pass

    @abstractmethod
    def cocinar(self):
        """Paso 2: Abstracto - cada subclase implementa"""
        pass

    def empaquetar(self):
        """Paso 3: Método concreto - igual para todos"""
        self.log("   → Empaquetando producto...")
        time.sleep(0.5)
        self.log("   ✓ Producto empaquetado correctamente")

    def receta_completa(self):
        """
        METODO PLANTILLA: Define el esqueleto del algoritmo.
        Ejecuta los pasos en orden fijo.
        """
        self.log("\n" + "="*50)
        self.log("INICIANDO RECETA COMPLETA")
        self.log("="*50)

        self.preparar_ingredientes()
        time.sleep(0.3)
        self.cocinar()
        time.sleep(0.3)
        self.empaquetar()

        self.log("✅ RECETA COMPLETADA\n")


class PizzaTemplate(CoccionTemplate):
    """Implementación de Pizza usando Template Method"""

    def preparar_ingredientes(self):
        self.log("\n📍 PIZZA - Preparando ingredientes:")
        self.log("   • Amasando masa con agua y harina")
        time.sleep(0.4)
        self.log("   • Agregando salsa de tomate")
        time.sleep(0.3)
        self.log("   • Esparciendo queso mozzarella")
        time.sleep(0.3)
        self.log("   • Agregando pepperoni y oregano")
        time.sleep(0.3)
        self.log("   ✓ Ingredientes listos")

    def cocinar(self):
        self.log("\n🔥 PIZZA - Cocinando:")
        self.log("   • Precalentando horno a 200°C")
        time.sleep(0.3)
        self.log("   • Introduciendo pizza en horno")
        time.sleep(0.4)
        self.log("   • Cocinando: 10 minutos a temperatura media")
        time.sleep(0.5)
        self.log("   ✓ Pizza lista (masa dorada, queso derretido)")


class PastelTemplate(CoccionTemplate):
    """Implementación de Pastel usando Template Method"""

    def preparar_ingredientes(self):
        self.log("\n📍 PASTEL - Preparando ingredientes:")
        self.log("   • Batiendo huevos con azúcar")
        time.sleep(0.4)
        self.log("   • Incorporando harina tamizada")
        time.sleep(0.3)
        self.log("   • Agregando vanilla y leche")
        time.sleep(0.3)
        self.log("   • Vertiendo en molde engrasado")
        time.sleep(0.3)
        self.log("   ✓ Mezcla lista en molde")

    def cocinar(self):
        self.log("\n🔥 PASTEL - Cocinando:")
        self.log("   • Precalentando horno a 175°C")
        time.sleep(0.3)
        self.log("   • Horneando: 35 minutos")
        time.sleep(0.5)
        self.log("   • Verificando con escarbadientes (sale limpio)")
        time.sleep(0.3)
        self.log("   ✓ Pastel horneado perfecto")


class PanTemplate(CoccionTemplate):
    """Implementación de Pan usando Template Method"""

    def preparar_ingredientes(self):
        self.log("\n📍 PAN - Preparando ingredientes:")
        self.log("   • Mezclando harina, agua y sal")
        time.sleep(0.4)
        self.log("   • Agregando levadura fresca")
        time.sleep(0.3)
        self.log("   • Amasando hasta obtener elasticidad")
        time.sleep(0.5)
        self.log("   • Dejando reposar 2 horas")
        time.sleep(0.3)
        self.log("   ✓ Masa fermentada")

    def cocinar(self):
        self.log("\n🔥 PAN - Cocinando:")
        self.log("   • Precalentando horno a 220°C")
        time.sleep(0.3)
        self.log("   • Colocando bandeja con agua para vapor")
        time.sleep(0.3)
        self.log("   • Horneando: 25 minutos")
        time.sleep(0.4)
        self.log("   ✓ Pan crujiente y dorado")


# ============================================================================
# PATRON: STRATEGY
# ============================================================================

class EstrategiaCoccion(ABC):
    """
    Interfaz que define el contrato para las estrategias de cocción.
    Cada estrategia implementa una forma diferente de cocinar.
    """

    @abstractmethod
    def ejecutar(self, alimento: str) -> List[str]:
        """
        Ejecuta la estrategia de cocción.
        Retorna una lista de pasos realizados.
        """
        pass


class CoccionHorno(EstrategiaCoccion):
    """Estrategia: Cocción en horno"""

    def ejecutar(self, alimento: str) -> List[str]:
        pasos = []
        pasos.append(f"🔥 HORNO: Precalentando a 180°C para {alimento}")
        time.sleep(0.3)
        pasos.append(f"🔥 HORNO: Introduciendo {alimento} en horno")
        time.sleep(0.3)
        pasos.append(f"🔥 HORNO: Horneando {alimento} por 20 minutos")
        time.sleep(0.4)
        pasos.append(f"🔥 HORNO: {alimento} listo (dorado y cocido)")
        return pasos


class CoccionSarten(EstrategiaCoccion):
    """Estrategia: Cocción en sartén"""

    def ejecutar(self, alimento: str) -> List[str]:
        pasos = []
        pasos.append(f"🍳 SARTEN: Calentando aceite en fuego medio")
        time.sleep(0.2)
        pasos.append(f"🍳 SARTEN: Colocando {alimento} en sartén")
        time.sleep(0.3)
        pasos.append(f"🍳 SARTEN: Cociendo {alimento} 8 minutos (moviendo frecuentemente)")
        time.sleep(0.4)
        pasos.append(f"🍳 SARTEN: {alimento} cocido y crujiente")
        return pasos


class CoccionMicroondas(EstrategiaCoccion):
    """Estrategia: Cocción en microondas"""

    def ejecutar(self, alimento: str) -> List[str]:
        pasos = []
        pasos.append(f"⚡ MICROONDAS: Colocando {alimento} en contenedor apto")
        time.sleep(0.2)
        pasos.append(f"⚡ MICROONDAS: Configurando potencia al 100%")
        time.sleep(0.2)
        pasos.append(f"⚡ MICROONDAS: Calentando {alimento} por 5 minutos")
        time.sleep(0.4)
        pasos.append(f"⚡ MICROONDAS: {alimento} caliente (rápido y eficiente)")
        return pasos


class AlimentoContext:
    """
    Context: Encapsula la estrategia y delega la cocción.
    Permite cambiar la estrategia en tiempo de ejecución.
    """

    def __init__(self, estrategia: EstrategiaCoccion = None):
        self.estrategia = estrategia
        self.alimento = "Alimento"

    def establecer_estrategia(self, estrategia: EstrategiaCoccion):
        """Cambia la estrategia dinámicamente"""
        self.estrategia = estrategia

    def cocinar_alimento(self, alimento: str) -> List[str]:
        """Delega al estrategia para cocinar"""
        if not self.estrategia:
            return ["❌ Error: No hay estrategia seleccionada"]

        self.alimento = alimento
        return self.estrategia.ejecutar(alimento)


# ============================================================================
# INTERFAZ GRAFICA: TKINTER
# ============================================================================

class AppDemoPatrones:
    """Aplicación gráfica para demostrar Strategy vs Template Method"""

    def __init__(self, root):
        self.root = root
        self.root.title("🍕 Strategy vs Template Method en Python 🎂")
        self.root.geometry("1200x700")
        self.root.resizable(True, True)

        # Variables de threading para evitar bloqueos
        self.thread_template = None
        self.thread_strategy = None

        # Crear interfaz
        self.crear_ui()

    def crear_ui(self):
        """Construye la interfaz gráfica"""
        # Frame principal con dos columnas
        frame_principal = tk.Frame(self.root, bg="white")
        frame_principal.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # COLUMNA IZQUIERDA: TEMPLATE METHOD
        self.frame_template = tk.LabelFrame(
            frame_principal,
            text="📌 TEMPLATE METHOD",
            font=("Arial", 12, "bold"),
            bg="#E3F2FD",
            fg="#0D47A1"
        )
        self.frame_template.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)

        # COLUMNA DERECHA: STRATEGY
        self.frame_strategy = tk.LabelFrame(
            frame_principal,
            text="🎯 STRATEGY",
            font=("Arial", 12, "bold"),
            bg="#E8F5E9",
            fg="#1B5E20"
        )
        self.frame_strategy.grid(row=0, column=1, sticky="nsew", padx=5, pady=5)

        # Pesos para que los frames ocupen igual espacio
        frame_principal.columnconfigure(0, weight=1)
        frame_principal.columnconfigure(1, weight=1)
        frame_principal.rowconfigure(0, weight=1)

        self.construir_panel_template()
        self.construir_panel_strategy()

    def construir_panel_template(self):
        """Construye el panel del patrón Template Method"""
        # Descripción
        desc = tk.Message(
            self.frame_template,
            text="Fija la estructura del algoritmo mediante herencia. "
                 "Las subclases solo implementan pasos específicos.",
            bg="#E3F2FD",
            fg="#0D47A1",
            width=300,
            font=("Arial", 9, "italic")
        )
        desc.pack(fill=tk.X, padx=10, pady=(10, 5))

        # Frame para botones
        frame_botones = tk.Frame(self.frame_template, bg="#E3F2FD")
        frame_botones.pack(fill=tk.X, padx=10, pady=5)

        # Botones
        tk.Button(
            frame_botones,
            text="🍕 Hacer Pizza",
            command=lambda: self.ejecutar_template_async(PizzaTemplate),
            bg="#1976D2",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=10
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            frame_botones,
            text="🎂 Hacer Pastel",
            command=lambda: self.ejecutar_template_async(PastelTemplate),
            bg="#1976D2",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=10
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            frame_botones,
            text="🍞 Hacer Pan",
            command=lambda: self.ejecutar_template_async(PanTemplate),
            bg="#1976D2",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=10
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            frame_botones,
            text="🗑️ Limpiar Log",
            command=self.limpiar_log_template,
            bg="#D32F2F",
            fg="white",
            font=("Arial", 9, "bold"),
            padx=10
        ).pack(side=tk.LEFT, padx=5)

        # Área de log
        self.log_template = scrolledtext.ScrolledText(
            self.frame_template,
            height=25,
            width=45,
            bg="white",
            fg="#0D47A1",
            font=("Courier", 9),
            state=tk.NORMAL
        )
        self.log_template.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    def construir_panel_strategy(self):
        """Construye el panel del patrón Strategy"""
        # Descripción
        desc = tk.Message(
            self.frame_strategy,
            text="Intercambia el algoritmo completo mediante composición. "
                 "Flexible en tiempo de ejecución.",
            bg="#E8F5E9",
            fg="#1B5E20",
            width=300,
            font=("Arial", 9, "italic")
        )
        desc.pack(fill=tk.X, padx=10, pady=(10, 5))

        # Frame para controles
        frame_controles = tk.Frame(self.frame_strategy, bg="#E8F5E9")
        frame_controles.pack(fill=tk.X, padx=10, pady=5)

        tk.Label(
            frame_controles,
            text="Estrategia de cocción:",
            bg="#E8F5E9",
            fg="#1B5E20",
            font=("Arial", 10, "bold")
        ).pack(side=tk.LEFT, padx=5)

        self.combo_estrategia = ttk.Combobox(
            frame_controles,
            values=["🔥 Horno", "🍳 Sartén", "⚡ Microondas"],
            state="readonly",
            width=18,
            font=("Arial", 10)
        )
        self.combo_estrategia.set("🔥 Horno")
        self.combo_estrategia.pack(side=tk.LEFT, padx=5)

        # Frame para alimento
        frame_alimento = tk.Frame(self.frame_strategy, bg="#E8F5E9")
        frame_alimento.pack(fill=tk.X, padx=10, pady=5)

        tk.Label(
            frame_alimento,
            text="Alimento a cocinar:",
            bg="#E8F5E9",
            fg="#1B5E20",
            font=("Arial", 10, "bold")
        ).pack(side=tk.LEFT, padx=5)

        self.combo_alimento = ttk.Combobox(
            frame_alimento,
            values=["Arroz", "Pollo", "Verduras", "Pescado"],
            state="readonly",
            width=18,
            font=("Arial", 10)
        )
        self.combo_alimento.set("Arroz")
        self.combo_alimento.pack(side=tk.LEFT, padx=5)

        # Frame para botones
        frame_botones_strategy = tk.Frame(self.frame_strategy, bg="#E8F5E9")
        frame_botones_strategy.pack(fill=tk.X, padx=10, pady=5)

        tk.Button(
            frame_botones_strategy,
            text="▶️ Ejecutar Estrategia",
            command=self.ejecutar_strategy_async,
            bg="#388E3C",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=10
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            frame_botones_strategy,
            text="🗑️ Limpiar Log",
            command=self.limpiar_log_strategy,
            bg="#D32F2F",
            fg="white",
            font=("Arial", 9, "bold"),
            padx=10
        ).pack(side=tk.LEFT, padx=5)

        # Área de log
        self.log_strategy = scrolledtext.ScrolledText(
            self.frame_strategy,
            height=25,
            width=45,
            bg="white",
            fg="#1B5E20",
            font=("Courier", 9),
            state=tk.NORMAL
        )
        self.log_strategy.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    def ejecutar_template_async(self, clase_template):
        """Ejecuta Template Method en thread para no bloquear GUI"""
        if self.thread_template and self.thread_template.is_alive():
            messagebox.showwarning("Ocupado", "Template Method ya se está ejecutando")
            return

        def _ejecutar():
            receta = clase_template(log_callback=self.agregar_log_template)
            receta.receta_completa()

        self.thread_template = Thread(target=_ejecutar, daemon=True)
        self.thread_template.start()

    def ejecutar_strategy_async(self):
        """Ejecuta Strategy en thread para no bloquear GUI"""
        if self.thread_strategy and self.thread_strategy.is_alive():
            messagebox.showwarning("Ocupado", "Strategy ya se está ejecutando")
            return

        def _ejecutar():
            # Mapear selecciones a estrategias
            seleccion = self.combo_estrategia.get()
            alimento = self.combo_alimento.get()

            estrategias = {
                "🔥 Horno": CoccionHorno(),
                "🍳 Sartén": CoccionSarten(),
                "⚡ Microondas": CoccionMicroondas()
            }

            self.agregar_log_strategy("\n" + "="*50)
            self.agregar_log_strategy(f"EJECUTANDO ESTRATEGIA: {seleccion}")
            self.agregar_log_strategy("="*50 + "\n")

            context = AlimentoContext(estrategias.get(seleccion))
            pasos = context.cocinar_alimento(alimento)

            for paso in pasos:
                self.agregar_log_strategy(paso)
                time.sleep(0.2)

            self.agregar_log_strategy("\n✅ ESTRATEGIA COMPLETADA\n")

        self.thread_strategy = Thread(target=_ejecutar, daemon=True)
        self.thread_strategy.start()

    def agregar_log_template(self, mensaje):
        """Agrega mensaje al log de Template Method"""
        self.log_template.config(state=tk.NORMAL)
        self.log_template.insert(tk.END, mensaje + "\n")
        self.log_template.see(tk.END)
        self.log_template.config(state=tk.NORMAL)
        self.root.update()

    def agregar_log_strategy(self, mensaje):
        """Agrega mensaje al log de Strategy"""
        self.log_strategy.config(state=tk.NORMAL)
        self.log_strategy.insert(tk.END, mensaje + "\n")
        self.log_strategy.see(tk.END)
        self.log_strategy.config(state=tk.NORMAL)
        self.root.update()

    def limpiar_log_template(self):
        """Limpia el log de Template Method"""
        self.log_template.config(state=tk.NORMAL)
        self.log_template.delete(1.0, tk.END)
        self.log_template.config(state=tk.NORMAL)

    def limpiar_log_strategy(self):
        """Limpia el log de Strategy"""
        self.log_strategy.config(state=tk.NORMAL)
        self.log_strategy.delete(1.0, tk.END)
        self.log_strategy.config(state=tk.NORMAL)


# ============================================================================
# PUNTO DE ENTRADA
# ============================================================================

if __name__ == "__main__":
    root = tk.Tk()
    app = AppDemoPatrones(root)
    root.mainloop()
