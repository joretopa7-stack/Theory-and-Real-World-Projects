// const fija la referencia. El arreglo conserva el orden de llegada.
const entradas = ["/pedidos?id=1", "/pedidos?id=2", "https://example.org/x"];
// Map permite usar rutas como claves sin heredar propiedades de objetos.
const visitas = new Map();
for (const texto of entradas) {
  // URL resuelve referencias relativas localmente. No abre conexiones.
  const url = new URL(texto, "http://localhost");
  // !== compara sin convertir tipos. continue salta a la siguiente entrada.
  if (url.origin !== "http://localhost") continue;
  // Extrae únicamente la ruta. Se descartan la consulta y el fragmento.
  const ruta = url.pathname;
  // ?? usa cero cuando get devuelve undefined por una clave ausente.
  visitas.set(ruta, (visitas.get(ruta) ?? 0) + 1);
}
// Cada entrada contiene una clave y un valor. Los corchetes los separan.
for (const [ruta, total] of visitas) console.log(ruta, total);
