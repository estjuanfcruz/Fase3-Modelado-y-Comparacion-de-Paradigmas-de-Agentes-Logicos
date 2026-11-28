"""
UNIVERSIDAD MILITAR NUEVA GRANADA (UMNG)
Programa de Ingeniería Informática Virtual - Inteligencia Artificial I
Juan Felipe Cruz Triana | 200584
Jamilton Estid Preciado Mosquera | 200605
Taller Reto de Aprendizaje
Taller Reto de Aprendizaje (Punto B): Agente Basado en Conocimiento (KB-Agent)
Caso de Estudio: Agente Organizador de Archivos y Descargas
"""

from typing import List, Dict, Set, Optional


# =============================================================================
# BLOQUE 1: ESTRUCTURA DE HECHOS Y REGLAS LÓGICAS
# =============================================================================

class ReglaConocimiento:
    """
    Representa una regla condicional en la Base de Conocimientos (P1 ^ P2 -> Q):
    SI (todas las premisas son verdaderas) ENTONCES (la consecuencia es verdadera).
    """
    def __init__(self, premisas: List[str], consecuencia: str, descripcion: str = ""):
        self.premisas = premisas          # Lista de condiciones requeridas
        self.consecuencia = consecuencia  # Hecho nuevo deducido por Modus Ponens
        self.descripcion = descripcion    # Justificación normativa en lenguaje natural

    def __repr__(self):
        condiciones = " Y ".join(self.premisas)
        return f"SI ({condiciones}) ENTONCES '{self.consecuencia}'"


# =============================================================================
# BLOQUE 2: BASE DE CONOCIMIENTO (KNOWLEDGE BASE - KB) Y MOTOR DE INFERENCIA
# =============================================================================

class BaseDeConocimiento:
    """
    Componente Declarativo: Separa las políticas de organización de archivos
    (hechos y reglas) de la lógica de control del motor de inferencia.
    """
    def __init__(self):
        # Conjunto de hechos afirmativos conocidos (sin duplicados)
        self.hechos: Set[str] = set()
        # Lista de reglas normativas del agente organizador
        self.reglas: List[ReglaConocimiento] = []

    def tell_hecho(self, hecho: str):
        """
        Operación TELL: Inserta un percepto o hecho atómico verdadero en la KB.
        """
        if hecho not in self.hechos:
            self.hechos.add(hecho)
            print(f"   [TELL -> KB]: Hecho registrado -> '{hecho}'")

    def tell_regla(self, premisas: List[str], consecuencia: str, descripcion: str = ""):
        """
        Operación TELL: Inserta una regla normativa condicional en la KB.
        """
        regla = ReglaConocimiento(premisas, consecuencia, descripcion)
        self.reglas.append(regla)
        print(f"   [TELL -> KB]: Regla registrada -> {regla}")

    def ejecutar_inferencia(self):
        """
        Motor de Inferencia: Aplica Encadenamiento Hacia Adelante (Forward Chaining)
        basado en Modus Ponens hasta que no existan nuevas deducciones posibles.
        """
        nuevas_deducciones = True
        while nuevas_deducciones:
            nuevas_deducciones = False
            for regla in self.reglas:
                # Verifica si la conclusión aún no existe en los hechos conocidos
                if regla.consecuencia not in self.hechos:
                    # Comprueba que todas las premisas se cumplan simultáneamente
                    if all(premisa in self.hechos for premisa in regla.premisas):
                        self.hechos.add(regla.consecuencia)
                        print("   [MOTOR DE INFERENCIA - Modus Ponens]:")
                        print(f"      Regla activada: {regla}")
                        if regla.descripcion:
                            print(f"      Explicación: {regla.descripcion}")
                        print(f"      -> Nuevo hecho deducido: '{regla.consecuencia}'")
                        nuevas_deducciones = True

    def ask(self, consulta: str) -> bool:
        """
        Operación ASK: Interroga a la KB para verificar si la consulta
        es una consecuencia lógica implícita de los hechos y reglas.
        """
        self.ejecutar_inferencia()
        return consulta in self.hechos


# =============================================================================
# BLOQUE 3: AGENTE BASADO EN CONOCIMIENTO (KB-AGENT)
# =============================================================================

class AgenteBasadoEnConocimiento:
    """
    Agente Racional que implementa el ciclo clásico TELL-ASK:
    1. Percibe metadatos del directorio /Descargas.
    2. Registra los hechos verdaderos en la KB mediante TELL.
    3. Consulta a la KB mediante ASK qué acción de organización está autorizada.
    4. Registra la acción ejecutada como memoria histórica mediante TELL.
    """
    def __init__(self, kb: BaseDeConocimiento):
        self.kb = kb
        self.paso_tiempo = 0

    def percibir(self, perceptos: Dict[str, bool]):
        """
        Captura perceptos del entorno e ingresa los hechos verdaderos a la KB.
        """
        print("\n===========================================================")
        print(f" [TIEMPO t = {self.paso_tiempo}] INGESTIÓN DE PERCEPTOS (/Descargas)")
        print("===========================================================")
        for concepto, estado in perceptos.items():
            if estado:
                self.kb.tell_hecho(concepto)

    def decidir_accion(self, catalogo_acciones: Dict[str, str]) -> Optional[str]:
        """
        Interroga a la KB mediante ASK para seleccionar la acción justificada.
        catalogo_acciones = {"NombreAccion": "CondicionRequeridaEnKB"}
        """
        print("\n--- EVALUACIÓN DE ACCIONES MEDIANTE CONSULTA ASK ---")
        accion_elegida = None

        for accion, condicion_requerida in catalogo_acciones.items():
            es_valida = self.kb.ask(condicion_requerida)
            print(f"  Consulta ASK: ¿KB ⊨ '{condicion_requerida}' para ejecutar '{accion}'? -> {es_valida}")
            if es_valida and accion_elegida is None:
                accion_elegida = accion

        if accion_elegida:
            print(f"\n  ==> [DECISIÓN RACIONAL TOMADA]: Se ejecuta '{accion_elegida}'")
            self.kb.tell_hecho(f"Accion_{accion_elegida}_Ejecutada_t{self.paso_tiempo}")
        else:
            print("\n  ==> [DECISIÓN RACIONAL TOMADA]: Ninguna acción justificada. Mantener en monitoreo.")

        self.paso_tiempo += 1
        return accion_elegida


# =============================================================================
# BLOQUE 4: SIMULACIÓN DE TRAZA DE EJECUCIÓN (t = 0 y t = 1)
# =============================================================================

def ejecutar_simulacion_organizador():
    print("===========================================================================")
    print("  UMNG - TALLER RETO (PUNTO B): AGENTE ORGANIZADOR DE ARCHIVOS (KB-AGENT)")
    print("===========================================================================")

    # 1. Instanciación de la KB y del Agente
    kb_archivos = BaseDeConocimiento()
    agente_archivos = AgenteBasadoEnConocimiento(kb_archivos)

    # 2. Carga declarativa de políticas del sistema de archivos (4 reglas >= 3)
    print("\n[PASO 1]: Carga de Reglas Normativas de Gestión de Archivos en la KB")
    kb_archivos.tell_regla(
        premisas=["Archivo_En_Descargas", "Descarga_Finalizada"],
        consecuencia="Archivo_Listo_Para_Gestion",
        descripcion="Solo se puede operar sobre archivos cuya descarga haya terminado sin bloqueos."
    )
    kb_archivos.tell_regla(
        premisas=["Archivo_Listo_Para_Gestion", "Hash_Duplicado_Confirmado"],
        consecuencia="Autorizar_Eliminacion_Papelera",
        descripcion="Todo archivo listo con hash SHA-256 duplicado debe enviarse a papelera."
    )
    kb_archivos.tell_regla(
        premisas=["Autorizar_Eliminacion_Papelera"],
        consecuencia="Ejecutar_Limpieza_Y_Auditoria",
        descripcion="Toda eliminación a papelera exige registro obligatorio en el log de auditoría."
    )
    kb_archivos.tell_regla(
        premisas=["Archivo_Listo_Para_Gestion", "Archivo_Tipo_Documento", "Nombre_Sin_Estandar"],
        consecuencia="Autorizar_Renombrar_Y_Mover",
        descripcion="Documentos únicos sin formato estándar deben renombrarse y moverse a /Documentos."
    )

    # Catálogo de acciones posibles sobre el sistema operativo
    acciones_disponibles = {
        "Enviar_Duplicado_A_Papelera_Y_Auditar": "Ejecutar_Limpieza_Y_Auditoria",
        "Renombrar_Y_Mover_A_Documentos": "Autorizar_Renombrar_Y_Mover"
    }

    # 3. Escenario t = 0: Llega un archivo duplicado ('informe_final (1).pdf'),
    #    pero su descarga AÚN ESTÁ EN CURSO (Descarga_Finalizada = False).
    #    Resultado esperado: NO se activa la eliminación; se mantiene en monitoreo.
    perceptos_t0 = {
        "Archivo_En_Descargas": True,
        "Descarga_Finalizada": False,
        "Hash_Duplicado_Confirmado": True,
        "Archivo_Tipo_Documento": True,
        "Nombre_Sin_Estandar": False
    }
    agente_archivos.percibir(perceptos_t0)
    agente_archivos.decidir_accion(acciones_disponibles)

    # 4. Escenario t = 1: El navegador libera el archivo y el monitor reporta
    #    que la descarga finalizó (Descarga_Finalizada = True).
    #    Resultado esperado: La KB encadena R1 -> R2 -> R3 por Modus Ponens y ejecuta la limpieza.
    perceptos_t1 = {
        "Descarga_Finalizada": True
    }
    agente_archivos.percibir(perceptos_t1)
    agente_archivos.decidir_accion(acciones_disponibles)


if __name__ == "__main__":
    ejecutar_simulacion_organizador()