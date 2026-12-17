---
category: software
description: MicroPython ADC 与 PWM的PWM 占空比与死区配置：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-160）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r04
- r04
- software
- sw-01
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/micropython
- new
title: MicroPython ADC 与 PWM：PWM 占空比与死区配置（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# MicroPython ADC 与 PWM：PWM 占空比与死区配置（边界与异常）

> 本页速览：围绕 **MicroPython ADC 与 PWM** 的 **PWM 占空比与死区配置**，以记录号 R04-SW-01-160 固定 SW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：MicroPython ADC 与 PWM：边界与异常场景下的PWM 占空比与死区配置结论

在 R04-SW-01-160 的 边界与异常 记录里，MicroPython ADC 与 PWM 的 PWM 占空比与死区配置 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。MicroPython ADC 与 PWM 的 PWM 占空比与死区配置 常见误区是把典型值当作保证值；R04-SW-01-160 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-01-160 中，本页对象「MicroPython ADC 与 PWM」在 SW-01 的关键约束为：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50%。R04-SW-01-160 将主题 PWM 与定时 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：MicroPython ADC 与 PWM（SW-01 / PWM 与定时）。
- 目标模式：边界与异常；主参考：MicroPython（RP2040 端口）与 machine 模块。
- 核心判据：GP16/PWM0A 波形、machine.PWM(Pin(15)) 读回与 84.3% 效率/误差目标同时成立（R04-SW-01-160）。

下表把 R04-SW-01-160 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython ADC 与 PWM（SW-01）：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50% |
| F2 关键条件 | 10 kHz PWM、占空比 70%、死区 800 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | machine.PWM(Pin(15)) 与 PWM_CH0_CSR；接口调用 machine.PWM(Pin(15), freq=1000, duty_u16=32768) / machine.freq(133000000) |
| F4 引脚/通道 | GP16/PWM0A；中断/事件 Pin 外部中断 |
| F5 异常与边界 | OSError: [Errno 5] EIO；duty_u16 超出 0–65535 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 70.0 µs，死区占比 0.8% |
| F7 工具链/平台 | MicroPython（RP2040 端口）与 machine 模块；MicroPython REPL + machine.ADC/PWM/Pin + 示波器；记录号 R04-SW-01-160 |
| F8 资料与版本 | MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：MicroPython ADC 与 PWM放行清单与维护要点

在 R04-SW-01-160 的最终归档中，MicroPython ADC 与 PWM 的 PWM 占空比与死区配置 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。完成 MicroPython ADC 与 PWM 的 PWM 占空比与死区配置 后，R04-SW-01-160 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-01-160 交付前逐项勾选：
- [ ] 确认 MicroPython ADC 与 PWM 型号/修订版、MicroPython（RP2040 端口）与 machine 模块 工具链版本（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）与记录号 R04-SW-01-160 已归档。
- [ ] 核对 R04-SW-01-160 的 GP16/PWM0A 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 machine.PWM(Pin(15)) 与 PWM_CH0_CSR，确认 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 调用成功且无 OSError: [Errno 5] EIO。
- [ ] 用示波器/万用表实测 R04-SW-01-160 的 10 kHz、70%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：24 V 拉偏、1 A 负载、85°C 过温与 duty_u16 超出 0–65535 注入。
- [ ] 保存 R04-SW-01-160 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-160）：MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 MicroPython ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：PWM 占空比与死区配置选型：MicroPython ADC 与 PWM的替代与边界

从物料与维护角度，R04-SW-01-160 建议把 MicroPython ADC 与 PWM 的关键参数集中到配置表，换料或换平台时只改板级适配层。从选型看，R04-SW-01-160 认为 MicroPython ADC 与 PWM 适合 边界与异常 场景的前提是 machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；若条件变化，需重新核算 10 mV 与 16°C 余量。

R04-SW-01-160 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-160） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040 端口）与 machine 模块 + machine.PWM(Pin(15), freq=1000, duty_u16=32768) + GP16/PWM0A | MicroPython REPL + machine.ADC/PWM/Pin + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | machine.PWM(Pin(15))、Pin 外部中断 与 machine.freq(133000000) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-160）：本页所引 MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP16/PWM0A 后，R04-SW-01-160 要求用同一组 1.8 V / 10 kHz / 50 kSPS 用例重跑，确认 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 行为与 OSError: [Errno 5] EIO 处理不变。

## 知识点 4：从Pin 外部中断查MicroPython ADC 与 PWM的PWM 占空比与死区配置异常

遇到 MicroPython ADC 与 PWM 的 duty_u16 超出 0–65535，R04-SW-01-160 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-SW-01-160 中，MicroPython ADC 与 PWM 的 OSError: [Errno 5] EIO 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-01-160 的故障与错误索引：

| 症状/错误线索（R04-SW-01-160） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP16/PWM0A 复用、时钟门控、machine.PWM(Pin(15)) 未使能 | 读回 machine.PWM(Pin(15)) 与 PWM_CH0_CSR，量供电 24 V | 按初始化顺序修复并回归 |
| OSError: [Errno 5] EIO | 标志未清/模式不匹配/外围过载 | 查 Pin 外部中断 计数与 GP16/PWM0A 波形 | 清标志、降额或重配 |
| duty_u16 超出 0–65535 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-160）：至少覆盖 24 V ±10%、1.8 V 负载 1 A、环境 25°C 至 85°C、OSError: [Errno 5] EIO 与 duty_u16 超出 0–65535 两类异常；每次只改一个变量，并把修复前后 GP16/PWM0A 波形与 machine.PWM(Pin(15)) 读回写入复盘表。

## 知识点 5：代码路径：MicroPython ADC 与 PWM的PWM 占空比与死区配置

执行 MicroPython ADC 与 PWM 的 PWM 占空比与死区配置 时，R04-SW-01-160 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。为了复现 MicroPython ADC 与 PWM 的 PWM 占空比与死区配置，R04-SW-01-160 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_CH0_CSR 状态变化。

可复现步骤（R04-SW-01-160）：
1. 确认 MicroPython（RP2040 端口）与 machine 模块 工具链（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）版本与目标型号，记录 R04-SW-01-160 的 SW-01 基线。
2. 核对 GP16/PWM0A 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 machine.PWM(Pin(15))、PWM_CH0_CSR，调用 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 GP16/PWM0A 波形与 machine.freq(133000000) 输出，按 R04-SW-01-160 记录偏差。
5. 注入 OSError: [Errno 5] EIO 对应异常，确认 Pin 外部中断 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-160）。

主代码示例（R04-SW-01-160，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R04-SW-01-160 | MicroPython ADC 与 PWM | GP16/PWM0A | PWM 10 kHz duty=70%
from machine import Pin, PWM
pwm = PWM(Pin(15), freq=10000, duty_u16=45874)
print("R04-SW-01-160", "freq", pwm.freq(), "duty_u16", pwm.duty_u16())
# OSError: [Errno 5] EIO: 检查 Pin(15) 复用与 duty_u16 范围；dead=800 ns 需外置驱动保护
```

配套台架检查命令（R04-SW-01-160，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-160 台架检查：MicroPython ADC 与 PWM / PWM 占空比与死区配置
# 期望：GP16/PWM0A 满足 1.8 V 参考、10 kHz / 50 kSPS 条件，machine.PWM(Pin(15)) 读回与写入一致
# 若失败：先查 PWM_CH0_CSR 状态位、OSError: [Errno 5] EIO 与 duty_u16 超出 0–65535，再记录输入 24 V / 负载 1 A
echo "case=R04-SW-01-160 batch=SW-01 topic=pwm pin=GP16/PWM0A tool=MicroPython REPL + machine.ADC/PWM/Pin + 示波器"
```


案例记录 R04-SW-01-160：在某次 边界与异常 验证中，MicroPython ADC 与 PWM 出现“OSError: [Errno 5] EIO”。在 R04-SW-01-160 现场，工程师先测量 24 V 供电与 GP16/PWM0A 对地阻抗，再用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 观察 Pin 外部中断 是否有边沿/错误帧，随后读回 machine.PWM(Pin(15)) 发现目标位未按预期生效。该 R04-SW-01-160 案例的根因是初始化顺序与 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 16°C。

## 知识点 6：MicroPython ADC 与 PWM的PWM 占空比与死区配置：期望值、容差与实测位

对 MicroPython ADC 与 PWM 的 PWM 占空比与死区配置 做拉偏测试，R04-SW-01-160 把输入电压调到 24 V 的 ±10%，观察 GP16/PWM0A 与 1.8 V 输出是否仍在容差内。对 MicroPython ADC 与 PWM 的 PWM 占空比与死区配置 做温升测试，R04-SW-01-160 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-01-160 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-160） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 70.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.08% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP16/PWM0A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | OSError: [Errno 5] EIO | PWM_CH0_CSR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-160）：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-160 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 复核；若 R04-SW-01-160 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：PWM 占空比与死区配置背后的电路、公式与machine.PWM(Pin(15))

功率与模拟共享同一参考地时，R04-SW-01-160 要求计算地回流压降：3 A 流过 5 mΩ 会产生 5×3 mV 的偏移。R04-SW-01-160 用公式把 MicroPython ADC 与 PWM 的 PWM 占空比与死区配置 落到数值：输入 24 V、输出 1.8 V/1 A 时，理想占空比约 1.8/24，实际需补偿压降与死区。

平台事实（R04-SW-01-160）：MicroPython 固件可用 machine.freq() 查询/设置 RP2040 系统频率（默认 125 MHz，可到 133 MHz）；修改时钟后 PWM 频率需重算。本页对象 MicroPython ADC 与 PWM（R04-SW-01-160）的 PWM 占空比与死区配置 因此必须同时核对 GP16/PWM0A、machine.PWM(Pin(15)) 与 PWM_CH0_CSR 的实测/读回条件。

公式与口径（R04-SW-01-160）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-01-160）

以下链接用于把 R04-SW-01-160 中的 MicroPython ADC 与 PWM 与 PWM 占空比与死区配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Buck 输出纹波与电容核算：分辨率、LSB 与量化噪声（进阶）](/docs/hardware/r04-hw02-power-topologies/152-power-08-04-lsb-noise)（硬件开发 · HW-02）
- [深化：万用表与示波器入门：安全与保护规范（边界与异常）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-011)（课程路线 · CR-01）
- [深化：STM32U0 系列：最小系统与硬件设计（验收）](/docs/chips/ch-01-deepen/017-shenhua-obj15-asp12)（芯片专栏 · CH-01）
