# Function Calls in String Interpolation

## Overview

The KAY-O interpreter now supports **function calls within string interpolation**, allowing you to evaluate expressions with functions directly inside the `{{ }}` syntax.

## Syntax

```kayo
show -> "result = {{function_name(arguments)}}";
```

## Built-in Functions

The following built-in functions are now available for use in interpolation:

| Function | Arguments | Description | Example |
|----------|-----------|-------------|---------|
| `abs` | 1 | Absolute value | `{{abs(-5)}}` → 5 |
| `sqrt` | 1 | Square root | `{{sqrt(16)}}` → 4.0 |
| `pow` | 2 | Power/Exponentiation | `{{pow(2, 3)}}` → 8 |
| `max` | 1+ | Maximum value | `{{max(3, 7, 2)}}` → 7 |
| `min` | 1+ | Minimum value | `{{min(3, 7, 2)}}` → 2 |
| `len` | 1 | Length (of string) | `{{len("hello")}}` → 5 |

## Examples

### Simple Function Call
```kayo
show -> "The absolute value of -10 is {{abs(-10)}}";
```
Output: `The absolute value of -10 is 10`

### Multiple Arguments
```kayo
show -> "Maximum of 5, 12, 8 is {{max(5, 12, 8)}}";
```
Output: `Maximum of 5, 12, 8 is 12`

### With Variables
```kayo
let x:int = 5;
let y:int = 3;
show -> "{{pow(x, y)}} = {{pow(x, y)}}";
```
Output: `125 = 125`

### Nested Function Calls
```kayo
show -> "sqrt(abs(-16)) = {{sqrt(abs(-16))}}";
```
Output: `sqrt(abs(-16)) = 4.0`

### Combined with Arithmetic
```kayo
show -> "Value: {{abs(-5) * 2}}";
```
Output: `Value: 10`

## Implementation Details

### Parser Changes
- Added `FunctionCall` AST node class to represent function calls
- Updated expression parsing to recognize function call syntax: `identifier(args)`

### Interpreter Changes
- Enhanced `evaluate()` method to handle `FunctionCall` nodes
- Added `call_function()` method to execute built-in functions
- Updated `parse_simple_expr()` and `parse_expr()` methods to parse function calls with:
  - Single arguments: `func(arg)`
  - Multiple arguments: `func(arg1, arg2, arg3)`
  - Nested calls: `func1(func2(arg))`
  - Argument expressions: `func(expr1 + expr2)`

### Key Features
✅ Single and multiple argument support
✅ Nested function calls
✅ Argument expressions (can be any valid expression)
✅ Proper parenthesis tracking for complex expressions
✅ Error handling with informative messages

## Testing

Run the test file to verify the implementation:
```bash
python test_function_calls.py
```

Or run the user example test:
```bash
python test_user_example.py
```

## Example Use Case

```kayo
let measurement:real = -42.5;
show -> "Absolute value: {{abs(measurement)}}";
show -> "Distance from origin: {{sqrt(abs(measurement))}}";
show -> "Maximum distance: {{max(abs(measurement), 50)}}";
```

This would output:
```
Absolute value: 42.5
Distance from origin: 6.519202405202649
Maximum distance: 50
```

## Future Enhancements

Potential additions:
- User-defined functions (def statement)
- More built-in functions (floor, ceil, round, etc.)
- Function variables/function pointers
- Lambda expressions
