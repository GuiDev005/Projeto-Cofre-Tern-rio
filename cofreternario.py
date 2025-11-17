# Projeto Cofre Ternário 
# Alunos: Guilherme Eduardo, Mathias Paiva, Jeane Espindola, Pedro Henrique

import RPi.GPIO as GPIO
import time
import random

# Definição dos pinos de saída a energia da Raspberry pi

led_verde1 = 17
led_verde2 = 27
led_vermelho = 22

# Definição dos pinos dos botões

botao_ciclo = 23 # Botão para ciclo entre 0, 1 e 2
botao_comfimar = 24 # Botão para comfirmar e pular para o próximo digito

# Definição do pino do buzzer


# Variavel para definição das pausas
pausas = 0.2

def inicializar_gpio():
    # Configuração dos pinos
    GPIO.setmode(GPIO.BCM)
    GPIO.setwarnings(False)

    # Leds começam desligados, definindo os mesmos como saída
    GPIO.setup(led_verde1, GPIO.OUT, initial=GPIO.LOW)
    GPIO.setup(led_verde2, GPIO.OUT, initial=GPIO.LOW)
    GPIO.setup(led_vermelho, GPIO.OUT, initial=GPIO.LOW)

    # Define os botões como mecanismos de entrada
    GPIO.setup(botao_ciclo, GPIO.IN, pull_up_down=GPIO.PUD_UP)
    GPIO.setup(botao_comfimar, GPIO.IN, pull_up_down=GPIO.PUD_UP)
    print("O jogo está pronto.")

def piscar(led, vezes):
    
    # Piscar o led
    for _ in range(vezes):
        GPIO.output(led, GPIO.HIGH)
        time.sleep(pausas)
        GPIO.output(led, GPIO.LOW)
        time.sleep(pausas)

def mostrar_sequencia(sequencia):
    
    # Mostra a sequência aos jogadores, alternando entre os leds
    print(f"Observe a sequência de {len(sequencia)} dígitos...")
    leds = [led_verde1, led_verde2]

    for i, digito in enumerate(sequencia):
        # Alterna o LED a cada dígito (i % 2)
        led_atual = leds[i % 2]
        
        piscadas = digito + 1
        
        piscar(led_atual, piscadas)
        time.sleep(pausas)
    
    print("Sequência terminada. Sua vez de digitar.")
    
def entrada_jogador(num_digitados):
    
    # Entrada do jogador clicando o botão

    sequencia_jogador = []
    
    for i in range(num_digitados):
        # Inicia em -1 para indicar "nenhuma seleção"
        selecao_atual = -1
        print(f"--- Digite o {i+1}º dígito ---")
        
        print("Pressione CICLAR para selecionar (0, 1, 2)...")

        while True:
            # Verifica o botão de CICLAR
            if not GPIO.input(botao_ciclo):
                # Se -1, nenhum digito. Se 1 clique, vira 0. Se 2, vira 1. Se 3, vira 2, se 3, vira 0.
                selecao_atual = (selecao_atual + 1) % 3
                print(f"Seleção atual: {selecao_atual}")
                time.sleep(pausas)
            
            # Verifica o botão de CONFIRMAR
            if not GPIO.input(botao_comfimar):
                
                # Verifica se o usuário clicou pelo menos uma vez no botão
                if selecao_atual == -1:
                    print("Por favor, selecione um valor (0, 1 ou 2) primeiro!")
                    time.sleep(pausas)
                else:

                    # Se clicou entra aqui 
                    sequencia_jogador.append(selecao_atual)
                    print(f"Dígito {selecao_atual} confirmado.")
                    time.sleep(pausas) # Anti-debounce
                    break # Sai do loop while e vai para o próximo dígito
            
            time.sleep(0.02)
            
    return sequencia_jogador

def perdeu():
    
    # Sinaliza que o jogador perdeu
    print("ERRO! Reiniciando do começo.")
    for _ in range(5):
        GPIO.output(led_vermelho, GPIO.HIGH)
        time.sleep(0.1)
        GPIO.output(led_vermelho, GPIO.LOW)
        time.sleep(0.1)

def ganhou():
    
    # Sinaliza que o Jogador ganhou
    print("CORRETO! Próxima fase.")
    GPIO.output(led_verde1, GPIO.HIGH)
    GPIO.output(led_verde2, GPIO.HIGH)
    time.sleep(2.0)
    GPIO.output(led_verde1, GPIO.LOW)
    GPIO.output(led_verde2, GPIO.LOW)

def jogo():

    # Jogo principal
    inicializar_gpio()
    fase_atual = 1
    fase_maxima = 6

    # Tratamento de excessões para evitar erros
    try:

        # Loop até a fase atual chegar na máxima
        while fase_atual<= fase_maxima:
            print(f"\n===== FASE {fase_atual} / {fase_maxima} =====")
            num_digitados = fase_atual
            
            # Sorteia a sequência para o jogador advinhar
            sequencia_secreta = [random.randint(0, 2) for _ in range(num_digitados)]
            
            
            time.sleep(2.0)
            mostrar_sequencia(sequencia_secreta)
            
            resposta_jogador = entrada_jogador(num_digitados)
            
            # Verifica a lista "resposta_jogador", se é igual a lista "sequencia_secreta", que é a sequência do jogo
            if resposta_jogador == sequencia_secreta:
                ganhou()
                fase_atual += 1
            else:
                print(f"Sua resposta: {resposta_jogador}")
                print(f"Correta era:   {sequencia_secreta}")
                perdeu()

                # Define a fase como a primeira, voltando do inicio
                fase_atual = 1 
        
        print("\nPARABÉNS! Você abriu o Cofre Ternário!")
        for _ in range(3):
            ganhou()
            time.sleep(0.5)

    except KeyboardInterrupt:
        print("\nJogo interrompido pelo usuário.")
    finally:
        print("Limpando GPIOs...")
        GPIO.cleanup()

jogo()