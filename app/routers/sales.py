from io import BytesIO
from fastapi import APIRouter, File, HTTPException, UploadFile
import pandas as pd

sales_router = APIRouter()

async def read_file_to_df(file: UploadFile) -> pd.DataFrame:
  if not (file.filename.endswith(".csv") or file.filename.endswith(".xlsx")):
    raise HTTPException(status_code=400, detail="Solo se permiten Archivos CSV o Excel (.xlsx)")
  
  try:
    content = await file.read()

    if file.filename.endswith(".csv"):
      df = pd.read_csv(BytesIO(content))
    else:
      df = pd.read_excel(BytesIO(content))
    return df
  except Exception as e:
    raise HTTPException(status_code=400, detail=f"Error al leer el archivo: {str(e)}")
    


@sales_router.post("/uploadfile")
async def upload_file(file: UploadFile = File(...)):
  
  df = await read_file_to_df(file)
  lines =  df.head().where(pd.notna(df), None).to_dict(orient="records")
  return {"filename": file.filename, "preview": lines}

    
