from typing import Dict, Callable, Any
import logging

logger = logging.getLogger(__name__)


class MCPClient:
    def __init__(self):
        self.tools: Dict[str, Callable] = {}
    
    def register_tool(self, name: str, func: Callable):
        self.tools[name] = func
        logger.info(f"Registered tool: {name}")
    
    async def call_tool(self, name: str, **kwargs) -> Any:
        if name not in self.tools:
            raise ValueError(f"Tool '{name}' not found")
        
        tool = self.tools[name]
        result = await tool(**kwargs) if asyncio.iscoroutinefunction(tool) else tool(**kwargs)
        return result


import asyncio
mcp = MCPClient()

