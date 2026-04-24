async function runAlgo(nombre){

let estado=document.getElementById("estado");
let salida=document.getElementById("output");

estado.innerHTML="Ejecutando...";
salida.textContent="Cargando simulación...";

try{

const response = await fetch(
`http://127.0.0.1:5000/run/${nombre}`
);

const data = await response.json();

if(data.error){
console.log(data.error);
}

salida.textContent=
data.output || data.error;

estado.innerHTML="Simulación completada";

}
catch(error){

estado.innerHTML="Error conexión backend";
salida.textContent=error;

}

}