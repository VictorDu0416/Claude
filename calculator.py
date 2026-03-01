from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import math
import os

app = FastAPI()

class CalcRequest(BaseModel):
    expression: str

class CalcResponse(BaseModel):
    result: float | str
    expression: str

@app.post("/api/calc")
async def calculate(request: CalcRequest):
    try:
        # Safely evaluate the expression
        expression = request.expression.strip()
        
        # Allowed functions and constants
        safe_dict = {
            'sin': math.sin,
            'cos': math.cos,
            'tan': math.tan,
            'sqrt': math.sqrt,
            'pi': math.pi,
            'e': math.e,
            '__builtins__': {}
        }
        
        # Evaluate the expression
        result = eval(expression, safe_dict)
        
        return CalcResponse(
            result=round(result, 10),
            expression=expression
        )
    except ZeroDivisionError:
        raise HTTPException(status_code=400, detail="Cannot divide by zero")
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Invalid expression: {str(e)}")

# Mount static files AFTER defining API routes (so they take precedence)
static_dir = os.path.join(os.path.dirname(__file__), "static")
if os.path.exists(static_dir):
    app.mount("/", StaticFiles(directory=static_dir, html=True), name="static")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)