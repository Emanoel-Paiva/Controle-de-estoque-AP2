import util
import pathlib

pasta_jsons = pathlib.Path(__file__).parent / "Arquivos Json"

ARQUIVO_ESTOQUE = pasta_jsons / 'lista_de_estoques_escolares.json'
ARQUIVO_RETIRADAS = pasta_jsons / 'lista_de_historico_retiradas.json'
ARQUIVO_COMPRAS = pasta_jsons / 'lista_de_solicitacoes_crede.json'
ARQUIVO_ESCOLAS = pasta_jsons / 'lista_de_escolas.json'
ARQUIVO_CREDE = pasta_jsons / 'lista_de_credes.json'


#FUNÇÕES DE ESTOQUE
def inserirProduto(cnpj_escola_logada):
    estoques = util.carregar_dados(ARQUIVO_ESTOQUE)
    estoque_da_escola = estoques.setdefault(cnpj_escola_logada, [])
    
    print("\n--- Inserir Novo Produto ---")
    nome = padronizar_nome_produto()
    categoria = padronizar_categoria_produto()
    quantidade = padronizar_quantidade_produto()
    validade = padronizar_validade_produto()

    novo_produto = {
        "id": util.gerar_id(estoque_da_escola),
        "nome": nome,
        "categoria": categoria,
        "quantidade": quantidade,
        "validade": validade
    }
    
    estoque_da_escola.append(novo_produto)
    util.salvar_dados(ARQUIVO_ESTOQUE, estoques)
    print(f"\nProduto '{nome}' inserido com sucesso (ID: {novo_produto['id']})!")
    util.timer()
    util.limpa_tela()

def retiradaDeProduto(cnpj_escola_logada):
    estoques = util.carregar_dados(ARQUIVO_ESTOQUE)
    retiradas = util.carregar_dados(ARQUIVO_RETIRADAS)
    estoque_da_escola = estoques.get(cnpj_escola_logada, [])
    retiradas_da_escola = retiradas.setdefault(cnpj_escola_logada, [])


    
    print("\n--- Retirada de Produto ---")
    id_produto = padronizar_id_produto()
    setor_solicitante = padronizar_setor_solicitante()
    qtd_retirar = padronizar_quantidade_retirada()

    for produto in estoque_da_escola:
        if produto["id"] == id_produto:
            if produto["quantidade"] >= qtd_retirar:
                produto["quantidade"] -= qtd_retirar
                
                # Para fazer o registro do histórico da movimentação
                registro_retirada = {
                    "id": util.gerar_id(retiradas_da_escola),
                    "id_produto": produto["id"],
                    "nome_produto": produto["nome"],
                    "setor": setor_solicitante,
                    "quantidade_retirada": qtd_retirar
                }
                
                retiradas_da_escola.append(registro_retirada)
                util.salvar_dados(ARQUIVO_ESTOQUE, estoques)
                util.salvar_dados(ARQUIVO_RETIRADAS, retiradas)
                
                print(f"\nRetirada autorizada! {qtd_retirar} unid. de '{produto['nome']}' enviadas para: {setor_solicitante}.")
                util.timer()
                util.limpa_tela()
                return
            else:
                print(f"\nErro: Estoque insuficiente. Quantidade disponível: {produto['quantidade']}")
                util.timer()
                util.limpa_tela()
                return
            
    print("\nErro: Produto não encontrado.")
    util.timer()
    util.limpa_tela()

def consultarEstoque(cnpj_escola_logada):
    estoques = util.carregar_dados(ARQUIVO_ESTOQUE)
    estoque_da_escola = estoques.get(cnpj_escola_logada, [])

    print("\n--- Estoque Atual ---")
    if not estoque_da_escola:
        print("O estoque está vazio.")
        util.timer()
        util.limpa_tela()
        return

    for p in estoque_da_escola:
        print(f"ID: {p['id']:03d} | Nome: {p['nome']:<15} | Categoria: {p['categoria']:<10} | Qtd: {p['quantidade']:<4} | Validade: {p['validade']}")
    input("\nPressione Enter para voltar ao menu...")
    util.limpa_tela()





#PADRONIZA ENTRADA PRODUTO
def padronizar_nome_produto():
    nome = input("Digite o nome do produto: ")
    return nome.title()

def padronizar_categoria_produto():
    categorias = ["Alimentos", "Material Escolar", "Limpeza", "Higiene Pessoal", "Outros"]
    for i in range(len(categorias)):
        print(f"{i + 1}. {categorias[i]}")
    opcao = input("Digite o número correspondente à categoria: ")
    if not opcao.isdigit() or int(opcao) < 1 or int(opcao) > len(categorias):
        print("Opção inválida. Tente novamente.")
        return padronizar_categoria_produto()
    return categorias[int(opcao) - 1]

def padronizar_validade_produto():
    print("Validade indeterminada deve ser informada como '00/00/0000'.")
    validade = input("Digite a validade (DD/MM/AAAA): ")
    if len(validade) != 10 or validade[2] != "/" or validade[5] != "/":
        print("Formato inválido. Tente novamente.")
        return padronizar_validade_produto()
    return validade

def padronizar_quantidade_produto():
    quantidade = input("Digite a quantidade: ")
    if not quantidade.isdigit() or int(quantidade) <= 0:
        print("Quantidade inválida. Tente novamente.")
        return padronizar_quantidade_produto()
    return int(quantidade)



#PADRONIZA ENTRADA RETIRADA
def padronizar_setor_solicitante():
    setores = ["Administração", "Docência", "Serviços Gerais", "Biblioteca", "Laboratório", "Outros"]
    for i in range(len(setores)):
        print(f"{i + 1}. {setores[i]}")
    opcao = input("Digite o número correspondente ao setor solicitante: ")
    if not opcao.isdigit() or int(opcao) < 1 or int(opcao) > len(setores):
        print("Opção inválida. Tente novamente.")
        return padronizar_setor_solicitante()
    return setores[int(opcao) - 1]

def padronizar_quantidade_retirada():
    quantidade = input("Digite a quantidade a ser retirada: ")
    if not quantidade.isdigit() or int(quantidade) <= 0:
        print("Quantidade inválida. Tente novamente.")
        return padronizar_quantidade_retirada()
    return int(quantidade)

def padronizar_id_produto():
    id_digitado = input("Informe o ID do produto: ")
    if not id_digitado.isdigit():
        print("ID inválido. Tente novamente.")
        return padronizar_id_produto()
    return int(id_digitado)