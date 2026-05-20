# game.py

import random
import pygame

from board import Board
from figures import create_random_piece, create_piece_by_name
from settings import (
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    BOARD_SIZE,
    COMBO_STEP,
    PANEL_COLOR,
    BACKGROUND_COLOR,
    WHITE,
    GRAY,
    GREEN,
    RED,
    YELLOW,
    BLUE,
    TEXT_COLOR,
    PIECE_SLOT_X,
    PIECE_SLOT_Y,
    PIECE_SLOT_WIDTH,
    PIECE_SLOT_HEIGHT,
    PIECE_SLOT_GAP,
    MINI_CELL_SIZE,
    MINI_CELL_GAP,
)


class Game:
    def __init__(self, screen):
        self.screen = screen
        self.running = True
        self.fullscreen = False

        self.font_big = pygame.font.SysFont("arial", 52, bold=True)
        self.font_medium = pygame.font.SysFont("arial", 30, bold=True)
        self.font_small = pygame.font.SysFont("arial", 22)
        self.font_tiny = pygame.font.SysFont("arial", 18)

        self.board = Board()

        self.state = "menu"
        self.mode = "classic"
        self.moves_left = None

        self.mode_buttons = {
            "classic": pygame.Rect(370, 340, 360, 65),
            "combo_survival": pygame.Rect(370, 425, 360, 65),
           "limited_moves": pygame.Rect(370, 510, 360, 65),
        }

        self.score = 0
        self.combo = 0
        self.moves_without_line = 0

        self.score = 0
        self.combo = 0
        self.moves_without_line = 0

        self.active_pieces = []
        self.selected_piece_index = None

        self.status_text = "Press ENTER to start"

        self.start_button_rect = pygame.Rect(390, 430, 320, 70)
        self.restart_button_rect = pygame.Rect(780, 560, 240, 58)

    def start_game_mode(self, mode):
        self.board.reset()
        self.score = 0
        self.combo = 0
        self.moves_without_line = 0
        self.selected_piece_index = None
        self.state = "playing"
        self.mode = mode

        if self.mode == "limited_moves":
            self.moves_left = 50
        else:
            self.moves_left = None

        if self.mode == "classic":
            self.status_text = "Classic Mode: clear lines and build combo."
        elif self.mode == "combo_survival":
            self.status_text = "Combo Survival: clear a line within 3 moves or lose."
        elif self.mode == "limited_moves":
            self.status_text = "Limited Moves: score as much as possible in 50 moves."

        self.active_pieces = self.generate_smart_pieces()

        if self.active_pieces is None:
            self.active_pieces = [
                create_piece_by_name("horizontal 5"),
                create_piece_by_name("horizontal 3"),
                create_piece_by_name("1 block"),
            ]

    def start_classic_mode(self):
        self.start_game_mode("classic")

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.KEYDOWN:
                self.handle_keydown(event)

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                self.handle_mouse_click(event.pos)

    def handle_keydown(self, event):
        if event.key == pygame.K_n:
            self.toggle_fullscreen()
            return

        if self.state == "menu":
            if event.key == pygame.K_RETURN or event.key == pygame.K_1:
                self.start_game_mode("classic")

            elif event.key == pygame.K_2:
                self.start_game_mode("combo_survival")

            elif event.key == pygame.K_3:
                self.start_game_mode("limited_moves")

        elif self.state == "playing":
            if event.key == pygame.K_r:
                self.start_game_mode(self.mode)

            if event.key == pygame.K_ESCAPE:
                self.state = "menu"

        elif self.state == "game_over":
            if event.key == pygame.K_r:
                self.start_game_mode(self.mode)

            if event.key == pygame.K_ESCAPE:
                self.state = "menu"

    def handle_mouse_click(self, mouse_pos):
        if self.state == "menu":
            for mode, button_rect in self.mode_buttons.items():
                if button_rect.collidepoint(mouse_pos):
                    self.start_game_mode(mode)
                    return

        elif self.state == "playing":
            clicked_piece_index = self.get_clicked_piece_index(mouse_pos)

            if clicked_piece_index is not None:
                self.select_piece(clicked_piece_index)
                return

            clicked_cell = self.board.get_cell_from_mouse(mouse_pos)

            if clicked_cell is not None and self.selected_piece_index is not None:
                row, col = clicked_cell
                self.try_place_selected_piece(row, col)

        elif self.state == "game_over":
            if self.restart_button_rect.collidepoint(mouse_pos):
                self.start_game_mode(self.mode)

    def select_piece(self, piece_index):
        if self.active_pieces[piece_index] is None:
            return

        self.selected_piece_index = piece_index
        self.status_text = "Now click a cell on the board."

    def get_clicked_piece_index(self, mouse_pos):
        for index in range(3):
            slot_rect = self.get_piece_slot_rect(index)

            if slot_rect.collidepoint(mouse_pos):
                if self.active_pieces[index] is not None:
                    return index

        return None

    def try_place_selected_piece(self, row, col):
        piece = self.active_pieces[self.selected_piece_index]

        if piece is None:
            return

        if not self.board.can_place(piece.shape, row, col):
            self.status_text = "You cannot place this piece here."
            return

        lines_cleared = self.board.place_piece(piece, row, col)

        if lines_cleared > 0:
            base_line_points = self.get_line_points()
            self.combo += 1
            self.moves_without_line = 0

            line_score = base_line_points * lines_cleared
            combo_bonus = self.combo * COMBO_STEP * lines_cleared
            earned = line_score + combo_bonus

            self.score += earned

            self.status_text = (
                f"Lines cleared: {lines_cleared}. "
                f"+{earned} points. Combo x{self.combo}!"
            )

        else:
            self.moves_without_line += 1

            if self.moves_without_line >= 3:
                if self.mode == "combo_survival":
                    self.status_text = "Combo Survival failed: 3 moves without clearing a line."
                else:
                    self.combo = 0
                    self.status_text = "3 moves without clearing a line. Combo reset."
            else:
                moves_left = 3 - self.moves_without_line
                self.status_text = f"No line cleared. {moves_left} moves before combo reset."

        self.active_pieces[self.selected_piece_index] = None
        self.selected_piece_index = None

        if self.mode == "limited_moves":
            self.moves_left -= 1

        if self.mode == "combo_survival" and self.moves_without_line >= 3:
            self.show_game_over("Combo Survival: you did not clear a line in 3 moves.")
            return

        if self.mode == "limited_moves" and self.moves_left <= 0:
            self.show_game_over("Limited Moves: no moves left.")
            return

        if all(piece is None for piece in self.active_pieces):
            new_pieces = self.generate_smart_pieces()

            if new_pieces is None:
                self.show_game_over("No smart trio can be generated.")
                return

            self.active_pieces = new_pieces
            self.status_text = "New 3 pieces generated."

        self.check_game_over()

    def check_game_over(self):
        remaining_pieces = [piece for piece in self.active_pieces if piece is not None]

        if not remaining_pieces:
            return

        can_make_move = any(
            self.board.can_fit_anywhere(piece.shape)
            for piece in remaining_pieces
        )

        if not can_make_move:
            self.show_game_over("No available moves.")

    def show_game_over(self, reason):
        self.state = "game_over"
        self.status_text = reason

    def get_line_points(self):
        if self.score < 1000:
            return 5

        if self.score < 10000:
            return 15

        if self.score < 100000:
            return 25

        return 25 + max(0, self.score // 100000 - 1) * 10

    def generate_smart_pieces(self):
        trio = self.generate_line_clear_trio()

        if trio is not None:
            random.shuffle(trio)
            return trio

        return None

    def generate_line_clear_trio(self):
        candidates = []

        for row in range(BOARD_SIZE):
            pieces = self.get_pieces_to_complete_row(row)

            if pieces is not None and 1 <= len(pieces) <= 3:
                candidates.append(("row", row, pieces))

        for col in range(BOARD_SIZE):
            pieces = self.get_pieces_to_complete_col(col)

            if pieces is not None and 1 <= len(pieces) <= 3:
                candidates.append(("col", col, pieces))

        if not candidates:
            return None

        random.shuffle(candidates)

        for line_type, line_index, pieces_info in candidates:
            simulated_grid = Board.copy_grid(self.board.grid)

            for piece_name, row, col in pieces_info:
                piece = create_piece_by_name(piece_name)

                if not Board.can_place_on_grid(simulated_grid, piece.shape, row, col):
                    simulated_grid = None
                    break

                simulated_grid = Board.place_shape_on_grid(
                    simulated_grid,
                    piece.shape,
                    row,
                    col,
                    value=True,
                )

            if simulated_grid is None:
                continue

            simulated_grid, lines = Board.clear_completed_lines_on_grid(simulated_grid)

            if lines <= 0:
                continue

            result = [create_piece_by_name(piece_name) for piece_name, _, _ in pieces_info]

            while len(result) < 3:
                filler = self.get_random_fitting_piece(simulated_grid)

                if filler is None:
                    filler = create_piece_by_name("1 block")

                result.append(filler)

            return result

        return None

    def get_random_fitting_piece(self, grid):
        for _ in range(100):
            piece = create_random_piece()

            if Board.can_fit_anywhere_on_grid(grid, piece.shape):
                return piece

        return None

    def get_pieces_to_complete_row(self, row):
        segments = self.get_empty_segments_in_row(row)

        if not segments:
            return None

        result = []

        for start_col, length in segments:
            parts = self.split_horizontal_length(length)

            if parts is None:
                return None

            current_col = start_col

            for part in parts:
                piece_name = self.get_horizontal_piece_name(part)
                result.append((piece_name, row, current_col))
                current_col += part

        if len(result) > 3:
            return None

        return result

    def get_pieces_to_complete_col(self, col):
        segments = self.get_empty_segments_in_col(col)

        if not segments:
            return None

        result = []

        for start_row, length in segments:
            parts = self.split_vertical_length(length)

            if parts is None:
                return None

            current_row = start_row

            for part in parts:
                piece_name = self.get_vertical_piece_name(part)
                result.append((piece_name, current_row, col))
                current_row += part

        if len(result) > 3:
            return None

        return result

    def get_empty_segments_in_row(self, row):
        segments = []
        col = 0

        while col < BOARD_SIZE:
            if self.board.grid[row][col] is not None:
                col += 1
                continue

            start_col = col

            while col < BOARD_SIZE and self.board.grid[row][col] is None:
                col += 1

            length = col - start_col
            segments.append((start_col, length))

        return segments

    def get_empty_segments_in_col(self, col):
        segments = []
        row = 0

        while row < BOARD_SIZE:
            if self.board.grid[row][col] is not None:
                row += 1
                continue

            start_row = row

            while row < BOARD_SIZE and self.board.grid[row][col] is None:
                row += 1

            length = row - start_row
            segments.append((start_row, length))

        return segments

    def split_horizontal_length(self, length):
        if length == 1:
            return [1]
        if length == 2:
            return [2]
        if length == 3:
            return [3]
        if length == 4:
            return [4]
        if length == 5:
            return [5]
        if length == 6:
            return [5, 1]
        if length == 7:
            return [5, 2]
        if length == 8:
            return [5, 3]

        return None

    def split_vertical_length(self, length):
        if length == 1:
            return [1]
        if length == 2:
            return [1, 1]
        if length == 3:
            return [1, 1, 1]
        if length == 4:
            return [4]
        if length == 5:
            return [5]
        if length == 6:
            return [5, 1]
        if length == 7:
            return [5, 1, 1]
        if length == 8:
            return [4, 4]

        return None

    def get_horizontal_piece_name(self, length):
        if length == 1:
            return "1 block"

        return f"horizontal {length}"

    def get_vertical_piece_name(self, length):
        if length == 1:
            return "1 block"

        return f"vertical {length}"

    def update(self):
        pass

    def draw(self):
        self.screen.fill(BACKGROUND_COLOR)

        if self.state == "menu":
            self.draw_menu()

        elif self.state == "playing":
            self.draw_playing_screen()

        elif self.state == "game_over":
            self.draw_playing_screen()
            self.draw_game_over_overlay()

    def draw_menu(self):
        title = self.font_big.render("Block Combo", True, WHITE)
        subtitle = self.font_small.render(
            "Choose game mode",
            True,
            GRAY,
        )

        self.screen.blit(title, title.get_rect(center=(WINDOW_WIDTH // 2, 190)))
        self.screen.blit(subtitle, subtitle.get_rect(center=(WINDOW_WIDTH // 2, 255)))

        modes = [
            ("classic", "1. Classic Mode", "Normal game with score and combo."),
            ("combo_survival", "2. Combo Survival", "Clear a line within 3 moves or lose."),
            ("limited_moves", "3. Limited Moves", "You have only 50 moves."),
        ]

        mouse_pos = pygame.mouse.get_pos()

        for mode_key, title_text, description in modes:
            button_rect = self.mode_buttons[mode_key]

            if button_rect.collidepoint(mouse_pos):
                button_color = BLUE
                text_color = (8, 47, 73)
            else:
                button_color = PANEL_COLOR
                text_color = WHITE

            pygame.draw.rect(self.screen, button_color, button_rect, border_radius=18)
            pygame.draw.rect(self.screen, WHITE, button_rect, width=2, border_radius=18)

            mode_title = self.font_small.render(title_text, True, text_color)
            mode_desc = self.font_tiny.render(description, True, text_color)

            self.screen.blit(mode_title, (button_rect.x + 22, button_rect.y + 10))
            self.screen.blit(mode_desc, (button_rect.x + 22, button_rect.y + 38))

        hint = self.font_tiny.render(
            "Press 1, 2, 3 or click a mode. N = fullscreen.",
            True,
            GRAY,
        )
        self.screen.blit(hint, hint.get_rect(center=(WINDOW_WIDTH // 2, 620)))

    def draw_playing_screen(self):
        selected_shape = None
        preview_cell = None

        if self.selected_piece_index is not None:
            selected_piece = self.active_pieces[self.selected_piece_index]

            if selected_piece is not None:
                selected_shape = selected_piece.shape
                preview_cell = self.board.get_cell_from_mouse(pygame.mouse.get_pos())

        self.draw_top_panel()
        self.board.draw(self.screen, selected_shape, preview_cell)
        self.draw_side_panel()
        self.draw_pieces()

    def draw_top_panel(self):
        mode_names = {
            "classic": "Classic Mode",
            "combo_survival": "Combo Survival",
            "limited_moves": "Limited Moves",
        }

        title = self.font_medium.render(
            f"Block Combo - {mode_names[self.mode]}",
            True,
            WHITE,
        )
        self.screen.blit(title, (70, 35))

        score_text = self.font_small.render(f"Score: {self.score}", True, WHITE)
        combo_text = self.font_small.render(f"Combo: {self.combo}", True, YELLOW)
        line_text = self.font_small.render(
            f"Line points: {self.get_line_points()}",
            True,
            GREEN,
        )

        if self.mode == "limited_moves":
            extra_text = self.font_small.render(
                f"Moves left: {self.moves_left}",
                True,
                GRAY,
            )
        elif self.mode == "combo_survival":
            extra_text = self.font_small.render(
                f"Survival: {self.moves_without_line}/3",
                True,
                RED if self.moves_without_line >= 2 else GRAY,
            )
        else:
            extra_text = self.font_small.render(
                f"Moves without line: {self.moves_without_line}/3",
                True,
                GRAY,
            )

        self.screen.blit(score_text, (70, 85))
        self.screen.blit(combo_text, (250, 85))
        self.screen.blit(line_text, (420, 85))
        self.screen.blit(extra_text, (640, 85))

    def draw_side_panel(self):
        panel_rect = pygame.Rect(650, 140, 380, 500)
        pygame.draw.rect(self.screen, PANEL_COLOR, panel_rect, border_radius=24)

        title = self.font_medium.render("Rules", True, WHITE)
        self.screen.blit(title, (680, 170))

        rules = [
            "1. Choose one of 3 pieces.",
            "2. Place all 3 pieces.",
            "3. Full row or column disappears.",
            "4. New pieces appear after all 3.",
            "5. Combo resets after 3 empty moves.",
            "6. Press R to restart.",
            "7. Press ESC to menu.",
        ]

        y = 220

        for rule in rules:
            text = self.font_tiny.render(rule, True, GRAY)
            self.screen.blit(text, (680, y))
            y += 32

        status_title = self.font_small.render("Status:", True, WHITE)
        self.screen.blit(status_title, (680, 470))

        status_lines = self.wrap_text(self.status_text, 34)

        y = 510
        for line in status_lines:
            text = self.font_tiny.render(line, True, YELLOW)
            self.screen.blit(text, (680, y))
            y += 24

    def draw_pieces(self):
        label = self.font_medium.render("Your pieces", True, WHITE)
        self.screen.blit(label, (70, 635))

        for index in range(3):
            slot_rect = self.get_piece_slot_rect(index)

            color = (51, 65, 85)

            if self.selected_piece_index == index:
                color = (14, 116, 144)

            pygame.draw.rect(self.screen, color, slot_rect, border_radius=20)
            pygame.draw.rect(self.screen, WHITE, slot_rect, width=2, border_radius=20)

            piece = self.active_pieces[index]

            if piece is None:
                text = self.font_small.render("Placed", True, GRAY)
                self.screen.blit(text, text.get_rect(center=slot_rect.center))
            else:
                self.draw_piece_in_slot(piece, slot_rect)

    def get_piece_slot_rect(self, index):
        x = PIECE_SLOT_X + index * (PIECE_SLOT_WIDTH + PIECE_SLOT_GAP)
        y = PIECE_SLOT_Y

        return pygame.Rect(x, y, PIECE_SLOT_WIDTH, PIECE_SLOT_HEIGHT)

    def draw_piece_in_slot(self, piece, slot_rect):
        shape = piece.shape
        rows = len(shape)
        cols = len(shape[0])

        total_width = cols * MINI_CELL_SIZE + (cols - 1) * MINI_CELL_GAP
        total_height = rows * MINI_CELL_SIZE + (rows - 1) * MINI_CELL_GAP

        start_x = slot_rect.centerx - total_width // 2
        start_y = slot_rect.centery - total_height // 2

        for r in range(rows):
            for c in range(cols):
                if shape[r][c] == 0:
                    continue

                x = start_x + c * (MINI_CELL_SIZE + MINI_CELL_GAP)
                y = start_y + r * (MINI_CELL_SIZE + MINI_CELL_GAP)

                cell_rect = pygame.Rect(x, y, MINI_CELL_SIZE, MINI_CELL_SIZE)
                pygame.draw.rect(self.screen, piece.color, cell_rect, border_radius=7)
                pygame.draw.rect(self.screen, WHITE, cell_rect, width=1, border_radius=7)

    def draw_game_over_overlay(self):
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        overlay.fill((2, 6, 23, 210))
        self.screen.blit(overlay, (0, 0))

        card_rect = pygame.Rect(310, 230, 480, 350)
        pygame.draw.rect(self.screen, PANEL_COLOR, card_rect, border_radius=26)
        pygame.draw.rect(self.screen, WHITE, card_rect, width=2, border_radius=26)

        title = self.font_big.render("GAME OVER", True, RED)
        self.screen.blit(title, title.get_rect(center=(WINDOW_WIDTH // 2, 310)))

        score = self.font_medium.render(f"Final score: {self.score}", True, WHITE)
        self.screen.blit(score, score.get_rect(center=(WINDOW_WIDTH // 2, 380)))

        reason = self.font_tiny.render(self.status_text, True, GRAY)
        self.screen.blit(reason, reason.get_rect(center=(WINDOW_WIDTH // 2, 425)))

        pygame.draw.rect(self.screen, BLUE, self.restart_button_rect, border_radius=16)

        restart_text = self.font_small.render("Restart", True, (8, 47, 73))
        self.screen.blit(
            restart_text,
            restart_text.get_rect(center=self.restart_button_rect.center),
        )

        hint = self.font_tiny.render("Press R to restart or ESC to menu", True, GRAY)
        self.screen.blit(hint, hint.get_rect(center=(WINDOW_WIDTH // 2, 535)))

    def toggle_fullscreen(self):
        self.fullscreen = not self.fullscreen

        if self.fullscreen:
            self.screen = pygame.display.set_mode(
                (WINDOW_WIDTH, WINDOW_HEIGHT),
                pygame.FULLSCREEN | pygame.SCALED
            )
        else:
            self.screen = pygame.display.set_mode(
                (WINDOW_WIDTH, WINDOW_HEIGHT),
                pygame.SCALED
            )

    def wrap_text(self, text, max_chars):
        words = text.split()
        lines = []
        current_line = ""

        for word in words:
            if len(current_line + " " + word) <= max_chars:
                current_line += " " + word if current_line else word
            else:
                lines.append(current_line)
                current_line = word

        if current_line:
            lines.append(current_line)

        return lines