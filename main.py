from flask import Flask
from threading import Thread

app = Flask('')

@app.route('/')
def home():
    return "Bot Online!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

# Chame a função para manter o bot acordado
keep_alive()

import discord
from discord.ext import commands
from discord.ui import Button, View
import pyautogui
import easyocr
import time

# Configuração dos Intents obrigatórios do Discord
intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True

bot = commands.Bot(command_prefix="!", intents=intents)

# Inicializa o leitor de texto (OCR) na memória para as salas
reader = easyocr.Reader(['en'])

# --- CONFIGURAÇÕES DA SUA LOJA ---
PRECO_PASSE = "R$ 15,00"
PIX_COPIA_E_COLA = "Forma de Pagamento Pix\n📧 Chave E-mail: benicioeliasmartinsryan@gmail.com"

@bot.event
async def on_ready():
    print(f"🔥 BOT MULTIFUNÇÕES ONLINE: {bot.user.name} 🔥")
    print("🤖 Automação de salas pronta. Deixe o emulador visível na tela principal.")
    try:
        synced = await bot.tree.sync()
        print(f"✅ Sincronizados {len(synced)} comandos slash com sucesso!")
    except Exception as e:
        print(e)

# ========================================================
#      SISTEMA 1: AUTOMAÇÃO DE SALAS (Apenas com !criarsala)
# ========================================================

@bot.command()
@commands.has_permissions(administrator=True)
async def criarsala(ctx, senha: str = "1234"):
    await ctx.send("⏳ Iniciando automação no emulador... Não mexa no mouse!")

    try:
        # Sequência de cliques no emulador
        pyautogui.click(x=1060, y=998)
        time.sleep(0.5)
        pyautogui.click(x=1445, y=901)
        time.sleep(0.5)
        pyautogui.click(x=125, y=354)
        time.sleep(0.5)
        pyautogui.click(x=868, y=467)
        time.sleep(0.5)
        pyautogui.click(x=595, y=581)
        time.sleep(0.5)
        pyautogui.click(x=134, y=545)
        time.sleep(0.5)
        pyautogui.click(x=1574, y=224)
        time.sleep(0.5)
        pyautogui.click(x=684, y=305)
        time.sleep(0.5)
        pyautogui.click(x=708, y=466)
        time.sleep(0.5)
        pyautogui.click(x=992, y=771)
        time.sleep(0.5)
        pyautogui.click(x=719, y=308)
        time.sleep(0.5)
        pyautogui.click(x=674, y=464)
        time.sleep(0.5)
        pyautogui.click(x=1066, y=370)
        time.sleep(0.5)
        pyautogui.click(x=108, y=261)
        time.sleep(0.5) 
        pyautogui.click(x=868, y=327)
        time.sleep(0.5)
        
        pyautogui.write(senha)
        time.sleep(0.5)

        pyautogui.click(x=1063, y=958)
        time.sleep(4.0)

        print_sala = pyautogui.screenshot()
        print_sala.save("id_sala.png")

        resultado = reader.readtext("id_sala.png", detail=0)
        
        id_encontrado = "Não detectado"
        for texto in resultado:
            numeros_limpos = "".join(filter(str.isdigit, texto))
            if 7 <= len(numeros_limpos) <= 9:
                id_encontrado = numeros_limpos
                break

        embed_sala = discord.Embed(
            title="🎮 SALA CRIADA COM SUCESSO! 🎮",
            description="A automação terminou de configurar a sala no Free Fire.",
            color=discord.Color.purple()
        )
        embed_sala.add_field(name="🆔 ID da Sala:", value=f"```\n{id_encontrado}\n```", inline=True)
        embed_sala.add_field(name="🔑 Senha:", value=f"```\n{senha}\n```", inline=True)
        embed_sala.set_footer(text="Corram para entrar antes que lote!")

        await ctx.send(embed=embed_sala)

    except Exception as error:
        await ctx.send(f"❌ Erro na automação: {error}")

@criarsala.error
async def criarsala_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("❌ Você não tem permissão de Administrador para usar este comando.")
# ========================================================
#      SISTEMA 2: LOJA E TICKETS COM TUDO INCLUSO
# ========================================================

class TicketView(View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Fechar Atendimento", style=discord.ButtonStyle.danger, custom_id="fechar_ticket")
    async def fechar_ticket(self, interaction: discord.Interaction, button: Button):
        await interaction.response.send_message("Este canal será deletado inb_instantes...")
        await interaction.channel.delete()

class CompraView(View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Comprar Passe FF", style=discord.ButtonStyle.success, emoji="🛒", custom_id="btn_comprar")
    async def comprar_callback(self, interaction: discord.Interaction, button: Button):
        guild = interaction.guild
        membro = interaction.user
        nome_canal = f"🛒-passe-{membro.name}".lower()
        
        overwrites = {
            guild.default_role: discord.PermissionOverwrite(read_messages=False),
            membro: discord.PermissionOverwrite(read_messages=True, send_messages=True),
            guild.me: discord.PermissionOverwrite(read_messages=True, send_messages=True)
        }
        
        canal_ticket = await guild.create_text_channel(name=nome_canal, overwrites=overwrites)
        
        embed_pagamento = discord.Embed(
            title="⚡ PORTAL DE ATENDIMENTO E COMPRAS ⚡",
            description=f"Olá {membro.mention}, confira abaixo os nossos produtos, faça o Pix e envie o comprovante!",
            color=discord.Color.green()
        )
        embed_pagamento.add_field(name="🎫 PASSE DE ELITE:", value=f"**{PRECO_PASSE}**", inline=False)
        
        tabela_dimas = (
            "🔹 310 Diamantes ➔ **R$ 17,00**\n"
            "🔹 520 Diamantes ➔ **R$ 25,00**\n"
            "🔹 1.060 Diamantes ➔ **R$ 52,00**\n"
            "🔹 2.180 Diamantes ➔ **R$ 98,00**\n"
            "🔹 5.600 Diamantes ➔ **R$ 230,00**\n"
            "🔹 22.400 Diamantes ➔ **R$ 899,00**"
        )
        embed_pagamento.add_field(name="💎 TABELA DE DIAMANTES:", value=tabela_dimas, inline=False)
        embed_pagamento.add_field(name="💳 CHAVE PIX (E-MAIL):", value=f"```\nbenicioeliasmartinsryan@gmail.com\n```", inline=False)
        embed_pagamento.add_field(
            name="⚠️ O QUE FAZER AGORA?", 
            value="1. Faça o Pix com o valor correto do produto desejado.\n2. Envie o **print do comprovante** aqui.\n3. Digite o seu **ID do Free Fire** para o dono fazer a sua entrega!", 
            inline=False
        )
        
        await canal_ticket.send(embed=embed_pagamento)
        await canal_ticket.send("Clique no botão vermelho abaixo apenas quando o atendimento terminar.", view=TicketView())
        await interaction.response.send_message(f"✅ Seu pedido foi gerado! Vá para o canal: {canal_ticket.mention}", ephemeral=True)

@bot.tree.command(name="loja", description="Envia a tabela de vendas do Passe Free Fire")
async def loja(interaction: discord.Interaction):
    embed = discord.Embed(
        title="🔥 LOJA DE PASSES FREE FIRE 🔥",
        description="Adquira seu Passe de Elite de forma rápida e segura!",
        color=discord.Color.orange()
    )
    embed.add_field(name="📦 Produto:", value="Passe de Elite Atual", inline=True)
    embed.add_field(name="💵 Preço:", value=PRECO_PASSE, inline=True)
    embed.set_footer(text="Clique no botão abaixo para iniciar a compra")
    await interaction.response.send_message(embed=embed, view=CompraView())


# ========================================================
#      SISTEMA 3: TROCA DE LIKES RESTRITA (Com /likes)
# ========================================================

class LikeView(View):
    def __init__(self, id_jogador):
        super().__init__(timeout=None)
        self.id_jogador = id_jogador

    @discord.ui.button(label="Já dei o Like! 👍", style=discord.ButtonStyle.primary, custom_id="btn_dei_like")
    async def dei_like_callback(self, interaction: discord.Interaction, button: Button):
        await interaction.response.send_message(
            f"✅ Obrigado {interaction.user.mention} por ajudar o jogador do ID `{self.id_jogador}`!", 
            ephemeral=True
        )

@bot.tree.command(name="likes", description="Pede ajuda para ganhar likes no Free Fire (Apenas para o Dono)")
async def likes(interaction: discord.Interaction, id_ff: str):
    app_info = await bot.application_info()
    if interaction.user.id != app_info.owner.id:
        await interaction.response.send_message(
            "❌ **Erro:** Este comando é privado e apenas o dono do bot pode pedir likes de graça!", 
            ephemeral=True
        )
        return

    embed = discord.Embed(
        title="🚀 PEDIDO DE LIKES - FREE FIRE 🚀",
        description=f"O dono do servidor {interaction.user.mention} está precisando de likes na conta!",
        color=discord.Color.blue()
    )
    embed.add_field(name="🆔 ID do Jogador:", value=f"```\n{id_ff}\n```", inline=False)
    embed.add_field(name="🎮 Como ajudar:", value="Abra o Free Fire, adicione o ID acima ou jogue com ele e deixe o seu Like!", inline=False)
    embed.set_footer(text="Clique no botão abaixo após dar o like no jogo")
    
    await interaction.response.send_message(embed=embed, view=LikeView(id_ff))


# ========================================================
#      SISTEMA 4: TABELA DE DIAMANTES ATUALIZADA
# ========================================================

@bot.tree.command(name="tabela", description="Mostra a tabela de valores de recarga de Diamantes")
async def tabela(interaction: discord.Interaction):
    embed = discord.Embed(
        title="💎 TABELA DE DIAMANTES - RECARGAS 💎",
        description="Confira os preços da nossa loja! Para comprar, abra um atendimento privado usando o comando `/loja`.",
        color=discord.Color.blue()
    )
    embed.add_field(name="🔹 310 Diamantes", value="**R$ 17,00**", inline=False)
    embed.add_field(name="🔹 520 Diamantes", value="**R$ 25,00**", inline=False)
    embed.add_field(name="🔹 1.060 Diamantes", value="**R$ 52,00**", inline=False)
    embed.add_field(name="🔹 2.180 Diamantes", value="**R$ 98,00**", inline=False)
    embed.add_field(name="🔹 5.600 Diamantes", value="**R$ 230,00**", inline=False)
    embed.add_field(name="🔹 22.400 Diamantes", value="**R$ 899,00**", inline=False)
    embed.set_footer(text="Aproveite as ofertas e suba de nível suas skins!")
    await interaction.response.send_message(embed=embed)


# TOKEN DO SEU BOT CONFIGURADO
bot.run("MTUwODI5NDgzNzc2ODY4NzY4Ng.GzTJrT.xtnSJbCfDncZFPfg9oTaxnP5j8PkN5jz3rt1yI")
