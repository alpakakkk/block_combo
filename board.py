# board.py

import pygame

from settings import (
    BOARD_SIZE,
    CELL_SIZE,
    CELL_GAP,
    BOARD_X,
    BOARD_Y,
    BOARD_PIXEL_SIZE,
    BOARD_BG_COLOR,
    EMPTY_CELL_COLOR,
    WHITE,
    GREEN,
    RED,
)


class Board:
    def __init__(self):
        self.grid = self.create_empty_grid()

    def create_empty_grid(self):
        return [[None for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]

    def reset(self):
        self.grid = self.create_empty_grid()

    def can_place(self, shape, start_row, start_col):
        return Board.can_place_on_grid(self.grid, shape, start_row, start_col)

    def place_piece(self, piece, start_row, start_col):
        if not self.can_place(piece.shape, start_row, start_col):
            return 0

        for r in range(len(piece.shape)):
            for c in range(len(piece.shape[r])):
                if piece.shape[r][c] == 1:
                    self.grid[start_row + r][start_col + c] = piece.color

        lines_cleared = self.clear_completed_lines()
        return lines_cleared

    def clear_completed_lines(self):
        rows_to_clear = []
        cols_to_clear = []

        for row in range(BOARD_SIZE):
            if all(self.grid[row][col] is not None for col in range(BOARD_SIZE)):
                rows_to_clear.append(row)

        for col in range(BOARD_SIZE):
            if all(self.grid[row][col] is not None for row in range(BOARD_SIZE)):
                cols_to_clear.append(col)

        for row in rows_to_clear:
            for col in range(BOARD_SIZE):
                self.grid[row][col] = None

        for col in cols_to_clear:
            for row in range(BOARD_SIZE):
                self.grid[row][col] = None

        return len(rows_to_clear) + len(cols_to_clear)

    def can_fit_anywhere(self, shape):
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                if self.can_place(shape, row, col):
                    return True

        return False

    def get_cell_from_mouse(self, mouse_pos):
        mouse_x, mouse_y = mouse_pos

        if not (
            BOARD_X <= mouse_x <= BOARD_X + BOARD_PIXEL_SIZE
            and BOARD_Y <= mouse_y <= BOARD_Y + BOARD_PIXEL_SIZE
        ):
            return None

        local_x = mouse_x - BOARD_X
        local_y = mouse_y - BOARD_Y

        cell_full_size = CELL_SIZE + CELL_GAP

        col = local_x // cell_full_size
        row = local_y // cell_full_size

        if row < 0 or row >= BOARD_SIZE or col < 0 or col >= BOARD_SIZE:
            return None

        return int(row), int(col)

    def draw(self, screen, selected_shape=None, preview_cell=None):
        board_rect = pygame.Rect(
            BOARD_X - 10,
            BOARD_Y - 10,
            BOARD_PIXEL_SIZE + 20,
            BOARD_PIXEL_SIZE + 20,
        )
        pygame.draw.rect(screen, BOARD_BG_COLOR, board_rect, border_radius=18)

        preview_cells = []
        preview_is_valid = False

        if selected_shape is not None and preview_cell is not None:
            preview_row, preview_col = preview_cell
            preview_is_valid = self.can_place(selected_shape, preview_row, preview_col)

            for r in range(len(selected_shape)):
                for c in range(len(selected_shape[r])):
                    if selected_shape[r][c] == 1:
                        preview_cells.append((preview_row + r, preview_col + c))

        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                x = BOARD_X + col * (CELL_SIZE + CELL_GAP)
                y = BOARD_Y + row * (CELL_SIZE + CELL_GAP)

                cell_rect = pygame.Rect(x, y, CELL_SIZE, CELL_SIZE)

                color = self.grid[row][col] if self.grid[row][col] is not None else EMPTY_CELL_COLOR

                pygame.draw.rect(screen, color, cell_rect, border_radius=10)

                if (row, col) in preview_cells:
                    border_color = GREEN if preview_is_valid else RED
                    pygame.draw.rect(screen, border_color, cell_rect, width=4, border_radius=10)

                pygame.draw.rect(screen, WHITE, cell_rect, width=1, border_radius=10)

    @staticmethod
    def can_place_on_grid(grid, shape, start_row, start_col):
        for r in range(len(shape)):
            for c in range(len(shape[r])):
                if shape[r][c] != 1:
                    continue

                board_row = start_row + r
                board_col = start_col + c

                if (
                    board_row < 0
                    or board_row >= BOARD_SIZE
                    or board_col < 0
                    or board_col >= BOARD_SIZE
                ):
                    return False

                if grid[board_row][board_col] is not None:
                    return False

        return True

    @staticmethod
    def can_fit_anywhere_on_grid(grid, shape):
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                if Board.can_place_on_grid(grid, shape, row, col):
                    return True

        return False

    @staticmethod
    def copy_grid(grid):
        return [row[:] for row in grid]

    @staticmethod
    def place_shape_on_grid(grid, shape, start_row, start_col, value=True):
        new_grid = Board.copy_grid(grid)

        for r in range(len(shape)):
            for c in range(len(shape[r])):
                if shape[r][c] == 1:
                    new_grid[start_row + r][start_col + c] = value

        return new_grid

    @staticmethod
    def clear_completed_lines_on_grid(grid):
        new_grid = Board.copy_grid(grid)

        rows_to_clear = []
        cols_to_clear = []

        for row in range(BOARD_SIZE):
            if all(new_grid[row][col] is not None for col in range(BOARD_SIZE)):
                rows_to_clear.append(row)

        for col in range(BOARD_SIZE):
            if all(new_grid[row][col] is not None for row in range(BOARD_SIZE)):
                cols_to_clear.append(col)

        for row in rows_to_clear:
            for col in range(BOARD_SIZE):
                new_grid[row][col] = None

        for col in cols_to_clear:
            for row in range(BOARD_SIZE):
                new_grid[row][col] = None

        return new_grid, len(rows_to_clear) + len(cols_to_clear)