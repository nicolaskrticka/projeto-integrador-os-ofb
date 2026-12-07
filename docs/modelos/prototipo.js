const filtro = document.querySelector("#faixa");
const linhas = document.querySelectorAll("[data-grupo]");

filtro.addEventListener("change", () => {
    let quantidade = 0;
    for (const linha of linhas) {
        linha.hidden = filtro.value !== "todas" && linha.dataset.grupo !== filtro.value;
        if (!linha.hidden) quantidade++;
    }
    document.querySelector("#vazio").hidden = quantidade > 0;
    document.querySelector("#total").textContent = quantidade === 1 ? "1 ordem" : quantidade + " ordens";
});
