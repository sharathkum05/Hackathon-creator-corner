"""Tools for creating Google Slides presentations and slides."""

from langchain_core.tools import tool
from pydantic import BaseModel, Field
from googleapiclient.errors import HttpError

from ..slides_api.client import get_slides_service
from . import ToolResult, handle_api_error


# === Input Schemas ===


class CreatePresentationInput(BaseModel):
    """Input schema for create_presentation tool."""

    title: str = Field(
        description="Title of the new presentation",
        min_length=1,
        max_length=200
    )


class AddSlideInput(BaseModel):
    """Input schema for add_slide tool."""

    presentation_id: str = Field(
        description="Target presentation ID"
    )
    insertion_index: int | None = Field(
        default=None,
        ge=0,
        description="Position to insert slide (0-based). None appends to end."
    )
    layout: str = Field(
        default="BLANK",
        description="Slide layout: BLANK, TITLE, BODY, SECTION_HEADER, TITLE_AND_BODY, TITLE_AND_TWO_COLUMNS, TITLE_ONLY, etc."
    )


class InsertTextInput(BaseModel):
    """Input schema for insert_text tool."""

    presentation_id: str = Field(
        description="Target presentation ID"
    )
    object_id: str = Field(
        description="Object ID of text box or shape to insert text into"
    )
    text: str = Field(
        description="Text content to insert",
        min_length=1,
        max_length=10000
    )
    insertion_index: int = Field(
        default=0,
        ge=0,
        description="Character index to insert at (0 = start)"
    )


# === Tool Implementations ===


@tool(args_schema=CreatePresentationInput)
def create_presentation(title: str) -> dict:
    """
    Creates a new Google Slides presentation with the given title.

    Returns a dictionary with 'presentation_id', 'url', and 'title'.
    Updates agent state with the new presentation's ID and URL.

    Args:
        title: Title of the presentation to create

    Returns:
        ToolResult with presentation_id and url in data field
    """
    try:
        service = get_slides_service()

        # Create the presentation
        body = {'title': title}
        presentation = service.presentations().create(body=body).execute()

        presentation_id = presentation.get('presentationId')
        url = f"https://docs.google.com/presentation/d/{presentation_id}"

        return ToolResult(
            success=True,
            message=f"Created presentation '{title}'",
            data={
                'presentation_id': presentation_id,
                'url': url,
                'title': title
            }
        ).model_dump()

    except Exception as error:
        return handle_api_error(error).model_dump()


@tool(args_schema=AddSlideInput)
def add_slide(presentation_id: str, insertion_index: int | None = None, layout: str = "BLANK") -> dict:
    """
    Adds a new slide to a Google Slides presentation.

    Creates a slide with the specified layout at the given position.
    If insertion_index is None, appends to the end.

    Args:
        presentation_id: Target presentation ID
        insertion_index: Position to insert slide (0-based), None to append
        layout: Slide layout type (BLANK, TITLE, BODY, etc.)

    Returns:
        ToolResult with slide_object_id and page_index in data field
    """
    try:
        service = get_slides_service()

        # Build the createSlide request
        create_slide_request = {
            'createSlide': {
                'slideLayoutReference': {
                    'predefinedLayout': layout
                }
            }
        }

        # Add insertion index if specified
        if insertion_index is not None:
            create_slide_request['createSlide']['insertionIndex'] = insertion_index

        # Execute the batch update
        body = {'requests': [create_slide_request]}
        response = service.presentations().batchUpdate(
            presentationId=presentation_id,
            body=body
        ).execute()

        # Extract the created slide info
        create_slide_response = response.get('replies')[0].get('createSlide')
        slide_object_id = create_slide_response.get('objectId')

        # Determine the actual index where the slide was inserted
        if insertion_index is not None:
            actual_index = insertion_index
        else:
            # Get presentation info to find the slide index
            presentation = service.presentations().get(
                presentationId=presentation_id
            ).execute()
            slides = presentation.get('slides', [])
            # Find the slide by object ID
            for idx, slide in enumerate(slides):
                if slide.get('objectId') == slide_object_id:
                    actual_index = idx
                    break
            else:
                actual_index = len(slides) - 1

        message = f"Added slide at position {actual_index} with {layout} layout"

        return ToolResult(
            success=True,
            message=message,
            data={
                'presentation_id': presentation_id,
                'slide_object_id': slide_object_id,
                'page_index': actual_index,
                'layout': layout
            }
        ).model_dump()

    except Exception as error:
        return handle_api_error(error).model_dump()


@tool(args_schema=InsertTextInput)
def insert_text(presentation_id: str, object_id: str, text: str, insertion_index: int = 0) -> dict:
    """
    Inserts text into a text box or shape on a slide.

    Adds the specified text at the given character position within the element.
    Default insertion_index=0 prepends text to the beginning.

    Args:
        presentation_id: Target presentation ID
        object_id: Object ID of text box or shape to insert text into
        text: Text content to insert
        insertion_index: Character position to insert at (0 = start)

    Returns:
        ToolResult with confirmation and text details
    """
    try:
        service = get_slides_service()

        # Build the insertText request
        insert_text_request = {
            'insertText': {
                'objectId': object_id,
                'text': text,
                'insertionIndex': insertion_index
            }
        }

        # Execute the batch update
        body = {'requests': [insert_text_request]}
        response = service.presentations().batchUpdate(
            presentationId=presentation_id,
            body=body
        ).execute()

        return ToolResult(
            success=True,
            message=f"Inserted text into object '{object_id}'",
            data={
                'presentation_id': presentation_id,
                'object_id': object_id,
                'text_inserted': text,
                'final_text_length': len(text) + insertion_index
            }
        ).model_dump()

    except Exception as error:
        return handle_api_error(error).model_dump()
