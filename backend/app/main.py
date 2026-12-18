
from uuid import uuid4

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(title="Guildbound Multiplayer Server")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "https://guild-bound.vercel.app",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ConnectionManager:
    def __init__(self):
        self.rooms: dict[str, dict[str, WebSocket]] = {}

    async def connect(self, room_id: str, websocket: WebSocket):
        await websocket.accept()

        guest_id = f"Guest-{uuid4().hex[:8]}"
        room = self.rooms.setdefault(room_id, {})
        room[guest_id] = websocket

        await self.broadcast(
            room_id,
            {
                "type": "player_joined",
                "guest_id": guest_id,
                "online_count": len(room),
            },
        )

        return guest_id

    def disconnect(self, room_id: str, guest_id: str):
        room = self.rooms.get(room_id)

        if not room:
            return

        room.pop(guest_id, None)

        if not room:
            self.rooms.pop(room_id, None)

    async def broadcast(self, room_id: str, message: dict):
        room = self.rooms.get(room_id, {})

        disconnected = []

        for guest_id, connection in list(room.items()):
            try:
                await connection.send_json(message)
            except Exception:
                disconnected.append(guest_id)

        for guest_id in disconnected:
            self.disconnect(room_id, guest_id)


manager = ConnectionManager()


@app.get("/")
async def root():
    return {
        "message": "Guildbound Multiplayer Server is running!"
    }


@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.websocket("/ws/{room_id}")
async def multiplayer(websocket: WebSocket, room_id: str):
    guest_id = await manager.connect(room_id, websocket)

    try:
        await websocket.send_json({
            "type": "welcome",
            "guest_id": guest_id,
            "room_id": room_id,
        })

        while True:
            data = await websocket.receive_json()

            await manager.broadcast(
                room_id,
                {
                    "type": "player_update",
                    "guest_id": guest_id,
                    "data": data,
                },
            )

    except WebSocketDisconnect:
        manager.disconnect(room_id, guest_id)

        await manager.broadcast(
            room_id,
            {
                "type": "player_left",
                "guest_id": guest_id,
                "online_count": len(manager.rooms.get(room_id, {})),
            },
        )
