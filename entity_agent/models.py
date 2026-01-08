from pydantic import BaseModel, Field, validator
from typing import Optional, Any, List, Literal

JSONType = Literal["string", "integer", "number", "boolean", "object", "array"]

class FieldSpec(BaseModel):
    name: str
    type: JSONType
    format: Optional[str] = None
    label: Optional[str] = None
    pk: bool = False
    required: bool = False
    defaultValue: Optional[Any] = None
    ref: Optional[str] = None   # se quiser suportar $ref depois
    items: Optional[dict] = None # arrays (opcional) – você pode expandir depois
    properties: Optional[dict] = None # objects (opcional)

class FilterSpec(BaseModel):
    field: str
    type: str
    label: Optional[str] = None
    sortable: bool = False
    valueField: Optional[str] = None
    labelFields: Optional[List[str]] = None

class EntitySpec(BaseModel):
    escopo: str
    codigo: str
    descricao: str
    url: Optional[str] = None
    fields: List[FieldSpec]
    filters: List[FilterSpec] = Field(default_factory=list)
