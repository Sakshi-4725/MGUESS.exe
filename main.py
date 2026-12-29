import sys
import random
import os
import pygame

from settings import *
from game_logic import NumberGuessingGame
from screens import (
    draw_menu, draw_instructions, draw_rolling, draw_game, draw_result
)


def to_logical(pos, window_size):
    """Map window coordinates into the fixed logical canvas, accounting for letterboxing."""
    scale = min(window_size[0] / LOGICAL_WIDTH, window_size[1] / LOGICAL_HEIGHT)
    rendered = (int(LOGICAL_WIDTH * scale), int(LOGICAL_HEIGHT * scale))
    offset = ((window_size[0] - rendered[0]) // 2,
              (window_size[1] - rendered[1]) // 2)
    x = int((pos[0] - offset[0]) / scale)
    y = int((pos[1] - offset[1]) / scale)
    return x, y


def main():
    pygame.init()
    window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.RESIZABLE)
    pygame.display.set_caption(TITLE)
    canvas = pygame.Surface((LOGICAL_WIDTH, LOGICAL_HEIGHT))
    clock = pygame.time.Clock()
    fonts = make_fonts()

    # Play one short applause sound when a victory is reached.
    # Audio is optional: the game still works if no audio device is available.
    applause_sound = None
    try:
        if not pygame.mixer.get_init():
            pygame.mixer.init()
        applause_path = os.path.join(os.path.dirname(__file__),
                                     "assets", "sounds", "applause.wav")
        applause_sound = pygame.mixer.Sound(applause_path)
        applause_sound.set_volume(0.72)
    except (pygame.error, OSError):
        applause_sound = None

    MENU, INSTRUCTIONS, ROLLING, PLAYING, RESULT = range(5)
    state = MENU
    game = None
    running = True
    tick = 0.0
    roll_elapsed = 0.0
    roll_duration = 1.8
    dice_value = 2
    input_text = ""
    message = "YOUR MISSION BEGINS HERE."
    message_color = PLUM
    last_roll_step = -1

    while running:
        dt = min(clock.tick(FPS) / 1000.0, 0.05)
        tick += dt
        window_size = window.get_size()
        logical_mouse = to_logical(pygame.mouse.get_pos(), window_size)

        if state == MENU:
            buttons = draw_menu(canvas, fonts, logical_mouse, tick)
        elif state == INSTRUCTIONS:
            back = draw_instructions(canvas, fonts, logical_mouse, tick)
        elif state == ROLLING:
            roll_elapsed += dt
            progress = min(1.0, roll_elapsed / roll_duration)
            step = int(roll_elapsed * 13)
            if step != last_roll_step and progress < 1:
                dice_value = random.randint(2, 6)
                last_roll_step = step
            if progress >= 1 and game:
                dice_value = game.attempts
            start_button = draw_rolling(canvas, fonts, logical_mouse, tick,
                                        dice_value, progress)
        elif state == PLAYING:
            submit_button, clear_button = draw_game(
                canvas, fonts, logical_mouse, tick, game,
                input_text, message, message_color
            )
        elif state == RESULT:
            retry_button, home_button = draw_result(canvas, fonts,
                                                    logical_mouse, tick, game)

        window.fill((5, 6, 22))
        scale = min(window_size[0] / LOGICAL_WIDTH, window_size[1] / LOGICAL_HEIGHT)
        rendered_size = (max(1, int(LOGICAL_WIDTH * scale)),
                         max(1, int(LOGICAL_HEIGHT * scale)))
        scaled = pygame.transform.smoothscale(canvas, rendered_size)
        offset = ((window_size[0] - rendered_size[0]) // 2,
                  (window_size[1] - rendered_size[1]) // 2)
        window.blit(scaled, offset)
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.VIDEORESIZE:
                window = pygame.display.set_mode(event.size, pygame.RESIZABLE)

            elif event.type == pygame.KEYDOWN:
                if state == MENU and event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    game = NumberGuessingGame()
                    roll_elapsed = 0.0
                    dice_value = 2
                    last_roll_step = -1
                    input_text = ""
                    state = ROLLING
                elif state == INSTRUCTIONS and event.key in (pygame.K_ESCAPE, pygame.K_BACKSPACE):
                    state = MENU
                elif state == PLAYING:
                    if event.key == pygame.K_RETURN:
                        status, feedback = game.check_guess(input_text)
                        if status in ("invalid", "range", "repeat"):
                            message, message_color = feedback, DANGER
                        else:
                            message = feedback
                            message_color = MINT if status == "won" else PLUM
                            if status in ("won", "lost"):
                                if status == "won" and applause_sound:
                                    applause_sound.play()
                                state = RESULT
                        if status not in ("invalid", "range", "repeat"):
                            input_text = ""
                    elif event.key == pygame.K_BACKSPACE:
                        input_text = input_text[:-1]
                    elif event.unicode.isdigit() and len(input_text) < 3:
                        input_text += event.unicode
                elif state == RESULT and event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    game = NumberGuessingGame()
                    roll_elapsed = 0.0
                    dice_value = 2
                    last_roll_step = -1
                    input_text = ""
                    state = ROLLING

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                pos = to_logical(event.pos, window.get_size())
                if state == MENU:
                    start, how, exit_btn = buttons
                    if start.collidepoint(pos):
                        game = NumberGuessingGame()
                        roll_elapsed = 0.0
                        dice_value = 2
                        last_roll_step = -1
                        input_text = ""
                        state = ROLLING
                    elif how.collidepoint(pos):
                        state = INSTRUCTIONS
                    elif exit_btn.collidepoint(pos):
                        running = False
                elif state == INSTRUCTIONS and back.collidepoint(pos):
                    state = MENU
                elif state == ROLLING and start_button and start_button.collidepoint(pos):
                    state = PLAYING
                    message = f"YOU HAVE {game.attempts} ATTEMPTS. GOOD LUCK!"
                    message_color = MINT
                elif state == PLAYING:
                    if submit_button.collidepoint(pos):
                        status, feedback = game.check_guess(input_text)
                        if status in ("invalid", "range", "repeat"):
                            message, message_color = feedback, DANGER
                        else:
                            message = feedback
                            message_color = MINT if status == "won" else PLUM
                            if status in ("won", "lost"):
                                if status == "won" and applause_sound:
                                    applause_sound.play()
                                state = RESULT
                        if status not in ("invalid", "range", "repeat"):
                            input_text = ""
                    elif clear_button.collidepoint(pos):
                        input_text = ""
                elif state == RESULT:
                    if retry_button.collidepoint(pos):
                        game = NumberGuessingGame()
                        roll_elapsed = 0.0
                        dice_value = 2
                        last_roll_step = -1
                        input_text = ""
                        state = ROLLING
                    elif home_button.collidepoint(pos):
                        state = MENU

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
