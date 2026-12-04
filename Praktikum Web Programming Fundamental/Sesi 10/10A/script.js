const inputTugas = document.getElementById("inputTugas");
const btnTambah = document.getElementById("btnTambah");
const daftarTugas = document.getElementById("daftarTugas");
const info = document.getElementById("info");
const btnTema = document.querySelector(".btnTema");

// FITUR 1: TAMBAH, TANDAI SELESAI & HAPUS TUGAS
btnTambah.addEventListener("click", tambahTugas);
inputTugas.addEventListener("keydown", function (e) {
    if (e.key === "Enter") {
        tambahTugas();
    }
});

function updateInfo() {
    const jumlah = daftarTugas.children.length;
    info.textContent = jumlah === 0 ? "Belum ada tugas" : `Total tugas: ${jumlah}`;
}

function tambahTugas() {
    const teks = inputTugas.value.trim();

    if (teks === "") {
        alert("Tugas Tidak Boleh Kosong");
        return;
    }

    const li = document.createElement("li");

    const spanTeks = document.createElement("span");
    spanTeks.textContent = teks;
    spanTeks.addEventListener("click", function () {
        li.classList.toggle("selesai");
    });

    const btnHapus = document.createElement("button");
    btnHapus.type = "button";
    btnHapus.textContent = "Hapus";
    btnHapus.className = "btnHapus";
    btnHapus.addEventListener("click", function () {
        li.remove();
        updateInfo();
    });

    li.appendChild(spanTeks);
    li.appendChild(btnHapus);
    daftarTugas.appendChild(li);

    inputTugas.value = "";
    inputTugas.focus();
    updateInfo();
}

// FITUR 2: GANTI TEMA (TERANG / GELAP)
if (btnTema) {
    btnTema.addEventListener("click", function () {
        document.body.classList.toggle("dark-theme");
        const isDark = document.body.classList.contains("dark-theme");
        btnTema.textContent = isDark ? "Tema Terang" : "Ganti Tema";
    });
}
