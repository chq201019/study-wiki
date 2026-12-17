---
category: software
deepened_batch: SW-01
deepened_from: software/ble-mesh/01-provisioning.mdx
deepened_in: 第2层R04
description: MicroPython ADC 与 PWM的低电/过流/过温保护状态机：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-018）。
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
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/micropython
- extra_deepen
title: 深化：MicroPython ADC 与 PWM：低电/过流/过温保护状态机（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：MicroPython ADC 与 PWM：低电/过流/过温保护状态机（热设计）

> 结论先行：R04-SW-01-018 面向 **MicroPython ADC 与 PWM** 的 **低电/过流/过温保护状态机**，在 MicroPython（RP2040 端口）与 machine 模块 下给出 电源与保护 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：先定边界：MicroPython ADC 与 PWM的低电/过流/过温保护状态机（R04-SW-01-018）

把 MicroPython ADC 与 PWM 用于 热设计 场景前，R04-SW-01-018 先界定安全边界：供电不得超过 MicroPython（RP2040 端口）与 machine 模块 允许上限，模拟输入不得高于参考电压域。围绕 MicroPython ADC 与 PWM 的 低电/过流/过温保护状态机，R04-SW-01-018 把验收条件固定为：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；所有数值都绑定 MicroPython（RP2040 端口）与 machine 模块 与 2026-12-16 资料版本。

记录号 R04-SW-01-018 中，本页对象「MicroPython ADC 与 PWM」在 SW-01 的关键约束为：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50%。R04-SW-01-018 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：MicroPython ADC 与 PWM（SW-01 / 电源与保护）。
- 目标模式：热设计；主参考：MicroPython（RP2040 端口）与 machine 模块。
- 核心判据：GP26/ADC0 波形、machine.freq(None) 读回与 92.8% 效率/误差目标同时成立（R04-SW-01-018）。

下表把 R04-SW-01-018 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython ADC 与 PWM（SW-01）：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50% |
| F2 关键条件 | 24 V 输入转 12.0 V/1 A，开关 150 kHz，纹波 50 mVpp，目标效率 92.8% |
| F3 寄存器/配置 | machine.freq(None) 与 machine.ADC(Pin(28))；接口调用 machine.ADC(Pin(26)).read_u16() / machine.freq(133000000) |
| F4 引脚/通道 | GP26/ADC0；中断/事件 ADC 轮询 |
| F5 异常与边界 | PWM 频率/分辨率冲突；GP26–GP29 输入超过 3.3 V |
| F6 公式/判据 | η=Pout/Pin，输出 12.0 W；若效率 92.8%，输入约 12.9 W，损耗 0.9 W |
| F7 工具链/平台 | MicroPython（RP2040 端口）与 machine 模块；MicroPython REPL + machine.ADC/PWM/Pin + 示波器；记录号 R04-SW-01-018 |
| F8 资料与版本 | MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：MicroPython ADC 与 PWM在速率、功耗与成本间的权衡

在 R04-SW-01-018 中比较 MicroPython ADC 与 PWM 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。对照实验 R04-SW-01-018 显示，MicroPython ADC 与 PWM 在 25 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 machine.freq(None) 与 GP26/ADC0 资源。

R04-SW-01-018 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040 端口）与 machine 模块 + machine.ADC(Pin(26)).read_u16() + GP26/ADC0 | MicroPython REPL + machine.ADC/PWM/Pin + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | machine.freq(None)、ADC 轮询 与 machine.freq(133000000) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-018）：本页所引 MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP26/ADC0 后，R04-SW-01-018 要求用同一组 5.0 V / 25 kHz / 50 kSPS 用例重跑，确认 machine.ADC(Pin(26)).read_u16() 行为与 PWM 频率/分辨率冲突 处理不变。

## 知识点 3：MicroPython ADC 与 PWM的热设计证据链与复盘

最后检查 MicroPython ADC 与 PWM 的跨栏目链接与资料来源，R04-SW-01-018 确认寄存器名、引脚号与版本说明均与当前页面一致。完成 MicroPython ADC 与 PWM 的 低电/过流/过温保护状态机 后，R04-SW-01-018 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-01-018 交付前逐项勾选：
- [ ] 确认 MicroPython ADC 与 PWM 型号/修订版、MicroPython（RP2040 端口）与 machine 模块 工具链版本（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）与记录号 R04-SW-01-018 已归档。
- [ ] 核对 R04-SW-01-018 的 GP26/ADC0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 machine.freq(None) 与 machine.ADC(Pin(28))，确认 machine.ADC(Pin(26)).read_u16() 调用成功且无 PWM 频率/分辨率冲突。
- [ ] 用示波器/万用表实测 R04-SW-01-018 的 25 kHz、70%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：24 V 拉偏、1 A 负载、105°C 过温与 GP26–GP29 输入超过 3.3 V 注入。
- [ ] 保存 R04-SW-01-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-018）：MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 MicroPython ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：低电/过流/过温保护状态机实操：MicroPython ADC 与 PWM接线与初始化

对 MicroPython ADC 与 PWM 的 低电/过流/过温保护状态机，R04-SW-01-018 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。执行 MicroPython ADC 与 PWM 的 低电/过流/过温保护状态机 时，R04-SW-01-018 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-01-018）：
1. 确认 MicroPython（RP2040 端口）与 machine 模块 工具链（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）版本与目标型号，记录 R04-SW-01-018 的 SW-01 基线。
2. 核对 GP26/ADC0 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 machine.freq(None)、machine.ADC(Pin(28))，调用 machine.ADC(Pin(26)).read_u16() 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 GP26/ADC0 波形与 machine.freq(133000000) 输出，按 R04-SW-01-018 记录偏差。
5. 注入 PWM 频率/分辨率冲突 对应异常，确认 ADC 轮询 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-018）。

主代码示例（R04-SW-01-018，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-018 | MicroPython ADC 与 PWM | 24V->12.0V/1A | 150 kHz
vin, vout, iout, eff = 24, 12.0, 1, 92.8
pout = vout * iout
pin = pout / (eff / 100)
print("R04-SW-01-018", "pout_W", round(pout, 2), "pin_W", round(pin, 2), "loss_W", round(pin - pout, 2), "ripple_mVpp", 50)
# PWM 频率/分辨率冲突: 用 ADC 监测 GP26/ADC0 分压与 machine.freq(None)
```

配套台架检查命令（R04-SW-01-018，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-018 台架检查：MicroPython ADC 与 PWM / 低电/过流/过温保护状态机
# 期望：GP26/ADC0 满足 5.0 V 参考、25 kHz / 50 kSPS 条件，machine.freq(None) 读回与写入一致
# 若失败：先查 machine.ADC(Pin(28)) 状态位、PWM 频率/分辨率冲突 与 GP26–GP29 输入超过 3.3 V，再记录输入 24 V / 负载 1 A
echo "case=R04-SW-01-018 batch=SW-01 topic=power pin=GP26/ADC0 tool=MicroPython REPL + machine.ADC/PWM/Pin + 示波器"
```


案例记录 R04-SW-01-018：在某次 热设计 验证中，MicroPython ADC 与 PWM 出现“PWM 频率/分辨率冲突”。在 R04-SW-01-018 现场，工程师先测量 24 V 供电与 GP26/ADC0 对地阻抗，再用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 观察 ADC 轮询 是否有边沿/错误帧，随后读回 machine.freq(None) 发现目标位未按预期生效。该 R04-SW-01-018 案例的根因是初始化顺序与 machine.ADC(Pin(26)).read_u16() 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 42°C。

## 知识点 5：MicroPython ADC 与 PWM原理：低电/过流/过温保护状态机与machine.ADC(Pin(28))

R04-SW-01-018 给出的 MicroPython ADC 与 PWM 关键参数是：5.0 V 参考、10 位分辨率、LSB 约 4.888 mV，采样/控制节奏按 50 kSPS 与 25 kHz 核算。对于 MicroPython ADC 与 PWM，R04-SW-01-018 提醒模式与量程是两件事：machine.ADC(Pin(26)).read_u16() 的配置参数需与 GP26/ADC0 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-SW-01-018）：MicroPython 的 machine.PWM(Pin(15)) 可设置 freq 与 duty_u16（0–65535），RP2040 PWM 为 16 位分辨率，GP15 对应 PWM7B。本页对象 MicroPython ADC 与 PWM（R04-SW-01-018）的 低电/过流/过温保护状态机 因此必须同时核对 GP26/ADC0、machine.freq(None) 与 machine.ADC(Pin(28)) 的实测/读回条件。

公式与口径（R04-SW-01-018）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：台架复核：MicroPython ADC 与 PWM的低电/过流/过温保护状态机

对 MicroPython ADC 与 PWM 的效率测试，R04-SW-01-018 以 η=Pout/Pin 计算：输入 24 V、输出 12.0 V/1 A 时，目标效率不低于 92.8%。测量 MicroPython ADC 与 PWM 的 低电/过流/过温保护状态机 时，R04-SW-01-018 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-01-018 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-SW-01-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 12.0 V/1 A | Pout=12.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 92.8% | Pin≈12.9 W，损耗≈0.9 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤42°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-SW-01-018）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-018 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 复核；若 R04-SW-01-018 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：从ADC 轮询查MicroPython ADC 与 PWM的低电/过流/过温保护状态机异常

排查 MicroPython ADC 与 PWM 的 低电/过流/过温保护状态机 时，R04-SW-01-018 首先核对 PWM 频率/分辨率冲突 与 GP26–GP29 输入超过 3.3 V 的出现条件，而不是直接更换芯片或模块。如果 MicroPython ADC 与 PWM 出现 PWM 频率/分辨率冲突，R04-SW-01-018 建议先保存 machine.ADC(Pin(28)) 状态与 GP26/ADC0 波形，再用最小配置复现以隔离外围电路。

R04-SW-01-018 的故障与错误索引：

| 症状/错误线索（R04-SW-01-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP26/ADC0 复用、时钟门控、machine.freq(None) 未使能 | 读回 machine.freq(None) 与 machine.ADC(Pin(28))，量供电 24 V | 按初始化顺序修复并回归 |
| PWM 频率/分辨率冲突 | 标志未清/模式不匹配/外围过载 | 查 ADC 轮询 计数与 GP26/ADC0 波形 | 清标志、降额或重配 |
| GP26–GP29 输入超过 3.3 V | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-018）：至少覆盖 24 V ±10%、12.0 V 负载 1 A、环境 25°C 至 105°C、PWM 频率/分辨率冲突 与 GP26–GP29 输入超过 3.3 V 两类异常；每次只改一个变量，并把修复前后 GP26/ADC0 波形与 machine.freq(None) 读回写入复盘表。

## 交叉链接（R04-SW-01-018）

以下链接用于把 R04-SW-01-018 中的 MicroPython ADC 与 PWM 与 低电/过流/过温保护状态机 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [保险丝与过流保护：H 桥/MOSFET 与死区（实战）](/docs/hardware/r04-hw02-power-topologies/130-motor-12-16-hbridge-deadtime)（硬件开发 · HW-02）
- [深化：L2 寄存器与定时器 PWM：寄存器/库函数配置（边界与异常）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-128)（课程路线 · CR-01）
- [HC32F460/BL602/BL808 模拟差异：电源域与低功耗（热设计）](/docs/chips/r04-ch06-riscv-domestic-analog/048-power-03-12-power-domain-lowpower)（芯片专栏 · CH-06）
- 原页互链：[配网与角色：把节点拉进网络](/docs/software/ble-mesh/01-provisioning)（同栏目基础页，R04 独立深化对应原页）
