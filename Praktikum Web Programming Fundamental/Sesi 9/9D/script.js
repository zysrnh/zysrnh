Judul.textContent = "LPKIA";
Judul.style.color = "Red";
Judul.style.backgroundColor = "white";
Judul.style.fontFamily = "Arial";

const tombol = document.getElementById("tombol");
const pesan = document.getElementById("pesan");

tombol.addEventListener("click", function(){
    pesan.textContent = "KEPALA BAPA KAU PECAH"
})