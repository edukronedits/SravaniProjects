from fastapi import APIRouter, File, UploadFile

router = APIRouter()

@router.post('/')
async def upload_report(file: UploadFile = File(...)):
    content = await file.read()
    return {'filename': file.filename, 'size': len(content), 'status': 'uploaded'}
