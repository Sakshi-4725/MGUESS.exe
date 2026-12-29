import math
import random
import pygame
from settings import *


def draw_text(surface, text, font, color, center, shadow=False):
    image = font.render(str(text), True, color)
    rect = image.get_rect(center=center)
    if shadow:
        surface.blit(font.render(str(text), True, PINK), rect.move(2, 2))
    surface.blit(image, rect)
    return rect


def draw_text_left(surface, text, font, color, topleft):
    image = font.render(str(text), True, color)
    rect = image.get_rect(topleft=topleft)
    surface.blit(image, rect)
    return rect


def draw_fit(surface, text, font, color, center, max_width, shadow=False):
    image = font.render(str(text), True, color)
    if image.get_width() > max_width:
        ratio = max_width / image.get_width()
        image = pygame.transform.smoothscale(image, (max(1, int(image.get_width()*ratio)),
                                                     max(1, int(image.get_height()*ratio))))
    rect = image.get_rect(center=center)
    if shadow:
        surface.blit(image, rect.move(2, 2))
    surface.blit(image, rect)
    return rect


def wrap_text(text, font, max_width):
    lines=[]
    for paragraph in str(text).split("\\n"):
        current=""
        for word in paragraph.split():
            candidate=word if not current else current+" "+word
            if font.size(candidate)[0] <= max_width:
                current=candidate
            else:
                if current: lines.append(current)
                current=word
        if current: lines.append(current)
    return lines


def draw_background(surface, tick):
    surface.fill(BG_TOP)
    # Layered indigo-to-violet night sky.
    for y in range(0, 245, 5):
        t=y/245
        col=tuple(int(BG_TOP[i]*(1-t)+BG_BOTTOM[i]*t) for i in range(3))
        pygame.draw.rect(surface,col,(0,y,550,5))
    # moon and halo
    pygame.draw.circle(surface,(73,65,132),(455,67),31)
    pygame.draw.circle(surface,(255,235,183),(455,67),22)
    pygame.draw.rect(surface,(255,235,183),(444,38,22,4))
    pygame.draw.circle(surface,(220,205,168),(463,59),3)
    # stars / twinkles
    for i in range(48):
        x=(i*113+17)%550
        y=(i*47+13)%205
        pulse=(math.sin(tick*(1.8+i%3)+i)+1)/2
        c= (int(135+120*pulse),int(150+100*pulse),255)
        if i%5==0:
            pygame.draw.rect(surface,c,(x,y,3,3))
            pygame.draw.rect(surface,c,(x+1,y-2,1,7))
            pygame.draw.rect(surface,c,(x-2,y+1,7,1))
        else:
            pygame.draw.rect(surface,c,(x,y,2,2))
    # distant mountain silhouettes
    pygame.draw.polygon(surface,(40,39,91),[(0,236),(76,135),(145,224),(230,119),(330,237),(420,157),(550,238)])
    pygame.draw.polygon(surface,(57,48,111),[(0,258),(105,184),(185,258),(300,165),(408,258),(500,185),(550,224)])
    # pink/purple horizon
    pygame.draw.rect(surface,(88,48,117),(0,247,550,12))
    pygame.draw.rect(surface,(113,54,119),(0,259,550,7))
    # foreground layers
    pygame.draw.polygon(surface,(25,35,72),[(0,276),(90,258),(180,278),(290,254),(405,278),(500,259),(550,270),(550,360),(0,360)])
    pygame.draw.rect(surface,(17,29,59),(0,307,550,53))
    # pixel trees
    for x,y in [(22,267),(92,285),(472,269),(520,288),(390,292)]:
        pygame.draw.rect(surface,(69,45,78),(x+8,y+18,6,25))
        for dx,dy,w,h in [(0,9,22,17),(4,0,15,17),(7,15,13,12)]:
            pygame.draw.rect(surface,(24,66,76),(x+dx,y+dy,w,h))
            pygame.draw.rect(surface,(40,102,100),(x+dx+3,y+dy+2,max(3,w-8),4))
    # grass pixels, flowers and drifting fireflies
    for i in range(42):
        x=(i*67+int(tick*(3+i%3)))%550
        y=310+(i*19)%44
        if i%4==0:
            pygame.draw.rect(surface,PINK,(x,y,3,3))
            pygame.draw.rect(surface,YELLOW,(x+1,y-2,2,2))
        elif i%3==0:
            glow= int(140+90*(math.sin(tick*3+i)+1)/2)
            pygame.draw.rect(surface,(glow,glow,110),(x,y,2,2))


def draw_panel(surface, rect, fill=PANEL, border=PURPLE, accent=CYAN):
    pygame.draw.rect(surface,SHADOW,rect.move(4,5))
    pygame.draw.rect(surface,fill,rect)
    pygame.draw.rect(surface,border,rect,2)
    # stepped pixel corners
    for x,y in [(rect.left,rect.top),(rect.right-6,rect.top),
                (rect.left,rect.bottom-6),(rect.right-6,rect.bottom-6)]:
        pygame.draw.rect(surface,accent,(x,y,6,6))
        pygame.draw.rect(surface,fill,(x+2,y+2,2,2))


def draw_button(surface,label,rect,mouse,font,accent=CYAN):
    hover=rect.collidepoint(mouse)
    fill=(69,55,119) if hover else PANEL_ALT
    pygame.draw.rect(surface,SHADOW,rect.move(3,4))
    pygame.draw.rect(surface,fill,rect)
    pygame.draw.rect(surface,accent if hover else BORDER,rect,2)
    draw_fit(surface,label,font,YELLOW if hover else CREAM,rect.center,rect.width-12)
    if hover:
        pygame.draw.rect(surface,accent,(rect.left+5,rect.centery-2,3,4))
    return hover


def draw_logo(surface, fonts, center, tick, max_width=400):
    # Render the title at low resolution then enlarge with nearest-neighbour scaling.
    raw=fonts["title"].render("MGUESS.exe",False,YELLOW)
    target_w=min(max_width,raw.get_width()*2)
    factor=min(2,target_w/max(1,raw.get_width()))
    size=(max(1,int(raw.get_width()*factor)),max(1,int(raw.get_height()*factor)))
    logo=pygame.transform.scale(raw,size)
    shadow=pygame.Surface(size,pygame.SRCALPHA)
    shadow.fill((255,105,190,255))
    shadow.blit(logo,(0,0),special_flags=pygame.BLEND_RGBA_MULT)
    r=logo.get_rect(center=(center[0]+2,center[1]+2+int(math.sin(tick*2)*1)))
    surface.blit(shadow,r)
    surface.blit(logo,r.move(-2,-2))


def draw_menu(surface,fonts,mouse,tick):
    draw_background(surface,tick)
    # A cleaner title stack: no player/status banner competing with the logo.
    draw_logo(surface,fonts,(275,91),tick,410)
    draw_text(surface,"THE CLASSIC NUMBER CHALLENGE",fonts["small"],CREAM,(275,137))
    draw_text(surface,"READY PLAYER ONE?",fonts["small"],PINK,(275,168))
    start=pygame.Rect(174,190,202,38)
    how=pygame.Rect(174,239,202,36)
    exit_btn=pygame.Rect(174,286,202,36)
    draw_button(surface,"START GAME",start,mouse,fonts["medium"],MINT)
    draw_button(surface,"HOW TO PLAY",how,mouse,fonts["small"],CYAN)
    draw_button(surface,"EXIT GAME",exit_btn,mouse,fonts["small"],PINK)
    draw_text(surface,"1 PLAYER  //  PRESS START",fonts["small"],YELLOW,(275,341))
    return start,how,exit_btn


def draw_instructions(surface,fonts,mouse,tick):
    draw_background(surface,tick)
    panel=pygame.Rect(30,22,490,316)
    draw_panel(surface,panel,fill=(18,20,53),border=PURPLE,accent=PINK)
    draw_text(surface,"HOW TO PLAY",fonts["large"],CREAM,(275,53))
    draw_text(surface,"SIX RULES TO MASTER",fonts["small"],CYAN,(275,82))
    lines=[
        "Roll the dice to receive 2-6 attempts.",
        "Guess the secret number between 1 and 100.",
        "Follow HIGHER or LOWER after a wrong guess.",
        "Use the random maths clue to narrow it down.",
        "Invalid and repeated guesses cost no attempts.",
        "No clue is given after your final wrong guess."
    ]
    for i,line in enumerate(lines):
        y=113+i*29
        pygame.draw.rect(surface,PINK if i%2==0 else CYAN,(65,y-3,5,13))
        draw_fit(surface,f"{i+1}.  {line}",fonts["small"],CREAM,(286,y+3),426)
    back=pygame.Rect(205,298,140,30)
    draw_button(surface,"BACK",back,mouse,fonts["small"],PINK)
    return back


def draw_dice(surface,value,center,size,rotation=0):
    tile=pygame.Surface((size,size),pygame.SRCALPHA)
    pygame.draw.rect(tile,YELLOW,(0,0,size,size))
    pygame.draw.rect(tile,(255,248,218),(4,4,size-8,size-8))
    pygame.draw.rect(tile,PURPLE,(0,0,size,size),max(2,size//13))
    positions={1:[(.5,.5)],2:[(.27,.27),(.73,.73)],3:[(.27,.27),(.5,.5),(.73,.73)],
    4:[(.27,.27),(.73,.27),(.27,.73),(.73,.73)],
    5:[(.27,.27),(.73,.27),(.5,.5),(.27,.73),(.73,.73)],
    6:[(.27,.25),(.73,.25),(.27,.5),(.73,.5),(.27,.75),(.73,.75)]}
    for px,py in positions[max(1,min(6,value))]:
        pygame.draw.rect(tile,(32,24,67),(int(px*size)-5,int(py*size)-5,10,10))
    rotated=pygame.transform.rotate(tile,rotation)
    surface.blit(rotated,rotated.get_rect(center=center))


def draw_rolling(surface,fonts,mouse,tick,dice_value,progress):
    draw_background(surface,tick)
    draw_panel(surface,pygame.Rect(105,18,340,324),fill=(18,20,53),border=PURPLE,accent=PINK)
    draw_text(surface,"YOUR LUCKY ROLL",fonts["large"],CREAM,(275,55))
    draw_text(surface,"THE ARCADE FATES ARE DECIDING...",fonts["small"],CYAN,(275,88))
    bounce=math.sin(progress*math.pi*10)*5
    rotation=math.sin(progress*math.pi*8)*13
    draw_dice(surface,dice_value,(275,174+bounce),86,rotation)
    draw_text(surface,"ROLLING YOUR ATTEMPTS",fonts["small"],CREAM,(275,244))
    bar=pygame.Rect(155,259,240,11)
    pygame.draw.rect(surface,(52,43,91),bar)
    pygame.draw.rect(surface,CYAN,(bar.x,bar.y,int(bar.width*progress),bar.height))
    pygame.draw.rect(surface,PINK,bar,1)
    start=None
    if progress>=1:
        draw_text(surface,f"YOU GOT {dice_value} ATTEMPTS!",fonts["medium"],YELLOW,(275,285))
        start=pygame.Rect(175,303,200,30)
        draw_button(surface,"START CHALLENGE",start,mouse,fonts["small"],MINT)
    return start


def draw_game(surface,fonts,mouse,tick,game,input_text,message,message_color):
    draw_background(surface,tick)
    draw_panel(surface,pygame.Rect(10,12,530,336),fill=(17,20,52),border=PURPLE,accent=PINK)
    draw_text(surface,"GAME IN PROGRESS",fonts["large"],CREAM,(275,39))
    draw_text(surface,"FIND THE SECRET NUMBER  //  1—100",fonts["small"],CYAN,(275,68))

    # Two-column layout. Every element stays inside the 550px logical canvas.
    left=pygame.Rect(22,91,145,239)
    right=pygame.Rect(180,91,348,239)
    draw_panel(surface,left,fill=(28,28,70),border=PURPLE,accent=PINK)
    draw_panel(surface,right,fill=(24,27,66),border=CYAN,accent=MINT)

    remaining=game.attempts-game.used_attempts
    draw_fit(surface,"ATTEMPTS LEFT",fonts["small"],CREAM,(left.centerx,119),left.width-12)
    draw_text(surface,str(remaining),fonts["large"],YELLOW,(left.centerx,157),True)
    draw_fit(surface,f"ATTEMPTS USED  {game.used_attempts}/{game.attempts}",fonts["small"],CYAN,(left.centerx,192),left.width-12)
    draw_text(surface,"YOUR GUESSES",fonts["small"],PINK,(left.centerx,229))
    guesses=", ".join(map(str,game.guessed_numbers[-5:])) or "NONE YET"
    for i,line in enumerate(wrap_text(guesses,fonts["small"],123)[:3]):
        draw_text(surface,line,fonts["small"],CREAM,(left.centerx,258+i*20))

    cx=354
    draw_text(surface,"ENTER YOUR GUESS",fonts["medium"],CREAM,(cx,119))
    field=pygame.Rect(198,141,312,42)
    pygame.draw.rect(surface,(250,247,255),field)
    pygame.draw.rect(surface,PURPLE,field,3)
    shown=input_text if input_text else "TYPE A NUMBER  (1—100)"
    draw_fit(surface,shown,fonts["medium"] if input_text else fonts["small"],
             (40,31,78) if input_text else (91,88,127),field.center,field.width-18)

    submit=pygame.Rect(198,195,145,38)
    clear=pygame.Rect(355,195,155,38)
    draw_button(surface,"SUBMIT",submit,mouse,fonts["small"],MINT)
    draw_button(surface,"CLEAR",clear,mouse,fonts["small"],PINK)

    draw_text_left(surface,"ARCADE FEEDBACK",fonts["small"],CYAN,(198,246))
    feedback_lines=wrap_text(message,fonts["small"],310)
    for i,line in enumerate(feedback_lines[:2]):
        draw_text_left(surface,line,fonts["small"],message_color,(198,272+i*20))
    draw_fit(surface,"ENTER: SUBMIT   •   BACKSPACE: DELETE",fonts["tiny"],MUTED,(354,318),320)
    return submit,clear


def draw_trophy(surface, center, tick):
    """Draw a classic, clean golden trophy (no character or hand artwork)."""
    x, y = center
    bob = int(math.sin(tick * 3.2) * 2)
    y += bob

    gold = (244, 181, 48)
    light = (255, 224, 112)
    highlight = (255, 244, 190)
    shade = (171, 105, 28)
    dark = (111, 69, 33)

    # Handles behind the cup.
    pygame.draw.arc(surface, shade, (x - 43, y - 27, 38, 42),
                    math.radians(85), math.radians(280), 7)
    pygame.draw.arc(surface, light, (x - 40, y - 25, 33, 38),
                    math.radians(85), math.radians(280), 5)
    pygame.draw.arc(surface, shade, (x + 5, y - 27, 38, 42),
                    math.radians(-100), math.radians(95), 7)
    pygame.draw.arc(surface, light, (x + 7, y - 25, 33, 38),
                    math.radians(-100), math.radians(95), 5)

    # Cup bowl with a gently tapered silhouette.
    bowl = [(x - 29, y - 34), (x + 29, y - 34),
            (x + 24, y - 4), (x + 14, y + 9),
            (x - 14, y + 9), (x - 24, y - 4)]
    pygame.draw.polygon(surface, dark, [(px + 2, py + 2) for px, py in bowl])
    pygame.draw.polygon(surface, gold, bowl)
    pygame.draw.polygon(surface, light,
                        [(x - 25, y - 30), (x - 7, y - 30),
                         (x - 11, y - 3), (x - 20, y - 5)])
    pygame.draw.line(surface, highlight, (x - 20, y - 26),
                     (x - 8, y - 26), 3)

    # Stem and wide weighted base.
    pygame.draw.rect(surface, shade, (x - 8, y + 7, 18, 19))
    pygame.draw.rect(surface, gold, (x - 10, y + 6, 18, 18))
    pygame.draw.rect(surface, light, (x - 7, y + 8, 4, 14))
    pygame.draw.ellipse(surface, dark, (x - 25, y + 21, 52, 13))
    pygame.draw.ellipse(surface, gold, (x - 26, y + 18, 52, 13))
    pygame.draw.ellipse(surface, light, (x - 18, y + 20, 36, 4))


def draw_firework(surface, x, y, tick, phase, color):
    radius = 5 + int((math.sin(tick * 2 + phase) + 1) * 5)
    points = [(0, -radius), (radius, 0), (0, radius), (-radius, 0),
              (int(radius*.7), int(-radius*.7)), (int(-radius*.7), int(radius*.7))]
    for dx, dy in points:
        pygame.draw.rect(surface, color, (x+dx-1, y+dy-1, 3, 3))


def draw_victory_result(surface, fonts, mouse, tick, game):
    draw_background(surface, tick)
    panel = pygame.Rect(35, 14, 480, 332)
    draw_panel(surface, panel, fill=(18, 20, 53), border=YELLOW, accent=PINK)

    # Confetti and fireworks remain behind the clean trophy and result details.
    for i in range(34):
        x = (i * 53 + int(tick * (13 + i % 4))) % 550
        y = (i * 29 + int(tick * (22 + i % 5))) % 350
        color = (YELLOW, PINK, CYAN, MINT, ORANGE)[i % 5]
        pygame.draw.rect(surface, color, (x, y, 3, 5))
    draw_firework(surface, 83, 104, tick, 0.3, PINK)
    draw_firework(surface, 467, 108, tick, 1.7, CYAN)

    draw_text(surface, "YOU DID IT!", fonts["large"], YELLOW, (275, 48), True)
    draw_text(surface, "LEGENDARY! YOU CRACKED THE CODE!", fonts["small"], CYAN, (275, 76))
    draw_trophy(surface, (275, 132), tick)
    draw_text(surface, "★  ARCADE CHAMPION  ★", fonts["small"], PINK, (275, 180))

    # The victory screen intentionally reveals only the secret number.
    stats = pygame.Rect(105, 207, 340, 48)
    pygame.draw.rect(surface, (29, 29, 76), stats)
    pygame.draw.rect(surface, BORDER, stats, 1)
    draw_text(surface, f"SECRET NUMBER: {game.secret_number}",
              fonts["medium"], YELLOW, stats.center)

    retry = pygame.Rect(112, 300, 145, 32)
    home = pygame.Rect(293, 300, 145, 32)
    draw_button(surface, "PLAY AGAIN", retry, mouse, fonts["small"], MINT)
    draw_button(surface, "HOME", home, mouse, fonts["small"], PINK)
    return retry, home

def draw_result(surface,fonts,mouse,tick,game):
    if game.won:
        return draw_victory_result(surface, fonts, mouse, tick, game)

    draw_background(surface,tick)
    panel=pygame.Rect(65,24,420,312)
    draw_panel(surface,panel,fill=(18,20,53),border=PINK,accent=CYAN)
    draw_text(surface,"GAME OVER",fonts["large"],CREAM,(275,66),True)
    draw_text(surface,"THE NUMBER ESCAPED THIS TIME.",fonts["small"],CYAN,(275,98))
    draw_text(surface,f"SECRET NUMBER:  {game.secret_number}",fonts["medium"],YELLOW,(275,148))
    draw_text(surface,f"ATTEMPTS USED:  {game.used_attempts}",fonts["small"],MUTED,(275,185))
    guesses=", ".join(map(str,game.guessed_numbers))
    draw_text(surface,"GUESSES MADE",fonts["small"],PINK,(275,218))
    for i,line in enumerate(wrap_text(guesses,fonts["small"],350)[:2]):
        draw_text(surface,line,fonts["small"],CREAM,(275,244+i*18))
    retry=pygame.Rect(125,291,140,32)
    home=pygame.Rect(285,291,140,32)
    draw_button(surface,"PLAY AGAIN",retry,mouse,fonts["small"],MINT)
    draw_button(surface,"HOME",home,mouse,fonts["small"],PINK)
    return retry,home
