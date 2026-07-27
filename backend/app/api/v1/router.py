from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
async def health() -> dict[str, str]:
    return {"status": "healthy"}


# Define your API routes here
# Example:
# @router.get("/example")
# async def example_endpoint():
#     return {"message": "This is an example endpoint."}