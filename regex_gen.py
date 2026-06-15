#!/usr/bin/env python3
import argparse
import json
import os
import re
from pathlib import Path
from typing import List, Dict, Optional, Tuple

import sys
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich import box

console = Console(force_terminal=True)
TEMPLATE_FILE = Path.home() / ".regex_gen_templates.json"
CHECK_OK = "OK"
CHECK_FAIL = "FAIL"

DEFAULT_TEMPLATES = {
    "port": {"min": 1, "max": 65535, "decimal": 0, "desc": "端口号"},
    "age": {"min": 0, "max": 150, "decimal": 0, "desc": "年龄"},
    "percent": {"min": 0, "max": 100, "decimal": 2, "desc": "百分比"},
    "price": {"min": 0, "max": 999999.99, "decimal": 2, "desc": "价格"},
    "score": {"min": 0, "max": 10, "decimal": 1, "desc": "评分"},
    "year": {"min": 1900, "max": 2100, "decimal": 0, "desc": "年份"},
    "month": {"min": 1, "max": 12, "decimal": 0, "desc": "月份"},
    "day": {"min": 1, "max": 31, "decimal": 0, "desc": "日期"},
}


def _generate_int_regex(min_val: int, max_val: int) -> str:
    if min_val < 0 and max_val < 0:
        pos_pattern = _generate_int_regex(abs(max_val), abs(min_val))
        if "|" in pos_pattern:
            return f"-({pos_pattern})"
        return f"-{pos_pattern}"
    if min_val < 0:
        pos_part = _generate_int_regex(0, max_val)
        neg_part = _generate_int_regex(1, abs(min_val))
        return f"-({neg_part})|({pos_part})"

    min_str, max_str = str(min_val), str(max_val)
    min_len, max_len = len(min_str), len(max_str)

    patterns = []

    for length in range(min_len, max_len + 1):
        if length == min_len and length == max_len:
            patterns.append(_range_to_pattern(min_str, max_str))
        elif length == min_len:
            lower = min_str
            upper = "9" * length
            patterns.append(_range_to_pattern(lower, upper))
        elif length == max_len:
            lower = "1" + "0" * (length - 1)
            upper = max_str
            patterns.append(_range_to_pattern(lower, upper))
        else:
            if length == 1:
                patterns.append("[0-9]")
            else:
                patterns.append(f"[1-9][0-9]{{{length - 1}}}")

    if len(patterns) == 1:
        return patterns[0]
    return "|".join(f"({p})" for p in patterns)


def _range_to_pattern(min_str: str, max_str: str) -> str:
    if min_str == max_str:
        return min_str

    if len(min_str) == 1:
        if min_str == "0" and max_str == "9":
            return "[0-9]"
        if int(max_str) - int(min_str) == 1:
            return f"[{min_str}{max_str}]"
        return f"[{min_str}-{max_str}]"

    prefix = ""
    for i in range(len(min_str)):
        if min_str[i] == max_str[i]:
            prefix += min_str[i]
        else:
            break

    if prefix:
        suffix_min = min_str[len(prefix):]
        suffix_max = max_str[len(prefix):]
        if not suffix_min:
            return prefix
        suffix_pattern = _range_to_pattern(suffix_min, suffix_max)
        if "|" in suffix_pattern:
            return f"{prefix}({suffix_pattern})"
        return prefix + suffix_pattern

    first_min, first_max = min_str[0], max_str[0]
    parts = []

    if int(first_min) < int(first_max) - 1:
        parts.append(f"[{first_min}-{str(int(first_max) - 1)}][0-9]{{{len(min_str) - 1}}}")
    elif int(first_min) == int(first_max) - 1:
        parts.append(f"{first_min}[0-9]{{{len(min_str) - 1}}}")

    if int(first_min) < int(first_max):
        suffix_min = "0" * (len(min_str) - 1)
        suffix_max = max_str[1:]
        if suffix_min == suffix_max:
            parts.append(f"{first_max}{suffix_min}")
        else:
            suffix_pattern = _range_to_pattern(suffix_min, suffix_max)
            if "|" in suffix_pattern:
                parts.append(f"{first_max}({suffix_pattern})")
            else:
                parts.append(f"{first_max}{suffix_pattern}")

    if first_min != "0" or len(min_str) == 1:
        suffix_min = min_str[1:]
        suffix_max = "9" * (len(min_str) - 1)
        if suffix_min == suffix_max:
            parts.insert(0, f"{first_min}{suffix_min}")
        else:
            suffix_pattern = _range_to_pattern(suffix_min, suffix_max)
            if "|" in suffix_pattern:
                parts.insert(0, f"{first_min}({suffix_pattern})")
            else:
                parts.insert(0, f"{first_min}{suffix_pattern}")

    return "|".join(f"({p})" for p in parts)


def generate_number_regex(min_val: float, max_val: float, decimal: int = 0) -> Tuple[str, str]:
    if decimal == 0:
        int_min, int_max = int(min_val), int(max_val)
        pattern = _generate_int_regex(int_min, int_max)
        full_regex = f"^({pattern})$"
        desc = f"整数 {int_min} ~ {int_max}"
        return full_regex, desc

    int_min = int(min_val)
    int_max = int(max_val)

    has_min_fraction = (min_val != int(min_val))
    has_max_fraction = (max_val != int(max_val))

    parts = []

    def _boundary_decimal_pattern(val: float, is_lower: bool) -> str:
        if val < 0:
            if is_lower:
                return f"(\\.0{{1,{decimal}}})?"
            else:
                return f"(\\.[0-9]{{1,{decimal}}})?"
        elif val > 0:
            if is_lower:
                return f"(\\.[0-9]{{1,{decimal}}})?"
            else:
                return f"(\\.0{{1,{decimal}}})?"
        else:
            if is_lower:
                return f"(\\.[0-9]{{1,{decimal}}})?"
            else:
                return f"(\\.0{{1,{decimal}}})?"

    if int_min < int_max:
        if int_min + 1 <= int_max - 1:
            mid_pattern = _generate_int_regex(int_min + 1, int_max - 1)
            parts.append(f"({mid_pattern})(\\.[0-9]{{1,{decimal}}})?")

        if has_min_fraction:
            min_int_part = str(int_min)
            min_frac = min_val - int_min
            min_frac_str = f"{min_frac:.{decimal}f}".split(".")[1]
            max_frac_str = "9" * decimal
            frac_pattern = _range_to_pattern(min_frac_str, max_frac_str)
            parts.append(f"{min_int_part}\\.({frac_pattern})")
        else:
            dec_pat = _boundary_decimal_pattern(min_val, is_lower=True)
            parts.append(f"{int_min}{dec_pat}")

        if has_max_fraction:
            max_int_part = str(int_max)
            max_frac = max_val - int_max
            max_frac_str = f"{max_frac:.{decimal}f}".split(".")[1]
            min_frac_str = "0" * decimal
            frac_pattern = _range_to_pattern(min_frac_str, max_frac_str)
            parts.append(f"{max_int_part}\\.({frac_pattern})")
        else:
            dec_pat = _boundary_decimal_pattern(max_val, is_lower=False)
            parts.append(f"{int_max}{dec_pat}")

    else:
        int_part = str(int_min)
        if has_min_fraction or has_max_fraction:
            min_frac = min_val - int_min
            max_frac = max_val - int_max
            min_frac_str = f"{min_frac:.{decimal}f}".split(".")[1]
            max_frac_str = f"{max_frac:.{decimal}f}".split(".")[1]
            frac_pattern = _range_to_pattern(min_frac_str, max_frac_str)
            parts.append(f"{int_part}\\.({frac_pattern})")
        else:
            parts.append(f"{int_part}(\\.0{{1,{decimal}}})?")

    pattern = "|".join(f"({p})" for p in parts)
    full_regex = f"^({pattern})$"
    desc = f"小数 {min_val} ~ {max_val} (最多{decimal}位小数)"
    return full_regex, desc


def parse_config_file(filepath: Path) -> List[Dict]:
    configs = []
    with open(filepath, "r", encoding="utf-8") as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue

            parts = [p.strip() for p in line.split(",")]
            if len(parts) < 3:
                console.print(f"[yellow]警告: 第{line_num}行格式错误，跳过: {line}[/yellow]")
                continue

            try:
                config = {
                    "name": parts[0],
                    "min": float(parts[1]),
                    "max": float(parts[2]),
                    "decimal": int(parts[3]) if len(parts) > 3 else 0,
                    "desc": parts[4] if len(parts) > 4 else "",
                }
                configs.append(config)
            except (ValueError, IndexError) as e:
                console.print(f"[yellow]警告: 第{line_num}行解析失败 {e}: {line}[/yellow]")
    return configs


def parse_test_file(filepath: Path) -> Dict[str, List[str]]:
    tests = {}
    current_name = None
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("[") and line.endswith("]"):
                current_name = line[1:-1]
                tests[current_name] = []
            elif current_name:
                tests[current_name].append(line)
    return tests


def _fmt_num(val: float, decimal: int) -> float:
    if decimal == 0:
        return int(val)
    return val


def generate_code_snippets(name: str, regex: str, min_val: float, max_val: float, decimal: int) -> Dict[str, str]:
    disp_min = _fmt_num(min_val, decimal)
    disp_max = _fmt_num(max_val, decimal)

    py_code = f'''def validate_{name}(value):
    """校验{name}: {disp_min} ~ {disp_max}"""
    pattern = r"{regex}"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return {min_val} <= num <= {max_val}'''

    js_code = f'''function validate{name[0].upper()}{name[1:]}(value) {{
    // 校验{name}: {disp_min} ~ {disp_max}
    const pattern = /{regex}/;
    if (!pattern.test(String(value))) {{
        return false;
    }}
    const num = parseFloat(value);
    return num >= {min_val} && num <= {max_val};
}}'''

    return {"python": py_code, "javascript": js_code}


def save_template(name: str, config: Dict):
    templates = load_templates()
    templates[name] = config
    with open(TEMPLATE_FILE, "w", encoding="utf-8") as f:
        json.dump(templates, f, ensure_ascii=False, indent=2)
    console.print(f"[green]{CHECK_OK} 模板 '{name}' 已保存[/green]")


def load_templates() -> Dict:
    if not TEMPLATE_FILE.exists():
        with open(TEMPLATE_FILE, "w", encoding="utf-8") as f:
            json.dump(DEFAULT_TEMPLATES, f, ensure_ascii=False, indent=2)
        return DEFAULT_TEMPLATES.copy()
    with open(TEMPLATE_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def list_templates():
    templates = load_templates()
    table = Table(title="可用正则模板", box=box.ROUNDED, show_lines=True)
    table.add_column("模板名", style="cyan", no_wrap=True)
    table.add_column("最小值", style="green")
    table.add_column("最大值", style="green")
    table.add_column("小数位", style="yellow")
    table.add_column("描述", style="magenta")

    for name, cfg in templates.items():
        table.add_row(
            name,
            str(cfg.get("min", "-")),
            str(cfg.get("max", "-")),
            str(cfg.get("decimal", "0")),
            cfg.get("desc", "")
        )
    console.print(table)


def test_regex(regex: str, test_cases: List[str]) -> List[Tuple[str, bool, str]]:
    results = []
    pattern = re.compile(regex)
    for test in test_cases:
        match = pattern.match(test)
        status = bool(match)
        note = f"{CHECK_OK} 匹配" if status else f"{CHECK_FAIL} 不匹配"
        results.append((test, status, note))
    return results


def export_markdown(results: List[Dict], filepath: Path):
    lines = [
        "# 数字区间正则表达式文档",
        "",
        "> 本文档由 regex_gen.py 自动生成",
        "",
        "## 正则表达式列表",
        "",
        "| 名称 | 区间 | 小数位 | 正则表达式 | 描述 |",
        "|------|------|--------|------------|------|",
    ]

    for r in results:
        lines.append(
            f"| {r['name']} | {r['min']} ~ {r['max']} | {r['decimal']} | `{r['regex']}` | {r['desc']} |"
        )

    lines.extend(["", "## Python 校验代码", ""])
    for r in results:
        lines.extend([f"### {r['name']}", "", "```python", r['code_python'], "```", ""])

    lines.extend(["", "## JavaScript 校验代码", ""])
    for r in results:
        lines.extend([f"### {r['name']}", "", "```javascript", r['code_javascript'], "```", ""])

    with open(filepath, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    console.print(f"[green]{CHECK_OK} Markdown文档已导出到: {filepath}[/green]")


def display_results(results: List[Dict]):
    table = Table(title="生成的正则表达式", box=box.ROUNDED, show_lines=True)
    table.add_column("#", style="dim", justify="right")
    table.add_column("名称", style="cyan", no_wrap=True)
    table.add_column("区间", style="green")
    table.add_column("小数位", style="yellow", justify="center")
    table.add_column("正则表达式", style="magenta", overflow="fold")
    table.add_column("描述", style="white")

    for i, r in enumerate(results, 1):
        table.add_row(
            str(i),
            r['name'],
            f"{r['min']} ~ {r['max']}",
            str(r['decimal']),
            Text(r['regex'], style="magenta"),
            r['desc']
        )
    console.print(table)


def display_test_results(name: str, test_results: List[Tuple[str, bool, str]]):
    table = Table(title=f"正则测试结果 - {name}", box=box.ROUNDED)
    table.add_column("测试用例", style="cyan")
    table.add_column("状态", style="green")
    table.add_column("说明", style="white")

    for case, status, note in test_results:
        status_style = "green" if status else "red"
        status_text = f"{CHECK_OK} PASS" if status else f"{CHECK_FAIL} FAIL"
        table.add_row(case, Text(status_text, style=status_style), note)

    console.print(table)

    passed = sum(1 for _, s, _ in test_results if s)
    total = len(test_results)
    console.print(f"[bold]总计: {passed}/{total} 通过[/bold]")


def process_config(config: Dict) -> Dict:
    min_val = config['min']
    max_val = config['max']
    decimal = config['decimal']
    regex, desc = generate_number_regex(min_val, max_val, decimal)
    codes = generate_code_snippets(config['name'], regex, min_val, max_val, decimal)
    return {
        "name": config['name'],
        "min": _fmt_num(min_val, decimal),
        "max": _fmt_num(max_val, decimal),
        "decimal": decimal,
        "desc": config.get('desc', desc),
        "regex": regex,
        "code_python": codes['python'],
        "code_javascript": codes['javascript'],
    }


def main():
    parser = argparse.ArgumentParser(
        description="数字区间正则表达式批量生成工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  # 单次生成
  python regex_gen.py --name age --min 0 --max 150 --decimal 0

  # 批量生成
  python regex_gen.py --name port,price,score --min 1,0,0 --max 65535,9999.99,10 --decimal 0,2,1

  # 从文件批量读取
  python regex_gen.py -f config.txt

  # 使用模板
  python regex_gen.py --template port

  # 保存模板
  python regex_gen.py --name myrange --min 10 --max 200 --save-template myrange

  # 正则测试
  python regex_gen.py --template port --test-file test_cases.txt

  # 导出Markdown
  python regex_gen.py -f config.txt --export docs/regex_rules.md

  # 输出代码文件
  python regex_gen.py -f config.txt --output-js validate.js --output-py validate.py
        """
    )

    parser.add_argument("--name", help="规则名称，多个用逗号分隔")
    parser.add_argument("--min", help="最小值，多个用逗号分隔")
    parser.add_argument("--max", help="最大值，多个用逗号分隔")
    parser.add_argument("--decimal", help="小数位数，多个用逗号分隔", default="0")
    parser.add_argument("--desc", help="描述，多个用逗号分隔")

    parser.add_argument("-f", "--file", help="批量配置文件路径")
    parser.add_argument("--test-file", help="测试用例文件路径")

    parser.add_argument("-t", "--template", help="使用预定义模板")
    parser.add_argument("--save-template", help="将当前配置保存为模板")
    parser.add_argument("--list-templates", action="store_true", help="列出所有可用模板")

    parser.add_argument("--export", help="导出Markdown文档路径")
    parser.add_argument("--output-js", help="输出JavaScript代码文件路径")
    parser.add_argument("--output-py", help="输出Python代码文件路径")

    parser.add_argument("--no-table", action="store_true", help="不显示结果表格")

    args = parser.parse_args()

    if args.list_templates:
        list_templates()
        return

    configs = []

    if args.file:
        filepath = Path(args.file)
        if not filepath.exists():
            console.print(f"[red]错误: 配置文件不存在: {filepath}[/red]")
            return
        configs = parse_config_file(filepath)
    elif args.template:
        templates = load_templates()
        template_names = [t.strip() for t in args.template.split(",")]
        for tpl_name in template_names:
            if tpl_name not in templates:
                console.print(f"[red]错误: 模板 '{tpl_name}' 不存在[/red]")
                list_templates()
                return
            tpl = templates[tpl_name]
            configs.append({
                "name": tpl_name,
                "min": tpl['min'],
                "max": tpl['max'],
                "decimal": tpl.get('decimal', 0),
                "desc": tpl.get('desc', ''),
            })
    elif args.name and args.min and args.max:
        names = [n.strip() for n in args.name.split(",")]
        mins = [float(m.strip()) for m in args.min.split(",")]
        maxs = [float(m.strip()) for m in args.max.split(",")]
        decimals = [int(d.strip()) for d in args.decimal.split(",")]
        descs = args.desc.split(",") if args.desc else [""] * len(names)

        max_len = max(len(names), len(mins), len(maxs))
        for i in range(max_len):
            configs.append({
                "name": names[i % len(names)],
                "min": mins[i % len(mins)],
                "max": maxs[i % len(maxs)],
                "decimal": decimals[i % len(decimals)],
                "desc": descs[i % len(descs)].strip(),
            })
    else:
        parser.print_help()
        return

    if not configs:
        console.print("[red]错误: 没有有效的配置[/red]")
        return

    if args.save_template:
        if len(configs) != 1:
            console.print("[red]错误: 保存模板时只能有一个配置[/red]")
            return
        save_template(args.save_template, configs[0])

    results = []
    for cfg in configs:
        try:
            result = process_config(cfg)
            results.append(result)
        except Exception as e:
            console.print(f"[red]处理配置 {cfg.get('name', '?')} 时出错: {e}[/red]")

    if not args.no_table and results:
        display_results(results)

    if args.test_file:
        test_filepath = Path(args.test_file)
        if test_filepath.exists():
            tests = parse_test_file(test_filepath)
            for r in results:
                if r['name'] in tests:
                    test_results = test_regex(r['regex'], tests[r['name']])
                    display_test_results(r['name'], test_results)
        else:
            console.print(f"[yellow]警告: 测试文件不存在: {test_filepath}[/yellow]")

    if args.export and results:
        export_markdown(results, Path(args.export))

    if args.output_js and results:
        js_content = "// 自动生成的数字校验函数\n\n"
        js_content += "\n\n".join(r['code_javascript'] for r in results)
        with open(args.output_js, "w", encoding="utf-8") as f:
            f.write(js_content + "\n")
        console.print(f"[green]{CHECK_OK} JavaScript代码已输出到: {args.output_js}[/green]")

    if args.output_py and results:
        py_content = "# 自动生成的数字校验函数\nimport re\n\n\n"
        py_content += "\n\n\n".join(r['code_python'] for r in results)
        with open(args.output_py, "w", encoding="utf-8") as f:
            f.write(py_content + "\n")
        console.print(f"[green]{CHECK_OK} Python代码已输出到: {args.output_py}[/green]")

    console.print(Panel.fit(
        f"[bold green]{CHECK_OK} 成功生成 {len(results)} 个正则表达式[/bold green]",
        border_style="green"
    ))


if __name__ == "__main__":
    main()
