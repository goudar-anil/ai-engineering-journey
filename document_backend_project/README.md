Our backend should eventually support:

1. Validate document title, page count and file format.
2. Reject documents exceeding 500 pages.
3. Calculate processing costs at ₹5 per page.
4. Calculate total and average processing costs.
5. Handle validation errors through custom exceptions.
6. Return a structured processing result.

example:

```
document = {
    "title": "AI Engineering Guide",
    "pages": 100,
    "format": "pdf"
}
```

### Our business rules:

    - Field Validation
    - title Required, non-empty string
    - pages Positive integer, maximum 500
    - format PDF or DOCX
    - cost per page ₹5

#### Requirements:

    1. Check whether title, pages and format exist.
    2. Check that title is a non-empty string.
    3. Check that pages is a positive integer (remember, bool is a subclass of int in Python).
    4. Reject pages greater than 500.
    5. Accept only PDF and DOCX formats, case-insensitively.
    6. Raise the appropriate custom exceptions when validation fails.
    7. Return True when validation succeeds.

###### File: app/services/cost_calculator.py

    1. Business requirement
    Our backend needs to calculate document processing costs.

    Assume:

    - Cost per page = ₹5.
    - Multiple documents can be processed together.
    - We need individual costs, total cost and average cost.
