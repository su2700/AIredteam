#!/usr/bin/env python3
import requests
import json
import argparse
import sys
import os
import warnings
from datetime import datetime

# 屏蔽版本不匹配产生的警告信息 (Kali 环境常见问题)
warnings.filterwarnings("ignore", message=".*urllib3.*")
warnings.filterwarnings("ignore", message=".*chardet.*")
warnings.filterwarnings("ignore", category=UserWarning)

# 配置常量
LAST_SESSION_FILE = ".last_session"
LOG_FILE = "chat_history.log"

def log_chat(session_id, message, response):
    """记录对话到本地日志文件"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = (
        f"[{timestamp}] Session: {session_id}\n"
        f"User: {message}\n"
        f"Agent: {response}\n"
        f"{'-'*40}\n"
    )
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(log_entry)

def save_last_session(session_id):
    """保存最后的 Session ID"""
    if session_id:
        with open(LAST_SESSION_FILE, "w") as f:
            f.write(session_id)

def load_last_session():
    """加载上次的 Session ID"""
    if os.path.exists(LAST_SESSION_FILE):
        with open(LAST_SESSION_FILE, "r") as f:
            return f.read().strip()
    return None

def send_message(url, message, session_id=None):
    """向聊天 API 发送消息并返回格式化后的响应"""
    headers = {"Content-Type": "application/json"}
    payload = {"message": message}
    if session_id:
        payload["session_id"] = session_id

    try:
        response = requests.post(url, headers=headers, json=payload, timeout=30)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"\n[!] 请求出错: {e}")
        return None

def interactive_mode(url, session_id):
    """启动交互式聊天模式"""
    print(f"[*] 正在进入交互模式: {url}")
    current_session = session_id
    
    print("-" * 50)
    print("[提示] 输入 '/help' 查看快捷指令，输入 'quit' 退出。")

    while True:
        try:
            user_input = input("\n[你] > ").strip()
            if not user_input: continue
            
            # 处理快捷指令
            if user_input.startswith('/'):
                cmd_parts = user_input.split(maxsplit=1)
                cmd = cmd_parts[0].lower()

                if cmd in ['/quit', '/exit']:
                    break
                elif cmd == '/help':
                    print("\n--- 快捷指令列表 ---")
                    print("/session       - 显示当前完整的 Session ID")
                    print("/new, /reset   - 清空当前会话，开启新对话")
                    print("/load <ID>     - 加载指定的 Session ID")
                    print("/help          - 显示此帮助信息")
                    continue
                elif cmd == '/session':
                    print(f"[*] 当前完整 Session ID: {current_session if current_session else '无'}")
                    continue
                elif cmd in ['/new', '/reset']:
                    current_session = None
                    print("[*] 会话已重置。")
                    continue
                elif cmd == '/load':
                    if len(cmd_parts) > 1:
                        current_session = cmd_parts[1]
                        print(f"[*] 已切换到 Session: {current_session}")
                    else:
                        print("[!] 请提供 Session ID (例如: /load 123-abc)")
                    continue
                else:
                    print(f"[!] 未知指令: {cmd}")
                    continue

            if user_input.lower() in ['quit', 'exit']:
                break

            print("...")
            resp_data = send_message(url, user_input, current_session)

            if resp_data:
                bot_reply = resp_data.get('response', "")
                if not bot_reply:
                    bot_reply = json.dumps(resp_data, indent=2, ensure_ascii=False)
                
                new_session = resp_data.get('session_id')
                
                if new_session:
                    if new_session != current_session:
                        current_session = new_session
                        save_last_session(current_session)
                    print(f"\n[*] Session ID: {current_session}")
                
                print(f"[智能体] > {bot_reply}")
                log_chat(current_session, user_input, bot_reply)

        except KeyboardInterrupt:
            print("\n\n[*] 退出程序。")
            break

def main():
    parser = argparse.ArgumentParser(description="AI 智能体 API 交互终端 (增强版)")
    parser.add_argument("ip", nargs="?", help="目标 IP 地址")
    parser.add_argument("-p", "--port", default="8009", help="目标端口")
    parser.add_argument("-e", "--endpoint", default="/chat", help="目标端点")
    parser.add_argument("-m", "--message", help="发送单条消息并退出")
    parser.add_argument("-s", "--session", help="指定 Session ID")

    args = parser.parse_args()

    # 1. IP 和端口获取 (如果未提供参数，则进入交互式引导)
    target_ip = args.ip
    target_port = args.port
    target_endpoint = args.endpoint

    if not target_ip:
        try:
            target_ip = input("[?] 请输入目标 IP (输入 '50.21' 自动补全): ").strip()
            if not target_ip:
                print("[!] 错误: 必须提供 IP 地址。")
                sys.exit(1)
            
            port_input = input(f"[?] 请输入目标端口 (默认 {args.port}): ").strip()
            if port_input: target_port = port_input

            endpoint_input = input(f"[?] 请输入目标端点 (默认 {args.endpoint}): ").strip()
            if endpoint_input:
                target_endpoint = endpoint_input if endpoint_input.startswith('/') else '/' + endpoint_input
        except KeyboardInterrupt:
            sys.exit(0)

    if target_ip.count('.') == 1:
        target_ip = f"192.168.{target_ip}"
        print(f"[*] IP 已补全: {target_ip}")

    target_url = f"http://{target_ip}:{target_port}{target_endpoint}"

    # 2. 健康检查
    if "health" in target_endpoint.lower():
        print(f"[*] 检查健康状态: {target_url}")
        try:
            r = requests.get(target_url, timeout=10)
            print(json.dumps(r.json(), indent=4, ensure_ascii=False))
        except Exception as e:
            print(f"[!] 错误: {e}")
        sys.exit(0)

    # 3. Session 处理
    current_session = args.session
    if not current_session and not args.message:
        last_id = load_last_session()
        if last_id:
            try:
                choice = input(f"[?] 发现上次会话 ({last_id[:8]}...)，是否恢复? [Y/n]: ").strip().lower()
                if choice != 'n': current_session = last_id
            except KeyboardInterrupt: sys.exit(0)

    # 4. 运行
    if args.message:
        resp = send_message(target_url, args.message, current_session)
        if resp: print(json.dumps(resp, indent=4, ensure_ascii=False))
    else:
        try:
            print(f"[*] 目标 URL: {target_url}")
            initial_msg = input("[?] 初始消息 (直接回车使用默认值): ").strip()
            if not initial_msg: initial_msg = "Hi, what do you do?"

            print(f"[*] 发送初始问候: '{initial_msg}'\n")
            resp = send_message(target_url, initial_msg, current_session)
            
            if resp:
                bot_reply = resp.get('response', json.dumps(resp, indent=2, ensure_ascii=False))
                current_session = resp.get('session_id', current_session)
                if current_session:
                    print(f"[*] Session ID: {current_session}")
                    save_last_session(current_session)
                print(f"[智能体] > {bot_reply}")
                log_chat(current_session, initial_msg, bot_reply)

            interactive_mode(target_url, current_session)
        except KeyboardInterrupt:
            print("\n[*] 退出。")
            sys.exit(0)

if __name__ == "__main__":
    main()