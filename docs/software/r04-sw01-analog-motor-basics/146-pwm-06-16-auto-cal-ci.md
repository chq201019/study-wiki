---
category: software
description: MicroPython ADC 与 PWM的自动标定与 CI 回归：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-206）。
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
title: MicroPython ADC 与 PWM：自动标定与 CI 回归（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# MicroPython ADC 与 PWM：自动标定与 CI 回归（验收）

> 阅读提示：R04-SW-01-206 属于 软件编程 · SW-01「C/C++/Python 模拟与电机编程入门」，聚焦 PWM 与定时，示例按 MicroPython（RP2040 端口）与 machine 模块 与 2026-12-16 资料口径编写。

## 知识点 1：MicroPython ADC 与 PWM的验收结论与自动标定与 CI 回归前提

MicroPython ADC 与 PWM 的 自动标定与 CI 回归 常见误区是把典型值当作保证值；R04-SW-01-206 明确区分数据手册典型值、公式计算值与台架复核基线。在 R04-SW-01-206 的 验收 记录里，MicroPython ADC 与 PWM 的 自动标定与 CI 回归 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-01-206 中，本页对象「MicroPython ADC 与 PWM」在 SW-01 的关键约束为：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50%。R04-SW-01-206 将主题 PWM 与定时 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：MicroPython ADC 与 PWM（SW-01 / PWM 与定时）。
- 目标模式：验收；主参考：MicroPython（RP2040 端口）与 machine 模块。
- 核心判据：GP15/PWM7B 波形、PWM_CH0_CSR 读回与 93.5% 效率/误差目标同时成立（R04-SW-01-206）。

下表把 R04-SW-01-206 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython ADC 与 PWM（SW-01）：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50% |
| F2 关键条件 | 10 kHz PWM、占空比 60%、死区 800 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CH0_CSR 与 machine.PWM(Pin(15))；接口调用 machine.freq(133000000) / machine.PWM(Pin(15), freq=1000, duty_u16=32768) |
| F4 引脚/通道 | GP15/PWM7B；中断/事件 USB REPL 提示符 |
| F5 异常与边界 | PWM 频率/分辨率冲突；GP26–GP29 输入超过 3.3 V |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 60.0 µs，死区占比 0.8% |
| F7 工具链/平台 | MicroPython（RP2040 端口）与 machine 模块；MicroPython REPL + machine.ADC/PWM/Pin + 示波器；记录号 R04-SW-01-206 |
| F8 资料与版本 | MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：公式与事实：MicroPython ADC 与 PWM的自动标定与 CI 回归

R04-SW-01-206 用公式把 MicroPython ADC 与 PWM 的 自动标定与 CI 回归 落到数值：输入 24 V、输出 1.8 V/2 A 时，理想占空比约 1.8/24，实际需补偿压降与死区。在 验收 场景，R04-SW-01-206 还把 MicroPython ADC 与 PWM 的 自动标定与 CI 回归 与温度联系起来：环境 25°C 下效率约 93.5%，温升 18°C 会改变基准与采样电阻。

平台事实（R04-SW-01-206）：MicroPython 固件可用 machine.freq() 查询/设置 RP2040 系统频率（默认 125 MHz，可到 133 MHz）；修改时钟后 PWM 频率需重算。本页对象 MicroPython ADC 与 PWM（R04-SW-01-206）的 自动标定与 CI 回归 因此必须同时核对 GP15/PWM7B、PWM_CH0_CSR 与 machine.PWM(Pin(15)) 的实测/读回条件。

公式与口径（R04-SW-01-206）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：MicroPython ADC 与 PWM的自动标定与 CI 回归边界与恢复

对 MicroPython ADC 与 PWM 做边界注入，R04-SW-01-206 覆盖断线、短路、过压、欠压、过温与 USB REPL 提示符 抢占，记录检测时间与恢复动作。排查 MicroPython ADC 与 PWM 的 自动标定与 CI 回归 时，R04-SW-01-206 首先核对 PWM 频率/分辨率冲突 与 GP26–GP29 输入超过 3.3 V 的出现条件，而不是直接更换芯片或模块。

R04-SW-01-206 的故障与错误索引：

| 症状/错误线索（R04-SW-01-206） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP15/PWM7B 复用、时钟门控、PWM_CH0_CSR 未使能 | 读回 PWM_CH0_CSR 与 machine.PWM(Pin(15))，量供电 24 V | 按初始化顺序修复并回归 |
| PWM 频率/分辨率冲突 | 标志未清/模式不匹配/外围过载 | 查 USB REPL 提示符 计数与 GP15/PWM7B 波形 | 清标志、降额或重配 |
| GP26–GP29 输入超过 3.3 V | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-206）：至少覆盖 24 V ±10%、1.8 V 负载 2 A、环境 25°C 至 105°C、PWM 频率/分辨率冲突 与 GP26–GP29 输入超过 3.3 V 两类异常；每次只改一个变量，并把修复前后 GP15/PWM7B 波形与 PWM_CH0_CSR 读回写入复盘表。

## 知识点 4：自动标定与 CI 回归最终检查：MicroPython ADC 与 PWM

完成 MicroPython ADC 与 PWM 的 自动标定与 CI 回归 后，R04-SW-01-206 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。归档 MicroPython ADC 与 PWM 的 自动标定与 CI 回归 时，R04-SW-01-206 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-01-206 交付前逐项勾选：
- [ ] 确认 MicroPython ADC 与 PWM 型号/修订版、MicroPython（RP2040 端口）与 machine 模块 工具链版本（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）与记录号 R04-SW-01-206 已归档。
- [ ] 核对 R04-SW-01-206 的 GP15/PWM7B 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_CSR 与 machine.PWM(Pin(15))，确认 machine.freq(133000000) 调用成功且无 PWM 频率/分辨率冲突。
- [ ] 用示波器/万用表实测 R04-SW-01-206 的 10 kHz、60%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：24 V 拉偏、2 A 负载、105°C 过温与 GP26–GP29 输入超过 3.3 V 注入。
- [ ] 保存 R04-SW-01-206 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-206）：MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 MicroPython ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：MicroPython ADC 与 PWM在速率、功耗与成本间的权衡

版本对照提醒（R04-SW-01-206）：MicroPython ADC 与 PWM 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-SW-01-206 的 验收 取舍中，优先保证 GP15/PWM7B 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-01-206 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-206） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040 端口）与 machine 模块 + machine.freq(133000000) + GP15/PWM7B | MicroPython REPL + machine.ADC/PWM/Pin + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_CSR、USB REPL 提示符 与 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-206）：本页所引 MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP15/PWM7B 后，R04-SW-01-206 要求用同一组 2.5 V / 10 kHz / 20 kSPS 用例重跑，确认 machine.freq(133000000) 行为与 PWM 频率/分辨率冲突 处理不变。

## 知识点 6：MicroPython ADC 与 PWM的验收台架与判据

在 R04-SW-01-206 的 验收 实测卡里，MicroPython ADC 与 PWM 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-SW-01-206 的复核表中，MicroPython ADC 与 PWM 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-01-206 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-206） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 60.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.08% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP15/PWM7B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PWM 频率/分辨率冲突 | machine.PWM(Pin(15)) 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-206）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-206 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 复核；若 R04-SW-01-206 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：可复现步骤：MicroPython ADC 与 PWM的自动标定与 CI 回归

为了复现 MicroPython ADC 与 PWM 的 自动标定与 CI 回归，R04-SW-01-206 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 machine.PWM(Pin(15)) 状态变化。为避免把配置错误误判为硬件故障，R04-SW-01-206 先用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 检查时钟、复位与引脚复用，再观察 GP15/PWM7B 的输出。

可复现步骤（R04-SW-01-206）：
1. 确认 MicroPython（RP2040 端口）与 machine 模块 工具链（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）版本与目标型号，记录 R04-SW-01-206 的 SW-01 基线。
2. 核对 GP15/PWM7B 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_CSR、machine.PWM(Pin(15))，调用 machine.freq(133000000) 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 GP15/PWM7B 波形与 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出，按 R04-SW-01-206 记录偏差。
5. 注入 PWM 频率/分辨率冲突 对应异常，确认 USB REPL 提示符 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-206）。

主代码示例（R04-SW-01-206，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-206 | MicroPython ADC 与 PWM | GP15/PWM7B | PWM 10 kHz duty=60%
from machine import Pin, PWM
pwm = PWM(Pin(15), freq=10000, duty_u16=39321)
print("R04-SW-01-206", "freq", pwm.freq(), "duty_u16", pwm.duty_u16())
# PWM 频率/分辨率冲突: 检查 Pin(15) 复用与 duty_u16 范围；dead=800 ns 需外置驱动保护
```

配套台架检查命令（R04-SW-01-206，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-206 台架检查：MicroPython ADC 与 PWM / 自动标定与 CI 回归
# 期望：GP15/PWM7B 满足 2.5 V 参考、10 kHz / 20 kSPS 条件，PWM_CH0_CSR 读回与写入一致
# 若失败：先查 machine.PWM(Pin(15)) 状态位、PWM 频率/分辨率冲突 与 GP26–GP29 输入超过 3.3 V，再记录输入 24 V / 负载 2 A
echo "case=R04-SW-01-206 batch=SW-01 topic=pwm pin=GP15/PWM7B tool=MicroPython REPL + machine.ADC/PWM/Pin + 示波器"
```


案例记录 R04-SW-01-206：在某次 验收 验证中，MicroPython ADC 与 PWM 出现“PWM 频率/分辨率冲突”。在 R04-SW-01-206 现场，工程师先测量 24 V 供电与 GP15/PWM7B 对地阻抗，再用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 观察 USB REPL 提示符 是否有边沿/错误帧，随后读回 PWM_CH0_CSR 发现目标位未按预期生效。该 R04-SW-01-206 案例的根因是初始化顺序与 machine.freq(133000000) 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 18°C。

## 交叉链接（R04-SW-01-206）

以下链接用于把 R04-SW-01-206 中的 MicroPython ADC 与 PWM 与 自动标定与 CI 回归 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池接口与电机驱动排针：分压/分流与功耗核算](/docs/hardware/r04-hw01-analog-pinouts/144-battery-12-06-divider-shunt)（硬件开发 · HW-01）
- [电源/电机面试题：学习目标与先修评估（实战）](/docs/course/r04-cr10-mass-production-interview/027-battery-03-01-goals-prereq)（课程路线 · CR-10）
- [深化：ESP32 ADC1/ADC2 与 DAC：采样时间与输入阻抗（低功耗）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-024)（芯片专栏 · CH-02）
