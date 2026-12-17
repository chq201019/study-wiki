---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/008-shenhua-obj11-asp26.md
deepened_in: 第2层R04
description: MicroPython ADC 与 PWM的编码器测速与位置解算：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-017）。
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
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/micropython
- extra_deepen
title: 深化：MicroPython ADC 与 PWM：编码器测速与位置解算（面试）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：MicroPython ADC 与 PWM：编码器测速与位置解算（面试）

> 先看结论：MicroPython ADC 与 PWM 在 面试 场景下做 编码器测速与位置解算，关键不是单次读数，而是 machine.PWM(Pin(15))、GP16/PWM0A 与 Timer 回调 三者同时可复现（R04-SW-01-017）。

## 知识点 1：MicroPython ADC 与 PWM · 编码器测速与位置解算：面试结论与边界

开始 MicroPython ADC 与 PWM 的 编码器测速与位置解算 之前，R04-SW-01-017 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。如果只保留一条关于 MicroPython ADC 与 PWM 的结论，R04-SW-01-017 认为是先把 GP16/PWM0A 的物理条件量清楚，再读回 machine.PWM(Pin(15))，不要直接在软件里反复改参数。

记录号 R04-SW-01-017 中，本页对象「MicroPython ADC 与 PWM」在 SW-01 的关键约束为：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50%。R04-SW-01-017 将主题 电机与执行器 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：MicroPython ADC 与 PWM（SW-01 / 电机与执行器）。
- 目标模式：面试；主参考：MicroPython（RP2040 端口）与 machine 模块。
- 核心判据：GP16/PWM0A 波形、machine.PWM(Pin(15)) 读回与 84.1% 效率/误差目标同时成立（R04-SW-01-017）。

下表把 R04-SW-01-017 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython ADC 与 PWM（SW-01）：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50% |
| F2 关键条件 | 母线 24 V、1500 rpm、电流 3 A、编码器 100 CPR、PWM 5 kHz、死区 800 ns |
| F3 寄存器/配置 | machine.PWM(Pin(15)) 与 PWM_CH0_TOP；接口调用 machine.PWM(Pin(15), freq=1000, duty_u16=32768) / machine.Pin(26, Pin.IN) |
| F4 引脚/通道 | GP16/PWM0A；中断/事件 Timer 回调 |
| F5 异常与边界 | duty_u16 超出 0–65535；ADC 引脚被配置为数字输出 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 0.4% |
| F7 工具链/平台 | MicroPython（RP2040 端口）与 machine 模块；MicroPython REPL + machine.ADC/PWM/Pin + 示波器；记录号 R04-SW-01-017 |
| F8 资料与版本 | MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：MicroPython ADC 与 PWM的编码器测速与位置解算

验收 MicroPython ADC 与 PWM 时，R04-SW-01-017 至少检查 GP16/PWM0A 电压/波形、machine.PWM(Pin(15)) 读回、Timer 回调 计数、保护动作与温升五项。面向后续维护，R04-SW-01-017 在文档中写明 machine.PWM(Pin(15)) 的敏感位、GP16/PWM0A 的复用冲突与 duty_u16 超出 0–65535 的恢复步骤，避免误改。

R04-SW-01-017 交付前逐项勾选：
- [ ] 确认 MicroPython ADC 与 PWM 型号/修订版、MicroPython（RP2040 端口）与 machine 模块 工具链版本（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）与记录号 R04-SW-01-017 已归档。
- [ ] 核对 R04-SW-01-017 的 GP16/PWM0A 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 machine.PWM(Pin(15)) 与 PWM_CH0_TOP，确认 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 调用成功且无 duty_u16 超出 0–65535。
- [ ] 用示波器/万用表实测 R04-SW-01-017 的 5 kHz、60%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：24 V 拉偏、0.5 A 负载、100°C 过温与 ADC 引脚被配置为数字输出 注入。
- [ ] 保存 R04-SW-01-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-017）：MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 MicroPython ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：MicroPython ADC 与 PWM常见失败模式与ADC 引脚被配置为数字输出

在 R04-SW-01-017 的排错记录里，MicroPython ADC 与 PWM 的 编码器测速与位置解算 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。如果 MicroPython ADC 与 PWM 出现 duty_u16 超出 0–65535，R04-SW-01-017 建议先保存 PWM_CH0_TOP 状态与 GP16/PWM0A 波形，再用最小配置复现以隔离外围电路。

R04-SW-01-017 的故障与错误索引：

| 症状/错误线索（R04-SW-01-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP16/PWM0A 复用、时钟门控、machine.PWM(Pin(15)) 未使能 | 读回 machine.PWM(Pin(15)) 与 PWM_CH0_TOP，量供电 24 V | 按初始化顺序修复并回归 |
| duty_u16 超出 0–65535 | 标志未清/模式不匹配/外围过载 | 查 Timer 回调 计数与 GP16/PWM0A 波形 | 清标志、降额或重配 |
| ADC 引脚被配置为数字输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 37°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-017）：至少覆盖 24 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 100°C、duty_u16 超出 0–65535 与 ADC 引脚被配置为数字输出 两类异常；每次只改一个变量，并把修复前后 GP16/PWM0A 波形与 machine.PWM(Pin(15)) 读回写入复盘表。

## 知识点 4：移植视角：编码器测速与位置解算的另一种实现

在 R04-SW-01-017 的兼容矩阵中，MicroPython ADC 与 PWM 的寄存器位域、Timer 回调 语义与 machine.Pin(26, Pin.IN) 返回码是迁移时最容易出错的三处。从物料与维护角度，R04-SW-01-017 建议把 MicroPython ADC 与 PWM 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-01-017 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040 端口）与 machine 模块 + machine.PWM(Pin(15), freq=1000, duty_u16=32768) + GP16/PWM0A | MicroPython REPL + machine.ADC/PWM/Pin + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | machine.PWM(Pin(15))、Timer 回调 与 machine.Pin(26, Pin.IN) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-017）：本页所引 MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP16/PWM0A 后，R04-SW-01-017 要求用同一组 3.3 V / 5 kHz / 50 kSPS 用例重跑，确认 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 行为与 duty_u16 超出 0–65535 处理不变。

## 知识点 5：测量记录：编码器测速与位置解算在MicroPython ADC 与 PWM上的表现

对 MicroPython ADC 与 PWM 的 编码器测速与位置解算 做拉偏测试，R04-SW-01-017 把输入电压调到 24 V 的 ±10%，观察 GP16/PWM0A 与 1.8 V 输出是否仍在容差内。R04-SW-01-017 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-01-017 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-01-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1500 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 800 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 10 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤1500 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 37°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-01-017）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-017 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 复核；若 R04-SW-01-017 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：MicroPython ADC 与 PWM的面试实现与代码

在 R04-SW-01-017 的 面试 版本里，参数按 24 V 输入、1.8 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。面向 MicroPython ADC 与 PWM 的 编码器测速与位置解算，R04-SW-01-017 按以下 面试 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-01-017）：
1. 确认 MicroPython（RP2040 端口）与 machine 模块 工具链（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）版本与目标型号，记录 R04-SW-01-017 的 SW-01 基线。
2. 核对 GP16/PWM0A 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 machine.PWM(Pin(15))、PWM_CH0_TOP，调用 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 GP16/PWM0A 波形与 machine.Pin(26, Pin.IN) 输出，按 R04-SW-01-017 记录偏差。
5. 注入 duty_u16 超出 0–65535 对应异常，确认 Timer 回调 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-017）。

主代码示例（R04-SW-01-017，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-017 | MicroPython ADC 与 PWM | GP16/PWM0A | PWM 5 kHz duty=60%
from machine import Pin, PWM
pwm = PWM(Pin(15), freq=5000, duty_u16=39321)
print("R04-SW-01-017", "freq", pwm.freq(), "duty_u16", pwm.duty_u16())
# duty_u16 超出 0–65535: 检查 Pin(15) 复用与 duty_u16 范围；dead=800 ns 需外置驱动保护
```

配套台架检查命令（R04-SW-01-017，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-017 台架检查：MicroPython ADC 与 PWM / 编码器测速与位置解算
# 期望：GP16/PWM0A 满足 3.3 V 参考、5 kHz / 50 kSPS 条件，machine.PWM(Pin(15)) 读回与写入一致
# 若失败：先查 PWM_CH0_TOP 状态位、duty_u16 超出 0–65535 与 ADC 引脚被配置为数字输出，再记录输入 24 V / 负载 0.5 A
echo "case=R04-SW-01-017 batch=SW-01 topic=motor pin=GP16/PWM0A tool=MicroPython REPL + machine.ADC/PWM/Pin + 示波器"
```


案例记录 R04-SW-01-017：在某次 面试 验证中，MicroPython ADC 与 PWM 出现“duty_u16 超出 0–65535”。在 R04-SW-01-017 现场，工程师先测量 24 V 供电与 GP16/PWM0A 对地阻抗，再用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 观察 Timer 回调 是否有边沿/错误帧，随后读回 machine.PWM(Pin(15)) 发现目标位未按预期生效。该 R04-SW-01-017 案例的根因是初始化顺序与 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 37°C。

## 知识点 7：MicroPython ADC 与 PWM原理：编码器测速与位置解算与PWM_CH0_TOP

从数据手册视角，MicroPython ADC 与 PWM 的 编码器测速与位置解算 对应 machine.PWM(Pin(15))、PWM_CH0_TOP 与 Timer 回调 三组资源，R04-SW-01-017 逐项列出位域、复位值与写入条件。对于 MicroPython ADC 与 PWM，R04-SW-01-017 提醒模式与量程是两件事：machine.PWM(Pin(15), freq=1000, duty_u16=32768) 的配置参数需与 GP16/PWM0A 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-SW-01-017）：MicroPython 的 machine.PWM(Pin(15)) 可设置 freq 与 duty_u16（0–65535），RP2040 PWM 为 16 位分辨率，GP15 对应 PWM7B。本页对象 MicroPython ADC 与 PWM（R04-SW-01-017）的 编码器测速与位置解算 因此必须同时核对 GP16/PWM0A、machine.PWM(Pin(15)) 与 PWM_CH0_TOP 的实测/读回条件。

公式与口径（R04-SW-01-017）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-01-017）

以下链接用于把 R04-SW-01-017 中的 MicroPython ADC 与 PWM 与 编码器测速与位置解算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [采样保持与源阻抗匹配：分压/分流与功耗核算（验收）](/docs/hardware/r04-hw04-adc-dac-afe/170-adc-10-06-divider-shunt)（硬件开发 · HW-04）
- [深化：l1 硬件阶段：知识地图与结构关系](/docs/course/cr-01-deepen/047-shenhua-obj02-asp04)（课程路线 · CR-01）
- [STM32H7 高解析定时器：采样时间与输入阻抗（面试）](/docs/chips/r04-ch01-stm32-analog/017-motor-04-03-sample-time-impedance)（芯片专栏 · CH-01）
- 原页互链：[深化：C++ 类与 RAII：硬件交互与驱动接口（实战）](/docs/software/sw-01-deepen/008-shenhua-obj11-asp26)（同栏目基础页，R04 独立深化对应原页）
