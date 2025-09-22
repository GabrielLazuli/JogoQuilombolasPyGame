import pygame
import random
import sys
import textwrap
import os
import time

# --- Inicialização do Pygame ---
pygame.init()

# --- Constantes do Jogo ---
SCREEN_WIDTH = (2000 / 10) * 7
SCREEN_HEIGHT = (1414 / 10) * 7
FPS = 60

# --- PALETA DE CORES TEMÁTICA ---
COR_FUNDO = (46, 34, 28)
COR_PAINEL = (85, 63, 52)
COR_PAINEL_INTERNO = (0, 0, 0)
COR_CASA_1 = (139, 115, 85)
COR_CASA_2 = (119, 100, 75)
COR_CASA_FINAL = (255, 215, 0)
COR_TEXTO = (240, 230, 220)
COR_TEXTO_ESCURO = (46, 34, 28)
COR_SOMBRA = (30, 20, 15)
COR_VERDE = (0, 140, 0)
COR_VERDE_HOVER = (0, 180, 0)
COR_VERMELHO = (180, 0, 0)
COR_VERMELHO_HOVER = (220, 0, 0)
COR_BOTAO_MENU = (100, 80, 70)
COR_BOTAO_MENU_HOVER = (130, 110, 100)
COR_INPUT_BOX = (200, 180, 160)
COR_BOTAO_OPCAO = (70, 90, 110)
COR_BOTAO_OPCAO_HOVER = (100, 120, 140)

# Cores dos jogadores
PLAYER_BASE_COLORS = [(0,140, 0), (0,0, 140), (140, 0, 0), (250,140, 0)]

# <<< INÍCIO DA MODIFICAÇÃO 1: Adicionar 'image_id' para cada casa especial >>>
SPECIAL_HOUSES = {
    43: {
        "type": "move_all_backward",
        "value": 2,
        "message": "CAGUETE, TODOS VOLTAM 2 CASAS.",
        "image_id": "im10" # <--- Adicionado
    },
    8: {
        "type": "move_forward",
        "value": 2,
        "message": "OGUM, AVANCE 2 CASAS",
        "image_id": "im2" # <--- Adicionado
    },
    12: {
        "type": "move_backward",
        "value": 3,
        "message": "FOME, VOLTE 3 CASAS",
        "image_id": "im3" 
    },
    17: {
        "type": "move_backward",
        "value": 3,
        "message": "CAPITÃO DO MATO, VOLTE 3 CASAS",
        "image_id": "im4" # <--- Adicionado
    },
    21: {
        "type": "move_forward",
        "value": 5,
        "message": "BENZEDERA, AVANCE PARA A PROXIMA CASA DE APOIO",
        "image_id": "im5" # <--- Adicionado
    },
    26: {
        "type": "move_all_forward",
        "value": 2,
        "message": "ALIADO DA MATA, AVANCE PARA A PROXIMA CASA DE APOIO",
        "image_id": "im6" # <--- Adicionado
    },
    30: {
        "type": "move_all_forward",
        "value": 0,
        "message": "SOMBRAS DA NOITE, SORTE NADA ACONTECE",
        "image_id": "im7" 
    },
    34: {
        "type": "move_forward",
        "value": 2,
        "message": "MILHO, AVANCE 2 CASAS",
        "image_id": "im8" # <--- Adicionado
    },
    38: {
        "type": "move_forward",
        "value": 3,
        "message": "OXÓSSI, AVANCE 3 CASAS",
        "image_id": "im9" # <--- Adicionado
    },
    4: {
        "type": "move_backward",
        "value": 2,
        "message": "BANZO, VOLTE 2 CASAS",
        "image_id": "im1" # <--- Adicionado
    }
}
# <<< FIM DA MODIFICAÇÃO 1 >>>


# Configurações da Tela
screen = pygame.display.set_mode((int(SCREEN_WIDTH), int(SCREEN_HEIGHT)))
pygame.display.set_caption("Trilha do Conhecimento")
clock = pygame.time.Clock()

# --- Carregamento de Recursos ---
try:
    FONT_DEFAULT = pygame.font.Font(None, 38)
    FONT_QUESTION = pygame.font.Font(None, 34)
    FONT_OPTIONS = pygame.font.Font(None, 28)
    FONT_BIG = pygame.font.Font(None, 80)
    FONT_SMALL = pygame.font.Font(None, 24)
except pygame.error:
    FONT_DEFAULT = pygame.font.SysFont('Arial', 38)
    FONT_QUESTION = pygame.font.SysFont('Arial', 34)
    FONT_OPTIONS = pygame.font.SysFont('Arial', 28)
    FONT_BIG = pygame.font.SysFont('Arial', 80)
    FONT_SMALL = pygame.font.SysFont('Arial', 24)

try:
    BACKGROUND_IMAGE = pygame.image.load('chao.png').convert()
    BACKGROUND_IMAGE = pygame.transform.scale(BACKGROUND_IMAGE, (int(SCREEN_WIDTH), int(SCREEN_HEIGHT)))
except pygame.error:
    print("Imagem 'chao.png' não encontrada. Usando cor sólida para o fundo.")
    BACKGROUND_IMAGE = pygame.Surface((int(SCREEN_WIDTH), int(SCREEN_HEIGHT)))
    BACKGROUND_IMAGE.fill(COR_FUNDO)

# --- CAPA ---
TARGET_CAPA_WIDTH = int((2000 / 10) * 7)
TARGET_CAPA_HEIGHT = int((1414 / 10) * 7)

try:
    ORIGINAL_CAPA = pygame.image.load('capainicial.png').convert_alpha()
    CAPA = pygame.transform.scale(ORIGINAL_CAPA, (TARGET_CAPA_WIDTH, TARGET_CAPA_HEIGHT))
    capa_x = (SCREEN_WIDTH - TARGET_CAPA_WIDTH) // 2
    capa_y = (SCREEN_HEIGHT - TARGET_CAPA_HEIGHT) // 2
    CAPA_POSITION = (capa_x, capa_y)
except pygame.error:
    print("Imagem 'capainicial.png' não encontrada. Usando cor sólida para a capa.")
    CAPA = pygame.Surface((TARGET_CAPA_WIDTH, TARGET_CAPA_HEIGHT))
    CAPA.fill(COR_PAINEL)
    CAPA_POSITION = ((SCREEN_WIDTH - TARGET_CAPA_WIDTH) // 2, (SCREEN_HEIGHT - TARGET_CAPA_HEIGHT) // 2)

# --- CARTA ---
TARGET_CARTA_WIDTH = int((2000 / 10) * 7)
TARGET_CARTA_HEIGHT = int((1414 / 10) * 7)

try:
    ORIGINAL_CARTA = pygame.image.load('B.png').convert_alpha()
    CARTA = pygame.transform.scale(ORIGINAL_CARTA, (TARGET_CARTA_WIDTH, TARGET_CARTA_HEIGHT))
except pygame.error:
    print("Imagem 'B.png' não encontrada. Usando cor sólida para a carta.")
    CARTA = pygame.Surface((TARGET_CARTA_WIDTH, TARGET_CARTA_HEIGHT))
    CARTA.fill(COR_PAINEL)

# --- Imagens dos Jogadores ---
PLAYER_IMAGES = []
PLAYER_IMAGE_FILES = ['player1.png', 'player2.png', 'player3.png', 'player4.png']
PEAO_SIZE = (60, 90)

for filename in PLAYER_IMAGE_FILES:
    try:
        image = pygame.image.load(filename).convert_alpha()
        scaled_image = pygame.transform.scale(image, PEAO_SIZE)
        PLAYER_IMAGES.append(scaled_image)
    except pygame.error:
        print(f"Imagem '{filename}' não encontrada. Usando fallback de cor sólida.")
        PLAYER_IMAGES.append(None)

# <<< INÍCIO DA MODIFICAÇÃO 2: Carregar imagens das casas especiais >>>
SPECIAL_IMAGES = {}
# O número 11 corresponde ao número de imagens (im1 a im10)
for i in range(1, 11):
    image_id = f"im{i}" 
    filename = f"{image_id}.png"
    try:
        image = pygame.image.load(filename).convert_alpha()
        # Redimensiona a imagem se necessário (ajuste os valores 600, 400)
        SPECIAL_IMAGES[image_id] = pygame.transform.scale(image, (1200, 800))
    except pygame.error:
        print(f"Atenção: Imagem da casa especial '{filename}' não encontrada.")
        SPECIAL_IMAGES[image_id] = None # Adiciona None para evitar erros
# <<< FIM DA MODIFICAÇÃO 2 >>>


# --- Perguntas do Jogo ---
QUESTIONS = [
 {
  "type": "tf",
  "q": "Em alguns quilombos, era possível encontrar valores religiosos do catolicismo misturados às religiões africanas?",
  "a": True,
  "exp": "Verdadeiro. Foram encontradas algumas imagens de santos em Palmares. No entanto, em alguns quilombos, a expressão religiosa do catolicismo não estava presente ou não tinha tanta relevância.",
 },
 {
  "type": "tf",
  "q": "Para além da existência do sincretismo religioso nos quilombos, como em Palmares, que envolve o catolicismo popular e as crenças africanas, principalmente bantos, também houve influência de religiões indígenas.",
  "a": True,
  "exp": "Verdadeiro. Houve a influência de religiões indígenas, que se fundiram às crenças dos bantos, originando na Bahia, por exemplo, o 'candomblé de caboclo'."
 },
 {
  "type": "tf",
  "q": "A quilombagem foi a única forma de resistência dos escravizados no Brasil colonial, sendo os quilombos a única estratégia utilizada para enfrentar a escravidão.",
  "a": False,
  "exp": "Falso. A quilombagem foi apenas uma das formas de resistência. Outras incluíam assassinatos de senhores e feitores, suicídios, fugas individuais, guerrilhas e insurreições urbanas."
 },
 {
  "type": "tf",
  "q": "Os quilombos ou mocambos surgiam em diversas regiões do Brasil onde havia trabalho escravo, atuando como forma de resistência e afetando economicamente as fazendas.",
  "a": True,
  "exp": "Verdadeiro. Os quilombos apareciam em várias regiões do Brasil onde existia trabalho escravo. Eles não eram apenas refúgios, mas também formas de resistência, porque atacavam ou fugiam das fazendas, levando embora escravizados e dificultando o trabalho dos senhores. Por isso, tinham impacto econômico, enfraquecendo a produção das fazendas."
 },
 {
  "type": "tf",
  "q": "O quilombola existia apenas no Brasil, não havendo comunidades semelhantes em outros países das Américas.",
  "a": False,
  "exp": "Falso. O quilombola aparecia em diversos países das Américas, como Colômbia, Cuba, Haiti, Jamaica, Peru e Guianas, como expressão de resistência à escravidão. Em Cuba, por exemplo, essas comunidades eram chamadas de palenques, algumas delas bastante conhecidas."
 },
 {
  "type": "tf",
  "q": "Os quilombos mantinham intercâmbio econômico com a sociedade ao redor para obter armas e suprimentos, apesar das penalidades impostas pelas autoridades.",
  "a": True,
  "exp": "Verdadeiro. Para se defenderem, quilombos como o do Ambrósio (Minas Gerais) e a república de Palmares precisavam de armas, pólvora e outros objetos. Por isso, realizavam escambo com pequenos proprietários, mascates e regatões, mesmo com a fiscalização das autoridades e as severas penas impostas, garantindo assim sua sobrevivência e resistência."
 },
 {
  "type": "mc",
  "q": "A palavra 'quilombo' tem como origem em qual língua?",
  "options": [
   "Tupi, dos povos Tupinambá.",
   "Quimbundo, língua banto de Angola.",
   "Iorubá, língua falada em países \n da África Ocidental.",
   "Mòoré, língua falada primariamente \n em Burkina Faso (África) pelos mossis."
  ],
  "a": "Quimbundo, língua banto de Angola.",
  "exp": "Resposta correta: Quimbundo, língua banto de Angola. A palavra 'quilombo' tem origem no quimbundo, língua banto falada em Angola."
 },
 {
  "type": "mc",
  "q": "Como eram chamadas as figuras vistas como profissionais de caça aos fugitivos no contexto brasileiro escravista?",
  "options": [
   "Ranchedores",
   "Coronéis",
   "Capitães do mato",
   "Senhores de Engenho"
  ],
  "a": "Capitães do mato",
  "exp": "Resposta correta: Os 'capitães do mato' eram responsáveis por capturar escravizados fugitivos."
 },
 {
  "type": "mc",
  "q": "Os quilombos se localizavam em áreas mais:",
  "options": [
   "Ocultas, montanhosos e de\n difíceis acessos.",
   "Nas zonas urbanas, com grande\n concentração de moradores.",
   "Dentro das fazendas, ao lado das\n casas-grandes dos senhores.",
   "No litoral, em áreas de fácil acesso \n para o comércio marítimo."
  ],
  "a": "Ocultas, montanhosos e de\n difíceis acessos.",
  "exp": "Resposta correta: Os quilombos buscavam lugares estratégicos e de difícil acesso para dificultar expedições."
 },
 {
  "type": "mc",
  "q": "Os quilombos tinham várias formas de organização e estrutura, mas todos tinham como objetivo:",
  "options": [
   "Criar um centro religioso",
   "Fugir do sistema escravista",
   "Servir como apoio às expedições coloniais",
   "Transformar-se em centros administrativos\ndo governo colonial"
  ],
  "a": "Fugir do sistema escravista",
  "exp": "Resposta correta: A principal função dos quilombos era servir de refúgio e resistência ao sistema escravista."
 },
 {
  "type": "mc",
  "q": "Os quilombos praticavam uma economia baseada na:",
  "options": [
   "Monocultura, a qual caracterizava\n a agricultura escravista.",
   "Policultura, distributiva e comunitária.",
   "Individual, cada um era responsável\n pelo seu próprio alimento.",
   "Produção comercial para obter lucro."
  ],
  "a": "Policultura, distributiva e comunitária.",
  "exp": "Resposta correta: A policultura nos quilombos visava a subsistência e o bem-estar coletivo."
 },
 {
  "type": "mc",
  "q": "O termo 'quilombola', entende-se como:",
  "options": [
   "Morador de quilombos no Brasil, podendo ser \nnegros, indígenas ou brancos foragidos.",
   "Indivíduo que participava apenas de \natividades comerciais europeias.",
   "Senhores de fazenda.",
   "Pessoas escravizadas que trabalhavam\n em ofícios urbanos."
  ],
  "a": "Morador de quilombos no Brasil, podendo ser \nnegros, indígenas ou brancos foragidos.",
  "exp": "Resposta correta: Os quilombolas eram habitantes dos quilombos, não restritos apenas a negros."
 },
 {
  "type": "mc",
  "q": "Qual foi o quilombo mais famoso do Brasil colonial?",
  "options": [
   "Quilombo do Ambrósio",
   "Quilombo dos Palmares",
   "Quilombo da Serra do Rodeador",
   "Quilombo do Piolho"
  ],
  "a": "Quilombo dos Palmares",
  "exp": "Resposta correta: O Quilombo dos Palmares, em Alagoas, foi o mais famoso e duradouro do período colonial."
 },
 {
  "type": "mc",
  "q": "Quem foi uma das lideranças mais conhecidas do Quilombo dos Palmares?",
  "options": [
   "Zumbi",
   "Tiradentes",
   "Sepé Tiaraju",
   "Dom Pedro I"
  ],
  "a": "Zumbi",
  "exp": "Resposta correta: Zumbi dos Palmares é lembrado como símbolo da resistência negra contra a escravidão."
 },
 {
  "type": "tf",
  "q": "Os quilombos eram apenas espaços de fuga, sem organização social ou política.",
  "a": False,
  "exp": "Resposta correta: Muitos quilombos tinham sistemas de defesa, produção agrícola e liderança política."
 },
 {
  "type": "tf",
  "q": "Mulheres tiveram papel importante nos quilombos, atuando tanto na produção quanto na defesa.",
  "a": True,
  "exp": "Resposta correta: Mulheres quilombolas participaram ativamente na agricultura, na organização social e até na guerra."
 },
 {
  "type": "mc",
  "q": "O que representava a existência dos quilombos para a economia escravista?",
  "options": [
   "Apoio financeiro aos senhores de engenho.",
   "Estabilidade na produção de açúcar.",
   "Um prejuízo constante, pois \nenfraqueciam as fazendas.",
   "Nenhum impacto econômico relevante."
  ],
  "a": "Um prejuízo constante, pois \nenfraqueciam as fazendas.",
  "exp": "Resposta correta: Os quilombos significavam perdas econômicas aos senhores, já que retiravam força de trabalho escravizada."
 },
 {
  "type": "mc",
  "q": "Além da agricultura, que outra atividade era praticada por quilombolas para sobreviver?",
  "options": [
   "Mineração e caça",
   "Artes plásticas",
   "Importação de mercadorias europeias",
   "Produção de açúcar para exportação"
  ],
  "a": "Mineração e caça",
  "exp": "Resposta correta: Além da agricultura, quilombolas praticavam caça, pesca, coleta e até mineração artesanal."
 },
 {
  "type": "tf",
  "q": "A palavra 'mocambo' também era usada como sinônimo de quilombo em várias regiões do Brasil.",
  "a": True,
  "exp": "Resposta correta: Mocambo era um termo popular usado para designar comunidades de fugitivos semelhantes aos quilombos."
 },
 {
  "type": "mc",
  "q": "Quais povos indígenas tiveram contato com quilombolas em algumas regiões do Brasil?",
  "options": [
   "Guaranis e Tupis",
   "Astecas e Maias",
   "Incas e Mapuches",
   "Cherokees e Sioux"
  ],
  "a": "Guaranis e Tupis",
  "exp": "Resposta correta: Em várias regiões, quilombolas estabeleceram alianças e trocas culturais com indígenas guaranis e tupis."
 },
 {
  "type": "tf",
  "q": "Os quilombos eram totalmente isolados e nunca se relacionavam com a sociedade colonial.",
  "a": False,
  "exp": "Resposta correta: Muitos quilombos trocavam produtos com vizinhos, faziam escambo e tinham relações com comerciantes."
 },
 {
  "type": "mc",
  "q": "Qual destes estados brasileiros foi palco do Quilombo dos Palmares?",
  "options": [
   "Alagoas",
   "Bahia",
   "Minas Gerais",
   "São Paulo"
  ],
  "a": "Alagoas",
  "exp": "Resposta correta: O Quilombo dos Palmares ficava na Serra da Barriga, atual estado de Alagoas."
 },
 {
  "type": "tf",
  "q": "A memória dos quilombos permanece viva no Brasil atual, especialmente nas comunidades quilombolas reconhecidas pela Constituição de 1988.",
  "a": True,
  "exp": "Resposta correta: A Constituição de 1988 garante direitos às comunidades remanescentes de quilombos."
 },
 {
  "type": "mc",
  "q": "Quais eram as principais formas de defesa usadas pelos quilombos?",
  "options": [
   "Fortificações de pedra e armas \nde fogo modernas.",
   "Alianças com a coroa portuguesa.",
   "Armadilhas, conhecimento do\n território e armas artesanais.",
   "Exércitos contratados da Europa."
  ],
  "a": "Armadilhas, conhecimento do\n território e armas artesanais.",
  "exp": "Resposta correta: Os quilombolas usavam táticas de guerrilha, armadilhas naturais e seu conhecimento da geografia."
 },
 {
  "type": "mc",
  "q": "Qual o estado brasileiro com maior número de pessoas quilombolas?",
  "options": [
   "Rio de Janeiro.",
   "Bahia.",
   "Maranhão.",
   "Rio Grande do Sul."
  ],
  "a": "Bahia.",
  "exp": "Resposta correta: Segundo o Censo do IBGE de 2022, 397.502 pessoas se autodeclararam quilombolas na Bahia."
 },
 {
  "type": "tf",
  "q": "O art. 68 do Ato das Disposições Constitucionais Transitórias garantiu a titulação das terras das comunidades negras.",
  "a": True,
  "exp": "Resposta correta: Esse foi um divisor de águas, permitindo que terras quilombolas pudessem ser reconhecidas oficialmente.."
 },
 {
  "type": "tf",
  "q": "As comunidades quilombolas atuais se encontram APENAS em territórios de antigos quilombos.",
  "a": False,
  "exp": "Resposta correta: Existem diversas origens para as comunidades remanescentes, algumas estão em terras que foram compradas por ex-cativos ou são de terras devolutas."
 },
 {
  "type": "mc",
  "q": "Como se denomina a única comunidade quilombola localizada no município de Ilhéus?",
  "options": [
   "Palmares.",
   "Rio dos Macacos.",
   "Morro do Miriqui.",
   "Batateira."
  ],
  "a": "Morro do Miriqui.",
  "exp": "Resposta correta: O Morro do Muriqui é a única comunidade quilombola certificada pela Fundação Cultural Palmares na cidade de Ilhéus."
 },
 {
  "type": "tf",
  "q": "Atualmente existem poucas comunidades quilombolas na Bahia, os quilombos só existiram no período colonial.",
  "a": False,
  "exp": "Resposta correta: Os quilombos persistem abrigando comunidades remanescentes. De acordo com o grupo de pesquisa GeografAR-UFBA, em 2022, foi registrada a existência de 674 comunidades quilombolas na Bahia."
 },
 {
  "type": "tf",
  "q": "Em Ilhéus não teve escravidão, portanto não houve escravizados que tentaram resistir e muito menos comunidades quilombolas remanescentes.",
  "a": False,
  "exp": "Resposta correta: O Engenho de Santana e a Revolta de 1789 apontam para a presença de escravizados, estes reivindicaram seus direitos representando uma das maiores rebeliões de escravizados do período colonial. Ainda hoje, há a comunidade Morro do Muriqui que fica localizada no bairro Banco da Vitória."
 },
 {
  "type": "mc",
  "q": "Por que alguns setores do Estado e grupos sociais são contra a titulação de terras quilombolas e indígenas?",
  "options": [
   "Riscos à soberania nacional.",
   "Interesses do latifúndio e do agronegócio.",
   "Perigo de crises sanitárias.",
   "Ameaça ao meio ambiente."
  ],
  "a": "Interesses do latifúndio e do agronegócio.",
  "exp": "Resposta correta: O Morro do Muriqui é a única comunidade quilombola certificada pela Fundação Cultural Palmares na cidade de Ilhéus."
 },
 {
  "type": "mc",
  "q": "Quais desses quilombos certificados e reconhecidos estão localizados em Itacaré?",
  "options": [
   "Palmares e Batateira.",
   "Rio dos Macacos e Morro do Miriqui.",
   "Jatobá e Agreste.",
   "Fojo e Porto de Trás."
  ],
  "a": "Fojo e Porto de Trás.",
  "exp": "Resposta correta: Fojo e Porto de Trás são dois dos sete quilombos reconhecidos em Itacaré, ao total são catorze comunidades quilombolas no município."
 },
 {
  "type": "tf",
  "q": "As alforrias, documento legal para libertação do escravizado, eram geralmente compradas pelos próprios escravizados.",
  "a": True,
  "exp": "Resposta correta: Também chamadas de alforrias onerosas e como aponta o livro Um Lugar na História, na sociedade ilheense do século XVIII mais de 57% das alforrias foram pagas pelo próprios escravizadas "
 },
 {
  "type": "tf",
  "q": "Há uma estreita ligação entre a religião e o conhecimento medicinal nas comunidades quilombolas.",
  "a": True,
  "exp": "Resposta correta: O documentário Quilombos da Bahia mostra o papel das rezadeiras nessas comunidades enquanto lideranças religiosas, elas também possuem um vasto conhecimento da medicina natural e atuam no cuidado dos moradores de suas comunidades."
 },
 {
  "type": "tf",
  "q": "A titulação de terras quilombolas não foi algo benéfico para essas comunidades.",
  "a": False,
  "exp": "Resposta correta: Para além de representar o reconhecimento das lutas das populações negras e escravizadas, a titulação garante o acesso a políticas públicas, como melhorias na infraestrutura e financiamentos para produção agrícola."
 },
 {
  "type": "mc",
  "q": "Qual palavra melhor descreve o que foram e são os quilombos?",
  "options": [
   "Liberdade.",
   "Colônia de férias.",
   "Resistência.",
   "Engenho."
  ],
  "a": "Resistência.",
  "exp": "Resposta correta: Os quilombos representaram a mais importante manifestação de resistência cativa no Brasil. Escravizados, revoltados com os maus-tratos e a supressão da liberdade, fugiam e formavam quilombos, que eram enclaves de liberdade no seio do regime escravista."
 }
]

# --- Estrutura do Jogo ---

class Player:
    def __init__(self, name, color, image, start_pos):
        self.name, self.color = name, color
        self.image = image
        self.position = 0
        self.rect = pygame.Rect(0, 0, PEAO_SIZE[0], PEAO_SIZE[1])
        self.rect.center = start_pos
        self.is_moving, self.move_queue = False, []
        self.start_pos, self.target_pos = None, None
        self.move_start_time, self.time_per_step = 0, 0

    def set_move(self, steps, board_path):
        if steps <= 0: return
        self.move_queue = []
        for i in range(steps):
            next_pos_index = self.position + 1 + i
            if next_pos_index < len(board_path):
                self.move_queue.append(board_path[next_pos_index])
        self.time_per_step = 300
        self.start_next_step()

    def start_next_step(self):
        if not self.move_queue:
            self.is_moving = False
            return
        self.is_moving = True
        self.start_pos = self.rect.center
        self.target_pos = self.move_queue.pop(0)
        self.move_start_time = pygame.time.get_ticks()
        self.position += 1

    def update(self):
        if not self.is_moving: return
        elapsed_time = pygame.time.get_ticks() - self.move_start_time
        progress = min(elapsed_time / self.time_per_step, 1.0)
        
        current_x = self.start_pos[0] + (self.target_pos[0] - self.start_pos[0]) * progress
        current_y = self.start_pos[1] + (self.target_pos[1] - self.start_pos[1]) * progress
        self.rect.center = (current_x, current_y)
        
        if progress >= 1.0:
            self.start_next_step()

class Button:
    def __init__(self, rect, text, normal_color, hover_color, font=None):
        self.rect = pygame.Rect(rect)
        self.text = text
        self.normal_color, self.hover_color = normal_color, hover_color
        self.font = font or FONT_DEFAULT
        self.is_hovered = False

    def draw(self, surface):
        self.is_hovered = self.rect.collidepoint(pygame.mouse.get_pos())
        color = self.hover_color if self.is_hovered else self.normal_color
        
        shadow_rect = self.rect.copy()
        shadow_rect.move_ip(4, 4)
        pygame.draw.rect(surface, COR_SOMBRA, shadow_rect, border_radius=12)
        
        pygame.draw.rect(surface, color, self.rect, border_radius=12)
        pygame.draw.rect(surface, COR_PAINEL, self.rect, 3, border_radius=12)
        
        draw_text(self.text, self.font, COR_TEXTO, surface, self.rect.centerx, self.rect.centery, center=True)

    def is_clicked(self, event):
        return event.type == pygame.MOUSEBUTTONDOWN and self.is_hovered

def create_custom_board_path():
    a = 215
    b = 420
    c = 630
    d = 835
    CUSTOM_HOUSE_COORDS = [
        (1200, a), (1100, a), (1000, a), (900, a), (800, a),
        (700, a), (600, a), (500, a), (385, a), (285, a),
        
        (190, a ),(190, b - 100), (190, b), (290, b), (390, b), (490, b),
        (590, b), (700, b), (800,b ), (900, b), (1000, b), (1100, b),
        
        (1200, b), (1200, c - 105), (1200, c), (1100, c), (1000, c),
        (900, c), (800, c), (700, c), (600, c), (500, c),
        (390, c), (290,  c), (190, c), (190, d - 107),
        
        (190, d), (294, d), (400, d), (500, d), (600, d),
        (700, d), (800, d), (900, d), (1000, d), (1100, d),(1210, d),
    ]
    
    if len(CUSTOM_HOUSE_COORDS) != 47:
        raise ValueError(f"O tabuleiro deve ter 47 casas, mas foram fornecidas {len(CUSTOM_HOUSE_COORDS)}. Por favor, ajuste CUSTOM_HOUSE_COORDS.")

    return CUSTOM_HOUSE_COORDS

def draw_board(screen, path):
    alpha_level = 0
    cor_casa_1_alpha = COR_CASA_1 + (alpha_level,)
    cor_casa_2_alpha = COR_CASA_2 + (alpha_level,)
    cor_casa_final_alpha = COR_CASA_FINAL + (alpha_level,)

def draw_text(text, font, color, surface, x, y, center=False, wrap_width=25):
    lines = textwrap.wrap(text, width=wrap_width) if wrap_width > 0 else [text]
    total_height = len(lines) * font.get_height()
    
    current_y = y - (total_height / 2) if center else y
    
    for line in lines:
        text_surface = font.render(line, True, color)
        text_rect = text_surface.get_rect()
        if center:
            text_rect.center = (x, current_y + text_rect.height / 2)
        else:
            text_rect.topleft = (x, current_y)
        surface.blit(text_surface, text_rect)
        current_y += font.get_height()

def player_selection_screen():
    buttons = [
        Button((SCREEN_WIDTH / 2 - 300, 450, 600, 70), "2 Jogadores", COR_BOTAO_MENU, COR_BOTAO_MENU_HOVER),
        Button((SCREEN_WIDTH / 2 - 300, 550, 600, 70), "3 Jogadores", COR_BOTAO_MENU, COR_BOTAO_MENU_HOVER),
        Button((SCREEN_WIDTH / 2 - 300, 650, 600, 70), "4 Jogadores", COR_BOTAO_MENU, COR_BOTAO_MENU_HOVER)
    ]
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); sys.exit()
            if buttons[0].is_clicked(event): return 2
            if buttons[1].is_clicked(event): return 3
            if buttons[2].is_clicked(event): return 4
        
        screen.blit(CAPA, (0, 0))
        for button in buttons: button.draw(screen)
        pygame.display.flip()
        clock.tick(FPS)

def telinha():
    buttons = [
        Button((SCREEN_WIDTH / 2 - 150, SCREEN_HEIGHT / 2 - 35, 300, 70), "JOGAR", COR_BOTAO_MENU, COR_BOTAO_MENU_HOVER),
    ]
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if buttons[0].is_clicked(event):
                return
        
        screen.blit(CAPA, (0, 0))
        for button in buttons:
            button.draw(screen)
        pygame.display.flip()
        clock.tick(FPS)

def get_player_names(num_players):
    player_names = []
    current_player_index = 0
    input_text = ""
    input_rect = pygame.Rect(SCREEN_WIDTH / 2 - 200, 530, 400, 50)
    
    while current_player_index < num_players:
        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                    if input_text:
                        player_names.append(input_text)
                        input_text = ""
                        current_player_index += 1
                elif event.key == pygame.K_BACKSPACE:
                    input_text = input_text[:-1]
                else:
                    input_text += event.unicode
        
        if current_player_index >= num_players: break
        
        screen.blit(CAPA, (0, 0))
        
        current_image = PLAYER_IMAGES[current_player_index]
        
        if current_image:
            image_center_pos = (400, 540)
            pygame.draw.circle(screen, COR_SOMBRA, (image_center_pos[0] + 4, image_center_pos[1] + 4), 64)
            pygame.draw.circle(screen, PLAYER_BASE_COLORS[current_player_index], image_center_pos, 60)
            
            image_rect = current_image.get_rect(center=image_center_pos)
            screen.blit(current_image, image_rect)

        prompt = f"Nome do Grupo / Jogador {current_player_index + 1}:"
        draw_text(prompt, FONT_DEFAULT, PLAYER_BASE_COLORS[current_player_index], screen, SCREEN_WIDTH / 2, 500, center=True)
        
        pygame.draw.rect(screen, COR_INPUT_BOX, input_rect, border_radius=10)
        pygame.draw.rect(screen, PLAYER_BASE_COLORS[current_player_index], input_rect, 4, border_radius=10)
        
        input_surface = FONT_DEFAULT.render(input_text, True, COR_TEXTO_ESCURO)
        screen.blit(input_surface, (input_rect.x + 10, input_rect.y + 5))
        
        pygame.display.flip()
        clock.tick(FPS)
    return player_names

def main_game(player_names):
    board_path = create_custom_board_path()
    
    players = [Player(name, PLAYER_BASE_COLORS[i], PLAYER_IMAGES[i], board_path[0]) for i, name in enumerate(player_names)]
    
    available_questions = QUESTIONS.copy()
    random.shuffle(available_questions)
    
    current_player_idx = 0
    game_state = 'NEW_QUESTION'
    current_question = None
    answer_buttons = []
    
    exp_button = Button((SCREEN_WIDTH / 2 - 125, SCREEN_HEIGHT / 2 + 120, 250, 60), "Próximo Turno", COR_BOTAO_MENU, COR_BOTAO_MENU_HOVER)

    feedback_title, feedback_explanation, feedback_color = "", "", COR_TEXTO
    dice_roll, winner = 0, None
    pause_timer = 0

    # <<< INÍCIO DA MODIFICAÇÃO 3: Novas variáveis para controlar a exibição da imagem >>>
    special_image_surface = None
    special_image_timer = 0
    # <<< FIM DA MODIFICAÇÃO 3 >>>

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); sys.exit()
            
            if game_state == 'ASKING':
                is_correct = None
                for button in answer_buttons:
                    if button.is_clicked(event):
                        if current_question['type'] == 'tf':
                            is_correct = (current_question['a'] == (button.text == "Verdadeiro"))
                        elif current_question['type'] == 'mc':
                            is_correct = (current_question['a'] == button.text)
                
                if is_correct is not None:
                    dice_roll = random.randint(1, 6) if is_correct else 0
                    if is_correct:
                        game_state = 'FEEDBACK'
                        feedback_title = "Correto!"
                        feedback_explanation = f"Ande {dice_roll} casas!"
                        feedback_color = COR_VERDE
                        pause_timer = pygame.time.get_ticks()
                    else:
                        game_state = 'SHOWING_EXP'
                        feedback_title = "Incorreto!"
                        feedback_explanation = current_question['exp']
                        feedback_color = COR_VERMELHO
            
            elif game_state == 'SHOWING_EXP' and exp_button.is_clicked(event):
                game_state = 'POST_MOVE_PAUSE'
                pause_timer = pygame.time.get_ticks()

            elif game_state == 'GAME_OVER' and event.type == pygame.MOUSEBUTTONDOWN:
                return

        current_player = players[current_player_idx]

        if game_state == 'NEW_QUESTION':
            if not available_questions:
                available_questions = QUESTIONS.copy()
                random.shuffle(available_questions)
            
            current_question = available_questions.pop()
            answer_buttons = []
            
            if current_question['type'] == 'tf':
                answer_buttons.append(Button((SCREEN_WIDTH/2 - 200, SCREEN_HEIGHT/2 + 60, 180, 60), "Verdadeiro", COR_VERDE, COR_VERDE_HOVER))
                answer_buttons.append(Button((SCREEN_WIDTH/2 + 20, SCREEN_HEIGHT/2 + 60, 180, 60), "Falso", COR_VERMELHO, COR_VERMELHO_HOVER))
            
            elif current_question['type'] == 'mc':
                options = current_question['options']
                btn_width, btn_height = 300, 80
                gap = 20
                
                pos_left = SCREEN_WIDTH/2 - btn_width - gap/2
                pos_right = SCREEN_WIDTH/2 + gap/2
                pos_top = SCREEN_HEIGHT/2 - 10
                pos_bottom = pos_top + btn_height + gap

                positions = [
                    (pos_left, pos_top), (pos_right, pos_top),
                    (pos_left, pos_bottom), (pos_right, pos_bottom)
                ]

                for i, option_text in enumerate(options):
                    rect = (positions[i][0], positions[i][1], btn_width, btn_height)
                    answer_buttons.append(Button(rect, option_text, COR_BOTAO_OPCAO, COR_BOTAO_OPCAO_HOVER, font=FONT_OPTIONS))
            
            game_state = 'ASKING'
        
        elif game_state == 'FEEDBACK':
            if pygame.time.get_ticks() - pause_timer > 1500:
                current_player.set_move(dice_roll, board_path)
                game_state = 'MOVING_PLAYER'

        elif game_state == 'MOVING_PLAYER':
            current_player.update()
            if not current_player.is_moving:
                game_state = 'POST_MOVE_PAUSE'
                pause_timer = pygame.time.get_ticks()

        elif game_state == 'POST_MOVE_PAUSE':
            special_move_triggered = False
            player_landed_pos = current_player.position

            if player_landed_pos in SPECIAL_HOUSES:
                rule = SPECIAL_HOUSES[player_landed_pos]
                
                # <<< INÍCIO DA MODIFICAÇÃO 4: Lógica para mostrar imagem >>>
                image_id = rule.get("image_id")
                if image_id and image_id in SPECIAL_IMAGES:
                    
                    special_image_surface = SPECIAL_IMAGES[image_id]
                    time.sleep(2)
                    special_image_timer = pygame.time.get_ticks()
                   
                # <<< FIM DA MODIFICAÇÃO 4 >>>
                
                if rule["type"] == "move_forward":
                    current_player.set_move(rule["value"], board_path)
                    special_move_triggered = True
                
                elif rule["type"] == "move_backward":
                    target_pos_index = max(0, player_landed_pos - rule["value"])
                    current_player.position = target_pos_index
                    current_player.rect.center = board_path[target_pos_index]

                elif rule["type"] == "go_to":
                    target_pos_index = min(len(board_path) - 1, rule["value"])
                    current_player.position = target_pos_index
                    current_player.rect.center = board_path[target_pos_index]

                elif rule["type"] == "move_all_forward":
                    for p in players:
                        new_pos = min(len(board_path) - 1, p.position + rule["value"])
                        p.position = new_pos
                        p.rect.center = board_path[new_pos]

                elif rule["type"] == "move_all_backward":
                    for p in players:
                        new_pos = max(0, p.position - rule["value"])
                        p.position = new_pos
                        p.rect.center = board_path[new_pos]

                if special_move_triggered:
                    game_state = 'MOVING_PLAYER'
                    continue

            if pygame.time.get_ticks() - pause_timer > 1000:
                if current_player.position >= len(board_path) - 1:
                    winner, game_state = current_player, 'GAME_OVER'
                else:
                    current_player_idx = (current_player_idx + 1) % len(players)
                    game_state = 'NEW_QUESTION'
            
        # --- Desenho na Tela ---
        screen.blit(BACKGROUND_IMAGE, (0, 0))
        draw_board(screen, board_path)

        for i, player in enumerate(players):
            offset_pos = (player.rect.centerx + i * 5 - (len(players) - 1) * 2.5, player.rect.centery)
            
            if player.image:
                blit_rect = player.image.get_rect(center=offset_pos)
                screen.blit(player.image, blit_rect)
            else:
                pygame.draw.circle(screen, COR_SOMBRA, (offset_pos[0] + 2, offset_pos[1] + 2), 16)
                pygame.draw.circle(screen, player.color, offset_pos, 15)
                pygame.draw.circle(screen, (0, 0, 0), offset_pos, 15, 2)
        
        if game_state in ['ASKING', 'SHOWING_EXP', 'FEEDBACK']:
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 180))
            screen.blit(overlay, (0, 0))

            panel_h = 450
            panel_rect = pygame.Rect(0, 0, 700, panel_h)
            panel_rect.center = (SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
            screen.blit(CARTA, (0, 0))

            if game_state == 'ASKING':
                draw_text(f"Turno de: {current_player.name}", FONT_DEFAULT, current_player.color, screen, SCREEN_WIDTH / 2, 700, center=True)
                draw_text(current_question['q'], FONT_QUESTION, COR_TEXTO_ESCURO, screen, panel_rect.centerx, panel_rect.top + 110, center=True, wrap_width=40)
                for button in answer_buttons: button.draw(screen)
            
            elif game_state == 'SHOWING_EXP':
                draw_text(feedback_title, FONT_BIG, feedback_color, screen, SCREEN_WIDTH / 2, panel_rect.top + 80, center=True)
                draw_text(feedback_explanation, FONT_QUESTION, COR_TEXTO_ESCURO, screen, SCREEN_WIDTH / 2, panel_rect.centery + 20, center=True, wrap_width=40)
                exp_button.draw(screen)

            elif game_state == 'FEEDBACK':
                draw_text(feedback_title, FONT_BIG, feedback_color, screen, SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 - 20, center=True)
                draw_text(feedback_explanation, FONT_DEFAULT, COR_TEXTO_ESCURO, screen, SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 40, center=True)

        elif game_state == 'GAME_OVER':
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 180))
            screen.blit(overlay, (0, 0))
            draw_text(f"{winner.name} VENCEU!", FONT_BIG, winner.color, screen, SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 - 50, center=True)
            draw_text("Clique para voltar ao menu", FONT_DEFAULT, COR_TEXTO, screen, SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 50, center=True)
        
        # <<< INÍCIO DA MODIFICAÇÃO 5: Desenhar a imagem da casa especial >>>
        if special_image_surface:
            # A imagem será mostrada por 3 segundos (3000 ms)
            if pygame.time.get_ticks() - special_image_timer < 3000:
                # Cria um fundo semi-transparente para focar na imagem
                overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
                overlay.fill((0, 0, 0, 180))
                screen.blit(overlay, (0,0))
                
                # Desenha a imagem centralizada na tela
                img_rect = special_image_surface.get_rect(center=(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2))
                screen.blit(special_image_surface, img_rect)
            else:
                # Reseta a variável para a imagem desaparecer
                special_image_surface = None
        # <<< FIM DA MODIFICAÇÃO 5 >>>


        pygame.display.flip()
        clock.tick(FPS)

if __name__ == '__main__':
    while True:
        telinha()
        num_players = player_selection_screen()
        player_names = get_player_names(num_players)
        main_game(player_names)