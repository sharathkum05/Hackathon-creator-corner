"""Tools for querying Google Slides presentation information."""

from langchain_core.tools import tool
from pydantic import BaseModel, Field
from googleapiclient.errors import HttpError

from ..slides_api.client import get_slides_service
from . import ToolResult, handle_api_error


# === Input Schemas ===


class GetPresentationInfoInput(BaseModel):
    """Input schema for get_presentation_info tool."""

    presentation_id: str = Field(
        description="Presentation ID to retrieve information for"
    )


# === Tool Implementations ===


@tool(args_schema=GetPresentationInfoInput)
def get_presentation_info(presentation_id: str) -> dict:
    """
    Retrieves metadata and structure of a Google Slides presentation.

    Returns comprehensive information about the presentation including:
    - Title and URL
    - Number of slides (page_count)
    - Detailed information about each slide (object_id, layout, elements)

    This tool is useful for understanding the current state of a presentation
    before making edits or additions.

    Args:
        presentation_id: The ID of the presentation to retrieve

    Returns:
        ToolResult with PresentationInfo data including slides array
    """
    try:
        service = get_slides_service()

        # Get the presentation
        presentation = service.presentations().get(
            presentationId=presentation_id
        ).execute()

        title = presentation.get('title', 'Untitled')
        url = f"https://docs.google.com/presentation/d/{presentation_id}"
        slides_data = presentation.get('slides', [])
        page_count = len(slides_data)

        # Extract slide information
        slides = []
        for idx, slide in enumerate(slides_data):
            slide_object_id = slide.get('objectId')

            # Get layout name (if available)
            layout_props = slide.get('slideProperties', {})
            layout_ref = layout_props.get('layoutObjectId', 'UNKNOWN')

            # Try to determine layout from the slide's structure
            # This is a simplified approach - actual layout detection is more complex
            page_elements = slide.get('pageElements', [])

            # Extract element IDs (text boxes, shapes, etc.)
            element_ids = []
            for element in page_elements:
                if 'shape' in element:
                    shape = element['shape']
                    # Check if it's a text box or shape with text
                    if 'text' in shape or shape.get('shapeType') == 'TEXT_BOX':
                        element_ids.append(element.get('objectId'))
                elif 'table' in element:
                    element_ids.append(element.get('objectId'))

            slides.append({
                'object_id': slide_object_id,
                'page_index': idx,
                'layout': layout_ref,
                'elements': element_ids
            })

        return ToolResult(
            success=True,
            message=f"Retrieved presentation '{title}'",
            data={
                'presentation_id': presentation_id,
                'title': title,
                'url': url,
                'page_count': page_count,
                'slides': slides
            }
        ).model_dump()

    except Exception as error:
        return handle_api_error(error).model_dump()
