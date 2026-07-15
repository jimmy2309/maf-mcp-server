import os
import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Any

from src.exceptions.handlers import register_exception_handlers
from src.utils.logger import system_logger, tool_logger
from src.tools.fetch_salary_tool import fetch_salary_by_department
from src.tools.interpreter_tool import execute_python_code

app = FastAPI(title="MAF MCP Server (Tool Hub)")
register_exception_handlers(app)

class ToolExecutionRequest(BaseModel):
    tool_name: str
    arguments: Dict[str, Any]

@app.get("/api/v1/tools")
def get_tools_schemas():
    """Returns all available tool schemas."""
    schemas = []
    schema_dir = os.path.join(os.path.dirname(__file__), "schemas", "tools")
    try:
        for filename in os.listdir(schema_dir):
            if filename.endswith(".json"):
                with open(os.path.join(schema_dir, filename), "r", encoding="utf-8") as f:
                    schemas.append(json.load(f))
        return {"tools": schemas}
    except Exception as e:
        system_logger.error(f"Failed to read tool schemas: {e}")
        raise HTTPException(status_code=500, detail="Failed to load tool schemas")

@app.post("/api/v1/tools/execute")
def execute_tool(request: ToolExecutionRequest):
    """Executes a specific tool by name."""
    tool_name = request.tool_name
    args = request.arguments
    
    tool_logger.info(f"Executing tool: {tool_name} with args: {args}")
    
    try:
        if tool_name == "fetch_salary_by_department":
            result = fetch_salary_by_department(**args)
        elif tool_name == "execute_python_code":
            result = execute_python_code(**args)
        else:
            raise HTTPException(status_code=404, detail=f"Tool '{tool_name}' not found.")
            
        tool_logger.info(f"Tool Result ({tool_name}): {result}")
        return {"result": result}
    except Exception as e:
        tool_logger.error(f"Tool Execution Failed ({tool_name}): {e}")
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/")
def root():
    return {"message": "MAF MCP Server is running."}
