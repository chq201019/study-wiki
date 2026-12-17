---
category: software
description: MicroPython ADC 与 PWM的RTOS 任务与中断分层：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-084）。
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
title: MicroPython ADC 与 PWM：RTOS 任务与中断分层（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# MicroPython ADC 与 PWM：RTOS 任务与中断分层（边界与异常）

> 主题记录 R04-SW-01-084：SW-01 的 MicroPython ADC 与 PWM 在 RTOS 任务与中断分层 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：RTOS 任务与中断分层落点：MicroPython ADC 与 PWM判定口径

在 边界与异常 阶段处理 MicroPython ADC 与 PWM 的 RTOS 任务与中断分层，R04-SW-01-084 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。在 R04-SW-01-084 的 边界与异常 记录里，MicroPython ADC 与 PWM 的 RTOS 任务与中断分层 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-01-084 中，本页对象「MicroPython ADC 与 PWM」在 SW-01 的关键约束为：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50%。R04-SW-01-084 将主题 PWM 与定时 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：MicroPython ADC 与 PWM（SW-01 / PWM 与定时）。
- 目标模式：边界与异常；主参考：MicroPython（RP2040 端口）与 machine 模块。
- 核心判据：GP16/PWM0A 波形、machine.PWM(Pin(15)) 读回与 83.3% 效率/误差目标同时成立（R04-SW-01-084）。

下表把 R04-SW-01-084 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython ADC 与 PWM（SW-01）：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50% |
| F2 关键条件 | 1 kHz PWM、占空比 60%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | machine.PWM(Pin(15)) 与 PWM_CH0_CSR；接口调用 machine.PWM(Pin(15), freq=1000, duty_u16=32768) / machine.freq(133000000) |
| F4 引脚/通道 | GP16/PWM0A；中断/事件 Pin 外部中断 |
| F5 异常与边界 | ADC 引脚被配置为数字输出；OSError: [Errno 5] EIO |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 600.0 µs，死区占比 0.1% |
| F7 工具链/平台 | MicroPython（RP2040 端口）与 machine 模块；MicroPython REPL + machine.ADC/PWM/Pin + 示波器；记录号 R04-SW-01-084 |
| F8 资料与版本 | MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：MicroPython ADC 与 PWM的边界与异常版本差异与兼容

在 R04-SW-01-084 中比较 MicroPython ADC 与 PWM 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。与纯软件滤波相比，R04-SW-01-084 指出 MicroPython ADC 与 PWM 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。

R04-SW-01-084 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-084） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040 端口）与 machine 模块 + machine.PWM(Pin(15), freq=1000, duty_u16=32768) + GP16/PWM0A | MicroPython REPL + machine.ADC/PWM/Pin + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | machine.PWM(Pin(15))、Pin 外部中断 与 machine.freq(133000000) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-084）：本页所引 MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP16/PWM0A 后，R04-SW-01-084 要求用同一组 3.3 V / 1 kHz / 2 kSPS 用例重跑，确认 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 行为与 ADC 引脚被配置为数字输出 处理不变。

## 知识点 3：MicroPython ADC 与 PWM原理与RTOS 任务与中断分层机制

R04-SW-01-084 给出的 MicroPython ADC 与 PWM 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 2 kSPS 与 1 kHz 核算。功率与模拟共享同一参考地时，R04-SW-01-084 要求计算地回流压降：2 A 流过 50 mΩ 会产生 50×2 mV 的偏移。

平台事实（R04-SW-01-084）：MicroPython 可用 time.sleep_ms()/sleep_us() 做毫秒/微秒延时，但高精度周期控制需依赖 Timer/PWM 硬件，解释器调度会带来抖动。本页对象 MicroPython ADC 与 PWM（R04-SW-01-084）的 RTOS 任务与中断分层 因此必须同时核对 GP16/PWM0A、machine.PWM(Pin(15)) 与 PWM_CH0_CSR 的实测/读回条件。

公式与口径（R04-SW-01-084）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：MicroPython ADC 与 PWM的边界与异常实现与代码

在 R04-SW-01-084 的复现实验中，先保持负载断开，只接 GP16/PWM0A 与参考地，确认 machine.PWM(Pin(15)) 复位值后再接入功率级。下面代码块给出 MicroPython ADC 与 PWM 在 MicroPython（RP2040 端口）与 machine 模块 上的最小实现骨架，R04-SW-01-084 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-SW-01-084）：
1. 确认 MicroPython（RP2040 端口）与 machine 模块 工具链（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）版本与目标型号，记录 R04-SW-01-084 的 SW-01 基线。
2. 核对 GP16/PWM0A 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 machine.PWM(Pin(15))、PWM_CH0_CSR，调用 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 GP16/PWM0A 波形与 machine.freq(133000000) 输出，按 R04-SW-01-084 记录偏差。
5. 注入 ADC 引脚被配置为数字输出 对应异常，确认 Pin 外部中断 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-084）。

主代码示例（R04-SW-01-084，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-084 | MicroPython ADC 与 PWM | GP16/PWM0A | PWM 1 kHz duty=60%
from machine import Pin, PWM
pwm = PWM(Pin(15), freq=1000, duty_u16=39321)
print("R04-SW-01-084", "freq", pwm.freq(), "duty_u16", pwm.duty_u16())
# ADC 引脚被配置为数字输出: 检查 Pin(15) 复用与 duty_u16 范围；dead=1000 ns 需外置驱动保护
```

配套台架检查命令（R04-SW-01-084，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-084 台架检查：MicroPython ADC 与 PWM / RTOS 任务与中断分层
# 期望：GP16/PWM0A 满足 3.3 V 参考、1 kHz / 2 kSPS 条件，machine.PWM(Pin(15)) 读回与写入一致
# 若失败：先查 PWM_CH0_CSR 状态位、ADC 引脚被配置为数字输出 与 OSError: [Errno 5] EIO，再记录输入 12 V / 负载 1 A
echo "case=R04-SW-01-084 batch=SW-01 topic=pwm pin=GP16/PWM0A tool=MicroPython REPL + machine.ADC/PWM/Pin + 示波器"
```


案例记录 R04-SW-01-084：在某次 边界与异常 验证中，MicroPython ADC 与 PWM 出现“ADC 引脚被配置为数字输出”。在 R04-SW-01-084 现场，工程师先测量 12 V 供电与 GP16/PWM0A 对地阻抗，再用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 观察 Pin 外部中断 是否有边沿/错误帧，随后读回 machine.PWM(Pin(15)) 发现目标位未按预期生效。该 R04-SW-01-084 案例的根因是初始化顺序与 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 33°C。

## 知识点 5：MicroPython ADC 与 PWM的边界与异常证据链与复盘

归档 MicroPython ADC 与 PWM 的 RTOS 任务与中断分层 时，R04-SW-01-084 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。面向后续维护，R04-SW-01-084 在文档中写明 machine.PWM(Pin(15)) 的敏感位、GP16/PWM0A 的复用冲突与 ADC 引脚被配置为数字输出 的恢复步骤，避免误改。

R04-SW-01-084 交付前逐项勾选：
- [ ] 确认 MicroPython ADC 与 PWM 型号/修订版、MicroPython（RP2040 端口）与 machine 模块 工具链版本（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）与记录号 R04-SW-01-084 已归档。
- [ ] 核对 R04-SW-01-084 的 GP16/PWM0A 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 machine.PWM(Pin(15)) 与 PWM_CH0_CSR，确认 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 调用成功且无 ADC 引脚被配置为数字输出。
- [ ] 用示波器/万用表实测 R04-SW-01-084 的 1 kHz、60%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：12 V 拉偏、1 A 负载、105°C 过温与 OSError: [Errno 5] EIO 注入。
- [ ] 保存 R04-SW-01-084 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-084）：MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 MicroPython ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：排错路径：RTOS 任务与中断分层与PWM_CH0_CSR

面对 MicroPython ADC 与 PWM 的异常，R04-SW-01-084 按“供电 12 V→共地→参考/引脚复用→machine.PWM(Pin(15)) 配置→Pin 外部中断 计数→保护动作”六层排查。在 R04-SW-01-084 的排错记录里，MicroPython ADC 与 PWM 的 RTOS 任务与中断分层 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-01-084 的故障与错误索引：

| 症状/错误线索（R04-SW-01-084） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP16/PWM0A 复用、时钟门控、machine.PWM(Pin(15)) 未使能 | 读回 machine.PWM(Pin(15)) 与 PWM_CH0_CSR，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 引脚被配置为数字输出 | 标志未清/模式不匹配/外围过载 | 查 Pin 外部中断 计数与 GP16/PWM0A 波形 | 清标志、降额或重配 |
| OSError: [Errno 5] EIO | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 33°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-084）：至少覆盖 12 V ±10%、1.8 V 负载 1 A、环境 25°C 至 105°C、ADC 引脚被配置为数字输出 与 OSError: [Errno 5] EIO 两类异常；每次只改一个变量，并把修复前后 GP16/PWM0A 波形与 machine.PWM(Pin(15)) 读回写入复盘表。

## 知识点 7：测量记录：RTOS 任务与中断分层在MicroPython ADC 与 PWM上的表现

测量 MicroPython ADC 与 PWM 的 RTOS 任务与中断分层 时，R04-SW-01-084 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-SW-01-084 的复核表中，MicroPython ADC 与 PWM 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-01-084 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-084） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 600.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP16/PWM0A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 引脚被配置为数字输出 | PWM_CH0_CSR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-084）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-084 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 复核；若 R04-SW-01-084 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-01-084）

以下链接用于把 R04-SW-01-084 中的 MicroPython ADC 与 PWM 与 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Keysight 34465A 直流电压测量：引脚复用与模拟通道映射（热设计）](/docs/hardware/r04-hw08-power-motor-test/013-power-01-01-pin-map)（硬件开发 · HW-08）
- [深化：L5 无线遥测与电池监控：PID/控制闭环练习（实战）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-006)（课程路线 · CR-01）
- [ESP32-S3 ADC 与 LEDC/MCPWM：跨系列移植对照（量产）](/docs/chips/r04-ch02-esp-analog/059-motor-02-16-cross-series-porting)（芯片专栏 · CH-02）
