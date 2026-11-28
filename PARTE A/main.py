"""
UNIVERSIDAD MILITAR NUEVA GRANADA (UMNG)
Programa de Ingeniería Informática Virtual - Inteligencia Artificial I
Juan Felipe Cruz Triana | 200584
Jamilton Estid Preciado Mosquera | 200605
Taller Reto de Aprendizaje
(Punto A - Enfoque 3): Agente Basado en Conocimiento (KB-Agent)
"""

from typing import List, Dict, Set, Optional


# =============================================================================
# BLOQUE 1: ESTRUCTURA DE HECHOS Y REGLAS LÓGICAS
# =============================================================================

class ReglaConocimiento:
    """
    Representa una regla condicional en la Base de Conocimientos (PropKB):
    SI (todas las premisas son verdaderas) ENTONCES (la consecuencia es verdadera).
    Ejemplo: SI ["Pruebas_Unitarias_OK", "Seguridad_Estatica_OK"] ENTONCES "Pre_Produccion_Habilitada"
    """
    def __init__(self, premisas: List[str], consecuencia: str, descripcion: str = ""):
        self.premisas = premisas          # Lista de condiciones requeridas
        self.consecuencia = consecuencia  # Hecho nuevo deducido mediante Modus Ponens
        self.descripcion = descripcion    # Explicación de la política en lenguaje natural

    def __repr__(self):
        condiciones = " Y ".join(self.premisas)
        return f"SI ({condiciones}) ENTONCES '{self.consecuencia}'"


# =============================================================================
# BLOQUE 2: BASE DE CONOCIMIENTO (KNOWLEDGE BASE/KB) Y MOTOR DE INFERENCIA
# =============================================================================

class BaseDeConocimiento:
    """
    Componente Declarativo: Almacena los hechos observados y las reglas
    de seguridad cloud de forma independiente a la lógica de control.
    """
    def __init__(self):
        # Conjunto de hechos verdaderos conocidos (evita duplicados)
        self.hechos: Set[str] = set()
        # Lista de reglas normativas de despliegue
        self.reglas: List[ReglaConocimiento] = []

    def tell_hecho(self, hecho: str):
        """
        Operación TELL: Inserta un hecho atómico verdadero en la KB.
        """
        if hecho not in self.hechos:
            self.hechos.add(hecho)
            print(f"   [TELL -> KB]: Hecho registrado -> '{hecho}'")

    def tell_regla(self, premisas: List[str], consecuencia: str, descripcion: str = ""):
        """
        Operación TELL: Inserta una regla de negocio condicional en la KB.
        """
        regla = ReglaConocimiento(premisas, consecuencia, descripcion)
        self.reglas.append(regla)
        print(f"   [TELL -> KB]: Regla registrada -> {regla}")

    def ejecutar_inferencia(self):
        """
        Motor de Inferencia: Aplica Encadenamiento Hacia Adelante (Forward Chaining)
        basado en la regla de deducción Modus Ponens hasta alcanzar un punto fijo.
        """
        nuevas_deducciones = True
        while nuevas_deducciones:
            nuevas_deducciones = False
            for regla in self.reglas:
                # Si la conclusión aún no ha sido deducida
                if regla.consecuencia not in self.hechos:
                    # Comprobar si todas las premisas se cumplen en la KB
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
        Interroga a la KB para verificar si la consulta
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
    1. Percibe el estado de las validaciones del microservicio.
    2. Registra los perceptos verdaderos en la KB mediante TELL.
    3. Consulta mediante ASK qué acción de despliegue está autorizada.
    4. Registra la acción tomada en la KB como memoria histórica.
    """
    def __init__(self, kb: BaseDeConocimiento):
        self.kb = kb
        self.paso_tiempo = 0

    def percibir(self, perceptos: Dict[str, bool]):
        """
        Captura perceptos del entorno e ingresa los hechos verdaderos a la KB.
        """
        print("\n===========================================================")
        print(f" [TIEMPO t = {self.paso_tiempo}] INGESTIÓN DE PERCEPTOS DEL ENTORNO (PIPELINE CLOUD)")
        print("===========================================================")
        for concepto, estado in perceptos.items():
            if estado:
                self.kb.tell_hecho(concepto)

    def decidir_accion(self, catalogo_acciones: Dict[str, str]) -> Optional[str]:
        """
        Interroga a la KB (ASK) para determinar la acción lógicamente justificada.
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
            print("\n  ==> [DECISIÓN RACIONAL TOMADA]: Ninguna acción justificada. Mantener en espera.")

        self.paso_tiempo += 1
        return accion_elegida


# =============================================================================
# BLOQUE 4: SIMULACIÓN DEL DESPLIEGUE SEGURO EN INFRAESTRUCTURA CLOUD
# =============================================================================

def ejecutar_simulacion_despliegue_cloud():
    print("===========================================================================")
    print("  PUNTO A (ENFOQUE 3): AGENTE KB PARA DESPLIEGUE SEGURO EN CLOUD")
    print("===========================================================================")

    # 1. Instanciación de la Base de Conocimiento (PropKB) y del Agente
    kb_cloud = BaseDeConocimiento()
    agente_cloud = AgenteBasadoEnConocimiento(kb_cloud)

    # 2. Carga de las 3 reglas de negocio mediante TELL (Capa Declarativa)
    print("\n[PASO 1]: Carga de Reglas de Seguridad y Despliegue en la KB")
    kb_cloud.tell_regla(
        premisas=["Pruebas_Unitarias_OK", "Seguridad_Estatica_OK"],
        consecuencia="Pre_Produccion_Habilitada",
        descripcion="Regla 1: Pruebas unitarias + seguridad estática habilitan pre-producción."
    )
    kb_cloud.tell_regla(
        premisas=["Pre_Produccion_Habilitada", "Aprobacion_Lider_Tecnico"],
        consecuencia="Despliegue_Produccion_Autorizado",
        descripcion="Regla 2: Pre-producción + aprobación del líder técnico autorizan despliegue."
    )
    kb_cloud.tell_regla(
        premisas=["Despliegue_Produccion_Autorizado"],
        consecuencia="Activar_MFA_Administrativo",
        descripcion="Regla 3: Todo despliegue a producción exige activar MFA administrativo."
    )

    # Catálogo de acciones posibles (priorizando el pase a producción con MFA)
    acciones_cloud = {
        "Desplegar_Produccion_Y_Activar_MFA": "Activar_MFA_Administrativo",
        "Habilitar_Entorno_PreProduccion": "Pre_Produccion_Habilitada"
    }

    # 3. Instante t = 0: Supera pruebas unitarias y seguridad estática,
    #    pero aún NO cuenta con la aprobación del líder técnico.
    perceptos_t0 = {
        "Pruebas_Unitarias_OK": True,
        "Seguridad_Estatica_OK": True,
        "Aprobacion_Lider_Tecnico": False
    }
    agente_cloud.percibir(perceptos_t0)
    agente_cloud.decidir_accion(acciones_cloud)

    # 4. Instante t = 1: Ingresa la aprobación del líder técnico.
    #    El motor encadena Regla 2 -> Regla 3 y autoriza despliegue + MFA obligatorio.
    perceptos_t1 = {
        "Aprobacion_Lider_Tecnico": True
    }
    agente_cloud.percibir(perceptos_t1)
    agente_cloud.decidir_accion(acciones_cloud)


if __name__ == "__main__":
    ejecutar_simulacion_despliegue_cloud()