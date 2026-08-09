import React from 'react';

function LudoBoard({ gameState, playerColor, onRollDice, onMoveToken }) {
    const isMyTurn = gameState.turn === playerColor;

    return (
        <div className="ludo-board-container" style={{ display: 'flex', gap: '2rem' }}>
            <div className="board-mockup" style={{
                width: '400px',
                height: '400px',
                border: '2px solid black',
                position: 'relative',
                display: 'grid',
                gridTemplateColumns: '1fr 1fr',
                gridTemplateRows: '1fr 1fr'
            }}>
                <div style={{ backgroundColor: '#ffcccc', border: '1px solid red', padding: '10px' }}>
                    <h4>Red Base</h4>
                    <p>Tokens: {gameState.players?.red?.tokens?.join(', ')}</p>
                </div>
                <div style={{ backgroundColor: '#ccffcc', border: '1px solid green', padding: '10px' }}>
                    <h4>Green Base</h4>
                    <p>Tokens: {gameState.players?.green?.tokens?.join(', ')}</p>
                </div>
                <div style={{ backgroundColor: '#ccccff', border: '1px solid blue', padding: '10px' }}>
                    <h4>Blue Base</h4>
                    <p>Tokens: {gameState.players?.blue?.tokens?.join(', ')}</p>
                </div>
                <div style={{ backgroundColor: '#ffffcc', border: '1px solid yellow', padding: '10px' }}>
                    <h4>Yellow Base</h4>
                    <p>Tokens: {gameState.players?.yellow?.tokens?.join(', ')}</p>
                </div>
            </div>

            <div className="controls">
                <h3>Controls</h3>
                <p>Current Turn: <strong>{gameState.turn}</strong></p>

                {gameState.winner ? (
                    <h2>{gameState.winner} HAS WON!</h2>
                ) : (
                    <>
                        <button
                            onClick={onRollDice}
                            disabled={!isMyTurn || gameState.has_rolled}
                        >
                            Roll Dice
                        </button>

                        {gameState.dice_value && (
                            <p>Rolled: <strong>{gameState.dice_value}</strong></p>
                        )}

                        <div className="token-actions" style={{ marginTop: '1rem' }}>
                            <h4>Move Token</h4>
                            {[0, 1, 2, 3].map(idx => (
                                <button
                                    key={idx}
                                    onClick={() => onMoveToken(idx)}
                                    disabled={!isMyTurn || !gameState.has_rolled}
                                    style={{ marginRight: '5px' }}
                                >
                                    Token {idx + 1}
                                </button>
                            ))}
                        </div>
                    </>
                )}

                <div className="messages" style={{ marginTop: '2rem', height: '150px', overflowY: 'auto', border: '1px solid #ccc', padding: '10px' }}>
                    <h4>Game Logs</h4>
                    {gameState.messages && gameState.messages.map((msg, i) => (
                        <div key={i}>{msg}</div>
                    ))}
                </div>
            </div>
        </div>
    );
}

export default LudoBoard;
