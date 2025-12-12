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
        contador = 0
        stringArray = []
        string_result = ""
        b10 = ''
        while True:
            if 'last_time' not in locals():
                last_time = time.time()
            else:
                tempo = time.time() - last_time
                if tempo > 0.2:
                    print(f"nBit: {contador}, tempo: {tempo:.2f} s")
                    print(f"{string_result}\n")
                    contador = 0
                    stringArray = []
                last_time = time.time()
            
            bit = ser.read()
            contador += 1
            if contador <= 3:
                stringArray.append(bit)
            elif contador == 4:
                stringArray.append(bit)
                string_result = ''.join([b.decode('utf-8') for b in stringArray])
            #elif contador == 5: #Sempre ' '
                #print("5: ",end='')
                #print(bit)
            elif contador == 6:
                valor_bit = bit.decode('utf-8')
                try:
                    valor = int(string_result)
                    if valor_bit == '1':
                        valor = valor/1000
                    elif valor_bit == '2':
                        valor = valor/100
                    elif valor_bit == '4':
                        valor = valor/10
                    elif valor_bit == '0':
                        valor = valor
                    else:
                        print("6: ",end='')
                        print(bit)
                    string_result = f"{valor}"
                except ValueError:
                    string_result = "Não é um número válido 0.L"
            elif contador == 7: #1:DC ):AC !:NADA 3:HOLD #AUTO e MANUAL
                if bit == b'1' or bit == b'\x11':
                    string_result = string_result + ' DC'
                elif bit == b')' or bit == b'\t':
                    string_result = string_result + ' AC'
                elif bit == b'!':
                    string_result = "AUTO\n" +string_result
                elif bit == b'\x00' or bit == b'\x01':
                    string_result = string_result
                elif bit == b'#':
                    string_result = "AUTO HOLD\n" +string_result
                elif bit == b'\x02' or bit == b'3':
                    string_result = "HOLD\n" + string_result
                elif bit == b'\x0b' or bit == b'\x13' or bit == b'"': #HOLD AC DC
                    string_result = string_result + ' HOLD'
                else:
                    print("7: ",end='')
                    print(bit)
            elif contador == 8:
                if bit == b'\x02':
                    string_result = string_result + ' n'
                elif bit == b'\x00':
                    string_result = string_result
                else:
                    print("8: ",end='')
                    print(bit)
            elif contador == 9: 
                if bit == b'\x10':
                    string_result = string_result + ' M'
                elif bit == b'\x00':
                    string_result = string_result + ''
                elif bit == b'@':
                    string_result = string_result + ' m'
                elif bit == b'\x80':
                    string_result = string_result + ' u'
                elif bit == b'\x04':
                    string_result = ' -->|\n' + string_result
                elif bit == b'\x08':
                    string_result = "BEEP\n" +string_result
                elif bit == b'\x01' or bit == b' ':
                    string_result = string_result + ' K'
                else:
                    print("9: ",end='')
                    print(bit)
            elif contador == 10: #2:C 1:F @:A x80:V x04:F x08:Hz
                if bit == b'2':
                    string_result = string_result + ' C'
                elif bit == b'1':
                    string_result = string_result + ' F'
                elif bit == b'@':
                    string_result = string_result + ' A'
                elif bit == b'\x80':
                    string_result = string_result + ' V'
                elif bit == b'\x04':
                    string_result = string_result + ' F'
                elif bit == b'\x08':
                    string_result = string_result + ' Hz'
                elif bit == b'\x02':
                    string_result = string_result + ' ºC'
                elif bit == b' ':
                    string_result = string_result + ' Ohms'
                else:
                    print("10: ",end='')
                    print(bit)
            elif contador == 11: #Barra Inferior 0-42
                bit_int = int.from_bytes(bit, byteorder='big')
                if bit_int >= 0 and bit_int < 43:
                    string_result = string_result
                elif bit_int == 128: #Barra Inferior -0 (<0)
                    string_result = '-' + string_result
                else:
                    print("11: ",end='')
                    print(bit)
            # elif contador == 12:
            #     print("12: ",end='') \r
            #     print(bit)
            # elif contador == 13:
            #     print("13: ",end='') \n
            #     print(bit)
            elif contador == 14:
                #print("14: ",end='')
                #print(bit)
                if bit == b'-':
                    valor = -valor
        # # Abre o arquivo CSV para escrita
        # while True:
        #     with open(arquivo_csv, 'a', newline='') as csvfile:
        #         writer = csv.writer(csvfile)

        #         # Loop infinito para ler e escrever dados
        #         try:
        #             # Ler uma linha da porta serial
        #             linha = ser.readline().decode('utf-8').strip()

        #             # Escreve a linha no arquivo CSV
        #             writer.writerow([linha, time.time()])

        #             print(f"Dados recebidos: {linha}")

        #         except serial.SerialException as e:
        #             print(f"Erro de porta serial: {e}")
        #             break

        #         except UnicodeDecodeError as e:
        #             print(f"Erro de decodificaÃ§Ã£o Unicode: {e}")
        #             # Se houver um erro de decodificaÃ§Ã£o, ignore a linha
        #             continue

        #         except KeyboardInterrupt:
        #             print("Leitura interrompida pelo usuÃ¡rio.")
        #             break
            
        #     csvfile.close()

    except serial.SerialException as e:
        print(f"Erro ao abrir a porta serial: {e}")

    finally:
        # Fecha a porta serial se estiver aberta
        if 'ser' in locals() and ser.is_open:
            ser.close()
            print("Porta serial fechada.")

# Exemplo de uso
#porta_serial = '/dev/ttyUSB0'  # Substitua pela sua porta serial
porta_serial = 'COM11'  # Substitua pela sua porta serial
taxa_baud = 2400  # Substitua pela taxa de baud correta
arquivo_csv = 'handsBat.csv'

ler_serial_e_escrever_csv(porta_serial, taxa_baud, arquivo_csv)
