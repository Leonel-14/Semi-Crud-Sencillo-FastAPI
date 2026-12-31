let seccion = document.getElementById("seccion_libro");

fetch("http://127.0.0.1:8000/obtener_libros")
    .then(response => response.json())
    .then(data => {
        console.log(data);
        Mostrar(data);
    })
    .catch(error => console.error('Error:', error));



function Mostrar(datos){
    for(let i = 0; i<datos.length;i++){
        console.log(datos[i]['titulo'])
        seccion.innerHTML += `<div><p>${datos[i]['titulo']}</p></div>`;
    }
}