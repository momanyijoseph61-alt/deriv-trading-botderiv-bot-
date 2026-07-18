"""Deriv API WebSocket client."""
import asyncio
import json
import logging
from typing import Optional, Callable, Any, Dict
import websockets
from websockets.client import WebSocketClientProtocol

from src.config.config import APIConfig
from src.errors.exceptions import ConnectionError, APIError

logger = logging.getLogger(__name__)


class DerivWebSocketClient:
    """WebSocket client for Deriv API."""
    
    def __init__(self, config: APIConfig):
        """Initialize WebSocket client.
        
        Args:
            config: API configuration
        """
        self.config = config
        self.ws: Optional[WebSocketClientProtocol] = None
        self.is_connected = False
        self.message_handlers: Dict[str, Callable] = {}
        self.request_id_counter = 1
        
    async def connect(self) -> bool:
        """Connect to Deriv WebSocket API.
        
        Returns:
            True if connection successful
        """
        try:
            self.ws = await websockets.connect(
                self.config.api_endpoint,
                ssl=self.config.enable_ssl_verification,
                ping_interval=20,
                ping_timeout=10,
            )
            self.is_connected = True
            logger.info(f"Connected to {self.config.api_endpoint}")
            return True
        except Exception as e:
            logger.error(f"Connection failed: {e}")
            raise ConnectionError(f"Failed to connect to Deriv API: {e}")
    
    async def disconnect(self) -> None:
        """Disconnect from WebSocket."""
        if self.ws and self.is_connected:
            try:
                await self.ws.close()
                self.is_connected = False
                logger.info("Disconnected from WebSocket")
            except Exception as e:
                logger.error(f"Error during disconnect: {e}")
    
    async def send(self, message: Dict[str, Any]) -> int:
        """Send message to API.
        
        Args:
            message: Message dictionary
            
        Returns:
            Request ID
        """
        if not self.is_connected or not self.ws:
            raise ConnectionError("Not connected to WebSocket")
        
        request_id = self.request_id_counter
        self.request_id_counter += 1
        
        message["req_id"] = request_id
        
        try:
            await self.ws.send(json.dumps(message))
            logger.debug(f"Sent message: {message}")
            return request_id
        except Exception as e:
            logger.error(f"Error sending message: {e}")
            raise APIError(f"Failed to send message: {e}")
    
    async def receive(self) -> Optional[Dict[str, Any]]:
        """Receive message from API.
        
        Returns:
            Received message dictionary
        """
        if not self.is_connected or not self.ws:
            raise ConnectionError("Not connected to WebSocket")
        
        try:
            message = await self.ws.recv()
            data = json.loads(message)
            logger.debug(f"Received message: {data}")
            return data
        except Exception as e:
            logger.error(f"Error receiving message: {e}")
            self.is_connected = False
            raise ConnectionError(f"Connection lost: {e}")
    
    async def subscribe(self, stream_type: str, symbols: list = None) -> int:
        """Subscribe to market data stream.
        
        Args:
            stream_type: Type of stream (ticks, candles, etc.)
            symbols: List of symbols to subscribe
            
        Returns:
            Request ID
        """
        message = {
            "subscribe": 1,
            "stream_type": stream_type,
        }
        
        if symbols:
            message["symbols"] = symbols
        
        return await self.send(message)
    
    async def unsubscribe(self, stream_id: int) -> int:
        """Unsubscribe from stream.
        
        Args:
            stream_id: Stream ID to unsubscribe from
            
        Returns:
            Request ID
        """
        message = {
            "forget": stream_id
        }
        return await self.send(message)
    
    async def ping(self) -> int:
        """Send ping to keep connection alive.
        
        Returns:
            Request ID
        """
        message = {"ping": 1}
        return await self.send(message)
    
    def is_ready(self) -> bool:
        """Check if client is ready to send messages.
        
        Returns:
            True if connected
        """
        return self.is_connected and self.ws is not None
