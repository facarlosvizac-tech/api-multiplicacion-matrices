from fastapi import APIRouter, Depends, HTTPException
from ..schemas import MatrixRequest, MatrixResponse
from ..models import User
from ..security import get_current_user

router = APIRouter(tags=["Matrices"])

@router.post("/multiplica", response_model=MatrixResponse)
def multiply_matrices(data: MatrixRequest, _: User = Depends(get_current_user)):
    a, b = data.matrix_a, data.matrix_b

    cols_a = len(a[0])
    rows_b = len(b)
    if any(len(row) != cols_a for row in a):
        raise HTTPException(status_code=422, detail="La primera matriz debe ser rectangular")
    cols_b = len(b[0])
    if any(len(row) != cols_b for row in b):
        raise HTTPException(status_code=422, detail="La segunda matriz debe ser rectangular")
    if cols_a != rows_b:
        raise HTTPException(
            status_code=400,
            detail=f"Matrices incompatibles: A tiene {cols_a} columnas y B tiene {rows_b} filas",
        )

    result = [
        [sum(a[i][k] * b[k][j] for k in range(cols_a)) for j in range(cols_b)]
        for i in range(len(a))
    ]
    return MatrixResponse(result=result)
