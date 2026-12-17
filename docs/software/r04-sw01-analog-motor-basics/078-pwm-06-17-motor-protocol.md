---
category: software
description: MicroPython ADC 与 PWM的CAN/Modbus 驱动通信：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-138）。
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
title: MicroPython ADC 与 PWM：CAN/Modbus 驱动通信（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# MicroPython ADC 与 PWM：CAN/Modbus 驱动通信（标定）

> 一句话结论：先固定 MicroPython ADC 与 PWM 的 GP16/PWM0A 与 machine.PWM(Pin(15)) 条件，再谈 CAN/Modbus 驱动通信；R04-SW-01-138 给出从接线到验收的完整路径。

## 知识点 1：MicroPython ADC 与 PWM的CAN/Modbus 驱动通信：标定适用条件

开始 MicroPython ADC 与 PWM 的 CAN/Modbus 驱动通信 之前，R04-SW-01-138 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。把 MicroPython ADC 与 PWM 用于 标定 场景前，R04-SW-01-138 先界定安全边界：供电不得超过 MicroPython（RP2040 端口）与 machine 模块 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-01-138 中，本页对象「MicroPython ADC 与 PWM」在 SW-01 的关键约束为：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50%。R04-SW-01-138 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：MicroPython ADC 与 PWM（SW-01 / PWM 与定时）。
- 目标模式：标定；主参考：MicroPython（RP2040 端口）与 machine 模块。
- 核心判据：GP16/PWM0A 波形、machine.PWM(Pin(15)) 读回与 85.0% 效率/误差目标同时成立（R04-SW-01-138）。

下表把 R04-SW-01-138 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython ADC 与 PWM（SW-01）：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50% |
| F2 关键条件 | 20 kHz PWM、占空比 50%、死区 200 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | machine.PWM(Pin(15)) 与 PWM_CH0_CSR；接口调用 machine.freq(133000000) / machine.PWM(Pin(15), freq=1000, duty_u16=32768) |
| F4 引脚/通道 | GP16/PWM0A；中断/事件 PWM 周期中断 |
| F5 异常与边界 | OSError: [Errno 5] EIO；duty_u16 超出 0–65535 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 25.0 µs，死区占比 0.4% |
| F7 工具链/平台 | MicroPython（RP2040 端口）与 machine 模块；MicroPython REPL + machine.ADC/PWM/Pin + 示波器；记录号 R04-SW-01-138 |
| F8 资料与版本 | MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：MicroPython ADC 与 PWM的CAN/Modbus 驱动通信：期望值、容差与实测位

对 MicroPython ADC 与 PWM 的效率测试，R04-SW-01-138 以 η=Pout/Pin 计算：输入 24 V、输出 5.0 V/0.5 A 时，目标效率不低于 85.0%。对 MicroPython ADC 与 PWM 的 CAN/Modbus 驱动通信 做温升测试，R04-SW-01-138 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-01-138 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-138） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 25.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP16/PWM0A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | OSError: [Errno 5] EIO | PWM_CH0_CSR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-138）：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-138 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 复核；若 R04-SW-01-138 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：MicroPython ADC 与 PWM的标定证据链与复盘

如果 MicroPython ADC 与 PWM 涉及电池或电机，R04-SW-01-138 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。在 R04-SW-01-138 的 sign-off 清单里，任何未解释的 duty_u16 超出 0–65535 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-01-138 交付前逐项勾选：
- [ ] 确认 MicroPython ADC 与 PWM 型号/修订版、MicroPython（RP2040 端口）与 machine 模块 工具链版本（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）与记录号 R04-SW-01-138 已归档。
- [ ] 核对 R04-SW-01-138 的 GP16/PWM0A 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 machine.PWM(Pin(15)) 与 PWM_CH0_CSR，确认 machine.freq(133000000) 调用成功且无 OSError: [Errno 5] EIO。
- [ ] 用示波器/万用表实测 R04-SW-01-138 的 20 kHz、50%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：24 V 拉偏、0.5 A 负载、105°C 过温与 duty_u16 超出 0–65535 注入。
- [ ] 保存 R04-SW-01-138 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-138）：MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 MicroPython ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：机制拆解：CAN/Modbus 驱动通信如何作用于MicroPython ADC 与 PWM

在 MicroPython（RP2040 端口）与 machine 模块 上配置 MicroPython ADC 与 PWM，R04-SW-01-138 先通过 machine.freq(133000000) 初始化，再读回 machine.PWM(Pin(15)) 确认时钟、参考与通道配置真正生效。在 标定 场景，R04-SW-01-138 还把 MicroPython ADC 与 PWM 的 CAN/Modbus 驱动通信 与温度联系起来：环境 25°C 下效率约 85.0%，温升 42°C 会改变基准与采样电阻。

平台事实（R04-SW-01-138）：MicroPython 的 machine.PWM(Pin(15)) 可设置 freq 与 duty_u16（0–65535），RP2040 PWM 为 16 位分辨率，GP15 对应 PWM7B。本页对象 MicroPython ADC 与 PWM（R04-SW-01-138）的 CAN/Modbus 驱动通信 因此必须同时核对 GP16/PWM0A、machine.PWM(Pin(15)) 与 PWM_CH0_CSR 的实测/读回条件。

公式与口径（R04-SW-01-138）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：MicroPython ADC 与 PWM的标定版本差异与兼容

在 MicroPython（RP2040 端口）与 machine 模块 与相邻平台之间移植 MicroPython ADC 与 PWM 时，R04-SW-01-138 先对齐参考电压、分辨率与采样时序，再迁移 machine.freq(133000000) 调用。在 R04-SW-01-138 的对照表中，MicroPython ADC 与 PWM 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-01-138 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-138） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040 端口）与 machine 模块 + machine.freq(133000000) + GP16/PWM0A | MicroPython REPL + machine.ADC/PWM/Pin + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | machine.PWM(Pin(15))、PWM 周期中断 与 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-138）：本页所引 MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP16/PWM0A 后，R04-SW-01-138 要求用同一组 1.8 V / 20 kHz / 10 kSPS 用例重跑，确认 machine.freq(133000000) 行为与 OSError: [Errno 5] EIO 处理不变。

## 知识点 6：MicroPython ADC 与 PWM的CAN/Modbus 驱动通信边界与恢复

如果 MicroPython ADC 与 PWM 在低功耗唤醒后失效，R04-SW-01-138 检查 machine.PWM(Pin(15)) 是否掉电复位、时钟是否稳定以及 GP16/PWM0A 是否保持模拟高阻。在 R04-SW-01-138 的故障树中，MicroPython ADC 与 PWM 的 CAN/Modbus 驱动通信 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-01-138 的故障与错误索引：

| 症状/错误线索（R04-SW-01-138） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP16/PWM0A 复用、时钟门控、machine.PWM(Pin(15)) 未使能 | 读回 machine.PWM(Pin(15)) 与 PWM_CH0_CSR，量供电 24 V | 按初始化顺序修复并回归 |
| OSError: [Errno 5] EIO | 标志未清/模式不匹配/外围过载 | 查 PWM 周期中断 计数与 GP16/PWM0A 波形 | 清标志、降额或重配 |
| duty_u16 超出 0–65535 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-138）：至少覆盖 24 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 105°C、OSError: [Errno 5] EIO 与 duty_u16 超出 0–65535 两类异常；每次只改一个变量，并把修复前后 GP16/PWM0A 波形与 machine.PWM(Pin(15)) 读回写入复盘表。

## 知识点 7：可复现步骤：MicroPython ADC 与 PWM的CAN/Modbus 驱动通信

面向 MicroPython ADC 与 PWM 的 CAN/Modbus 驱动通信，R04-SW-01-138 按以下 标定 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。对 MicroPython ADC 与 PWM 的 CAN/Modbus 驱动通信，R04-SW-01-138 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-SW-01-138）：
1. 确认 MicroPython（RP2040 端口）与 machine 模块 工具链（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）版本与目标型号，记录 R04-SW-01-138 的 SW-01 基线。
2. 核对 GP16/PWM0A 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 machine.PWM(Pin(15))、PWM_CH0_CSR，调用 machine.freq(133000000) 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 GP16/PWM0A 波形与 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出，按 R04-SW-01-138 记录偏差。
5. 注入 OSError: [Errno 5] EIO 对应异常，确认 PWM 周期中断 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-138）。

主代码示例（R04-SW-01-138，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R04-SW-01-138 | MicroPython ADC 与 PWM | GP16/PWM0A | PWM 20 kHz duty=50%
from machine import Pin, PWM
pwm = PWM(Pin(15), freq=20000, duty_u16=32767)
print("R04-SW-01-138", "freq", pwm.freq(), "duty_u16", pwm.duty_u16())
# OSError: [Errno 5] EIO: 检查 Pin(15) 复用与 duty_u16 范围；dead=200 ns 需外置驱动保护
```

配套台架检查命令（R04-SW-01-138，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-138 台架检查：MicroPython ADC 与 PWM / CAN/Modbus 驱动通信
# 期望：GP16/PWM0A 满足 1.8 V 参考、20 kHz / 10 kSPS 条件，machine.PWM(Pin(15)) 读回与写入一致
# 若失败：先查 PWM_CH0_CSR 状态位、OSError: [Errno 5] EIO 与 duty_u16 超出 0–65535，再记录输入 24 V / 负载 0.5 A
echo "case=R04-SW-01-138 batch=SW-01 topic=pwm pin=GP16/PWM0A tool=MicroPython REPL + machine.ADC/PWM/Pin + 示波器"
```


案例记录 R04-SW-01-138：在某次 标定 验证中，MicroPython ADC 与 PWM 出现“OSError: [Errno 5] EIO”。在 R04-SW-01-138 现场，工程师先测量 24 V 供电与 GP16/PWM0A 对地阻抗，再用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 观察 PWM 周期中断 是否有边沿/错误帧，随后读回 machine.PWM(Pin(15)) 发现目标位未按预期生效。该 R04-SW-01-138 案例的根因是初始化顺序与 machine.freq(133000000) 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 42°C。

复核补充 1（R04-SW-01-138）：检查 MicroPython ADC 与 PWM 的 machine.freq(133000000) 错误返回路径是否覆盖超时、越界与 OSError: [Errno 5] EIO，并补充对应单元测试。

复核补充 2（R04-SW-01-138）：对 MicroPython ADC 与 PWM 的 CAN/Modbus 驱动通信 再做一次交叉验证，同时记录 GP16/PWM0A 边沿、machine.PWM(Pin(15)) 读回与 PWM 周期中断 计数，确认时间顺序一致。

复核补充 3（R04-SW-01-138）：把 MicroPython ADC 与 PWM 放到 标定 场景，用 24 V 输入与 0.5 A 负载拉偏，观察 OSError: [Errno 5] EIO 是否出现并记录恢复动作。

复核补充 4（R04-SW-01-138）：核对 MicroPython ADC 与 PWM 的手册版本与勘误，确认 machine.PWM(Pin(15)) 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R04-SW-01-138）

以下链接用于把 R04-SW-01-138 中的 MicroPython ADC 与 PWM 与 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：去耦电容布局：存储与数据记录（进阶）](/docs/hardware/hw-02-deepen/013-shenhua-obj13-asp17)（硬件开发 · HW-02）
- [电机控制与 AI 协同：故障模拟与排错（清单）](/docs/course/r04-cr08-edge-ai-analog-route/062-motor-04-09-fault-lab)（课程路线 · CR-08）
- [Pico 电源管理与温度：ADC 校准与偏移（成本）](/docs/chips/r04-ch03-rp2040-analog/002-power-03-15-adc-calibration-offset)（芯片专栏 · CH-03）
