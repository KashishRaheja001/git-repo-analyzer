from typing import Dict
from langchain_core.messages import SystemMessage , AIMessage , HumanMessage
from app.models.llm import get_llm_structured


from app.prompts.teacher_prompts import teacher_agent_prompt
from app.states.teacher_states import GenerateTopic , Lesson

# _llm = GoogleGenerativeAI(
#     model = 'gemini-2.0-flash'
# )
_llm_with_json = get_llm_structured(Lesson)

def generate_topic(state : GenerateTopic ) -> Dict : 
    
    
    topic = state.get('topic', "")
    user_level = state.get('user_level' ,"beginner")
    history = state.get('messages' , [])

    sys_msg = SystemMessage(content=teacher_agent_prompt)
    user_msg = HumanMessage(content=f"""teach the TOPIC: {topic}
                            user learning level : {user_level}
                        RETURN ONLY JOSN THAT MATCHES THE SCHEMA YOU WERE INSTRUCTED TO FOLLOW 
                            """)
    

    msg = [*history , sys_msg , user_msg ]

    lesson_obj: Lesson = _llm_with_json.invoke(msg)

    lesson_dict = lesson_obj.model_dump()

    ai_msg = AIMessage(content=lesson_obj.model_dump_json())

    return{
        "messages" : [ai_msg],
        "lessons" : lesson_dict
    }







