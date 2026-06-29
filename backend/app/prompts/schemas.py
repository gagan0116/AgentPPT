OUTLINE_SCHEMA = {
    "type": "json_schema",
    "json_schema": {
        "name": "outline_schema",
        "schema": {
            "type": "object",
            "properties": {
                "outline": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "slideNumber": {"type": "integer"},
                            "title": {"type": "string"},
                            "layoutType": {"type": "string", "enum": ["title-slide", "section-divider", "bullets", "two-column", "stats-grid", "timeline", "image-with-text", "quote", "summary"]},
                            "contentNotes": {"type": "string"}
                        },
                        "required": ["slideNumber", "title", "layoutType", "contentNotes"],
                        "additionalProperties": False
                    }
                },
                "metadata": {
                    "type": "object",
                    "properties": {
                        "title": {"type": "string"},
                        "tokensUsed": {"type": "integer"}
                    },
                    "required": ["title", "tokensUsed"],
                    "additionalProperties": False
                }
            },
            "required": ["outline", "metadata"],
            "additionalProperties": False
        },
        "strict": True
    }
}

SLIDE_SPEC_SCHEMA = {
    "type": "json_schema",
    "json_schema": {
        "name": "slide_spec_schema",
        "schema": {
            "type": "object",
            "properties": {
                "slides": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "slideNumber": {"type": "integer"},
                            "layoutType": {"type": "string"},
                            "content": {
                                "type": "object",
                                "description": "Layout-specific content properties"
                                # Note: OpenAI structured outputs require deterministic schemas.
                                # Since 'content' shape varies by layoutType, we might have to use a broad schema or strict off for content.
                                # For strict mode with varying structures, we can use anyOf, but OpenAI structured outputs support for anyOf is limited.
                                # Alternatively, we turn off strict mode for this specific endpoint or define all possible fields as optional.
                            }
                        },
                        "required": ["slideNumber", "layoutType", "content"],
                        "additionalProperties": True
                    }
                }
            },
            "required": ["slides"],
            "additionalProperties": False
        },
        "strict": False # Set to False because content shape varies
    }
}
