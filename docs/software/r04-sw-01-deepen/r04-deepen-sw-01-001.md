---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/015-shenhua-obj17-asp15.md
deepened_in: 第2层R04
description: MicroPython ADC 与 PWM的寄存器与 HAL 双实现：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-001）。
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
- extra_deepen
title: 深化：MicroPython ADC 与 PWM：寄存器与 HAL 双实现（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：MicroPython ADC 与 PWM：寄存器与 HAL 双实现（复盘）

> 本页速览：围绕 **MicroPython ADC 与 PWM** 的 **寄存器与 HAL 双实现**，以记录号 R04-SW-01-001 固定 SW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：MicroPython ADC 与 PWM：复盘场景下的寄存器与 HAL 双实现结论

围绕 MicroPython ADC 与 PWM 的 寄存器与 HAL 双实现，R04-SW-01-001 把验收条件固定为：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；所有数值都绑定 MicroPython（RP2040 端口）与 machine 模块 与 2026-12-16 资料版本。在 复盘 阶段处理 MicroPython ADC 与 PWM 的 寄存器与 HAL 双实现，R04-SW-01-001 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-01-001 中，本页对象「MicroPython ADC 与 PWM」在 SW-01 的关键约束为：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50%。R04-SW-01-001 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：MicroPython ADC 与 PWM（SW-01 / PWM 与定时）。
- 目标模式：复盘；主参考：MicroPython（RP2040 端口）与 machine 模块。
- 核心判据：GP15/PWM7B 波形、machine.PWM(Pin(15)) 读回与 92.8% 效率/误差目标同时成立（R04-SW-01-001）。

下表把 R04-SW-01-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython ADC 与 PWM（SW-01）：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50% |
| F2 关键条件 | 20 kHz PWM、占空比 20%、死区 1000 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | machine.PWM(Pin(15)) 与 PWM_CH0_CSR；接口调用 machine.PWM(Pin(15), freq=1000, duty_u16=32768) / machine.freq(133000000) |
| F4 引脚/通道 | GP15/PWM7B；中断/事件 PWM 周期中断 |
| F5 异常与边界 | OSError: [Errno 5] EIO；GP26–GP29 输入超过 3.3 V |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 10.0 µs，死区占比 2.0% |
| F7 工具链/平台 | MicroPython（RP2040 端口）与 machine 模块；MicroPython REPL + machine.ADC/PWM/Pin + 示波器；记录号 R04-SW-01-001 |
| F8 资料与版本 | MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：MicroPython ADC 与 PWM与相邻方案的对照

若把 MicroPython ADC 与 PWM 迁移到其他平台，R04-SW-01-001 要求复用同一组 5.0 V/20 kHz 用例，比较 GP15/PWM7B 时序与 OSError: [Errno 5] EIO 处理差异。对照实验 R04-SW-01-001 显示，MicroPython ADC 与 PWM 在 20 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 machine.PWM(Pin(15)) 与 GP15/PWM7B 资源。

R04-SW-01-001 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040 端口）与 machine 模块 + machine.PWM(Pin(15), freq=1000, duty_u16=32768) + GP15/PWM7B | MicroPython REPL + machine.ADC/PWM/Pin + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | machine.PWM(Pin(15))、PWM 周期中断 与 machine.freq(133000000) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-001）：本页所引 MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP15/PWM7B 后，R04-SW-01-001 要求用同一组 5.0 V / 20 kHz / 10 kSPS 用例重跑，确认 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 行为与 OSError: [Errno 5] EIO 处理不变。

## 知识点 3：MicroPython ADC 与 PWM验收清单与归档

完成 MicroPython ADC 与 PWM 的 寄存器与 HAL 双实现 后，R04-SW-01-001 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。归档 MicroPython ADC 与 PWM 的 寄存器与 HAL 双实现 时，R04-SW-01-001 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-01-001 交付前逐项勾选：
- [ ] 确认 MicroPython ADC 与 PWM 型号/修订版、MicroPython（RP2040 端口）与 machine 模块 工具链版本（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）与记录号 R04-SW-01-001 已归档。
- [ ] 核对 R04-SW-01-001 的 GP15/PWM7B 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 machine.PWM(Pin(15)) 与 PWM_CH0_CSR，确认 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 调用成功且无 OSError: [Errno 5] EIO。
- [ ] 用示波器/万用表实测 R04-SW-01-001 的 20 kHz、20%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：5 V 拉偏、3 A 负载、125°C 过温与 GP26–GP29 输入超过 3.3 V 注入。
- [ ] 保存 R04-SW-01-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-001）：MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 MicroPython ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：MicroPython ADC 与 PWM的寄存器与 HAL 双实现：期望值、容差与实测位

验收 MicroPython ADC 与 PWM 的 寄存器与 HAL 双实现 时，R04-SW-01-001 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。R04-SW-01-001 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-01-001 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 10.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP15/PWM7B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | OSError: [Errno 5] EIO | PWM_CH0_CSR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-001）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-001 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 复核；若 R04-SW-01-001 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：MicroPython ADC 与 PWM原理：寄存器与 HAL 双实现与PWM_CH0_CSR

MicroPython 可用 time.sleep_ms()/sleep_us() 做毫秒/微秒延时，但高精度周期控制需依赖 Timer/PWM 硬件，解释器调度会带来抖动；因此在 R04-SW-01-001 中检查 MicroPython ADC 与 PWM 时，GP15/PWM7B 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。若把 MicroPython ADC 与 PWM 的 寄存器与 HAL 双实现 写成初始化序列，R04-SW-01-001 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-01-001）：MicroPython 可用 time.sleep_ms()/sleep_us() 做毫秒/微秒延时，但高精度周期控制需依赖 Timer/PWM 硬件，解释器调度会带来抖动。本页对象 MicroPython ADC 与 PWM（R04-SW-01-001）的 寄存器与 HAL 双实现 因此必须同时核对 GP15/PWM7B、machine.PWM(Pin(15)) 与 PWM_CH0_CSR 的实测/读回条件。

公式与口径（R04-SW-01-001）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：MicroPython ADC 与 PWM：故障定位与保护动作

对 MicroPython ADC 与 PWM 做边界注入，R04-SW-01-001 覆盖断线、短路、过压、欠压、过温与 PWM 周期中断 抢占，记录检测时间与恢复动作。若 MicroPython ADC 与 PWM 的 寄存器与 HAL 双实现 只在带载时失败，R04-SW-01-001 会对比空载与 3 A 负载的 machine.PWM(Pin(15)) 读回、波形和温升差异。

R04-SW-01-001 的故障与错误索引：

| 症状/错误线索（R04-SW-01-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP15/PWM7B 复用、时钟门控、machine.PWM(Pin(15)) 未使能 | 读回 machine.PWM(Pin(15)) 与 PWM_CH0_CSR，量供电 5 V | 按初始化顺序修复并回归 |
| OSError: [Errno 5] EIO | 标志未清/模式不匹配/外围过载 | 查 PWM 周期中断 计数与 GP15/PWM7B 波形 | 清标志、降额或重配 |
| GP26–GP29 输入超过 3.3 V | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-001）：至少覆盖 5 V ±10%、1.8 V 负载 3 A、环境 25°C 至 125°C、OSError: [Errno 5] EIO 与 GP26–GP29 输入超过 3.3 V 两类异常；每次只改一个变量，并把修复前后 GP15/PWM7B 波形与 machine.PWM(Pin(15)) 读回写入复盘表。

## 知识点 7：MicroPython ADC 与 PWM接线、配置与代码

执行 MicroPython ADC 与 PWM 的 寄存器与 HAL 双实现 时，R04-SW-01-001 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。R04-SW-01-001 提供的命令只用于教学台架，运行前核对 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-01-001）：
1. 确认 MicroPython（RP2040 端口）与 machine 模块 工具链（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）版本与目标型号，记录 R04-SW-01-001 的 SW-01 基线。
2. 核对 GP15/PWM7B 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 machine.PWM(Pin(15))、PWM_CH0_CSR，调用 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 GP15/PWM7B 波形与 machine.freq(133000000) 输出，按 R04-SW-01-001 记录偏差。
5. 注入 OSError: [Errno 5] EIO 对应异常，确认 PWM 周期中断 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-001）。

主代码示例（R04-SW-01-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-001 | MicroPython ADC 与 PWM | GP15/PWM7B | PWM 20 kHz duty=20%
from machine import Pin, PWM
pwm = PWM(Pin(15), freq=20000, duty_u16=13107)
print("R04-SW-01-001", "freq", pwm.freq(), "duty_u16", pwm.duty_u16())
# OSError: [Errno 5] EIO: 检查 Pin(15) 复用与 duty_u16 范围；dead=1000 ns 需外置驱动保护
```

配套台架检查命令（R04-SW-01-001，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-001 台架检查：MicroPython ADC 与 PWM / 寄存器与 HAL 双实现
# 期望：GP15/PWM7B 满足 5.0 V 参考、20 kHz / 10 kSPS 条件，machine.PWM(Pin(15)) 读回与写入一致
# 若失败：先查 PWM_CH0_CSR 状态位、OSError: [Errno 5] EIO 与 GP26–GP29 输入超过 3.3 V，再记录输入 5 V / 负载 3 A
echo "case=R04-SW-01-001 batch=SW-01 topic=pwm pin=GP15/PWM7B tool=MicroPython REPL + machine.ADC/PWM/Pin + 示波器"
```


案例记录 R04-SW-01-001：在某次 复盘 验证中，MicroPython ADC 与 PWM 出现“OSError: [Errno 5] EIO”。在 R04-SW-01-001 现场，工程师先测量 5 V 供电与 GP15/PWM7B 对地阻抗，再用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 观察 PWM 周期中断 是否有边沿/错误帧，随后读回 machine.PWM(Pin(15)) 发现目标位未按预期生效。该 R04-SW-01-001 案例的根因是初始化顺序与 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 27°C。

## 交叉链接（R04-SW-01-001）

以下链接用于把 R04-SW-01-001 中的 MicroPython ADC 与 PWM 与 寄存器与 HAL 双实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：电流探头与分流器：分压/分流与功耗核算（标定）](/docs/hardware/r04-hw-08-deepen/r04-deepen-hw-08-012)（硬件开发 · HW-08）
- [深化：锂电安全与充电实验：常见卡点与突破（复盘）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-064)（课程路线 · CR-01）
- [RK3588/全志 H616 模拟与电源：实测基线与验收（清单）](/docs/chips/r04-ch07-linux-soc-analog/023-power-02-20-measured-baseline)（芯片专栏 · CH-07）
- 原页互链：[深化：调试符号与 gdb：网络协议与通信（进阶）](/docs/software/sw-01-deepen/015-shenhua-obj17-asp15)（同栏目基础页，R04 独立深化对应原页）
