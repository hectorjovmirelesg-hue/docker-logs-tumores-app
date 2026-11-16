
console.log("JavaScript cargado correctamente");
const formulario = document.getElementById("formulario");
const contenedorCampos = document.getElementById("campos");
const resultado = document.getElementById("resultado");
const botonEjemplo = document.getElementById("ejemplo");
const botonAnalizar = document.getElementById("analizar");


let columnas = [];




// 1. Solicitar configuración del modelo
async function cargarConfiguracion() {

    try {
        const respuesta = await fetch("/config");


        if (!respuesta.ok) {
            throw new Error("No se pudo cargar la configuración");
        }


        const configuracion = await respuesta.json();
        console.log("Configuración recibida:", configuracion);

        columnas = configuracion.columnas;


        crearFormulario();


    } catch (error) {
        contenedorCampos.textContent = error.message;
    }
}




// 2. Crear los 30 campos automáticamente
function crearFormulario() {
    contenedorCampos.replaceChildren();


    columnas.forEach((columna, indice) => {
        const grupo = document.createElement("div");
        grupo.className = "campo";


        const etiqueta = document.createElement("label");
        etiqueta.textContent = columna;
        etiqueta.htmlFor = "campo_" + indice;


        const entrada = document.createElement("input");
        entrada.type = "number";
        entrada.id = "campo_" + indice;
        entrada.step = "any";
        entrada.required = true;


        grupo.appendChild(etiqueta);
        grupo.appendChild(entrada);
        contenedorCampos.appendChild(grupo);
    });
}



// 3. Cargar ejemplo desde el backend
botonEjemplo.addEventListener("click", async () => {


    try {
        const respuesta = await fetch("/example");


        if (!respuesta.ok) {
            throw new Error("No se pudo cargar el ejemplo");
        }


        const datos = await respuesta.json();


        columnas.forEach((columna, indice) => {
            const entrada = document.getElementById(
                "campo_" + indice
            );


            entrada.value = datos.caracteristicas[columna];
        });


        resultado.hidden = true;


    } catch (error) {
        alert(error.message);
    }
});




// 4. Enviar datos a la API
formulario.addEventListener("submit", async (evento) => {


    evento.preventDefault();


    const caracteristicas = {};


    columnas.forEach((columna, indice) => {


        const entrada = document.getElementById(
            "campo_" + indice
        );


        caracteristicas[columna] = Number(entrada.value);
    });


    botonAnalizar.disabled = true;
    botonAnalizar.textContent = "Analizando...";


    try {


        const respuesta = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                caracteristicas: caracteristicas
            })
        });


        if (!respuesta.ok) {
            throw new Error(
                "Error al procesar datos: " + respuesta.status
            );
        }


        const datos = await respuesta.json();


        mostrarResultado(datos);


    } catch (error) {


        resultado.replaceChildren();


        const mensaje = document.createElement("p");
        mensaje.className = "error";
        mensaje.textContent = error.message;


        resultado.appendChild(mensaje);
        resultado.hidden = false;


    } finally {


        botonAnalizar.disabled = false;
        botonAnalizar.textContent = "Analizar tumor";
    }
});




// 5. Mostrar la predicción
function mostrarResultado(datos) {


    resultado.replaceChildren();


    const titulo = document.createElement("h2");
    titulo.textContent = "Resultado de clasificación";


    const prediccion = document.createElement("p");
    prediccion.textContent =
        "Clasificación: "+datos.clasificacion;


    const probabilidad = document.createElement("p");
    probabilidad.textContent =
        "Probabilidad estimada de malignidad: " +
        (datos.probabilidad_malignidad * 100).toFixed(2) + " %";


    const umbral = document.createElement("p");
    umbral.textContent =
        "Umbral utilizado: " + datos.umbral;


    const advertencia = document.createElement("p");
    advertencia.className = "aviso";
    advertencia.textContent = datos.advertencia;


    resultado.append(
        titulo,
        prediccion,
        probabilidad,
        umbral,
        advertencia
    );


    resultado.hidden = false;
}




// Inicializar la aplicación
cargarConfiguracion();