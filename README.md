# Projeto_Hardware

# 🔒 Cofre Ternário

**Um jogo de memória e lógica baseado em Raspberry Pi e no sistema numérico ternário.**

Este projeto é um jogo interativo que desafia a memória e o raciocínio lógico do jogador. Baseado no conceito de máquina de estados, o "Cofre Ternário" usa piscadas de LED para comunicar uma sequência numérica que o jogador deve decodificar e inserir corretamente para avançar de fase e "abrir" o cofre.

O jogo é dividido em 6 fases de dificuldade progressiva, começando com uma sequência de 1 dígito e terminando com uma de 6 dígitos.

---

## 📜 Sumário

* [Sobre o Projeto](#-sobre-o-projeto)
* [🛠️ Componentes Necessários](#-componentes-necessários)
* [⚙️ Como Funciona](#-como-funciona)
    * [A Lógica Ternária](#a-lógica-ternária)
    * [A Lógica do Código](#a-lógica-do-código)
* [🎮 Como Jogar](#-como-jogar)
* [🚀 Tecnologias Utilizadas](#-tecnologias-utilizadas)
* [👨‍💻 Autores](#-autores)

---

## 📖 Sobre o Projeto

O objetivo principal do Cofre Ternário é criar uma experiência prática e lúdica para o aprendizado de conceitos de lógica, sistemas de numeração alternativos e hardware embarcado. O jogador precisa observar, decodificar e replicar uma sequência.

* **Sistema Ternário:** Em vez do sistema decimal (0-9) ou binário (0-1), o jogo usa o sistema ternário (0-2).
* **Comunicação Visual:** O sistema usa piscadas de LED para representar cada número.
* **Progressão:** O jogo possui 6 fases. A Fase 1 exige uma sequência de 1 dígito, a Fase 2 exige 2 dígitos, e assim por diante, até a Fase 6.
* **Desafio:** Se o jogador errar a sequência em qualquer fase, o LED vermelho pisca e o jogo é reiniciado imediatamente para a Fase 1.

---

## 🛠️ Componentes Necessários

Para montar este projeto, você precisará de:

* 1x Raspberry Pi 4
* 2x LEDs Verdes (para exibir a sequência e indicar sucesso)
    * *(Nota: O código usa `led_verde1` e `led_verde2` para mostrar a sequência, alternando entre eles. Um LED verde adicional pode ser usado para sucesso, ou os mesmos podem ser usados para a indicação de `ganhou()`)*.
* 1x LED Vermelho (para indicar erro)
* 2x Botões (Push-buttons) (um para "ciclar" e um para "confirmar")
* Resistores (ex: 220Ω para os LEDs, 10kΩ para os botões)
* 1x Protoboard (Matriz de contatos)
* Jumpers (fios de conexão)
* (Opcional) 1x Buzzer para alertas sonoros

---

## ⚙️ Como Funciona

O sistema combina uma lógica de hardware simples com um script Python para criar o jogo.

### A Lógica Ternária

A parte mais importante do jogo é como os números são comunicados. Como não temos um display, usamos piscadas de LED. A sequência secreta é composta por dígitos **0**, **1** e **2**.

* **1 piscada** = representa o número **0**
* **2 piscadas** = representa o número **1**
* **3 piscadas** = representa o número **2**

### A Lógica do Código (`cofreternario.py`)

1.  **Inicialização:** O script (`inicializar_gpio()`) configura os pinos da Raspberry Pi. Os LEDs são definidos como saídas (OUT) e os botões como entradas (IN) com resistores pull-up internos (`PUD_UP`).
2.  **Geração da Sequência:** Para cada fase, uma nova sequência secreta é criada usando `random.randint(0, 2)`. O tamanho da sequência é igual ao número da fase atual.
3.  **Exibição da Sequência (`mostrar_sequencia()`):**
    * O sistema percorre a sequência secreta, dígito por dígito.
    * Para evitar que o jogador se confunda (ex: duas piscadas seguidas de três piscadas), o sistema **alterna entre os dois LEDs verdes** (`led_verde1` e `led_verde2`) para cada dígito.
    * O número de piscadas é sempre `digito + 1` (confirmando a lógica ternária acima).
4.  **Entrada do Jogador (`entrada_jogador()`):**
    * O sistema espera que o jogador insira o mesmo número de dígitos que foi mostrado.
    * **Botão de Ciclo (`botao_ciclo`):** Cada vez que o jogador pressiona este botão, a seleção atual muda: `0` → `1` → `2` → `0`...
    * **Botão de Confirmar (`botao_confirmar`):** Quando o jogador pressiona este botão, o número atualmente selecionado é "travado" e adicionado à tentativa do jogador. O sistema então espera pelo próximo dígito.
5.  **Verificação:**
    * **Sucesso (`ganhou()`):** Se a sequência do jogador for idêntica (`==`) à sequência secreta, os dois LEDs verdes acendem fixamente, e o jogo avança para a próxima fase (`fase_atual += 1`).
    * **Erro (`perdeu()`):** Se a sequência for diferente, o LED vermelho pisca 5 vezes, e o jogo é reiniciado (`fase_atual = 1`).

---

## 🎮 Como Jogar

1.  **Execute o Script:** Inicie o jogo na sua Raspberry Pi.
2.  **Observe (Fase 1):** O jogo começará na Fase 1. Um dos LEDs verdes piscará 1, 2 ou 3 vezes.
3.  **Decodifique:** Lembre-se do número que você viu (1 piscada=0, 2=1, 3=2).
4.  **Sua Vez (Entrada):**
    * Pressione o **Botão de Ciclo** até selecionar o número que você acha que é o correto. O console (terminal) mostrará sua seleção atual ("Seleção atual: X").
    * Quando tiver certeza, pressione o **Botão de Confirmar**.
5.  **Resultado:**
    * **Se correto:** Os LEDs verdes acenderão. O jogo passará para a Fase 2.
    * **Se errado:** O LED vermelho piscará, e você voltará ao início da Fase 1.
6.  **Continue:** O processo se repete. Na Fase 2, você verá uma sequência de 2 dígitos (ex: o LED1 pisca 2 vezes, depois o LED2 pisca 1 vez. A sequência é `1, 0`). Você deve então inserir `1` (confirmar) e depois `0` (confirmar).
7.  **Vença:** Complete todas as 6 fases para abrir o cofre e vencer o jogo!

---

## 🚀 Tecnologias Utilizadas

* **Hardware:** Raspberry Pi 4
* **Linguagem:** Python 3
* **Bibliotecas (Frameworks):**
    * **`RPi.GPIO`**: A principal biblioteca para interagir com os pinos de entrada e saída (GPIO) da Raspberry Pi, controlando os LEDs e lendo os botões.
    * **`time`**: Usada para criar as pausas (`time.sleep()`) necessárias para as piscadas dos LEDs e para evitar o "debounce" (múltiplos cliques) dos botões.
    * **`random`**: Usada para gerar a sequência secreta aleatória em cada fase do jogo.

---

## 👨‍💻 Autores

* Guilherme Eduardo
* Mathias Paiva
* Jeane Espindola
* Pedro Henrique