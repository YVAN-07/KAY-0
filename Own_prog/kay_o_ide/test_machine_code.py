"""
Quick test for MIPS machine code compilation
"""

from parser import create_parser
from bytecode import MIPSCompiler

# Test compilation
code = """let x:int = 42;
let y:int = 10;\n"""

parser = create_parser()
ast, errors = parser.parse(code)

if errors:
    print(f"✗ Parse errors: {errors}")
else:
    compiler = MIPSCompiler()
    instructions, data_section, comp_errors = compiler.compile(ast)
    
    if comp_errors:
        print(f"✗ Compile errors: {comp_errors}")
    else:
        print(f"✓ MIPS Compilation successful!")
        print(f"  Data section: {len(data_section)} entries")
        print(f"  Code section: {len(instructions)} instructions")
        
        print("\n.data section:")
        for line, label, directive, value in data_section:
            print(f"  {label}: {directive} {value}")
        
        print("\n.code section:")
        for i, instr in enumerate(instructions[:5]):  # Show first 5
            print(f"  {i}: {instr.to_assembly():30s} | {instr.to_hex():12s}")
            print(f"     BIN: {instr.to_binary()}")
            print(f"     DESC: {instr.desc}")
