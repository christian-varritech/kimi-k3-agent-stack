"""
Drop-in AI agent implementation using Kimi K3 or Claude.

Usage:
    from agent import Agent
    agent = Agent()
    response = agent.chat("Explain quantum entanglement")
"""

import os
from openai import OpenAI
from anthropic import Anthropic
from config import get_provider_config, PROVIDER


class Agent:
    """Provider-agnostic AI agent."""
    
    def __init__(self, system_prompt: str = None):
        self.config = get_provider_config()
        self.system_prompt = system_prompt or "You are a helpful AI assistant."
        
        if self.config["name"] == "kimi":
            # Kimi uses OpenAI-compatible API
            self.client = OpenAI(
                api_key=self.config["api_key"],
                base_url="https://api.moonshot.cn/v1"
            )
        elif self.config["name"] == "claude":
            self.client = Anthropic(api_key=self.config["api_key"])
        else:
            raise ValueError(f"Unknown provider: {self.config['name']}")
    
    def chat(self, user_message: str, max_tokens: int = 4096) -> str:
        """Send a message and get a response."""
        messages = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": user_message}
        ]
        
        if self.config["name"] == "kimi":
            response = self.client.chat.completions.create(
                model=self.config["model"],
                messages=messages,
                max_tokens=max_tokens
            )
            return response.choices[0].message.content
        
        elif self.config["name"] == "claude":
            response = self.client.messages.create(
                model=self.config["model"],
                max_tokens=max_tokens,
                system=self.system_prompt,
                messages=[{"role": "user", "content": user_message}]
            )
            return response.content[0].text
    
    def chat_stream(self, user_message: str, max_tokens: int = 4096):
        """Stream a response (yields chunks)."""
        messages = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": user_message}
        ]
        
        if self.config["name"] == "kimi":
            response = self.client.chat.completions.create(
                model=self.config["model"],
                messages=messages,
                max_tokens=max_tokens,
                stream=True
            )
            for chunk in response:
                if chunk.choices[0].delta.content:
                    yield chunk.choices[0].delta.content
        
        elif self.config["name"] == "claude":
            with self.client.messages.stream(
                model=self.config["model"],
                max_tokens=max_tokens,
                system=self.system_prompt,
                messages=[{"role": "user", "content": user_message}]
            ) as stream:
                for text in stream.text_stream:
                    yield text


if __name__ == "__main__":
    # Quick test
    agent = Agent()
    print(f"Using provider: {agent.config['name']}")
    print(f"Model: {agent.config['model']}")
    
    response = agent.chat("What is 2 + 2?")
    print(f"Response: {response}")
