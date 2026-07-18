"""Authentication manager for Deriv API."""
import logging
from typing import Optional
from src.config.config import APIConfig
from src.errors.exceptions import AuthenticationError

logger = logging.getLogger(__name__)


class AuthManager:
    """Manages authentication with Deriv API."""
    
    def __init__(self, config: APIConfig):
        """Initialize authentication manager.
        
        Args:
            config: API configuration
        """
        self.config = config
        self.api_token = config.api_token
        self.is_authenticated = False
        
    def authenticate(self) -> bool:
        """Authenticate with Deriv API.
        
        Returns:
            True if authentication successful
            
        Raises:
            AuthenticationError: If authentication fails
        """
        if not self.api_token:
            raise AuthenticationError("API token not provided")
        
        try:
            # Token validation can be done via WebSocket connection
            # For now, just verify token is not empty
            if len(self.api_token) > 0:
                self.is_authenticated = True
                logger.info("Authentication successful")
                return True
            else:
                raise AuthenticationError("Invalid API token")
        except Exception as e:
            logger.error(f"Authentication failed: {e}")
            raise AuthenticationError(f"Authentication error: {e}")
    
    def get_auth_header(self) -> dict:
        """Get authentication header for API requests.
        
        Returns:
            Dictionary with authorization header
        """
        if not self.is_authenticated:
            raise AuthenticationError("Not authenticated")
        
        return {"Authorization": f"Bearer {self.api_token}"}
    
    def get_token(self) -> str:
        """Get API token.
        
        Returns:
            API token
        """
        if not self.is_authenticated:
            raise AuthenticationError("Not authenticated")
        
        return self.api_token
    
    def is_valid(self) -> bool:
        """Check if authentication is valid.
        
        Returns:
            True if authenticated
        """
        return self.is_authenticated
