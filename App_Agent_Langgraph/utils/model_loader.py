from utils.config_loader import load_config
from dotenv import load_dotenv
from typing import Literal,Optional, Any
from langchain_groq import ChatGroq
from pydantic import BaseModel, Field
import os


class Configloader:

    def __init__(self):
        load_dotenv()
        self.config = load_config()

    def __getitem__(self,key):
        return self.config[key]

class Modelloader (BaseModel):
    model_provider : Literal["groq","openai"] = "groq"
    config: Optional[Configloader] = Field(default=None,exclude=True)

    def model_post_init(self, __context:Any) -> None:
        self.config = Configloader()
    
    class Config:
        arbitrary_types_allowed = True

    def load_llm(self):
        """
        Load the llm and return

        """
        print('Loading LLM...')
        print(f'Loading model from provider: {self.model_provider}')

        if self.model_provider == 'groq':
            grop_api_key = os.getenv('GROQ_API_KEY')
            model_name = self.config['llm']['groq']['model_name']
            llm = ChatGroq(model=model_name,api_key=grop_api_key)

        return llm




    

    
     
