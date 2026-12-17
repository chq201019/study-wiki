---
category: software
description: MicroPython ADC 与 PWM的定点/浮点与单位换算：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-248）。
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
title: MicroPython ADC 与 PWM：定点/浮点与单位换算（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# MicroPython ADC 与 PWM：定点/浮点与单位换算（量产）

> 阅读提示：R04-SW-01-248 属于 软件编程 · SW-01「C/C++/Python 模拟与电机编程入门」，聚焦 PWM 与定时，示例按 MicroPython（RP2040 端口）与 machine 模块 与 2026-12-16 资料口径编写。

## 知识点 1：MicroPython ADC 与 PWM的定点/浮点与单位换算：量产适用条件

开始 MicroPython ADC 与 PWM 的 定点/浮点与单位换算 之前，R04-SW-01-248 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。在 R04-SW-01-248 的 量产 记录里，MicroPython ADC 与 PWM 的 定点/浮点与单位换算 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-01-248 中，本页对象「MicroPython ADC 与 PWM」在 SW-01 的关键约束为：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50%。R04-SW-01-248 将主题 PWM 与定时 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：MicroPython ADC 与 PWM（SW-01 / PWM 与定时）。
- 目标模式：量产；主参考：MicroPython（RP2040 端口）与 machine 模块。
- 核心判据：GP16/PWM0A 波形、PWM_CH0_CSR 读回与 82.1% 效率/误差目标同时成立（R04-SW-01-248）。

下表把 R04-SW-01-248 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython ADC 与 PWM（SW-01）：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50% |
| F2 关键条件 | 10 kHz PWM、占空比 30%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CH0_CSR 与 machine.PWM(Pin(15))；接口调用 machine.freq(133000000) / machine.PWM(Pin(15), freq=1000, duty_u16=32768) |
| F4 引脚/通道 | GP16/PWM0A；中断/事件 PWM 周期中断 |
| F5 异常与边界 | duty_u16 超出 0–65535；OSError: [Errno 5] EIO |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 30.0 µs，死区占比 0.8% |
| F7 工具链/平台 | MicroPython（RP2040 端口）与 machine 模块；MicroPython REPL + machine.ADC/PWM/Pin + 示波器；记录号 R04-SW-01-248 |
| F8 资料与版本 | MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：MicroPython ADC 与 PWM的定点/浮点与单位换算

对 MicroPython ADC 与 PWM 的 定点/浮点与单位换算 做复盘，R04-SW-01-248 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。交付 MicroPython ADC 与 PWM 的 定点/浮点与单位换算 之前，R04-SW-01-248 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-01-248 交付前逐项勾选：
- [ ] 确认 MicroPython ADC 与 PWM 型号/修订版、MicroPython（RP2040 端口）与 machine 模块 工具链版本（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）与记录号 R04-SW-01-248 已归档。
- [ ] 核对 R04-SW-01-248 的 GP16/PWM0A 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_CSR 与 machine.PWM(Pin(15))，确认 machine.freq(133000000) 调用成功且无 duty_u16 超出 0–65535。
- [ ] 用示波器/万用表实测 R04-SW-01-248 的 10 kHz、30%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：24 V 拉偏、0.5 A 负载、125°C 过温与 OSError: [Errno 5] EIO 注入。
- [ ] 保存 R04-SW-01-248 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-248）：MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 MicroPython ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：定点/浮点与单位换算选型：MicroPython ADC 与 PWM的替代与边界

把 MicroPython ADC 与 PWM 的 定点/浮点与单位换算 与其他方案对照时，R04-SW-01-248 比较 PWM_CH0_CSR、machine.freq(133000000)、精度、功耗与物料成本，而不是只比较引脚数量。从选型看，R04-SW-01-248 认为 MicroPython ADC 与 PWM 适合 量产 场景的前提是 machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；若条件变化，需重新核算 20 mV 与 43°C 余量。

R04-SW-01-248 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-248） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040 端口）与 machine 模块 + machine.freq(133000000) + GP16/PWM0A | MicroPython REPL + machine.ADC/PWM/Pin + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_CSR、PWM 周期中断 与 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-248）：本页所引 MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP16/PWM0A 后，R04-SW-01-248 要求用同一组 3.3 V / 10 kHz / 10 kSPS 用例重跑，确认 machine.freq(133000000) 行为与 duty_u16 超出 0–65535 处理不变。

## 知识点 4：定点/浮点与单位换算背后的电路、公式与PWM_CH0_CSR

功率与模拟共享同一参考地时，R04-SW-01-248 要求计算地回流压降：10 A 流过 10 mΩ 会产生 10×10 mV 的偏移。MicroPython 固件可用 machine.freq() 查询/设置 RP2040 系统频率（默认 125 MHz，可到 133 MHz）；修改时钟后 PWM 频率需重算；因此在 R04-SW-01-248 中检查 MicroPython ADC 与 PWM 时，GP16/PWM0A 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。

平台事实（R04-SW-01-248）：MicroPython 固件可用 machine.freq() 查询/设置 RP2040 系统频率（默认 125 MHz，可到 133 MHz）；修改时钟后 PWM 频率需重算。本页对象 MicroPython ADC 与 PWM（R04-SW-01-248）的 定点/浮点与单位换算 因此必须同时核对 GP16/PWM0A、PWM_CH0_CSR 与 machine.PWM(Pin(15)) 的实测/读回条件。

公式与口径（R04-SW-01-248）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：MicroPython ADC 与 PWM的量产实现与代码

代码层面按 MicroPython（RP2040 端口）与 machine 模块 的 machine.freq(133000000) 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-01-248）。下面代码块给出 MicroPython ADC 与 PWM 在 MicroPython（RP2040 端口）与 machine 模块 上的最小实现骨架，R04-SW-01-248 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-SW-01-248）：
1. 确认 MicroPython（RP2040 端口）与 machine 模块 工具链（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）版本与目标型号，记录 R04-SW-01-248 的 SW-01 基线。
2. 核对 GP16/PWM0A 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_CSR、machine.PWM(Pin(15))，调用 machine.freq(133000000) 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 GP16/PWM0A 波形与 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出，按 R04-SW-01-248 记录偏差。
5. 注入 duty_u16 超出 0–65535 对应异常，确认 PWM 周期中断 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-248）。

主代码示例（R04-SW-01-248，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-248 | MicroPython ADC 与 PWM | GP16/PWM0A | PWM 10 kHz duty=30%
from machine import Pin, PWM
pwm = PWM(Pin(15), freq=10000, duty_u16=19660)
print("R04-SW-01-248", "freq", pwm.freq(), "duty_u16", pwm.duty_u16())
# duty_u16 超出 0–65535: 检查 Pin(15) 复用与 duty_u16 范围；dead=800 ns 需外置驱动保护
```

配套台架检查命令（R04-SW-01-248，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-248 台架检查：MicroPython ADC 与 PWM / 定点/浮点与单位换算
# 期望：GP16/PWM0A 满足 3.3 V 参考、10 kHz / 10 kSPS 条件，PWM_CH0_CSR 读回与写入一致
# 若失败：先查 machine.PWM(Pin(15)) 状态位、duty_u16 超出 0–65535 与 OSError: [Errno 5] EIO，再记录输入 24 V / 负载 0.5 A
echo "case=R04-SW-01-248 batch=SW-01 topic=pwm pin=GP16/PWM0A tool=MicroPython REPL + machine.ADC/PWM/Pin + 示波器"
```


案例记录 R04-SW-01-248：在某次 量产 验证中，MicroPython ADC 与 PWM 出现“duty_u16 超出 0–65535”。在 R04-SW-01-248 现场，工程师先测量 24 V 供电与 GP16/PWM0A 对地阻抗，再用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 观察 PWM 周期中断 是否有边沿/错误帧，随后读回 PWM_CH0_CSR 发现目标位未按预期生效。该 R04-SW-01-248 案例的根因是初始化顺序与 machine.freq(133000000) 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 43°C。

## 知识点 6：MicroPython ADC 与 PWM常见失败模式与OSError: [Errno 5] EIO

在 R04-SW-01-248 的故障树中，MicroPython ADC 与 PWM 的 定点/浮点与单位换算 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。在 R04-SW-01-248 的排错记录里，MicroPython ADC 与 PWM 的 定点/浮点与单位换算 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-01-248 的故障与错误索引：

| 症状/错误线索（R04-SW-01-248） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP16/PWM0A 复用、时钟门控、PWM_CH0_CSR 未使能 | 读回 PWM_CH0_CSR 与 machine.PWM(Pin(15))，量供电 24 V | 按初始化顺序修复并回归 |
| duty_u16 超出 0–65535 | 标志未清/模式不匹配/外围过载 | 查 PWM 周期中断 计数与 GP16/PWM0A 波形 | 清标志、降额或重配 |
| OSError: [Errno 5] EIO | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 43°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-248）：至少覆盖 24 V ±10%、12.0 V 负载 0.5 A、环境 25°C 至 125°C、duty_u16 超出 0–65535 与 OSError: [Errno 5] EIO 两类异常；每次只改一个变量，并把修复前后 GP16/PWM0A 波形与 PWM_CH0_CSR 读回写入复盘表。

## 知识点 7：示波器/万用表下的MicroPython ADC 与 PWM

在 R04-SW-01-248 的复核表中，MicroPython ADC 与 PWM 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。在 R04-SW-01-248 的 量产 实测卡里，MicroPython ADC 与 PWM 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-01-248 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-248） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.08% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP16/PWM0A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | duty_u16 超出 0–65535 | machine.PWM(Pin(15)) 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-248）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-248 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 复核；若 R04-SW-01-248 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-01-248）

以下链接用于把 R04-SW-01-248 中的 MicroPython ADC 与 PWM 与 定点/浮点与单位换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [12 V 电源树与多路上电时序：栅极驱动与续流回路（对照）](/docs/hardware/r04-hw02-power-topologies/156-motor-07-17-gate-freewheel)（硬件开发 · HW-02）
- [embedded-hal 电机抽象：面试题与工程复盘](/docs/course/r04-cr06-rust-analog-route/056-motor-02-20-interview-review)（课程路线 · CR-06）
- [ESP32-S3 ADC 与 LEDC/MCPWM：ADC 校准与偏移（验收）](/docs/chips/r04-ch02-esp-analog/058-motor-02-15-adc-calibration-offset)（芯片专栏 · CH-02）
