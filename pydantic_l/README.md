### Pydantic

    - It is a python library for data validation and serialization using python type annotations
    - Similar to defining types and interfaces in JS/TS.
    - helps to define the contract of objects, similar to data models in TS

`pip install pydantic`

        from pydantic import BaseModel
        class Document(BaseModel):
            title: str
            pages: int
            format: str
