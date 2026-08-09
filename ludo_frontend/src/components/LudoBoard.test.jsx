import { render, screen } from '@testing-library/react';
import LudoBoard from './LudoBoard';
import { describe, it, expect } from 'vitest';

describe('LudoBoard', () => {
    const mockGameState = {
        turn: 'red',
        has_rolled: false,
        dice_value: null,
        players: {
            red: { tokens: [-1, -1, -1, -1] },
            green: { tokens: [-1, -1, -1, -1] },
            blue: { tokens: [-1, -1, -1, -1] },
            yellow: { tokens: [-1, -1, -1, -1] }
        },
        messages: []
    };

    it('renders the board bases and controls correctly', () => {
        render(<LudoBoard
            gameState={mockGameState}
            playerColor="red"
            onRollDice={() => {}}
            onMoveToken={() => {}}
        />);

        expect(screen.getByText(/Red Base/i)).toBeInTheDocument();
        expect(screen.getByText(/Controls/i)).toBeInTheDocument();
        expect(screen.getByRole('button', { name: /Roll Dice/i })).toBeInTheDocument();
    });
});
