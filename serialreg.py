import serial
import csv
import time

def ler_serial_e_escrever_csv(porta_serial, taxa_baud, arquivo_csv):
    """
    Le dados de uma porta serial e os escreve em um arquivo CSV.

    Args:
        porta_serial (str): O nome da porta serial (ex: '/dev/ttyUSB0').
        taxa_baud (int): A taxa de baud da porta serial.
        arquivo_csv (str): O nome do arquivo CSV para escrever os dados.
    """

    try:
        # Abre a porta serial
        ser = serial.Serial(porta_serial, taxa_baud)
        print(f"Conectado a porta serial {porta_serial}")

        # Abre o arquivo CSV para escrita
        while True:
            with open(arquivo_csv, 'a', newline='') as csvfile:
                writer = csv.writer(csvfile)

                # Loop infinito para ler e escrever dados
                try:
                    # Ler uma linha da porta serial
                    linha = ser.readline().decode('utf-8').strip()

                    # Escreve a linha no arquivo CSV
                    writer.writerow([linha, time.time()])

                    print(f"Dados recebidos: {linha}")

                except serial.SerialException as e:
                    print(f"Erro de porta serial: {e}")
                    break

                except UnicodeDecodeError as e:
                    print(f"Erro de decodificaÃ§Ã£o Unicode: {e}")
                    # Se houver um erro de decodificaÃ§Ã£o, ignore a linha
                    continue

                except KeyboardInterrupt:
                    print("Leitura interrompida pelo usuÃ¡rio.")
                    break
            
            csvfile.close()

    except serial.SerialException as e:
        print(f"Erro ao abrir a porta serial: {e}")

    finally:
        # Fecha a porta serial se estiver aberta
        if 'ser' in locals() and ser.is_open:
            ser.close()
            print("Porta serial fechada.")

# Exemplo de uso
#porta_serial = '/dev/ttyUSB0'  # Substitua pela sua porta serial
porta_serial = 'COM8'  # Substitua pela sua porta serial
taxa_baud = 115200  # Substitua pela taxa de baud correta
arquivo_csv = 'handsBat.csv'

ler_serial_e_escrever_csv(porta_serial, taxa_baud, arquivo_csv)
