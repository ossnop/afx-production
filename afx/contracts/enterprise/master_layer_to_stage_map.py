"""Master layer to stage map contract."""

from pydantic import BaseModel


class MasterLayerToStageMap(BaseModel):
    """Maps master layers to pipeline stages."""

    layer: str
    stages: list[str]
    owning_service: str

    class Config:
        frozen = True
