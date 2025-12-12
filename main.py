import sys
from src.agent import create_agent
from src.config import WORKSPACE_DIR

def main():
    """Entry point của ứng dụng"""
    try:
        agent = create_agent()
    except Exception as e:
        print(f"Lỗi khởi tạo agent: {e}")
        print("\nVui lòng kiểm tra:")
        print("1. Đã cài đặt dependencies: pip install -r requirements.txt")
        print("2. Đã tạo file .env với OPENAI_API_KEY")
        sys.exit(1)
    
    if len(sys.argv) > 1:
        # Single command mode
        query = " ".join(sys.argv[1:])
        print(f"Đang xử lý: {query}\n")
        try:
            result = agent.invoke({
                "messages": [{"role": "user", "content": query}]
            })
            print(result["messages"][-1].content)
        except Exception as e:
            print(f"Lỗi: {e}")
    else:
        # Interactive mode
        print("=" * 60)
        print("🤖 Deep Agent CLI")
        print("=" * 60)
        print(f"Workspace: {WORKSPACE_DIR}")
        print("Nhập 'exit' hoặc 'quit' để thoát\n")
        
        while True:
            try:
                user_input = input("> ")
                if user_input.lower() in ['exit', 'quit', 'q']:
                    print("\nTạm biệt!")
                    break
                
                if not user_input.strip():
                    continue
                
                print("\nĐang xử lý...\n")
                result = agent.invoke({
                    "messages": [{"role": "user", "content": user_input}]
                })
                
                print("\n" + "=" * 60)
                print(result["messages"][-1].content)
                print("=" * 60 + "\n")
                
            except KeyboardInterrupt:
                print("\n\nThoát...")
                break
            except Exception as e:
                print(f"\nLỗi: {e}\n")

if __name__ == "__main__":
    main()

