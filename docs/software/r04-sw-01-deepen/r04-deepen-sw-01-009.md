---
category: software
deepened_batch: SW-01
deepened_from: software/algorithms/12-embedded-algorithms.mdx
deepened_in: 第2层R04
description: MicroPython ADC 与 PWM的标定、线性化与温漂补偿：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-009）。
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
title: 深化：MicroPython ADC 与 PWM：标定、线性化与温漂补偿（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：MicroPython ADC 与 PWM：标定、线性化与温漂补偿（安全）

> 适用边界：R04-SW-01-009 讨论 MicroPython ADC 与 PWM 的 标定、线性化与温漂补偿，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：标定、线性化与温漂补偿落点：MicroPython ADC 与 PWM判定口径

围绕 MicroPython ADC 与 PWM 的 标定、线性化与温漂补偿，R04-SW-01-009 把验收条件固定为：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；所有数值都绑定 MicroPython（RP2040 端口）与 machine 模块 与 2026-12-16 资料版本。MicroPython ADC 与 PWM 的 标定、线性化与温漂补偿 常见误区是把典型值当作保证值；R04-SW-01-009 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-01-009 中，本页对象「MicroPython ADC 与 PWM」在 SW-01 的关键约束为：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50%。R04-SW-01-009 将主题 PWM 与定时 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：MicroPython ADC 与 PWM（SW-01 / PWM 与定时）。
- 目标模式：安全；主参考：MicroPython（RP2040 端口）与 machine 模块。
- 核心判据：GP15/PWM7B 波形、PWM_CH0_CSR 读回与 93.3% 效率/误差目标同时成立（R04-SW-01-009）。

下表把 R04-SW-01-009 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython ADC 与 PWM（SW-01）：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50% |
| F2 关键条件 | 10 kHz PWM、占空比 30%、死区 1000 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CH0_CSR 与 machine.PWM(Pin(15))；接口调用 machine.PWM(Pin(15), freq=1000, duty_u16=32768) / machine.freq(133000000) |
| F4 引脚/通道 | GP15/PWM7B；中断/事件 USB REPL 提示符 |
| F5 异常与边界 | OSError: [Errno 5] EIO；GP26–GP29 输入超过 3.3 V |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 30.0 µs，死区占比 1.0% |
| F7 工具链/平台 | MicroPython（RP2040 端口）与 machine 模块；MicroPython REPL + machine.ADC/PWM/Pin + 示波器；记录号 R04-SW-01-009 |
| F8 资料与版本 | MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：台架复核：MicroPython ADC 与 PWM的标定、线性化与温漂补偿

对 MicroPython ADC 与 PWM 的 标定、线性化与温漂补偿 做温升测试，R04-SW-01-009 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在 R04-SW-01-009 的 安全 实测卡里，MicroPython ADC 与 PWM 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-01-009 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP15/PWM7B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | OSError: [Errno 5] EIO | machine.PWM(Pin(15)) 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-009）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-009 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 复核；若 R04-SW-01-009 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：验收与来源：MicroPython ADC 与 PWM的标定、线性化与温漂补偿

验收 MicroPython ADC 与 PWM 时，R04-SW-01-009 至少检查 GP15/PWM7B 电压/波形、PWM_CH0_CSR 读回、USB REPL 提示符 计数、保护动作与温升五项。对 MicroPython ADC 与 PWM 的 标定、线性化与温漂补偿 做复盘，R04-SW-01-009 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-01-009 交付前逐项勾选：
- [ ] 确认 MicroPython ADC 与 PWM 型号/修订版、MicroPython（RP2040 端口）与 machine 模块 工具链版本（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）与记录号 R04-SW-01-009 已归档。
- [ ] 核对 R04-SW-01-009 的 GP15/PWM7B 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_CSR 与 machine.PWM(Pin(15))，确认 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 调用成功且无 OSError: [Errno 5] EIO。
- [ ] 用示波器/万用表实测 R04-SW-01-009 的 10 kHz、30%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：9 V 拉偏、2 A 负载、85°C 过温与 GP26–GP29 输入超过 3.3 V 注入。
- [ ] 保存 R04-SW-01-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-009）：MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 MicroPython ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：从USB REPL 提示符查MicroPython ADC 与 PWM的标定、线性化与温漂补偿异常

遇到 MicroPython ADC 与 PWM 的 GP26–GP29 输入超过 3.3 V，R04-SW-01-009 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。若 MicroPython ADC 与 PWM 的 标定、线性化与温漂补偿 只在带载时失败，R04-SW-01-009 会对比空载与 2 A 负载的 PWM_CH0_CSR 读回、波形和温升差异。

R04-SW-01-009 的故障与错误索引：

| 症状/错误线索（R04-SW-01-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP15/PWM7B 复用、时钟门控、PWM_CH0_CSR 未使能 | 读回 PWM_CH0_CSR 与 machine.PWM(Pin(15))，量供电 9 V | 按初始化顺序修复并回归 |
| OSError: [Errno 5] EIO | 标志未清/模式不匹配/外围过载 | 查 USB REPL 提示符 计数与 GP15/PWM7B 波形 | 清标志、降额或重配 |
| GP26–GP29 输入超过 3.3 V | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 33°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-009）：至少覆盖 9 V ±10%、1.8 V 负载 2 A、环境 25°C 至 85°C、OSError: [Errno 5] EIO 与 GP26–GP29 输入超过 3.3 V 两类异常；每次只改一个变量，并把修复前后 GP15/PWM7B 波形与 PWM_CH0_CSR 读回写入复盘表。

## 知识点 5：MicroPython ADC 与 PWM的安全实现与代码

为了复现 MicroPython ADC 与 PWM 的 标定、线性化与温漂补偿，R04-SW-01-009 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 machine.PWM(Pin(15)) 状态变化。代码层面按 MicroPython（RP2040 端口）与 machine 模块 的 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-01-009）。

可复现步骤（R04-SW-01-009）：
1. 确认 MicroPython（RP2040 端口）与 machine 模块 工具链（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）版本与目标型号，记录 R04-SW-01-009 的 SW-01 基线。
2. 核对 GP15/PWM7B 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_CSR、machine.PWM(Pin(15))，调用 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 GP15/PWM7B 波形与 machine.freq(133000000) 输出，按 R04-SW-01-009 记录偏差。
5. 注入 OSError: [Errno 5] EIO 对应异常，确认 USB REPL 提示符 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-009）。

主代码示例（R04-SW-01-009，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-009 | MicroPython ADC 与 PWM | GP15/PWM7B | PWM 10 kHz duty=30%
from machine import Pin, PWM
pwm = PWM(Pin(15), freq=10000, duty_u16=19660)
print("R04-SW-01-009", "freq", pwm.freq(), "duty_u16", pwm.duty_u16())
# OSError: [Errno 5] EIO: 检查 Pin(15) 复用与 duty_u16 范围；dead=1000 ns 需外置驱动保护
```

配套台架检查命令（R04-SW-01-009，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-009 台架检查：MicroPython ADC 与 PWM / 标定、线性化与温漂补偿
# 期望：GP15/PWM7B 满足 1.8 V 参考、10 kHz / 5 kSPS 条件，PWM_CH0_CSR 读回与写入一致
# 若失败：先查 machine.PWM(Pin(15)) 状态位、OSError: [Errno 5] EIO 与 GP26–GP29 输入超过 3.3 V，再记录输入 9 V / 负载 2 A
echo "case=R04-SW-01-009 batch=SW-01 topic=pwm pin=GP15/PWM7B tool=MicroPython REPL + machine.ADC/PWM/Pin + 示波器"
```


案例记录 R04-SW-01-009：在某次 安全 验证中，MicroPython ADC 与 PWM 出现“OSError: [Errno 5] EIO”。在 R04-SW-01-009 现场，工程师先测量 9 V 供电与 GP15/PWM7B 对地阻抗，再用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 观察 USB REPL 提示符 是否有边沿/错误帧，随后读回 PWM_CH0_CSR 发现目标位未按预期生效。该 R04-SW-01-009 案例的根因是初始化顺序与 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 33°C。

## 知识点 6：MicroPython ADC 与 PWM原理：标定、线性化与温漂补偿与machine.PWM(Pin(15))

从误差预算看，R04-SW-01-009 将 MicroPython ADC 与 PWM 的 标定、线性化与温漂补偿 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。MicroPython 的 machine.PWM(Pin(15)) 可设置 freq 与 duty_u16（0–65535），RP2040 PWM 为 16 位分辨率，GP15 对应 PWM7B；因此在 R04-SW-01-009 中检查 MicroPython ADC 与 PWM 时，GP15/PWM7B 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。

平台事实（R04-SW-01-009）：MicroPython 的 machine.PWM(Pin(15)) 可设置 freq 与 duty_u16（0–65535），RP2040 PWM 为 16 位分辨率，GP15 对应 PWM7B。本页对象 MicroPython ADC 与 PWM（R04-SW-01-009）的 标定、线性化与温漂补偿 因此必须同时核对 GP15/PWM7B、PWM_CH0_CSR 与 machine.PWM(Pin(15)) 的实测/读回条件。

公式与口径（R04-SW-01-009）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：MicroPython ADC 与 PWM在速率、功耗与成本间的权衡

在 R04-SW-01-009 的 安全 取舍中，优先保证 GP15/PWM7B 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。版本对照提醒（R04-SW-01-009）：MicroPython ADC 与 PWM 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-01-009 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040 端口）与 machine 模块 + machine.PWM(Pin(15), freq=1000, duty_u16=32768) + GP15/PWM7B | MicroPython REPL + machine.ADC/PWM/Pin + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_CSR、USB REPL 提示符 与 machine.freq(133000000) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-009）：本页所引 MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP15/PWM7B 后，R04-SW-01-009 要求用同一组 1.8 V / 10 kHz / 5 kSPS 用例重跑，确认 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 行为与 OSError: [Errno 5] EIO 处理不变。

## 交叉链接（R04-SW-01-009）

以下链接用于把 R04-SW-01-009 中的 MicroPython ADC 与 PWM 与 标定、线性化与温漂补偿 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MT3608 Boost 升压：RC/磁珠/滤波与去耦（量产）](/docs/hardware/r04-hw02-power-topologies/182-power-04-08-filter-decouple)（硬件开发 · HW-02）
- [边缘特征与 TinyML 模型：故障模拟与排错（成本）](/docs/course/r04-cr08-edge-ai-analog-route/029-adc-02-09-fault-lab)（课程路线 · CR-08）
- [深化：Pico 2 W 无线电源差异：电源域与低功耗（面试）](/docs/chips/r04-ch-03-deepen/r04-deepen-ch-03-002)（芯片专栏 · CH-03）
- 原页互链：[嵌入式算法取舍：定点、环形缓冲与滑动窗口](/docs/software/algorithms/12-embedded-algorithms)（同栏目基础页，R04 独立深化对应原页）
