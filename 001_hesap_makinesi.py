import ast
import math
import operator


_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def calculate(expression: str) -> int | float:
    """Evaluate a small arithmetic expression without executing Python code."""
    if not isinstance(expression, str) or not expression.strip():
        raise ValueError("İşlem boş olamaz.")
    if len(expression) > 120:
        raise ValueError("İşlem çok uzun.")

    try:
        tree = ast.parse(expression, mode="eval")
    except SyntaxError as exc:
        raise ValueError("Geçersiz matematiksel ifade.") from exc

    if sum(1 for _ in ast.walk(tree)) > 50:
        raise ValueError("İşlem çok karmaşık.")

    def visit(node):
        if isinstance(node, ast.Expression):
            return visit(node.body)
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            value = node.value
        elif isinstance(node, ast.UnaryOp) and type(node.op) in _OPERATORS:
            value = _OPERATORS[type(node.op)](visit(node.operand))
        elif isinstance(node, ast.BinOp) and type(node.op) in _OPERATORS:
            left = visit(node.left)
            right = visit(node.right)
            if isinstance(node.op, ast.Pow) and abs(right) > 100:
                raise ValueError("Üs değeri çok büyük.")
            value = _OPERATORS[type(node.op)](left, right)
        else:
            raise ValueError("Yalnızca temel matematik işlemleri desteklenir.")

        if isinstance(value, complex) or not math.isfinite(value) or abs(value) > 1e100:
            raise ValueError("Sonuç hesaplanamayacak kadar büyük.")
        return value

    try:
        return visit(tree)
    except (ZeroDivisionError, OverflowError) as exc:
        raise ValueError("Sıfıra bölme veya sayı sınırı hatası.") from exc


def run_app():
    import tkinter as tk
    from tkinter import messagebox

    root = tk.Tk()
    root.title("001 - Hesap Makinesi")
    root.geometry("320x220")
    entry = tk.Entry(root, width=20, font=("Arial", 16), justify="right")
    entry.pack(pady=15)

    def calculate_from_input():
        try:
            result = calculate(entry.get())
            entry.delete(0, tk.END)
            entry.insert(0, str(result))
        except ValueError as exc:
            messagebox.showerror("Hata", str(exc))

    tk.Button(
        root,
        text="Hesapla (=)",
        command=calculate_from_input,
        bg="#4CAF50",
        fg="white",
        width=15,
    ).pack(pady=10)
    root.mainloop()


if __name__ == "__main__":
    run_app()
