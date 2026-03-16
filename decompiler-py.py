#!/usr/bin/env python3
"""Simple bytecode decompiler — converts stack ops back to expressions."""
import sys

OPS={'ADD':'+','SUB':'-','MUL':'*','DIV':'/','MOD':'%','EQ':'==','LT':'<','GT':'>'}

def decompile(bytecode):
    stack=[];output=[]
    for inst in bytecode:
        parts=inst.strip().split(None,1)
        op=parts[0];arg=parts[1] if len(parts)>1 else None
        if op=='PUSH':stack.append(arg)
        elif op=='LOAD':stack.append(arg)
        elif op=='STORE':output.append(f"{arg} = {stack.pop()}")
        elif op in OPS:
            b,a=stack.pop(),stack.pop()
            stack.append(f"({a} {OPS[op]} {b})")
        elif op=='CALL':
            nargs=int(arg.split(',')[1]) if ',' in arg else 1
            fname=arg.split(',')[0] if ',' in arg else arg
            args=[stack.pop() for _ in range(nargs)][::-1]
            stack.append(f"{fname}({', '.join(args)})")
        elif op=='PRINT':output.append(f"print({stack.pop()})")
        elif op=='RETURN':output.append(f"return {stack.pop()}")
        elif op=='POP':stack.pop()
        elif op=='DUP':stack.append(stack[-1])
        elif op=='NEG':stack.append(f"(-{stack.pop()})")
    return output

def main():
    if len(sys.argv)>1 and sys.argv[1]=="--test":
        code=["PUSH 3","PUSH 4","ADD","PUSH 2","MUL","STORE x"]
        r=decompile(code)
        assert r==["x = ((3 + 4) * 2)"]
        code2=["LOAD x","PUSH 1","ADD","STORE x","LOAD x","PRINT"]
        r2=decompile(code2)
        assert r2==["x = (x + 1)","print(x)"]
        code3=["PUSH 5","CALL factorial,1","RETURN"]
        r3=decompile(code3)
        assert r3==["return factorial(5)"]
        print("All tests passed!")
    else:
        code=["PUSH 3","PUSH 4","ADD","PUSH 2","MUL","STORE result","LOAD result","PRINT"]
        for line in decompile(code):print(f"  {line}")
if __name__=="__main__":main()
