from utils.model_loader import Modelloader
from prompt_library.prompt import SYSTEM_PROMPT
from langgraph.graph import START,END,StateGraph,MessagesState
from langgraph.prebuilt import ToolNode,tools_condition
from tools.weather_info_tool import WeatherInfoTool
from tools.curreny_conversion_tool import CurrencyConversionTool
from tools.place_search_tool import PlaceSearchTool
from tools.calculator_tool import CalculatorTool



class GraphBuilder():
    
    def __init__(self,model_provider:str = "groq"):
        self.model_provider = Modelloader(model_provider=model_provider)
        self.llm = self.model_provider.load_llm()
        self.tools = []

        self.weather_tool = WeatherInfoTool()
        self.place_search_tool = PlaceSearchTool()
        self.currency_tool = CurrencyConversionTool()
        self.calculator_tool = CalculatorTool()
        self.tools.extend([*self.weather_tool.weather_tool_list,*self.place_search_tool.place_search_tool_list,
                          *self.currency_tool.currency_tool_list,*self.calculator_tool.calculator_tool_list])
        self.llm_with_tools = self.llm.bind_tools(self.tools)
        self.graph = None
        self.system_prompt = SYSTEM_PROMPT

    def agent_function(self, state:MessagesState):
    
        """Main agent function"""
        user_query = state['messages']
        input_query = [self.system_prompt] + user_query
        response = self.llm_with_tools.invoke(input_query)
        return {"messages":[response]}

    def build_graph(self):
        graph_builder = StateGraph(MessagesState)
        graph_builder.add_node('agent',self.agent_function)
        graph_builder.add_node('tools',ToolNode(tools=self.tools))
        graph_builder.add_edge(START,'agent')
        graph_builder.add_conditional_edges('agent',tools_condition)
        graph_builder.add_edge('tools','agent')
        graph_builder.add_edge('agent',END)
        self.graph = graph_builder.compile()
        return self.graph

    def __call__(self):
        return self.build_graph()





