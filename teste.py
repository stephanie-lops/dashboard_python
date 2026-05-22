import sys

preco_cenoura = 4.50
preco_oleo = 12
preco_fermento = 15
preco_leite = 5
preco_acucar = 6
preco_ovos = 12

def soma_ingredientes (tem_cenoura, tem_oleo, tem_fermento, tem_leite, tem_acucar, tem_ovos):
    total = 0
    if tem_cenoura:
        total += preco_cenoura
    if tem_oleo:
        total += preco_oleo
    if tem_fermento:
        total += preco_fermento
    if tem_leite:
        total += preco_leite
    if tem_acucar:
        total += preco_acucar
    if tem_ovos:
        total += preco_ovos
    return total

if __name__ == "__main__":
    terminal_tem_cenoura = sys.argv[1] == "Sim"
    terminal_tem_oleo = sys.argv[2] == "Sim"
    terminal_tem_fermento = sys.argv[3] == "Sim"
    terminal_tem_leite = sys.argv[4] == "Sim"
    terminal_tem_acucar = sys.argv[5] == "Sim"
    terminal_tem_ovos = sys.argv[6] == "Sim"

    total = soma_ingredientes(terminal_tem_cenoura, terminal_tem_oleo, terminal_tem_fermento, terminal_tem_leite, terminal_tem_acucar, terminal_tem_ovos)
    print(f"O total dos ingredientes é: R$ {total:.2f}")

