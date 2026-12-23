const tiempos = [80, 120];
let lentos = 0;
for (const ms of tiempos) {
  if (ms > 100) lentos += 1;
}
console.log(lentos);
