from __future__ import annotations
from abc import ABC, abstractmethod
from typing import List

class ComponenteMusical(ABC):
    """
    La clase Componente base declara la interfaz común tanto para
    objetos simples como para los complejos en una composición.
    """
    def __init__(self, nombre: str):
        self.nombre = nombre

    def agregar(self, componente: ComponenteMusical) -> None:
        """
        Los componentes hoja (Instrumento) no pueden agregar otros componentes.
        Por defecto, este método no hace nada.
        """
        pass

    def eliminar(self, componente: ComponenteMusical) -> None:
        """
        Los componentes hoja (Instrumento) no pueden eliminar otros componentes.
        Por defecto, este método no hace nada.
        """
        pass

    @abstractmethod
    def tocar(self) -> None:
        """
        Método que debe ser implementado por todas las clases hijas.
        """
        pass

    @abstractmethod
    def afinar(self) -> None:
        """
        Método que debe ser implementado por todas las clases hijas.
        """
        pass


class Instrumento(ComponenteMusical):
    """
    La clase Instrumento representa los objetos hoja de una composición.
    Un instrumento no puede tener hijos.
    """
    def tocar(self) -> None:
        print(f"Instrumento: {self.nombre} -> ¡Tocando!")

    def afinar(self) -> None:
        print(f"Instrumento: {self.nombre} -> ¡Afinando!")


class Grupo(ComponenteMusical):
    """
    La clase Grupo representa los componentes compuestos que pueden tener hijos.
    Estos pueden ser otros grupos o instrumentos.
    """
    def __init__(self, nombre: str):
        super().__init__(nombre)
        self._hijos: List[ComponenteMusical] = []

    def agregar(self, componente: ComponenteMusical) -> None:
        """Agrega un componente (instrumento o subgrupo) a este grupo."""
        self._hijos.append(componente)

    def eliminar(self, componente: ComponenteMusical) -> None:
        """Elimina un componente de este grupo."""
        if componente in self._hijos:
            self._hijos.remove(componente)

    def tocar(self) -> None:
        """
        Un grupo delega la acción de tocar a todos sus hijos.
        """
        print(f"\n--- Grupo: {self.nombre} ---")
        for hijo in self._hijos:
            hijo.tocar()

    def afinar(self) -> None:
        """
        Un grupo delega la acción de afinar a todos sus hijos.
        """
        print(f"\n--- Grupo: {self.nombre} ---")
        for hijo in self._hijos:
            hijo.afinar()

# La clase Banda es funcionalmente idéntica a Grupo, pero representa
# el nivel más alto de la jerarquía para mayor claridad semántica.
class Banda(Grupo):
    """
    La clase Banda es el contenedor principal. Es un tipo de Grupo.
    """
    def __init__(self, nombre: str):
        super().__init__(nombre)
        print(f"¡Se ha formado la banda '{self.nombre}'!")


# --- Código Cliente para Demostración ---
if __name__ == "__main__":
    # 1. Crear instrumentos individuales (hojas)
    guitarra = Instrumento("Guitarra Eléctrica")
    bajo = Instrumento("Bajo")
    bateria = Instrumento("Batería")
    trompeta = Instrumento("Trompeta")
    flauta = Instrumento("Flauta")

    # 2. Crear grupos (compuestos)
    grupo_cuerdas = Grupo("Cuerdas")
    grupo_percusion = Grupo("Percusión")
    grupo_viento = Grupo("Viento")

    # 3. Agregar instrumentos a sus respectivos grupos
    grupo_cuerdas.agregar(guitarra)
    grupo_cuerdas.agregar(bajo)
    grupo_percusion.agregar(bateria)
    grupo_viento.agregar(trompeta)
    grupo_viento.agregar(flauta)

    # 4. Crear la banda (el compuesto raíz)
    mi_banda = Banda("Los Increíbles Composites")

    # 5. Agregar los grupos a la banda
    mi_banda.agregar(grupo_cuerdas)
    mi_banda.agregar(grupo_percusion)
    mi_banda.agregar(grupo_viento)

    # 6. Ejecutar acciones en toda la banda
    # La llamada se propaga a todos los grupos e instrumentos
    print("\n=====================================")
    print("¡La banda completa va a TOCAR!")
    mi_banda.tocar()

    print("\n=====================================")
    print("¡La banda completa va a AFINAR!")
    mi_banda.afinar()

    # 7. Demostración de eliminar un componente
    print("\n=====================================")
    print("La flauta se va del grupo de viento...")
    grupo_viento.eliminar(flauta)
    print("¡La banda vuelve a TOCAR sin la flauta!")
    mi_banda.tocar()