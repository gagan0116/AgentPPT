import pytest
from unittest.mock import patch, AsyncMock
from app.services.pipeline import pipeline

@pytest.mark.asyncio
@patch('app.services.pipeline.llm_service.chat', new_callable=AsyncMock)
async def test_step1_analyze(mock_chat):
    # Mock LLM response returning valid JSON
    mock_chat.return_value = '{"outline": [{"slideNumber": 1, "title": "Intro", "layoutType": "title-slide", "contentNotes": "Introduction note"}], "metadata": {"title": "Test", "tokensUsed": 100}}'
    
    result = await pipeline.step1_analyze("test-doc-123", "Sample document text", "project-proposal")
    
    assert "outline" in result
    assert result["outline"][0]["title"] == "Intro"
    mock_chat.assert_called_once()
