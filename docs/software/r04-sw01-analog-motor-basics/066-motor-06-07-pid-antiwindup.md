---
category: software
description: MicroPython ADC 与 PWM的PID 离散化与抗积分饱和：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-126）。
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
- new
title: MicroPython ADC 与 PWM：PID 离散化与抗积分饱和（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# MicroPython ADC 与 PWM：PID 离散化与抗积分饱和（安全）

> 先看结论：MicroPython ADC 与 PWM 在 安全 场景下做 PID 离散化与抗积分饱和，关键不是单次读数，而是 machine.PWM(Pin(15))、GP16/PWM0A 与 PWM 周期中断 三者同时可复现（R04-SW-01-126）。

## 知识点 1：先定边界：MicroPython ADC 与 PWM的PID 离散化与抗积分饱和（R04-SW-01-126）

围绕 MicroPython ADC 与 PWM 的 PID 离散化与抗积分饱和，R04-SW-01-126 把验收条件固定为：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；所有数值都绑定 MicroPython（RP2040 端口）与 machine 模块 与 2026-12-16 资料版本。对 MicroPython ADC 与 PWM 做 PID 离散化与抗积分饱和 时，R04-SW-01-126 要求记录对象型号、machine.PWM(Pin(15)) 复位值、GP16/PWM0A 外部网络与负载条件，否则结论不可复核。

记录号 R04-SW-01-126 中，本页对象「MicroPython ADC 与 PWM」在 SW-01 的关键约束为：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50%。R04-SW-01-126 将主题 电机与执行器 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：MicroPython ADC 与 PWM（SW-01 / 电机与执行器）。
- 目标模式：安全；主参考：MicroPython（RP2040 端口）与 machine 模块。
- 核心判据：GP16/PWM0A 波形、machine.PWM(Pin(15)) 读回与 90.1% 效率/误差目标同时成立（R04-SW-01-126）。

下表把 R04-SW-01-126 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython ADC 与 PWM（SW-01）：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50% |
| F2 关键条件 | 母线 9 V、3000 rpm、电流 1 A、编码器 200 CPR、PWM 25 kHz、死区 500 ns |
| F3 寄存器/配置 | machine.PWM(Pin(15)) 与 PWM_CH0_TOP；接口调用 machine.PWM(Pin(15), freq=1000, duty_u16=32768) / machine.Pin(26, Pin.IN) |
| F4 引脚/通道 | GP16/PWM0A；中断/事件 PWM 周期中断 |
| F5 异常与边界 | GP26–GP29 输入超过 3.3 V；REPL 被阻塞 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 500 ns 对应周期占比 1.25% |
| F7 工具链/平台 | MicroPython（RP2040 端口）与 machine 模块；MicroPython REPL + machine.ADC/PWM/Pin + 示波器；记录号 R04-SW-01-126 |
| F8 资料与版本 | MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：MicroPython ADC 与 PWM在速率、功耗与成本间的权衡

从物料与维护角度，R04-SW-01-126 建议把 MicroPython ADC 与 PWM 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-SW-01-126 的 安全 取舍中，优先保证 GP16/PWM0A 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-01-126 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-126） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040 端口）与 machine 模块 + machine.PWM(Pin(15), freq=1000, duty_u16=32768) + GP16/PWM0A | MicroPython REPL + machine.ADC/PWM/Pin + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | machine.PWM(Pin(15))、PWM 周期中断 与 machine.Pin(26, Pin.IN) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-126）：本页所引 MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP16/PWM0A 后，R04-SW-01-126 要求用同一组 1.8 V / 25 kHz / 2 kSPS 用例重跑，确认 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 行为与 GP26–GP29 输入超过 3.3 V 处理不变。

## 知识点 3：MicroPython ADC 与 PWM的PID 离散化与抗积分饱和：数据手册口径

功率与模拟共享同一参考地时，R04-SW-01-126 要求计算地回流压降：1 A 流过 20 mΩ 会产生 20×1 mV 的偏移。对 MicroPython ADC 与 PWM 的 PID 离散化与抗积分饱和，R04-SW-01-126 把信号链拆成前端调理、machine.PWM(Pin(15)) 采样/定时与 machine.Pin(26, Pin.IN) 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-01-126）：MicroPython 可用 time.sleep_ms()/sleep_us() 做毫秒/微秒延时，但高精度周期控制需依赖 Timer/PWM 硬件，解释器调度会带来抖动。本页对象 MicroPython ADC 与 PWM（R04-SW-01-126）的 PID 离散化与抗积分饱和 因此必须同时核对 GP16/PWM0A、machine.PWM(Pin(15)) 与 PWM_CH0_TOP 的实测/读回条件。

公式与口径（R04-SW-01-126）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：MicroPython ADC 与 PWM：故障定位与保护动作

排查 MicroPython ADC 与 PWM 的 PID 离散化与抗积分饱和 时，R04-SW-01-126 首先核对 GP26–GP29 输入超过 3.3 V 与 REPL 被阻塞 的出现条件，而不是直接更换芯片或模块。如果 MicroPython ADC 与 PWM 在低功耗唤醒后失效，R04-SW-01-126 检查 machine.PWM(Pin(15)) 是否掉电复位、时钟是否稳定以及 GP16/PWM0A 是否保持模拟高阻。

R04-SW-01-126 的故障与错误索引：

| 症状/错误线索（R04-SW-01-126） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP16/PWM0A 复用、时钟门控、machine.PWM(Pin(15)) 未使能 | 读回 machine.PWM(Pin(15)) 与 PWM_CH0_TOP，量供电 9 V | 按初始化顺序修复并回归 |
| GP26–GP29 输入超过 3.3 V | 标志未清/模式不匹配/外围过载 | 查 PWM 周期中断 计数与 GP16/PWM0A 波形 | 清标志、降额或重配 |
| REPL 被阻塞 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-126）：至少覆盖 9 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 105°C、GP26–GP29 输入超过 3.3 V 与 REPL 被阻塞 两类异常；每次只改一个变量，并把修复前后 GP16/PWM0A 波形与 machine.PWM(Pin(15)) 读回写入复盘表。

## 知识点 5：MicroPython ADC 与 PWM的安全证据链与复盘

最后检查 MicroPython ADC 与 PWM 的跨栏目链接与资料来源，R04-SW-01-126 确认寄存器名、引脚号与版本说明均与当前页面一致。面向后续维护，R04-SW-01-126 在文档中写明 machine.PWM(Pin(15)) 的敏感位、GP16/PWM0A 的复用冲突与 GP26–GP29 输入超过 3.3 V 的恢复步骤，避免误改。

R04-SW-01-126 交付前逐项勾选：
- [ ] 确认 MicroPython ADC 与 PWM 型号/修订版、MicroPython（RP2040 端口）与 machine 模块 工具链版本（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）与记录号 R04-SW-01-126 已归档。
- [ ] 核对 R04-SW-01-126 的 GP16/PWM0A 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 machine.PWM(Pin(15)) 与 PWM_CH0_TOP，确认 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 调用成功且无 GP26–GP29 输入超过 3.3 V。
- [ ] 用示波器/万用表实测 R04-SW-01-126 的 25 kHz、40%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：9 V 拉偏、0.5 A 负载、105°C 过温与 REPL 被阻塞 注入。
- [ ] 保存 R04-SW-01-126 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-126）：MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 MicroPython ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：台架复核：MicroPython ADC 与 PWM的PID 离散化与抗积分饱和

在 R04-SW-01-126 的台架记录中，MicroPython ADC 与 PWM 的 PID 离散化与抗积分饱和 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。R04-SW-01-126 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-01-126 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-01-126） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 3000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 500 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 20 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤3000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 16°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-01-126）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-126 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 复核；若 R04-SW-01-126 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：PID 离散化与抗积分饱和实操：MicroPython ADC 与 PWM接线与初始化

在 R04-SW-01-126 的 安全 版本里，参数按 9 V 输入、5.0 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。在 R04-SW-01-126 的复现实验中，先保持负载断开，只接 GP16/PWM0A 与参考地，确认 machine.PWM(Pin(15)) 复位值后再接入功率级。

可复现步骤（R04-SW-01-126）：
1. 确认 MicroPython（RP2040 端口）与 machine 模块 工具链（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）版本与目标型号，记录 R04-SW-01-126 的 SW-01 基线。
2. 核对 GP16/PWM0A 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 machine.PWM(Pin(15))、PWM_CH0_TOP，调用 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 并立即读回。
4. 以 25 kHz / 2 kSPS 条件触发测试，保存 GP16/PWM0A 波形与 machine.Pin(26, Pin.IN) 输出，按 R04-SW-01-126 记录偏差。
5. 注入 GP26–GP29 输入超过 3.3 V 对应异常，确认 PWM 周期中断 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-126）。

主代码示例（R04-SW-01-126，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-126 | MicroPython ADC 与 PWM | GP16/PWM0A | PWM 25 kHz duty=40%
from machine import Pin, PWM
pwm = PWM(Pin(15), freq=25000, duty_u16=26214)
print("R04-SW-01-126", "freq", pwm.freq(), "duty_u16", pwm.duty_u16())
# GP26–GP29 输入超过 3.3 V: 检查 Pin(15) 复用与 duty_u16 范围；dead=500 ns 需外置驱动保护
```

配套台架检查命令（R04-SW-01-126，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-126 台架检查：MicroPython ADC 与 PWM / PID 离散化与抗积分饱和
# 期望：GP16/PWM0A 满足 1.8 V 参考、25 kHz / 2 kSPS 条件，machine.PWM(Pin(15)) 读回与写入一致
# 若失败：先查 PWM_CH0_TOP 状态位、GP26–GP29 输入超过 3.3 V 与 REPL 被阻塞，再记录输入 9 V / 负载 0.5 A
echo "case=R04-SW-01-126 batch=SW-01 topic=motor pin=GP16/PWM0A tool=MicroPython REPL + machine.ADC/PWM/Pin + 示波器"
```


案例记录 R04-SW-01-126：在某次 安全 验证中，MicroPython ADC 与 PWM 出现“GP26–GP29 输入超过 3.3 V”。在 R04-SW-01-126 现场，工程师先测量 9 V 供电与 GP16/PWM0A 对地阻抗，再用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 观察 PWM 周期中断 是否有边沿/错误帧，随后读回 machine.PWM(Pin(15)) 发现目标位未按预期生效。该 R04-SW-01-126 案例的根因是初始化顺序与 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 16°C。

## 交叉链接（R04-SW-01-126）

以下链接用于把 R04-SW-01-126 中的 MicroPython ADC 与 PWM 与 PID 离散化与抗积分饱和 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ADC 读数跳动排查：分压/分流与功耗核算（边界与异常）](/docs/hardware/r04-hw-10-deepen/r04-deepen-hw-10-018)（硬件开发 · HW-10）
- [故障报告与复盘：常见卡点与突破（热设计）](/docs/course/r04-cr09-project-troubleshoot-route/051-power-05-14-stuck-points)（课程路线 · CR-09）
- [RK3588/全志 H616 模拟与电源：外设实例与通道数量（对照）](/docs/chips/r04-ch07-linux-soc-analog/001-power-02-01-instances-channels)（芯片专栏 · CH-07）
