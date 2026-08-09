import { useState, useEffect, useCallback } from 'react'
import useWebSocket, { ReadyState } from 'react-use-websocket'
import LudoBoard from './components/LudoBoard'
import './App.css'

function App() {
  const [roomCode, setRoomCode] = useState('testroom')
  const [playerName, setPlayerName] = useState('Player1')
  const [playerColor, setPlayerColor] = useState('red')
  const [hasJoined, setHasJoined] = useState(false)

  const [gameState, setGameState] = useState(null)

  const socketUrl = hasJoined ? `ws://localhost:8000/ws/game/${roomCode}/` : null;
  const { sendMessage, lastMessage, readyState } = useWebSocket(socketUrl, {
      onOpen: () => {
          sendMessage(JSON.stringify({
              action: 'join',
              name: playerName,
              color: playerColor
          }));
      },
      shouldReconnect: () => true,
  });

  useEffect(() => {
    if (lastMessage !== null) {
      try {
        const data = JSON.parse(lastMessage.data)
        if (data.state) {
            setGameState(data.state)
        }
      } catch(e) {
          console.error("Failed to parse message", e)
      }
    }
  }, [lastMessage]);

  const handleJoin = (e) => {
      e.preventDefault();
      setHasJoined(true);
  }

  const handleRollDice = useCallback(() => {
      if (readyState === ReadyState.OPEN) {
          sendMessage(JSON.stringify({
              action: 'roll_dice',
              color: playerColor
          }));
      }
  }, [readyState, sendMessage, playerColor]);

  const handleMoveToken = useCallback((tokenIdx) => {
      if (readyState === ReadyState.OPEN) {
          sendMessage(JSON.stringify({
              action: 'move_token',
              color: playerColor,
              token_idx: tokenIdx
          }));
      }
  }, [readyState, sendMessage, playerColor]);

  if (!hasJoined) {
      return (
          <div className="join-screen">
              <h1>Ludo Online</h1>
              <form onSubmit={handleJoin}>
                  <div>
                      <label>Room Code: </label>
                      <input value={roomCode} onChange={e => setRoomCode(e.target.value)} required />
                  </div>
                  <div>
                      <label>Your Name: </label>
                      <input value={playerName} onChange={e => setPlayerName(e.target.value)} required />
                  </div>
                  <div>
                      <label>Color: </label>
                      <select value={playerColor} onChange={e => setPlayerColor(e.target.value)}>
                          <option value="red">Red</option>
                          <option value="green">Green</option>
                          <option value="yellow">Yellow</option>
                          <option value="blue">Blue</option>
                      </select>
                  </div>
                  <button type="submit">Join Game</button>
              </form>
          </div>
      )
  }

  const connectionStatus = {
    [ReadyState.CONNECTING]: 'Connecting',
    [ReadyState.OPEN]: 'Open',
    [ReadyState.CLOSING]: 'Closing',
    [ReadyState.CLOSED]: 'Closed',
    [ReadyState.UNINSTANTIATED]: 'Uninstantiated',
  }[readyState];

  return (
    <div className="game-screen">
      <div className="header">
          <h2>Room: {roomCode}</h2>
          <p>WebSocket: {connectionStatus}</p>
          <p>Playing as: {playerName} ({playerColor})</p>
      </div>

      {gameState ? (
          <LudoBoard
            gameState={gameState}
            playerColor={playerColor}
            onRollDice={handleRollDice}
            onMoveToken={handleMoveToken}
          />
      ) : (
          <p>Waiting for game state...</p>
      )}
    </div>
  )
}

export default App
