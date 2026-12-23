// &str toma prestado el texto. Result distingue éxito de error.
fn puerto(texto: &str) -> Result<u16, &'static str> {
    // parse intenta convertir. map_err traduce el error y ? lo propaga.
    let n = texto.parse::<u16>().map_err(|_| "fuera de rango")?;
    if n == 0 {
        return Err("puerto reservado");
    }
    Ok(n) // Sin punto y coma, esta expresión es el retorno.
}

fn main() {
    let datos = ["443", "0", "65535", "65536", "x"];
    // into_iter entrega cada elemento. filter presta cada elemento al cierre.
    let total = datos.into_iter().filter(|s| puerto(s).is_ok()).count();
    println!("{}", total); // {} inserta el valor mediante Display.
}
