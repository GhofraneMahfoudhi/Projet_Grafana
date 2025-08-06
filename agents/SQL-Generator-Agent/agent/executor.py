from langchain.agents import create_react_agent, AgentExecutor, Tool
from langchain_community.agent_toolkits.sql.toolkit import SQLDatabaseToolkit
from agent.tools import final_answer_tool_func, enhanced_schema_tool
from agent.prompt import create_agent_prompt
from config.config import Config

def setup_agent_executor(llm, db):
    """Setup the agent executor with improved error handling and validation"""
    
    # Create SQL toolkit
    toolkit = SQLDatabaseToolkit(db=db, llm=llm)
    sql_tools = toolkit.get_tools()

    # Add custom tools
    custom_tools = [
        Tool(
            name="final_answer_tool", 
            func=final_answer_tool_func, 
            description="Use this tool ONLY when you have a working SQL query that has been successfully tested with sql_db_query. Input should be the clean SQL query string.",
            return_direct=True
        ),
       Tool(
            name="enhanced_schema",
            func=lambda table_names: enhanced_schema_tool(table_names, db),
            description="Get detailed schema information for specific tables. Input: comma-separated table names or 'ALL' for all tables"
        )
    ]
    
    # Combine all tools
    all_tools = sql_tools + custom_tools
    
    # Create prompt
    prompt = create_agent_prompt(all_tools)
    
    # Create agent
    agent = create_react_agent(llm, all_tools, prompt)
    
    # Return executor with improved configuration
    return AgentExecutor(
        agent=agent,
        tools=all_tools,
        verbose=True,
        handle_parsing_errors=True,
        max_iterations=Config.MAX_ITERATIONS,
        max_execution_time=Config.EXECUTION_TIMEOUT,
        return_intermediate_steps=True,  # Help with debugging
        early_stopping_method="force"  # Stop on first successful result
    )