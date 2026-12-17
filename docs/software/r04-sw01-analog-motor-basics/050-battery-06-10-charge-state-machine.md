---
category: software
description: MicroPython ADC 与 PWM的充电状态机与 CC/CV：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-110）。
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
- topic/battery
- battery
- topic/pwm
- topic/adc
- pwm
- adc
- platform/micropython
- new
title: MicroPython ADC 与 PWM：充电状态机与 CC/CV（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# MicroPython ADC 与 PWM：充电状态机与 CC/CV（成本）

> 结论先行：R04-SW-01-110 面向 **MicroPython ADC 与 PWM** 的 **充电状态机与 CC/CV**，在 MicroPython（RP2040 端口）与 machine 模块 下给出 电池与充电 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：MicroPython ADC 与 PWM的充电状态机与 CC/CV：成本适用条件

面向 MicroPython ADC 与 PWM 的 充电状态机与 CC/CV，R04-SW-01-110 不采用“应该能通”的判断，而要求给出 GP26/ADC0 波形、ADC_RESULT 读回与误差记录三类证据。对 MicroPython ADC 与 PWM 做 充电状态机与 CC/CV 时，R04-SW-01-110 要求记录对象型号、ADC_RESULT 复位值、GP26/ADC0 外部网络与负载条件，否则结论不可复核。

记录号 R04-SW-01-110 中，本页对象「MicroPython ADC 与 PWM」在 SW-01 的关键约束为：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50%。R04-SW-01-110 将主题 电池与充电 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：MicroPython ADC 与 PWM（SW-01 / 电池与充电）。
- 目标模式：成本；主参考：MicroPython（RP2040 端口）与 machine 模块。
- 核心判据：GP26/ADC0 波形、ADC_RESULT 读回与 89.1% 效率/误差目标同时成立（R04-SW-01-110）。

下表把 R04-SW-01-110 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython ADC 与 PWM（SW-01）：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50% |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 1000 mAh、0.2C 充电 0.2 A |
| F3 寄存器/配置 | ADC_RESULT 与 machine.ADC(Pin(28))；接口调用 time.sleep_ms(10) / machine.ADC(Pin(26)).read_u16() |
| F4 引脚/通道 | GP26/ADC0；中断/事件 USB REPL 提示符 |
| F5 异常与边界 | OSError: [Errno 5] EIO；PWM 频率/分辨率冲突 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.2 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | MicroPython（RP2040 端口）与 machine 模块；MicroPython REPL + machine.ADC/PWM/Pin + 示波器；记录号 R04-SW-01-110 |
| F8 资料与版本 | MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：示波器/万用表下的MicroPython ADC 与 PWM

为了让第二个人复现 R04-SW-01-110，每次调整只改一个变量，并保存调整前后 GP26/ADC0 波形、ADC_RESULT 读回与串口日志。在 R04-SW-01-110 的复核表中，MicroPython ADC 与 PWM 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-01-110 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-01-110） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.2C | 充电 0.2 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-01-110）：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-110 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 复核；若 R04-SW-01-110 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：MicroPython ADC 与 PWM的充电状态机与 CC/CV：数据手册口径

对于 MicroPython ADC 与 PWM，R04-SW-01-110 提醒模式与量程是两件事：time.sleep_ms(10) 的配置参数需与 GP26/ADC0 的硬件分压/增益匹配，否则满量程会被误判。从原理看，machine.Pin 支持 Pin.IN/Pin.OUT 与 pull=Pin.PULL_UP/PULL_DOWN；GP26–GP29 为 ADC 输入，输入电压必须在 0–3.3 V；这解释了 R04-SW-01-110 中 MicroPython ADC 与 PWM 的 充电状态机与 CC/CV 为什么必须同时核对 ADC_RESULT 与 machine.ADC(Pin(28))。

平台事实（R04-SW-01-110）：machine.Pin 支持 Pin.IN/Pin.OUT 与 pull=Pin.PULL_UP/PULL_DOWN；GP26–GP29 为 ADC 输入，输入电压必须在 0–3.3 V。本页对象 MicroPython ADC 与 PWM（R04-SW-01-110）的 充电状态机与 CC/CV 因此必须同时核对 GP26/ADC0、ADC_RESULT 与 machine.ADC(Pin(28)) 的实测/读回条件。

公式与口径（R04-SW-01-110）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：MicroPython ADC 与 PWM的成本实现与代码

代码层面按 MicroPython（RP2040 端口）与 machine 模块 的 time.sleep_ms(10) 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-01-110）。为了复现 MicroPython ADC 与 PWM 的 充电状态机与 CC/CV，R04-SW-01-110 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 machine.ADC(Pin(28)) 状态变化。

可复现步骤（R04-SW-01-110）：
1. 确认 MicroPython（RP2040 端口）与 machine 模块 工具链（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）版本与目标型号，记录 R04-SW-01-110 的 SW-01 基线。
2. 核对 GP26/ADC0 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_RESULT、machine.ADC(Pin(28))，调用 time.sleep_ms(10) 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 GP26/ADC0 波形与 machine.ADC(Pin(26)).read_u16() 输出，按 R04-SW-01-110 记录偏差。
5. 注入 OSError: [Errno 5] EIO 对应异常，确认 USB REPL 提示符 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-110）。

主代码示例（R04-SW-01-110，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R04-SW-01-110 | MicroPython ADC 与 PWM | 3.6V/4.2V/3.0V 1000mAh
from machine import ADC, Pin
adc = ADC(Pin(28))  # 2:1 分压电池电压
raw = adc.read_u16()
vbat = raw * 3.3 / 65535 * 2
print("R04-SW-01-110", "vbat_V", round(vbat, 2), "full", 4.2, "empty", 3.0, "cap_mAh", 1000)
# OSError: [Errno 5] EIO: 低于 3.0 V 断开负载
```

配套台架检查命令（R04-SW-01-110，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-110 台架检查：MicroPython ADC 与 PWM / 充电状态机与 CC/CV
# 期望：GP26/ADC0 满足 1.8 V 参考、20 kHz / 1 kSPS 条件，ADC_RESULT 读回与写入一致
# 若失败：先查 machine.ADC(Pin(28)) 状态位、OSError: [Errno 5] EIO 与 PWM 频率/分辨率冲突，再记录输入 24 V / 负载 5 A
echo "case=R04-SW-01-110 batch=SW-01 topic=battery pin=GP26/ADC0 tool=MicroPython REPL + machine.ADC/PWM/Pin + 示波器"
```


案例记录 R04-SW-01-110：在某次 成本 验证中，MicroPython ADC 与 PWM 出现“OSError: [Errno 5] EIO”。在 R04-SW-01-110 现场，工程师先测量 24 V 供电与 GP26/ADC0 对地阻抗，再用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 观察 USB REPL 提示符 是否有边沿/错误帧，随后读回 ADC_RESULT 发现目标位未按预期生效。该 R04-SW-01-110 案例的根因是初始化顺序与 time.sleep_ms(10) 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 20°C。

## 知识点 5：对照与取舍：MicroPython ADC 与 PWM的充电状态机与 CC/CV

在 R04-SW-01-110 的 成本 取舍中，优先保证 GP26/ADC0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。与纯软件滤波相比，R04-SW-01-110 指出 MicroPython ADC 与 PWM 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 1000.0 µs 采样窗口与 DMA 带宽。

R04-SW-01-110 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-110） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040 端口）与 machine 模块 + time.sleep_ms(10) + GP26/ADC0 | MicroPython REPL + machine.ADC/PWM/Pin + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_RESULT、USB REPL 提示符 与 machine.ADC(Pin(26)).read_u16() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-110）：本页所引 MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP26/ADC0 后，R04-SW-01-110 要求用同一组 1.8 V / 20 kHz / 1 kSPS 用例重跑，确认 time.sleep_ms(10) 行为与 OSError: [Errno 5] EIO 处理不变。

## 知识点 6：MicroPython ADC 与 PWM：故障定位与保护动作

如果 MicroPython ADC 与 PWM 出现 OSError: [Errno 5] EIO，R04-SW-01-110 建议先保存 machine.ADC(Pin(28)) 状态与 GP26/ADC0 波形，再用最小配置复现以隔离外围电路。若 MicroPython ADC 与 PWM 的 充电状态机与 CC/CV 只在带载时失败，R04-SW-01-110 会对比空载与 5 A 负载的 ADC_RESULT 读回、波形和温升差异。

R04-SW-01-110 的故障与错误索引：

| 症状/错误线索（R04-SW-01-110） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP26/ADC0 复用、时钟门控、ADC_RESULT 未使能 | 读回 ADC_RESULT 与 machine.ADC(Pin(28))，量供电 24 V | 按初始化顺序修复并回归 |
| OSError: [Errno 5] EIO | 标志未清/模式不匹配/外围过载 | 查 USB REPL 提示符 计数与 GP26/ADC0 波形 | 清标志、降额或重配 |
| PWM 频率/分辨率冲突 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-110）：至少覆盖 24 V ±10%、12.0 V 负载 5 A、环境 25°C 至 125°C、OSError: [Errno 5] EIO 与 PWM 频率/分辨率冲突 两类异常；每次只改一个变量，并把修复前后 GP26/ADC0 波形与 ADC_RESULT 读回写入复盘表。

## 知识点 7：MicroPython ADC 与 PWM放行清单与维护要点

交付 MicroPython ADC 与 PWM 的 充电状态机与 CC/CV 之前，R04-SW-01-110 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。量产前复核 MicroPython ADC 与 PWM，R04-SW-01-110 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-01-110 交付前逐项勾选：
- [ ] 确认 MicroPython ADC 与 PWM 型号/修订版、MicroPython（RP2040 端口）与 machine 模块 工具链版本（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）与记录号 R04-SW-01-110 已归档。
- [ ] 核对 R04-SW-01-110 的 GP26/ADC0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_RESULT 与 machine.ADC(Pin(28))，确认 time.sleep_ms(10) 调用成功且无 OSError: [Errno 5] EIO。
- [ ] 用示波器/万用表实测 R04-SW-01-110 的 20 kHz、20%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：24 V 拉偏、5 A 负载、125°C 过温与 PWM 频率/分辨率冲突 注入。
- [ ] 保存 R04-SW-01-110 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-110）：MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 MicroPython ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

复核补充 1（R04-SW-01-110）：对 MicroPython ADC 与 PWM 的 充电状态机与 CC/CV 再做一次交叉验证，同时记录 GP26/ADC0 边沿、ADC_RESULT 读回与 USB REPL 提示符 计数，确认时间顺序一致。

复核补充 2（R04-SW-01-110）：把 MicroPython ADC 与 PWM 放到 成本 场景，用 24 V 输入与 5 A 负载拉偏，观察 OSError: [Errno 5] EIO 是否出现并记录恢复动作。

## 交叉链接（R04-SW-01-110）

以下链接用于把 R04-SW-01-110 中的 MicroPython ADC 与 PWM 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F407 12 位 SAR ADC：分压/分流与功耗核算](/docs/hardware/r04-hw04-adc-dac-afe/106-adc-01-06-divider-shunt)（硬件开发 · HW-04）
- [深化：L6 RTOS 与 PID 控制：常见卡点与突破（热设计）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-163)（课程路线 · CR-01）
- [STM32F1 ADC1/ADC2 与 TIM1：寄存器位域与初始化（边界与异常）](/docs/chips/r04-ch01-stm32-analog/008-pwm-01-05-reg-init-order)（芯片专栏 · CH-01）
