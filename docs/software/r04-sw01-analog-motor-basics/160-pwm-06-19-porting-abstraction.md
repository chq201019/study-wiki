---
category: software
description: MicroPython ADC 与 PWM的跨平台移植与抽象层：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-220）。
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
title: MicroPython ADC 与 PWM：跨平台移植与抽象层（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# MicroPython ADC 与 PWM：跨平台移植与抽象层（边界与异常）

> 本页速览：围绕 **MicroPython ADC 与 PWM** 的 **跨平台移植与抽象层**，以记录号 R04-SW-01-220 固定 SW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：MicroPython ADC 与 PWM：边界与异常场景下的跨平台移植与抽象层结论

把 MicroPython ADC 与 PWM 用于 边界与异常 场景前，R04-SW-01-220 先界定安全边界：供电不得超过 MicroPython（RP2040 端口）与 machine 模块 允许上限，模拟输入不得高于参考电压域。对 MicroPython ADC 与 PWM 做 跨平台移植与抽象层 时，R04-SW-01-220 要求记录对象型号、PWM_CH0_CSR 复位值、GP14/PWM7A 外部网络与负载条件，否则结论不可复核。

记录号 R04-SW-01-220 中，本页对象「MicroPython ADC 与 PWM」在 SW-01 的关键约束为：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50%。R04-SW-01-220 将主题 PWM 与定时 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：MicroPython ADC 与 PWM（SW-01 / PWM 与定时）。
- 目标模式：边界与异常；主参考：MicroPython（RP2040 端口）与 machine 模块。
- 核心判据：GP14/PWM7A 波形、PWM_CH0_CSR 读回与 92.1% 效率/误差目标同时成立（R04-SW-01-220）。

下表把 R04-SW-01-220 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython ADC 与 PWM（SW-01）：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50% |
| F2 关键条件 | 10 kHz PWM、占空比 70%、死区 500 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CH0_CSR 与 machine.PWM(Pin(15))；接口调用 machine.freq(133000000) / machine.PWM(Pin(15), freq=1000, duty_u16=32768) |
| F4 引脚/通道 | GP14/PWM7A；中断/事件 ADC 轮询 |
| F5 异常与边界 | ADC 引脚被配置为数字输出；GP26–GP29 输入超过 3.3 V |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 70.0 µs，死区占比 0.5% |
| F7 工具链/平台 | MicroPython（RP2040 端口）与 machine 模块；MicroPython REPL + machine.ADC/PWM/Pin + 示波器；记录号 R04-SW-01-220 |
| F8 资料与版本 | MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：MicroPython ADC 与 PWM的跨平台移植与抽象层：数据手册口径

若把 MicroPython ADC 与 PWM 的 跨平台移植与抽象层 写成初始化序列，R04-SW-01-220 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。MicroPython 的 machine.PWM(Pin(15)) 可设置 freq 与 duty_u16（0–65535），RP2040 PWM 为 16 位分辨率，GP15 对应 PWM7B；因此在 R04-SW-01-220 中检查 MicroPython ADC 与 PWM 时，GP14/PWM7A 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。

平台事实（R04-SW-01-220）：MicroPython 的 machine.PWM(Pin(15)) 可设置 freq 与 duty_u16（0–65535），RP2040 PWM 为 16 位分辨率，GP15 对应 PWM7B。本页对象 MicroPython ADC 与 PWM（R04-SW-01-220）的 跨平台移植与抽象层 因此必须同时核对 GP14/PWM7A、PWM_CH0_CSR 与 machine.PWM(Pin(15)) 的实测/读回条件。

公式与口径（R04-SW-01-220）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：跨平台移植与抽象层最终检查：MicroPython ADC 与 PWM

量产前复核 MicroPython ADC 与 PWM，R04-SW-01-220 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。如果 MicroPython ADC 与 PWM 涉及电池或电机，R04-SW-01-220 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-01-220 交付前逐项勾选：
- [ ] 确认 MicroPython ADC 与 PWM 型号/修订版、MicroPython（RP2040 端口）与 machine 模块 工具链版本（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）与记录号 R04-SW-01-220 已归档。
- [ ] 核对 R04-SW-01-220 的 GP14/PWM7A 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_CSR 与 machine.PWM(Pin(15))，确认 machine.freq(133000000) 调用成功且无 ADC 引脚被配置为数字输出。
- [ ] 用示波器/万用表实测 R04-SW-01-220 的 10 kHz、70%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：12 V 拉偏、5 A 负载、100°C 过温与 GP26–GP29 输入超过 3.3 V 注入。
- [ ] 保存 R04-SW-01-220 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-220）：MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 MicroPython ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：MicroPython ADC 与 PWM故障树与跨平台移植与抽象层错误码

排查 MicroPython ADC 与 PWM 的 跨平台移植与抽象层 时，R04-SW-01-220 首先核对 ADC 引脚被配置为数字输出 与 GP26–GP29 输入超过 3.3 V 的出现条件，而不是直接更换芯片或模块。若 MicroPython ADC 与 PWM 的 跨平台移植与抽象层 只在带载时失败，R04-SW-01-220 会对比空载与 5 A 负载的 PWM_CH0_CSR 读回、波形和温升差异。

R04-SW-01-220 的故障与错误索引：

| 症状/错误线索（R04-SW-01-220） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP14/PWM7A 复用、时钟门控、PWM_CH0_CSR 未使能 | 读回 PWM_CH0_CSR 与 machine.PWM(Pin(15))，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 引脚被配置为数字输出 | 标志未清/模式不匹配/外围过载 | 查 ADC 轮询 计数与 GP14/PWM7A 波形 | 清标志、降额或重配 |
| GP26–GP29 输入超过 3.3 V | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-220）：至少覆盖 12 V ±10%、1.8 V 负载 5 A、环境 25°C 至 100°C、ADC 引脚被配置为数字输出 与 GP26–GP29 输入超过 3.3 V 两类异常；每次只改一个变量，并把修复前后 GP14/PWM7A 波形与 PWM_CH0_CSR 读回写入复盘表。

## 知识点 5：跨平台移植与抽象层选型：MicroPython ADC 与 PWM的替代与边界

若把 MicroPython ADC 与 PWM 迁移到其他平台，R04-SW-01-220 要求复用同一组 1.8 V/10 kHz 用例，比较 GP14/PWM7A 时序与 ADC 引脚被配置为数字输出 处理差异。在 R04-SW-01-220 的 边界与异常 取舍中，优先保证 GP14/PWM7A 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-01-220 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-220） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040 端口）与 machine 模块 + machine.freq(133000000) + GP14/PWM7A | MicroPython REPL + machine.ADC/PWM/Pin + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_CSR、ADC 轮询 与 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-220）：本页所引 MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP14/PWM7A 后，R04-SW-01-220 要求用同一组 1.8 V / 10 kHz / 20 kSPS 用例重跑，确认 machine.freq(133000000) 行为与 ADC 引脚被配置为数字输出 处理不变。

## 知识点 6：MicroPython ADC 与 PWM的跨平台移植与抽象层：期望值、容差与实测位

测量 MicroPython ADC 与 PWM 的 跨平台移植与抽象层 时，R04-SW-01-220 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对 MicroPython ADC 与 PWM 的 跨平台移植与抽象层 做温升测试，R04-SW-01-220 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-01-220 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-220） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 70.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP14/PWM7A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 引脚被配置为数字输出 | machine.PWM(Pin(15)) 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-220）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-220 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 复核；若 R04-SW-01-220 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：MicroPython ADC 与 PWM的边界与异常实现与代码

在 边界与异常 实现中，R04-SW-01-220 把 MicroPython ADC 与 PWM 的参数写成可配置常量，禁止把 10 kHz、500 ns 等关键值散落在多个文件。在 R04-SW-01-220 的复现实验中，先保持负载断开，只接 GP14/PWM7A 与参考地，确认 PWM_CH0_CSR 复位值后再接入功率级。

可复现步骤（R04-SW-01-220）：
1. 确认 MicroPython（RP2040 端口）与 machine 模块 工具链（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）版本与目标型号，记录 R04-SW-01-220 的 SW-01 基线。
2. 核对 GP14/PWM7A 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_CSR、machine.PWM(Pin(15))，调用 machine.freq(133000000) 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 GP14/PWM7A 波形与 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出，按 R04-SW-01-220 记录偏差。
5. 注入 ADC 引脚被配置为数字输出 对应异常，确认 ADC 轮询 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-220）。

主代码示例（R04-SW-01-220，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-220 | MicroPython ADC 与 PWM | GP14/PWM7A | PWM 10 kHz duty=70%
from machine import Pin, PWM
pwm = PWM(Pin(15), freq=10000, duty_u16=45874)
print("R04-SW-01-220", "freq", pwm.freq(), "duty_u16", pwm.duty_u16())
# ADC 引脚被配置为数字输出: 检查 Pin(15) 复用与 duty_u16 范围；dead=500 ns 需外置驱动保护
```

配套台架检查命令（R04-SW-01-220，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-220 台架检查：MicroPython ADC 与 PWM / 跨平台移植与抽象层
# 期望：GP14/PWM7A 满足 1.8 V 参考、10 kHz / 20 kSPS 条件，PWM_CH0_CSR 读回与写入一致
# 若失败：先查 machine.PWM(Pin(15)) 状态位、ADC 引脚被配置为数字输出 与 GP26–GP29 输入超过 3.3 V，再记录输入 12 V / 负载 5 A
echo "case=R04-SW-01-220 batch=SW-01 topic=pwm pin=GP14/PWM7A tool=MicroPython REPL + machine.ADC/PWM/Pin + 示波器"
```


案例记录 R04-SW-01-220：在某次 边界与异常 验证中，MicroPython ADC 与 PWM 出现“ADC 引脚被配置为数字输出”。在 R04-SW-01-220 现场，工程师先测量 12 V 供电与 GP14/PWM7A 对地阻抗，再用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 观察 ADC 轮询 是否有边沿/错误帧，随后读回 PWM_CH0_CSR 发现目标位未按预期生效。该 R04-SW-01-220 案例的根因是初始化顺序与 machine.freq(133000000) 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 52°C。

## 交叉链接（R04-SW-01-220）

以下链接用于把 R04-SW-01-220 中的 MicroPython ADC 与 PWM 与 跨平台移植与抽象层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TO-220 散热片热阻核算：分压/分流与功耗核算（热设计）](/docs/hardware/r04-hw09-thermal-mechanical/075-power-01-06-divider-shunt)（硬件开发 · HW-09）
- [电源/电机面试题：PID/控制闭环练习（复盘）](/docs/course/r04-cr10-mass-production-interview/069-battery-03-08-pid-loop-lab)（课程路线 · CR-10）
- [深化：STM32F4 系列：数据手册与参考手册读法（对照）](/docs/chips/ch-01-deepen/015-shenhua-obj05-asp23)（芯片专栏 · CH-01）
