"""工程计算助手：面向初学者的命令行电学计算工具。"""

def calculate_voltage(current: float, resistance: float) -> float:
    """根据欧姆定律 U = I × R 计算电压（V）。"""
    _require_nonnegative(current, "电流")
    _require_nonnegative(resistance, "电阻")
    return current * resistance


def calculate_current(voltage: float, resistance: float) -> float:
    """根据 I = U / R 计算电流（A）。"""
    _require_nonnegative(voltage, "电压")
    _require_positive(resistance, "电阻")
    return voltage / resistance


def calculate_resistance(voltage: float, current: float) -> float:
    """根据 R = U / I 计算电阻（Ω）。"""
    _require_nonnegative(voltage, "电压")
    _require_positive(current, "电流")
    return voltage / current


def calculate_power(voltage: float, current: float) -> float:
    """根据 P = U × I 计算电功率（W）。"""
    _require_nonnegative(voltage, "电压")
    _require_nonnegative(current, "电流")
    return voltage * current


def convert_voltage(value: float, from_unit: str, to_unit: str) -> float:
    """在 V、mV、kV 之间换算。"""
    factors = {"V": 1.0, "mV": 0.001, "kV": 1000.0}
    return _convert(value, from_unit, to_unit, factors)


def convert_current(value: float, from_unit: str, to_unit: str) -> float:
    """在 A、mA、μA 之间换算。"""
    factors = {"A": 1.0, "mA": 0.001, "μA": 0.000001}
    return _convert(value, from_unit, to_unit, factors)


def convert_resistance(value: float, from_unit: str, to_unit: str) -> float:
    """在 Ω、kΩ、MΩ 之间换算。"""
    factors = {"Ω": 1.0, "kΩ": 1000.0, "MΩ": 1000000.0}
    return _convert(value, from_unit, to_unit, factors)


def _require_nonnegative(value: float, name: str) -> None:
    if value < 0:
        raise ValueError(f"{name}不能小于 0。")


def _require_positive(value: float, name: str) -> None:
    if value <= 0:
        raise ValueError(f"{name}必须大于 0。")


def _convert(value: float, from_unit: str, to_unit: str, factors: dict) -> float:
    if value < 0:
        raise ValueError("数值不能小于 0。")
    if from_unit not in factors or to_unit not in factors:
        available = "、".join(factors)
        raise ValueError(f"单位不支持。可用单位：{available}")
    return value * factors[from_unit] / factors[to_unit]


def _read_number(prompt: str) -> float:
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
            if value < 0:
                print("请输入大于或等于 0 的数值。")
                continue
            return value
        except ValueError:
            print("输入无效，请输入数字，例如 12 或 3.5。")


def run() -> None:
    print("\n================================")
    print("       工程计算助手")
    print("  Engineering Calculator")
    print("================================")
    while True:
        print("\n请选择功能：")
        print("1. 根据电流和电阻计算电压（U = I × R）")
        print("2. 根据电压和电阻计算电流（I = U / R）")
        print("3. 根据电压和电流计算电阻（R = U / I）")
        print("4. 计算电功率（P = U × I）")
        print("5. 电压单位换算（V / mV / kV）")
        print("6. 电流单位换算（A / mA / μA）")
        print("7. 电阻单位换算（Ω / kΩ / MΩ）")
        print("0. 退出")
        choice = input("请输入选项：").strip()

        try:
            if choice == "1":
                i = _read_number("请输入电流 I（A）：")
                r = _read_number("请输入电阻 R（Ω）：")
                print(f"计算结果：电压 U = {calculate_voltage(i, r):g} V")
            elif choice == "2":
                u = _read_number("请输入电压 U（V）：")
                r = _read_number("请输入电阻 R（Ω，必须大于 0）：")
                print(f"计算结果：电流 I = {calculate_current(u, r):g} A")
            elif choice == "3":
                u = _read_number("请输入电压 U（V）：")
                i = _read_number("请输入电流 I（A，必须大于 0）：")
                print(f"计算结果：电阻 R = {calculate_resistance(u, i):g} Ω")
            elif choice == "4":
                u = _read_number("请输入电压 U（V）：")
                i = _read_number("请输入电流 I（A）：")
                print(f"计算结果：电功率 P = {calculate_power(u, i):g} W")
            elif choice in {"5", "6", "7"}:
                configs = {
                    "5": ("电压", "V、mV、kV", convert_voltage),
                    "6": ("电流", "A、mA、μA", convert_current),
                    "7": ("电阻", "Ω、kΩ、MΩ", convert_resistance),
                }
                name, units, converter = configs[choice]
                value = _read_number(f"请输入{ name }数值：")
                from_unit = input(f"原单位（{units}）：").strip()
                to_unit = input(f"目标单位（{units}）：").strip()
                print(f"换算结果：{converter(value, from_unit, to_unit):g} {to_unit}")
            elif choice == "0":
                print("感谢使用，再见！")
                break
            else:
                print("没有这个选项，请重新输入。")
        except ValueError as error:
            print(f"无法计算：{error}")


if __name__ == "__main__":
    run()
