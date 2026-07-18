"""WebSocket connection manager."""
import asyncio
import logging
from typing import Optional, Callable, Any
from src.api.deriv_client import DerivWebSocketClient
from src.api.auth import AuthManager
from src.config.config import APIConfig
from src.errors.exceptions import ConnectionError

logger = logging.getLogger(__name__)


class WebSocketManager:
    """Manages WebSocket connections with automatic reconnection."""
    
    def __init__(self, api_config: APIConfig, auth_manager: AuthManager):
        """Initialize WebSocket manager.
        
        Args:
            api_config: API configuration
            auth_manager: Authentication manager
        """
        self.api_config = api_config
        self.auth_manager = auth_manager
        self.client = DerivWebSocketClient(api_config)
        self.is_running = False
        self.reconnect_delay = 5
        self.max_reconnect_attempts = 10
        self.reconnect_attempts = 0
        self.message_callbacks: list[Callable] = []
        
    async def start(self) -> None:
        """Start WebSocket connection with automatic reconnection."""
        self.is_running = True
        
        while self.is_running:
            try:
                await self.client.connect()
                self.reconnect_attempts = 0
                logger.info("WebSocket connected")
                
                # Listen for messages
                await self._listen()
                
            except ConnectionError as e:
                self.reconnect_attempts += 1
                
                if self.reconnect_attempts >= self.max_reconnect_attempts:
                    logger.error(f"Max reconnection attempts reached: {e}")
                    raise
                
                logger.warning(
                    f"Connection lost. Reconnecting in {self.reconnect_delay}s "
                    f"(attempt {self.reconnect_attempts}/{self.max_reconnect_attempts})"
                )
                await asyncio.sleep(self.reconnect_delay)
            except Exception as e:
                logger.error(f"Unexpected error: {e}")
                await asyncio.sleep(self.reconnect_delay)
    
    async def _listen(self) -> None:
        """Listen for incoming messages."""
        while self.is_running and self.client.is_ready():
            try:
                message = await self.client.receive()
                
                if message:
                    await self._handle_message(message)
                    
            except ConnectionError:
                logger.warning("Connection lost during message listening")
                break
            except Exception as e:
                logger.error(f"Error listening to messages: {e}")
                await asyncio.sleep(1)
    
    async def _handle_message(self, message: dict) -> None:
        """Handle received message.
        
        Args:
            message: Message dictionary
        """
        for callback in self.message_callbacks:
            try:
                await callback(message)
            except Exception as e:
                logger.error(f"Error in message callback: {e}")
    
    def add_message_callback(self, callback: Callable) -> None:
        """Add message callback.
        
        Args:
            callback: Async callback function
        """
        self.message_callbacks.append(callback)
    
    async def send_message(self, message: dict) -> int:
        """Send message via WebSocket.
        
        Args:
            message: Message dictionary
            
        Returns:
            Request ID
        """
        if not self.client.is_ready():
            raise ConnectionError("WebSocket not ready")
        
        return await self.client.send(message)
    
    async def stop(self) -> None:
        """Stop WebSocket connection."""
        self.is_running = False
        await self.client.disconnect()
        logger.info("WebSocket stopped")
