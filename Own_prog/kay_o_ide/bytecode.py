"""
KAY-O MIPS-like Bytecode Compiler
Compiles AST into MIPS-like machine code with proper instruction encoding
"""

from parser import *

# MIPS Opcode Constants
OP_DADDIU = 0x19  # 25
OP_LW     = 0x23  # 35
OP_SW     = 0x2B  # 43
OP_LB     = 0x20  # 32
OP_SB     = 0x28  # 40

# MIPS Function Codes (R-type)
FN_DADD   = 0x2C  # 44
FN_DSUBU  = 0x2F  # 47
FN_DMULT  = 0x1C  # 28
FN_DDIV   = 0x1E  # 30
FN_MFLO   = 0x12  # 18

# Register Names
R0 = 0   # Zero register
R8 = 8   # Temp register T0
R9 = 9   # Temp register T1

class MIPSInstruction:
    """Represents a MIPS instruction"""
    def __init__(self, itype, op=0, rs=0, rt=0, rd=0, imm=0, sa=0, fn=0, line_num=None, desc=""):
        self.itype = itype  # 'I' or 'R'
        self.op = op
        self.rs = rs
        self.rt = rt
        self.rd = rd
        self.imm = imm
        self.sa = sa
        self.fn = fn
        self.line_num = line_num
        self.desc = desc
        self.assembly = ""
    
    def pack_i_type(self):
        """Pack I-type instruction into 32-bit word"""
        word = 0
        word |= ((self.op & 0x3F) << 26)
        word |= ((self.rs & 0x1F) << 21)
        word |= ((self.rt & 0x1F) << 16)
        word |= (self.imm & 0xFFFF)
        return word & 0xFFFFFFFF
    
    def pack_r_type(self):
        """Pack R-type instruction into 32-bit word"""
        word = 0
        # op = 0 for R-type
        word |= ((self.rs & 0x1F) << 21)
        word |= ((self.rt & 0x1F) << 16)
        word |= ((self.rd & 0x1F) << 11)
        word |= ((self.sa & 0x1F) << 6)
        word |= (self.fn & 0x3F)
        return word & 0xFFFFFFFF
    
    def get_word(self):
        """Get 32-bit word value"""
        if self.itype == 'I':
            return self.pack_i_type()
        else:
            return self.pack_r_type()
    
    def to_hex(self):
        """Convert to 32-bit hex"""
        return f"0x{self.get_word():08X}"
    
    def to_binary(self):
        """Convert to 32-bit binary"""
        word = self.get_word()
        return bin(word)[2:].zfill(32)
    
    def to_assembly(self):
        """Return assembly representation"""
        return self.assembly
    
    def to_dict(self):
        """Convert to dictionary for JSON"""
        return {
            'assembly': self.to_assembly(),
            'hex': self.to_hex(),
            'binary': self.to_binary(),
            'description': self.desc,
            'line': self.line_num
        }


class MIPSCompiler:
    def __init__(self):
        self.instructions = []
        self.symbol_table = {}  # name -> (type, offset, declared)
        self.data_section = []  # (line, label, directive, value)
        self.offset = 0
        self.line_counter = 1
    
    def compile(self, ast):
        """Compile AST to MIPS bytecode"""
        self.instructions = []
        self.symbol_table = {}
        self.data_section = []
        self.offset = 0
        
        try:
            if ast is None:
                return self.instructions, self.data_section, ["Failed to parse"]
            
            self._compile_node(ast)
            return self.instructions, self.data_section, []
        except Exception as e:
            return self.instructions, self.data_section, [f"Compilation error: {str(e)}"]
    
    def find_symbol(self, name):
        """Find symbol in symbol table"""
        return name in self.symbol_table
    
    def ensure_scalar_storage(self, ln, name, dtype, allow_existing=False):
        """Ensure variable has storage allocated"""
        if name not in self.symbol_table:
            self.symbol_table[name] = {
                'type': dtype,
                'offset': self.offset,
                'declared': True
            }
            if dtype == 'int':
                self.data_section.append((ln, name, '.word', 0))
            else:
                self.data_section.append((ln, name, '.byte', 0))
            self.offset += 4
            return True
        elif allow_existing:
            return True
        return False
    
    def emit_i_type(self, ln, op, rs, rt, imm, assembly, desc):
        """Emit I-type instruction"""
        instr = MIPSInstruction('I', op=op, rs=rs, rt=rt, imm=imm & 0xFFFF, line_num=ln, desc=desc)
        instr.assembly = assembly
        self.instructions.append(instr)
    
    def emit_r_type(self, ln, rs, rt, rd, fn, assembly, desc):
        """Emit R-type instruction"""
        instr = MIPSInstruction('R', rs=rs, rt=rt, rd=rd, fn=fn, line_num=ln, desc=desc)
        instr.assembly = assembly
        self.instructions.append(instr)
    
    def emit_daddiu(self, ln, rt, rs, imm, dst, src):
        """DADDIU: R[rt] = R[rs] + imm"""
        self.emit_i_type(ln, OP_DADDIU, rs, rt, imm,
                        f"DADDIU R{rt},R{rs},{imm}",
                        f"R[{rt}]=R[{rs}]+{imm} ({dst}={src}+{imm})")
    
    def emit_dadd(self, ln, rd, rs, rt, a, b, c):
        """DADD: R[rd] = R[rs] + R[rt]"""
        self.emit_r_type(ln, rs, rt, rd, FN_DADD,
                        f"DADD R{rd},R{rs},R{rt}",
                        f"R[{rd}]=R[{rs}]+R[{rt}] ({a}={b}+{c})")
    
    def emit_dsubu(self, ln, rd, rs, rt, a, b, c):
        """DSUBU: R[rd] = R[rs] - R[rt]"""
        self.emit_r_type(ln, rs, rt, rd, FN_DSUBU,
                        f"DSUBU R{rd},R{rs},R{rt}",
                        f"R[{rd}]=R[{rs}]-R[{rt}] ({a}={b}-{c})")
    
    def emit_lw(self, ln, rt, label):
        """LW: R[rt] = MEM[label]"""
        self.emit_i_type(ln, OP_LW, R0, rt, 0,
                        f"LW R{rt},{label}(R{R0})",
                        f"R[{rt}]=MEM32[{label}]")
    
    def emit_sw(self, ln, rt, label):
        """SW: MEM[label] = R[rt]"""
        self.emit_i_type(ln, OP_SW, R0, rt, 0,
                        f"SW R{rt},{label}(R{R0})",
                        f"MEM32[{label}]=R[{rt}]")
    
    def emit_lb(self, ln, rt, label):
        """LB: R[rt] = MEM[label] (byte)"""
        self.emit_i_type(ln, OP_LB, R0, rt, 0,
                        f"LB R{rt},{label}(R{R0})",
                        f"R[{rt}]=MEM8[{label}]")
    
    def emit_sb(self, ln, rt, label):
        """SB: MEM[label] = R[rt] (byte)"""
        self.emit_i_type(ln, OP_SB, R0, rt, 0,
                        f"SB R{rt},{label}(R{R0})",
                        f"MEM8[{label}]=R[{rt}]")
    
    def emit_dmult_mflo(self, ln, rd, rs, rt):
        """DMULT + MFLO: R[rd] = R[rs] * R[rt]"""
        self.emit_r_type(ln, rs, rt, R0, FN_DMULT,
                        f"DMULT R{rs},R{rt}",
                        f"HI,LO=R[{rs}]*R[{rt}]")
        self.emit_r_type(ln, R0, R0, rd, FN_MFLO,
                        f"MFLO R{rd}",
                        f"R[{rd}]=LO")
    
    def emit_ddiv_mflo(self, ln, rd, rs, rt):
        """DDIV + MFLO: R[rd] = R[rs] / R[rt]"""
        self.emit_r_type(ln, rs, rt, R0, FN_DDIV,
                        f"DDIV R{rs},R{rt}",
                        f"LO=R[{rs}]/R[{rt}],HI=rem")
        self.emit_r_type(ln, R0, R0, rd, FN_MFLO,
                        f"MFLO R{rd}",
                        f"R[{rd}]=LO")
    
    def _compile_node(self, node):
        """Recursively compile AST nodes"""
        if isinstance(node, Program):
            for stmt in node.statements:
                self._compile_node(stmt)
        
        elif isinstance(node, Declaration):
            self.ensure_scalar_storage(self.line_counter, node.identifier, node.datatype)
            if node.init_value:
                self._compile_expr(node.init_value)
                self.emit_sw(self.line_counter, R8, node.identifier)
            self.line_counter += 1
        
        elif isinstance(node, Assignment):
            self._compile_expr(node.expression)
            if node.identifier in self.symbol_table:
                sym_type = self.symbol_table[node.identifier]['type']
                if sym_type == 'char':
                    self.emit_sb(self.line_counter, R8, node.identifier)
                else:
                    self.emit_sw(self.line_counter, R8, node.identifier)
            self.line_counter += 1
        
        elif isinstance(node, Print):
            # For print, just load the string (would output at runtime)
            self.emit_daddiu(self.line_counter, R8, R0, 0, "output", "0")
            self.line_counter += 1
    
    def _compile_expr(self, node, target=R8):
        """Compile expression, result goes to target register"""
        if isinstance(node, Number):
            val = int(node.value) if isinstance(node.value, int) else int(node.value)
            self.emit_daddiu(self.line_counter, target, R0, val, f"R{target}", f"0")
        
        elif isinstance(node, Identifier):
            if node.name in self.symbol_table:
                if self.symbol_table[node.name]['type'] == 'char':
                    self.emit_lb(self.line_counter, target, node.name)
                else:
                    self.emit_lw(self.line_counter, target, node.name)
        
        elif isinstance(node, BinOp):
            # Compile left side to R8
            self._compile_expr(node.left, R8)
            # Save left in R9
            self.emit_dadd(self.line_counter, R9, R8, R0, "R9", "R8", "0")
            # Compile right side to R8
            self._compile_expr(node.right, R8)
            # Perform operation
            if node.op == '+':
                self.emit_dadd(self.line_counter, target, R9, R8, f"R{target}", "R9", "R8")
            elif node.op == '-':
                self.emit_dsubu(self.line_counter, target, R9, R8, f"R{target}", "R9", "R8")
            elif node.op == '*':
                self.emit_dmult_mflo(self.line_counter, target, R9, R8)
            elif node.op == '/':
                self.emit_ddiv_mflo(self.line_counter, target, R9, R8)
        
        elif isinstance(node, UnaryOp):
            self._compile_expr(node.operand, target)
            if node.op == '-':
                self.emit_dsubu(self.line_counter, target, R0, target, f"R{target}", "0", f"R{target}")
