import java.util.List; // Permite referirse a List por su nombre corto.

public class Informe {
    // record genera constructor, accesores y comparación por componentes.
    record Evento(int estado, long ms) {
        Evento { // El constructor compacto valida antes de asignar campos.
            if (estado < 100 || estado > 599 || ms < 0) {
                throw new IllegalArgumentException("evento inválido");
            }
        }

        boolean lento() {
            // && exige las tres condiciones. El límite de 250 queda fuera.
            return estado >= 200 && estado < 300 && ms > 250;
        }
    }

    public static void main(String[] args) {
        // List.of conserva el orden e impide modificar la lista.
        var eventos = List.of(new Evento(200, 250), new Evento(201, 251),
                              new Evento(503, 900));
        // filter conserva coincidencias y count ejecuta el recorrido.
        long total = eventos.stream().filter(Evento::lento).count();
        System.out.println(total); // Imprime el entero y un salto de línea.
    }
}
