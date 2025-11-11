from typing import Type, Any
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate

MODEL_NAME = "gemini-2.5-flash"

def get_llm():
    # Tags appear in LangSmith runs for easy filtering
    return ChatGoogleGenerativeAI(
        model=MODEL_NAME,
        temperature=0.4,
        tags=["agent:teacher", "project:ai-tutor-mvp"],
    )

def get_llm_structured(schema: Type[Any]):
    """
    Preferred: provider-native structured output.
    Fallback: parser chain with format instructions.
    """
    llm = get_llm()
    try:
        return llm.with_structured_output(schema)
    except NotImplementedError:
        parser = PydanticOutputParser(pydantic_object=schema)
        fmt = parser.get_format_instructions()
        prompt = ChatPromptTemplate.from_messages([
            ("system",
             "You are a precise teaching agent. "
             "Return ONLY JSON that matches the requested schema."),
            ("human",
             "{user_prompt}\n\n" + fmt),
        ])
        # Runnable: prompt | llm | parser
        return prompt | llm | parser
