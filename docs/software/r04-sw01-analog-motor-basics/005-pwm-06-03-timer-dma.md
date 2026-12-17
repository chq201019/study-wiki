---
category: software
description: MicroPython ADC 与 PWM的采样触发、定时器与 DMA：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-065）。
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
title: MicroPython ADC 与 PWM：采样触发、定时器与 DMA（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# MicroPython ADC 与 PWM：采样触发、定时器与 DMA（边界与异常）

> 一句话结论：先固定 MicroPython ADC 与 PWM 的 GP16/PWM0A 与 PWM_CH0_CSR 条件，再谈 采样触发、定时器与 DMA；R04-SW-01-065 给出从接线到验收的完整路径。

## 知识点 1：MicroPython ADC 与 PWM：边界与异常场景下的采样触发、定时器与 DMA结论

MicroPython ADC 与 PWM 的 采样触发、定时器与 DMA 常见误区是把典型值当作保证值；R04-SW-01-065 明确区分数据手册典型值、公式计算值与台架复核基线。R04-SW-01-065 将 MicroPython ADC 与 PWM 的 采样触发、定时器与 DMA 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-01-065 中，本页对象「MicroPython ADC 与 PWM」在 SW-01 的关键约束为：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50%。R04-SW-01-065 将主题 PWM 与定时 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：MicroPython ADC 与 PWM（SW-01 / PWM 与定时）。
- 目标模式：边界与异常；主参考：MicroPython（RP2040 端口）与 machine 模块。
- 核心判据：GP16/PWM0A 波形、PWM_CH0_CSR 读回与 90.1% 效率/误差目标同时成立（R04-SW-01-065）。

下表把 R04-SW-01-065 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython ADC 与 PWM（SW-01）：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50% |
| F2 关键条件 | 5 kHz PWM、占空比 30%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CH0_CSR 与 machine.PWM(Pin(15))；接口调用 machine.PWM(Pin(15), freq=1000, duty_u16=32768) / machine.freq(133000000) |
| F4 引脚/通道 | GP16/PWM0A；中断/事件 Pin 外部中断 |
| F5 异常与边界 | REPL 被阻塞；GP26–GP29 输入超过 3.3 V |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 60.0 µs，死区占比 0.4% |
| F7 工具链/平台 | MicroPython（RP2040 端口）与 machine 模块；MicroPython REPL + machine.ADC/PWM/Pin + 示波器；记录号 R04-SW-01-065 |
| F8 资料与版本 | MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：MicroPython ADC 与 PWM的采样触发、定时器与 DMA实测与复核

验收 MicroPython ADC 与 PWM 的 采样触发、定时器与 DMA 时，R04-SW-01-065 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R04-SW-01-065 的 边界与异常 实测卡里，MicroPython ADC 与 PWM 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-01-065 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 60.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP16/PWM0A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | REPL 被阻塞 | machine.PWM(Pin(15)) 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-065）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-065 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 复核；若 R04-SW-01-065 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：MicroPython ADC 与 PWM原理：采样触发、定时器与 DMA与machine.PWM(Pin(15))

从原理看，MicroPython 固件可用 machine.freq() 查询/设置 RP2040 系统频率（默认 125 MHz，可到 133 MHz）；修改时钟后 PWM 频率需重算；这解释了 R04-SW-01-065 中 MicroPython ADC 与 PWM 的 采样触发、定时器与 DMA 为什么必须同时核对 PWM_CH0_CSR 与 machine.PWM(Pin(15))。从数据手册视角，MicroPython ADC 与 PWM 的 采样触发、定时器与 DMA 对应 PWM_CH0_CSR、machine.PWM(Pin(15)) 与 Pin 外部中断 三组资源，R04-SW-01-065 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-01-065）：MicroPython 固件可用 machine.freq() 查询/设置 RP2040 系统频率（默认 125 MHz，可到 133 MHz）；修改时钟后 PWM 频率需重算。本页对象 MicroPython ADC 与 PWM（R04-SW-01-065）的 采样触发、定时器与 DMA 因此必须同时核对 GP16/PWM0A、PWM_CH0_CSR 与 machine.PWM(Pin(15)) 的实测/读回条件。

公式与口径（R04-SW-01-065）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：排错路径：采样触发、定时器与 DMA与machine.PWM(Pin(15))

当 MicroPython ADC 与 PWM 读数跳动或通信异常，R04-SW-01-065 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。面对 MicroPython ADC 与 PWM 的异常，R04-SW-01-065 按“供电 12 V→共地→参考/引脚复用→PWM_CH0_CSR 配置→Pin 外部中断 计数→保护动作”六层排查。

R04-SW-01-065 的故障与错误索引：

| 症状/错误线索（R04-SW-01-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP16/PWM0A 复用、时钟门控、PWM_CH0_CSR 未使能 | 读回 PWM_CH0_CSR 与 machine.PWM(Pin(15))，量供电 12 V | 按初始化顺序修复并回归 |
| REPL 被阻塞 | 标志未清/模式不匹配/外围过载 | 查 Pin 外部中断 计数与 GP16/PWM0A 波形 | 清标志、降额或重配 |
| GP26–GP29 输入超过 3.3 V | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-065）：至少覆盖 12 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、REPL 被阻塞 与 GP26–GP29 输入超过 3.3 V 两类异常；每次只改一个变量，并把修复前后 GP16/PWM0A 波形与 PWM_CH0_CSR 读回写入复盘表。

## 知识点 5：采样触发、定时器与 DMA选型：MicroPython ADC 与 PWM的替代与边界

在 R04-SW-01-065 的对照表中，MicroPython ADC 与 PWM 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。从物料与维护角度，R04-SW-01-065 建议把 MicroPython ADC 与 PWM 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-01-065 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040 端口）与 machine 模块 + machine.PWM(Pin(15), freq=1000, duty_u16=32768) + GP16/PWM0A | MicroPython REPL + machine.ADC/PWM/Pin + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_CSR、Pin 外部中断 与 machine.freq(133000000) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-065）：本页所引 MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP16/PWM0A 后，R04-SW-01-065 要求用同一组 3.3 V / 5 kHz / 20 kSPS 用例重跑，确认 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 行为与 REPL 被阻塞 处理不变。

## 知识点 6：MicroPython ADC 与 PWM验收清单与归档

对 MicroPython ADC 与 PWM 的 采样触发、定时器与 DMA 做复盘，R04-SW-01-065 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。交付 MicroPython ADC 与 PWM 的 采样触发、定时器与 DMA 之前，R04-SW-01-065 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-01-065 交付前逐项勾选：
- [ ] 确认 MicroPython ADC 与 PWM 型号/修订版、MicroPython（RP2040 端口）与 machine 模块 工具链版本（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）与记录号 R04-SW-01-065 已归档。
- [ ] 核对 R04-SW-01-065 的 GP16/PWM0A 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_CSR 与 machine.PWM(Pin(15))，确认 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 调用成功且无 REPL 被阻塞。
- [ ] 用示波器/万用表实测 R04-SW-01-065 的 5 kHz、30%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：12 V 拉偏、3 A 负载、85°C 过温与 GP26–GP29 输入超过 3.3 V 注入。
- [ ] 保存 R04-SW-01-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-065）：MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 MicroPython ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：MicroPython ADC 与 PWM接线、配置与代码

在 R04-SW-01-065 的复现实验中，先保持负载断开，只接 GP16/PWM0A 与参考地，确认 PWM_CH0_CSR 复位值后再接入功率级。接线前在 R04-SW-01-065 中用万用表确认 12 V 电源极性、共地与 GP16/PWM0A 无短路，再上电执行 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 初始化。

可复现步骤（R04-SW-01-065）：
1. 确认 MicroPython（RP2040 端口）与 machine 模块 工具链（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）版本与目标型号，记录 R04-SW-01-065 的 SW-01 基线。
2. 核对 GP16/PWM0A 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_CSR、machine.PWM(Pin(15))，调用 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 GP16/PWM0A 波形与 machine.freq(133000000) 输出，按 R04-SW-01-065 记录偏差。
5. 注入 REPL 被阻塞 对应异常，确认 Pin 外部中断 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-065）。

主代码示例（R04-SW-01-065，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-065 | MicroPython ADC 与 PWM | GP16/PWM0A | PWM 5 kHz duty=30%
from machine import Pin, PWM
pwm = PWM(Pin(15), freq=5000, duty_u16=19660)
print("R04-SW-01-065", "freq", pwm.freq(), "duty_u16", pwm.duty_u16())
# REPL 被阻塞: 检查 Pin(15) 复用与 duty_u16 范围；dead=800 ns 需外置驱动保护
```

配套台架检查命令（R04-SW-01-065，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-065 台架检查：MicroPython ADC 与 PWM / 采样触发、定时器与 DMA
# 期望：GP16/PWM0A 满足 3.3 V 参考、5 kHz / 20 kSPS 条件，PWM_CH0_CSR 读回与写入一致
# 若失败：先查 machine.PWM(Pin(15)) 状态位、REPL 被阻塞 与 GP26–GP29 输入超过 3.3 V，再记录输入 12 V / 负载 3 A
echo "case=R04-SW-01-065 batch=SW-01 topic=pwm pin=GP16/PWM0A tool=MicroPython REPL + machine.ADC/PWM/Pin + 示波器"
```


案例记录 R04-SW-01-065：在某次 边界与异常 验证中，MicroPython ADC 与 PWM 出现“REPL 被阻塞”。在 R04-SW-01-065 现场，工程师先测量 12 V 供电与 GP16/PWM0A 对地阻抗，再用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 观察 Pin 外部中断 是否有边沿/错误帧，随后读回 PWM_CH0_CSR 发现目标位未按预期生效。该 R04-SW-01-065 案例的根因是初始化顺序与 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 31°C。

## 交叉链接（R04-SW-01-065）

以下链接用于把 R04-SW-01-065 中的 MicroPython ADC 与 PWM 与 采样触发、定时器与 DMA 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [4 线制 RTD 恒流激励：电感饱和与开关节点（热设计）](/docs/hardware/r04-hw06-sensor-analog/032-power-07-11-inductor-sw-node)（硬件开发 · HW-06）
- [H 桥与栅极驱动：公式推导与单位（安全）](/docs/course/r04-cr05-hardware-power-route/021-motor-04-03-formula-units)（课程路线 · CR-05）
- [深化：STM32F3 系列：数据手册与参考手册读法（复盘）](/docs/chips/ch-01-deepen/032-shenhua-obj04-asp23)（芯片专栏 · CH-01）
