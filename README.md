# 工程计算助手 | Engineering Calculator

一个面向电气学习者和初学者的 Python 命令行小工具。项目使用 Python 标准库，不需要安装第三方依赖。

## 功能

- 欧姆定律：计算电压、电流和电阻
- 电功率：根据电压和电流计算功率
- 单位换算：
  - 电压：V、mV、kV
  - 电流：A、mA、μA
  - 电阻：Ω、kΩ、MΩ
- 输入检查和中文错误提示
- 使用 Python `unittest` 的自动化测试

## 环境要求

- Python 3.9 或更高版本
- Windows、macOS 或 Linux

## 快速开始

1. 下载或克隆本仓库。
2. 在项目文件夹中打开终端。
3. 运行：

```bash
python engineering_calculator.py
```

如果你的电脑使用 `python3` 命令：

```bash
python3 engineering_calculator.py
```

## 运行测试

在项目根目录运行：

```bash
python -m unittest discover -s tests -v
```

## 计算公式

| 名称 | 公式 | 说明 |
|---|---|---|
| 电压 | U = I × R | 电流乘以电阻 |
| 电流 | I = U / R | 电压除以电阻 |
| 电阻 | R = U / I | 电压除以电流 |
| 电功率 | P = U × I | 电压乘以电流 |

符号：U 为电压（V），I 为电流（A），R 为电阻（Ω），P 为功率（W）。

## 项目结构

```text
engineering-calculator/
├── engineering_calculator.py
├── tests/
│   └── test_engineering_calculator.py
├── README.md
├── LICENSE
├── CONTRIBUTING.md
└── .gitignore
```

## 适用范围与安全说明

本工具用于学习和基础计算。计算结果取决于输入值及所用公式，不替代专业电气设计、设备说明书、现场测量或安全审查。请勿仅凭本工具结果进行带电操作或安全关键决策。

## 参与贡献

欢迎提交 Issue 报告问题，或提交 Pull Request 改进代码、测试和文档。请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 许可证

本项目采用 MIT License，详见 [LICENSE](LICENSE)。
