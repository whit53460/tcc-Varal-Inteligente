
console.log("Varal Inteligente conectado!");

// Elementos do HTML
const chuva = document.getElementById("chuva");
const periodo = document.getElementById("periodo");

const ldr1 = document.getElementById("ldr1");
const ldr2 = document.getElementById("ldr2");

const estadoVaral = document.getElementById("estado_varal");
const estadoAquecedor = document.getElementById("estado_aquecedor");

const servo1 = document.getElementById("s1v");
const servo2 = document.getElementById("s2s");

// Controle da comunicação
let conectado = false;

// Receber dados do Python
async function receberDados() {

    try {

        const resposta = await fetch("/dados", {
            cache: "no-store"
        });

        if (!resposta.ok) {
            throw new Error("Erro ao receber dados do servidor");
        }

        const dados = await resposta.json();

        // SENSOR DE CHUVA
        chuva.textContent = dados.chuva
            ? "Está chovendo"
            : "Sem chuva";

        chuva.style.color = dados.chuva
            ? "red"
            : "green";

        // PERÍODO
        periodo.textContent = dados.periodo;

        // SENSORES LDR
        ldr1.textContent = dados.ldr1;
        ldr2.textContent = dados.ldr2;

        // ESTADO DO VARAL
        estadoVaral.textContent = dados.estado_varal;

        // ESTADO DO AQUECEDOR (LED)
        estadoAquecedor.textContent = dados.estado_aquecedor;

        // POSIÇÃO DOS SERVOMOTORES
        servo1.textContent = dados.s1v + "°";
        servo2.textContent = dados.s2s + "°";

        // Comunicação estabelecida
        if (!conectado) {
            console.log("Comunicação com Arduino estabelecida!");
            conectado = true;
        }

        // Monitoramento
        console.log("Leituras dos sensores:", {
            chuva: dados.chuva,
            ldr1: dados.ldr1,
            ldr2: dados.ldr2,
            servo1: dados.s1v,
            servo2: dados.s2s
        });

    } catch (erro) {

        console.error("Erro de comunicação:", erro);

        conectado = false;

    }

}

// Atualização do painel
receberDados();

setInterval(receberDados, 500);
