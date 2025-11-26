from openai import OpenAI
from typing import List, Dict
from app.core.config import settings
from app.agents.mcp_client import mcp
from app.agents.tools.postgres_tool import query_recent_messages
from app.agents.tools.http_tool import get_placeholder_data
import logging
import json

logger = logging.getLogger(__name__)

mcp.register_tool("query_messages", query_recent_messages)
mcp.register_tool("get_external_data", get_placeholder_data)


class Agent:
    def __init__(self):
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
        self.system_prompt = """You are a helpful AI assistant with access to tools.
You can query the database for recent messages and call external APIs when needed.
Be concise and helpful."""
    
    def build_messages(self, history: List[Dict], user_message: str) -> List[Dict]:
        messages = [{"role": "system", "content": self.system_prompt}]
        
        for msg in history[-10:]:
            messages.append({
                "role": msg["role"],
                "content": msg["content"]
            })
        
        messages.append({"role": "user", "content": user_message})
        return messages
    
    def parse_tool_call(self, content: str) -> tuple[str, Dict]:
        """Simple tool call parsing - extend for production."""
        if "query_messages" in content.lower():
            return "query_messages", {}
        if "get_external_data" in content.lower():
            return "get_external_data", {}
        return None, {}
    
    async def generate_response(self, history: List[Dict], user_message: str) -> str:
        messages = self.build_messages(history, user_message)
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=messages,
                temperature=0.7,
                max_tokens=500
            )
            
            reply = response.choices[0].message.content
            
            tool_name, tool_params = self.parse_tool_call(reply)
            if tool_name:
                try:
                    tool_result = await mcp.call_tool(tool_name, **tool_params)
                    
                    followup_messages = messages + [
                        {"role": "assistant", "content": reply},
                        {"role": "user", "content": f"Tool result: {json.dumps(tool_result)}"}
                    ]
                    
                    followup_response = self.client.chat.completions.create(
                        model="gpt-3.5-turbo",
                        messages=followup_messages,
                        temperature=0.7,
                        max_tokens=500
                    )
                    
                    return followup_response.choices[0].message.content
                except Exception as e:
                    logger.error(f"Tool execution failed: {e}")
            
            return reply
            
        except Exception as e:
            logger.error(f"LLM call failed: {e}")
            return "I apologize, but I encountered an error processing your request."


agent = Agent()

