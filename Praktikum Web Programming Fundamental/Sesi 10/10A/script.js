const inputTugas = document.getElementById("inputTugas");
const btnTambah = document.getElementById("btnTambah");
const daftarTugas = document.getElementById("daftarTugas");
const info = document.getElementById("info");
const btnTema = document.querySelector(".btnTema");

//FITUR 1 TAMBAH TUGAS
btnTambah.addEventListener("click", tambahTugas);

function tambahTugas() {
    const teks = inputTugas.value.trim();

    if (teks === "") {
        alert("Tugas Tidak Boleh Kosong");
        return;
    }



}
