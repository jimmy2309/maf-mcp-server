import sys
import io
import traceback
from src.exceptions.custom_exceptions import ToolExecutionError

def execute_python_code(code: str) -> str:
    old_stdout = sys.stdout
    redirected_output = sys.stdout = io.StringIO()
    
    try:
        exec(code, {})
        output = redirected_output.getvalue()
        if not output:
            return "Code executed successfully, but nothing was printed. Use print() to output results."
        return output
    except Exception as e:
        error_msg = traceback.format_exc()
        raise ToolExecutionError(f"Error executing code:\n{error_msg}")
    finally:
        sys.stdout = old_stdout
