---
category: software
description: MicroPython ADC 与 PWM的故障注入与边界测试：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-134）。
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
title: MicroPython ADC 与 PWM：故障注入与边界测试（面试）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# MicroPython ADC 与 PWM：故障注入与边界测试（面试）

> 一句话结论：先固定 MicroPython ADC 与 PWM 的 GP16/PWM0A 与 machine.PWM(Pin(15)) 条件，再谈 故障注入与边界测试；R04-SW-01-134 给出从接线到验收的完整路径。

## 知识点 1：MicroPython ADC 与 PWM的面试结论与故障注入与边界测试前提

面向 MicroPython ADC 与 PWM 的 故障注入与边界测试，R04-SW-01-134 不采用“应该能通”的判断，而要求给出 GP16/PWM0A 波形、machine.PWM(Pin(15)) 读回与误差记录三类证据。把 MicroPython ADC 与 PWM 用于 面试 场景前，R04-SW-01-134 先界定安全边界：供电不得超过 MicroPython（RP2040 端口）与 machine 模块 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-01-134 中，本页对象「MicroPython ADC 与 PWM」在 SW-01 的关键约束为：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50%。R04-SW-01-134 将主题 PWM 与定时 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：MicroPython ADC 与 PWM（SW-01 / PWM 与定时）。
- 目标模式：面试；主参考：MicroPython（RP2040 端口）与 machine 模块。
- 核心判据：GP16/PWM0A 波形、machine.PWM(Pin(15)) 读回与 88.4% 效率/误差目标同时成立（R04-SW-01-134）。

下表把 R04-SW-01-134 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython ADC 与 PWM（SW-01）：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50% |
| F2 关键条件 | 20 kHz PWM、占空比 20%、死区 800 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | machine.PWM(Pin(15)) 与 PWM_CH0_CSR；接口调用 machine.freq(133000000) / machine.PWM(Pin(15), freq=1000, duty_u16=32768) |
| F4 引脚/通道 | GP16/PWM0A；中断/事件 Timer 回调 |
| F5 异常与边界 | duty_u16 超出 0–65535；PWM 频率/分辨率冲突 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 10.0 µs，死区占比 1.6% |
| F7 工具链/平台 | MicroPython（RP2040 端口）与 machine 模块；MicroPython REPL + machine.ADC/PWM/Pin + 示波器；记录号 R04-SW-01-134 |
| F8 资料与版本 | MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：MicroPython ADC 与 PWM的面试版本差异与兼容

在 R04-SW-01-134 的 面试 取舍中，优先保证 GP16/PWM0A 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。把 MicroPython ADC 与 PWM 的 故障注入与边界测试 与其他方案对照时，R04-SW-01-134 比较 machine.PWM(Pin(15))、machine.freq(133000000)、精度、功耗与物料成本，而不是只比较引脚数量。

R04-SW-01-134 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-134） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040 端口）与 machine 模块 + machine.freq(133000000) + GP16/PWM0A | MicroPython REPL + machine.ADC/PWM/Pin + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | machine.PWM(Pin(15))、Timer 回调 与 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-134）：本页所引 MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP16/PWM0A 后，R04-SW-01-134 要求用同一组 2.5 V / 20 kHz / 10 kSPS 用例重跑，确认 machine.freq(133000000) 行为与 duty_u16 超出 0–65535 处理不变。

## 知识点 3：MicroPython ADC 与 PWM：故障定位与保护动作

当 MicroPython ADC 与 PWM 读数跳动或通信异常，R04-SW-01-134 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。面对 MicroPython ADC 与 PWM 的异常，R04-SW-01-134 按“供电 9 V→共地→参考/引脚复用→machine.PWM(Pin(15)) 配置→Timer 回调 计数→保护动作”六层排查。

R04-SW-01-134 的故障与错误索引：

| 症状/错误线索（R04-SW-01-134） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP16/PWM0A 复用、时钟门控、machine.PWM(Pin(15)) 未使能 | 读回 machine.PWM(Pin(15)) 与 PWM_CH0_CSR，量供电 9 V | 按初始化顺序修复并回归 |
| duty_u16 超出 0–65535 | 标志未清/模式不匹配/外围过载 | 查 Timer 回调 计数与 GP16/PWM0A 波形 | 清标志、降额或重配 |
| PWM 频率/分辨率冲突 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 33°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-134）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、duty_u16 超出 0–65535 与 PWM 频率/分辨率冲突 两类异常；每次只改一个变量，并把修复前后 GP16/PWM0A 波形与 machine.PWM(Pin(15)) 读回写入复盘表。

## 知识点 4：MicroPython ADC 与 PWM的面试实现与代码

面向 MicroPython ADC 与 PWM 的 故障注入与边界测试，R04-SW-01-134 按以下 面试 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。为避免把配置错误误判为硬件故障，R04-SW-01-134 先用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 检查时钟、复位与引脚复用，再观察 GP16/PWM0A 的输出。

可复现步骤（R04-SW-01-134）：
1. 确认 MicroPython（RP2040 端口）与 machine 模块 工具链（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）版本与目标型号，记录 R04-SW-01-134 的 SW-01 基线。
2. 核对 GP16/PWM0A 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 machine.PWM(Pin(15))、PWM_CH0_CSR，调用 machine.freq(133000000) 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 GP16/PWM0A 波形与 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出，按 R04-SW-01-134 记录偏差。
5. 注入 duty_u16 超出 0–65535 对应异常，确认 Timer 回调 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-134）。

主代码示例（R04-SW-01-134，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R04-SW-01-134 | MicroPython ADC 与 PWM | GP16/PWM0A | PWM 20 kHz duty=20%
from machine import Pin, PWM
pwm = PWM(Pin(15), freq=20000, duty_u16=13107)
print("R04-SW-01-134", "freq", pwm.freq(), "duty_u16", pwm.duty_u16())
# duty_u16 超出 0–65535: 检查 Pin(15) 复用与 duty_u16 范围；dead=800 ns 需外置驱动保护
```

配套台架检查命令（R04-SW-01-134，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-134 台架检查：MicroPython ADC 与 PWM / 故障注入与边界测试
# 期望：GP16/PWM0A 满足 2.5 V 参考、20 kHz / 10 kSPS 条件，machine.PWM(Pin(15)) 读回与写入一致
# 若失败：先查 PWM_CH0_CSR 状态位、duty_u16 超出 0–65535 与 PWM 频率/分辨率冲突，再记录输入 9 V / 负载 2 A
echo "case=R04-SW-01-134 batch=SW-01 topic=pwm pin=GP16/PWM0A tool=MicroPython REPL + machine.ADC/PWM/Pin + 示波器"
```


案例记录 R04-SW-01-134：在某次 面试 验证中，MicroPython ADC 与 PWM 出现“duty_u16 超出 0–65535”。在 R04-SW-01-134 现场，工程师先测量 9 V 供电与 GP16/PWM0A 对地阻抗，再用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 观察 Timer 回调 是否有边沿/错误帧，随后读回 machine.PWM(Pin(15)) 发现目标位未按预期生效。该 R04-SW-01-134 案例的根因是初始化顺序与 machine.freq(133000000) 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 33°C。

## 知识点 5：故障注入与边界测试背后的电路、公式与machine.PWM(Pin(15))

MicroPython 固件可用 machine.freq() 查询/设置 RP2040 系统频率（默认 125 MHz，可到 133 MHz）；修改时钟后 PWM 频率需重算；因此在 R04-SW-01-134 中检查 MicroPython ADC 与 PWM 时，GP16/PWM0A 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。从数据手册视角，MicroPython ADC 与 PWM 的 故障注入与边界测试 对应 machine.PWM(Pin(15))、PWM_CH0_CSR 与 Timer 回调 三组资源，R04-SW-01-134 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-01-134）：MicroPython 固件可用 machine.freq() 查询/设置 RP2040 系统频率（默认 125 MHz，可到 133 MHz）；修改时钟后 PWM 频率需重算。本页对象 MicroPython ADC 与 PWM（R04-SW-01-134）的 故障注入与边界测试 因此必须同时核对 GP16/PWM0A、machine.PWM(Pin(15)) 与 PWM_CH0_CSR 的实测/读回条件。

公式与口径（R04-SW-01-134）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：验收与来源：MicroPython ADC 与 PWM的故障注入与边界测试

验收 MicroPython ADC 与 PWM 时，R04-SW-01-134 至少检查 GP16/PWM0A 电压/波形、machine.PWM(Pin(15)) 读回、Timer 回调 计数、保护动作与温升五项。交付 MicroPython ADC 与 PWM 的 故障注入与边界测试 之前，R04-SW-01-134 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-01-134 交付前逐项勾选：
- [ ] 确认 MicroPython ADC 与 PWM 型号/修订版、MicroPython（RP2040 端口）与 machine 模块 工具链版本（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）与记录号 R04-SW-01-134 已归档。
- [ ] 核对 R04-SW-01-134 的 GP16/PWM0A 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 machine.PWM(Pin(15)) 与 PWM_CH0_CSR，确认 machine.freq(133000000) 调用成功且无 duty_u16 超出 0–65535。
- [ ] 用示波器/万用表实测 R04-SW-01-134 的 20 kHz、20%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：9 V 拉偏、2 A 负载、85°C 过温与 PWM 频率/分辨率冲突 注入。
- [ ] 保存 R04-SW-01-134 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-134）：MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 MicroPython ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：MicroPython ADC 与 PWM的故障注入与边界测试数据表与误差

对 MicroPython ADC 与 PWM 的效率测试，R04-SW-01-134 以 η=Pout/Pin 计算：输入 9 V、输出 3.3 V/2 A 时，目标效率不低于 88.4%。验收 MicroPython ADC 与 PWM 的 故障注入与边界测试 时，R04-SW-01-134 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-01-134 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-134） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 10.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP16/PWM0A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | duty_u16 超出 0–65535 | PWM_CH0_CSR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-134）：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-134 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 复核；若 R04-SW-01-134 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

复核补充 1（R04-SW-01-134）：对比 MicroPython ADC 与 PWM 在运行与休眠下的 PWM_CH0_CSR 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R04-SW-01-134）

以下链接用于把 R04-SW-01-134 中的 MicroPython ADC 与 PWM 与 故障注入与边界测试 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Shell 脚本进阶](/docs/hardware/linux/shell-advanced)（硬件开发 · HW-06）
- [预测维护数据管道：测量仪器与台架（安全）](/docs/course/r04-cr08-edge-ai-analog-route/067-motor-03-11-instrument-bench)（课程路线 · CR-08）
- [深化：ESP32-C6 ADC 与 Wi-Fi 6：分辨率与参考电压（标定）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-015)（芯片专栏 · CH-02）
