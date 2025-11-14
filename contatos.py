contatos = []

def adicionar_contato(nome, telefone, email, favorito=False):
    contato = {
        "nome": nome,
        "telefone": telefone,
        "email": email,
        "favorito": favorito
    }
    contatos.append(contato)
    print(f"\n✅ Contato {nome} adicionado com sucesso!")

def listar_contatos():
    if not contatos:
        print("\n📭 Nenhum contato cadastrado.")
        return
    print("\n📋 Lista de contatos:")
    for i, c in enumerate(contatos):
        fav = "★" if c["favorito"] else " "
        print(f"{i+1}. {c['nome']} ({c['telefone']}) - {c['email']} {fav}")

def editar_contato(indice, nome, telefone, email):
    if 0 <= indice < len(contatos):
        contatos[indice]["nome"] = nome
        contatos[indice]["indice"]= telefone
        contatos[indice]["email"]= email
        print("\n✏️ Contato atualizado com sucesso!")
    else:
        print("\n❌ Contato não encontrado.")

def marcar_favoritos():
    if 0 <=indice < len(contatos):
        contatos[indice]["favorito"] = not contatos[indice]["favorito"]
        status = "favoritos" if contatos[indice]["favorito"] else "normal"
        print(f"\n⭐ Comntato marcado como {status}!")
    else:
        print("\n❌ Contato não encontrado.")
    
def listar_favoritos():
    favoritos = [c for c in contatos if c["favoritos"]]
    if not favoritos:
        print("\n💤 Nenhum contato favorito.")
        return
    print("\n🌟 Contatos favoritos:")
    for c in favoritos:
        print(f"{c["nome"]} ({c['telefone']} - {c['email']})")

def apagar_contato(indice):
    if 0 <= indice < len(contatos):
        contato = comtatos.pop(indice)
        print(f"\n🗑️ Contato {contato['nome']} apagado.")
    else:
        print("\n❌ Contato não encontrado.")