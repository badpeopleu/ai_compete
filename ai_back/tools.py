def add(num1:int, num2:int) -> int:
    '''
    将两个数相加
    
    Args:
        num1: 第一个加数
        num2: 第二个加数
    Returns:
        int: 这两个数相加的结果
    '''
    return num1 + num2

tools = [
    {
        "type": "function",
        "function": {
            "name": "add",
            "description": "让num1和num2相加",
            "parameters": {
                "type": "object",
                "properties": {
                    "num1": {
                        "type": "float",
                        "description": "第一个加数"
                    },
                    "num2": {
                        "type": "float",
                        "description": "第二个加数"
                    }
                },
                "required": ["num1", "num2"]
            }
        }
    }
]