import serial
import time

def enviar_comando_vp(ser, vp_address, value):
    """
    Envia o comando de escrita de VP para o display Proculos/DWIN.
    
    Estrutura do Frame (Escrita):
    [0x5A, 0xA5] -> Header
    [0x05]       -> Tamanho dos dados seguintes (Cmd + VP + Valor)
    [0x82]       -> Comando de escrita
    [VP_H, VP_L] -> Endereço do VP (2 bytes)
    [VAL_H, VAL_L] -> Valor a ser gravado (2 bytes)
    """
    
    # Quebra o endereço do VP em dois bytes (High e Low)
    vp_h = (vp_address >> 8) & 0xFF
    vp_l = vp_address & 0xFF
    
    # Quebra o valor em dois bytes (High e Low)
    val_h = (value >> 8) & 0xFF
    val_l = value & 0xFF
    
    # Monta o frame completo
    # Header (5A A5), Tamanho (05), Comando (82), VP_H, VP_L, VAL_H, VAL_L
    frame = bytearray([0x5A, 0xA5, 0x05, 0x82, vp_h, vp_l, val_h, val_l])
    
    # Envia para a serial
    ser.write(frame)
    print(f"VP {vp_address:04X} gravado com valor {value:04X} -> Frame: {frame.hex(' ').upper()}")

def main():
    # Configurações da porta
    porta_serial = 'COM13'
    taxa_baud = 9600 # Verifique se o seu display está nesta velocidade
    
    try:
        # Inicializa a conexão
        print(f"Iniciando comunicação na porta {porta_serial}...")
        ser = serial.Serial(porta_serial, taxa_baud, timeout=1)
        
        # Pequena pausa para estabilizar a conexão
        time.sleep(1)

        print(f"Iniciando gravação nos VPs de 1 a 100...")
        
        # Loop de 1 a 100 (range 1 a 101 para incluir o 100)
        for vp in range(1, 101):
            enviar_comando_vp(ser, vp, 0x0000)
            
            # Pequeno delay entre comandos para não sobrecarregar o buffer do display
            time.sleep(0.02) 

        # Comando para salvar na memória não volátil conforme solicitado
        print("\nGravando alterações na memória não volátil...")
        save_cmd = bytearray.fromhex("5AA50C80565A500000000000010099")
        ser.write(save_cmd)
        print(f"Comando de salvamento enviado: {save_cmd.hex(' ').upper()}")

        print("\nProcesso concluído com sucesso!")

    except serial.SerialException as e:
        print(f"Erro ao acessar a porta serial {porta_serial}: {e}")
    except KeyboardInterrupt:
        print("\nInterrompido pelo usuário.")
    finally:
        if 'ser' in locals() and ser.is_open:
            ser.close()
            print("Porta serial fechada.")

if __name__ == "__main__":
    main()