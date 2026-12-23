// db.aggregate ejecuta una agregación a nivel de base de datos.
const filas = db.aggregate([
  // $documents genera la entrada sin crear una colección persistente.
  { $documents: [
    { servicio: "api", abierto: true },
    { servicio: "web", abierto: false },
    { servicio: "api", abierto: true }
  ] },
  // $match conserva únicamente documentos con el booleano verdadero.
  { $match: { abierto: true } },
  // $servicio lee el campo. $sum añade una unidad por documento.
  { $group: { _id: "$servicio", total: { $sum: 1 } } },
  // -1 ordena de mayor a menor y 1 resuelve empates por nombre.
  { $sort: { total: -1, _id: 1 } }
]);
// Recorre el cursor e imprime solo los dos campos del informe.
filas.forEach(fila => print(fila._id + " " + fila.total));
