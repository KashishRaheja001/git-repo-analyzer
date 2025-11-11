# def main():
#     print("Hello from ai-bot!")


# if __name__ == "__main__":
#     main()


# import json
# from app.agent import Build_graph

# def demo(topic: str):
#     graph = Build_graph()
#     result = graph.invoke({"topic": topic, "messages": []})
#     lesson = result.get("lesson", {})
#     print(json.dumps(lesson, indent=2))

# if __name__ == "__main__":
#     demo("Attention Mechanism")


import json
import app  # loads .env
from app.agent import Build_graph

def demo(topic: str):
    graph = Build_graph()
    result = graph.invoke({"topic": topic, "messages": []})

    # Debug to verify keys present
    # print("FINAL STATE KEYS:", list(result.keys()))

    lesson = result.get("lesson")
    if not lesson:
        # Extra diagnostics so you can see what's in state
        print("No 'lesson' in final state. Full state below:")
        print(json.dumps(result, indent=2, default=str))
        return

    print(json.dumps(lesson, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    demo("Attention Mechanism")
