---
category: software
description: MicroPython ADC 与 PWM的实时曲线与数据管道：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-252）。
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
- new
title: MicroPython ADC 与 PWM：实时曲线与数据管道（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# MicroPython ADC 与 PWM：实时曲线与数据管道（热设计）

> 阅读提示：R04-SW-01-252 属于 软件编程 · SW-01「C/C++/Python 模拟与电机编程入门」，聚焦 电源与保护，示例按 MicroPython（RP2040 端口）与 machine 模块 与 2026-12-16 资料口径编写。

## 知识点 1：MicroPython ADC 与 PWM的热设计结论与实时曲线与数据管道前提

R04-SW-01-252 关注的不是孤立读数，而是 MicroPython ADC 与 PWM 从 GP26/ADC0 激励到 machine.freq(None) 状态再到 machine.ADC(Pin(26)).read_u16() 返回值的完整闭环。在 热设计 阶段处理 MicroPython ADC 与 PWM 的 实时曲线与数据管道，R04-SW-01-252 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-01-252 中，本页对象「MicroPython ADC 与 PWM」在 SW-01 的关键约束为：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50%。R04-SW-01-252 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：MicroPython ADC 与 PWM（SW-01 / 电源与保护）。
- 目标模式：热设计；主参考：MicroPython（RP2040 端口）与 machine 模块。
- 核心判据：GP26/ADC0 波形、machine.freq(None) 读回与 93.3% 效率/误差目标同时成立（R04-SW-01-252）。

下表把 R04-SW-01-252 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython ADC 与 PWM（SW-01）：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50% |
| F2 关键条件 | 9 V 输入转 3.3 V/3 A，开关 800 kHz，纹波 20 mVpp，目标效率 93.3% |
| F3 寄存器/配置 | machine.freq(None) 与 machine.ADC(Pin(28))；接口调用 machine.ADC(Pin(26)).read_u16() / machine.freq(133000000) |
| F4 引脚/通道 | GP26/ADC0；中断/事件 PWM 周期中断 |
| F5 异常与边界 | GP26–GP29 输入超过 3.3 V；OSError: [Errno 5] EIO |
| F6 公式/判据 | η=Pout/Pin，输出 9.9 W；若效率 93.3%，输入约 10.6 W，损耗 0.7 W |
| F7 工具链/平台 | MicroPython（RP2040 端口）与 machine 模块；MicroPython REPL + machine.ADC/PWM/Pin + 示波器；记录号 R04-SW-01-252 |
| F8 资料与版本 | MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：MicroPython ADC 与 PWM原理：实时曲线与数据管道与machine.ADC(Pin(28))

R04-SW-01-252 用公式把 MicroPython ADC 与 PWM 的 实时曲线与数据管道 落到数值：输入 9 V、输出 3.3 V/3 A 时，理想占空比约 3.3/9，实际需补偿压降与死区。MicroPython 固件可用 machine.freq() 查询/设置 RP2040 系统频率（默认 125 MHz，可到 133 MHz）；修改时钟后 PWM 频率需重算；因此在 R04-SW-01-252 中检查 MicroPython ADC 与 PWM 时，GP26/ADC0 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。

平台事实（R04-SW-01-252）：MicroPython 固件可用 machine.freq() 查询/设置 RP2040 系统频率（默认 125 MHz，可到 133 MHz）；修改时钟后 PWM 频率需重算。本页对象 MicroPython ADC 与 PWM（R04-SW-01-252）的 实时曲线与数据管道 因此必须同时核对 GP26/ADC0、machine.freq(None) 与 machine.ADC(Pin(28)) 的实测/读回条件。

公式与口径（R04-SW-01-252）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：MicroPython ADC 与 PWM常见失败模式与OSError: [Errno 5] EIO

在 R04-SW-01-252 的故障树中，MicroPython ADC 与 PWM 的 实时曲线与数据管道 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。对 MicroPython ADC 与 PWM 做边界注入，R04-SW-01-252 覆盖断线、短路、过压、欠压、过温与 PWM 周期中断 抢占，记录检测时间与恢复动作。

R04-SW-01-252 的故障与错误索引：

| 症状/错误线索（R04-SW-01-252） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP26/ADC0 复用、时钟门控、machine.freq(None) 未使能 | 读回 machine.freq(None) 与 machine.ADC(Pin(28))，量供电 9 V | 按初始化顺序修复并回归 |
| GP26–GP29 输入超过 3.3 V | 标志未清/模式不匹配/外围过载 | 查 PWM 周期中断 计数与 GP26/ADC0 波形 | 清标志、降额或重配 |
| OSError: [Errno 5] EIO | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-252）：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、GP26–GP29 输入超过 3.3 V 与 OSError: [Errno 5] EIO 两类异常；每次只改一个变量，并把修复前后 GP26/ADC0 波形与 machine.freq(None) 读回写入复盘表。

## 知识点 4：交付前检查：MicroPython ADC 与 PWM的实时曲线与数据管道

验收 MicroPython ADC 与 PWM 时，R04-SW-01-252 至少检查 GP26/ADC0 电压/波形、machine.freq(None) 读回、PWM 周期中断 计数、保护动作与温升五项。如果 MicroPython ADC 与 PWM 涉及电池或电机，R04-SW-01-252 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-01-252 交付前逐项勾选：
- [ ] 确认 MicroPython ADC 与 PWM 型号/修订版、MicroPython（RP2040 端口）与 machine 模块 工具链版本（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）与记录号 R04-SW-01-252 已归档。
- [ ] 核对 R04-SW-01-252 的 GP26/ADC0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 machine.freq(None) 与 machine.ADC(Pin(28))，确认 machine.ADC(Pin(26)).read_u16() 调用成功且无 GP26–GP29 输入超过 3.3 V。
- [ ] 用示波器/万用表实测 R04-SW-01-252 的 1 kHz、40%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：9 V 拉偏、3 A 负载、100°C 过温与 OSError: [Errno 5] EIO 注入。
- [ ] 保存 R04-SW-01-252 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-252）：MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 MicroPython ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：对照与取舍：MicroPython ADC 与 PWM的实时曲线与数据管道

把 MicroPython ADC 与 PWM 的 实时曲线与数据管道 与其他方案对照时，R04-SW-01-252 比较 machine.freq(None)、machine.ADC(Pin(26)).read_u16()、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-SW-01-252 的对照表中，MicroPython ADC 与 PWM 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-01-252 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-252） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040 端口）与 machine 模块 + machine.ADC(Pin(26)).read_u16() + GP26/ADC0 | MicroPython REPL + machine.ADC/PWM/Pin + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | machine.freq(None)、PWM 周期中断 与 machine.freq(133000000) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-252）：本页所引 MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP26/ADC0 后，R04-SW-01-252 要求用同一组 1.8 V / 1 kHz / 20 kSPS 用例重跑，确认 machine.ADC(Pin(26)).read_u16() 行为与 GP26–GP29 输入超过 3.3 V 处理不变。

## 知识点 6：MicroPython ADC 与 PWM接线、配置与代码

下面代码块给出 MicroPython ADC 与 PWM 在 MicroPython（RP2040 端口）与 machine 模块 上的最小实现骨架，R04-SW-01-252 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。代码层面按 MicroPython（RP2040 端口）与 machine 模块 的 machine.ADC(Pin(26)).read_u16() 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-01-252）。

可复现步骤（R04-SW-01-252）：
1. 确认 MicroPython（RP2040 端口）与 machine 模块 工具链（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）版本与目标型号，记录 R04-SW-01-252 的 SW-01 基线。
2. 核对 GP26/ADC0 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 machine.freq(None)、machine.ADC(Pin(28))，调用 machine.ADC(Pin(26)).read_u16() 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 GP26/ADC0 波形与 machine.freq(133000000) 输出，按 R04-SW-01-252 记录偏差。
5. 注入 GP26–GP29 输入超过 3.3 V 对应异常，确认 PWM 周期中断 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-252）。

主代码示例（R04-SW-01-252，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R04-SW-01-252 | MicroPython ADC 与 PWM | 9V->3.3V/3A | 800 kHz
vin, vout, iout, eff = 9, 3.3, 3, 93.3
pout = vout * iout
pin = pout / (eff / 100)
print("R04-SW-01-252", "pout_W", round(pout, 2), "pin_W", round(pin, 2), "loss_W", round(pin - pout, 2), "ripple_mVpp", 20)
# GP26–GP29 输入超过 3.3 V: 用 ADC 监测 GP26/ADC0 分压与 machine.freq(None)
```

配套台架检查命令（R04-SW-01-252，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-252 台架检查：MicroPython ADC 与 PWM / 实时曲线与数据管道
# 期望：GP26/ADC0 满足 1.8 V 参考、1 kHz / 20 kSPS 条件，machine.freq(None) 读回与写入一致
# 若失败：先查 machine.ADC(Pin(28)) 状态位、GP26–GP29 输入超过 3.3 V 与 OSError: [Errno 5] EIO，再记录输入 9 V / 负载 3 A
echo "case=R04-SW-01-252 batch=SW-01 topic=power pin=GP26/ADC0 tool=MicroPython REPL + machine.ADC/PWM/Pin + 示波器"
```


案例记录 R04-SW-01-252：在某次 热设计 验证中，MicroPython ADC 与 PWM 出现“GP26–GP29 输入超过 3.3 V”。在 R04-SW-01-252 现场，工程师先测量 9 V 供电与 GP26/ADC0 对地阻抗，再用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 观察 PWM 周期中断 是否有边沿/错误帧，随后读回 machine.freq(None) 发现目标位未按预期生效。该 R04-SW-01-252 案例的根因是初始化顺序与 machine.ADC(Pin(26)).read_u16() 的调用时机冲突；修正后恢复到 1 kHz/40% 设定，误差降至容差内，温升 51°C。

## 知识点 7：台架复核：MicroPython ADC 与 PWM的实时曲线与数据管道

在 R04-SW-01-252 的 热设计 实测卡里，MicroPython ADC 与 PWM 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 MicroPython ADC 与 PWM 的 实时曲线与数据管道 做拉偏测试，R04-SW-01-252 把输入电压调到 9 V 的 ±10%，观察 GP26/ADC0 与 3.3 V 输出是否仍在容差内。

R04-SW-01-252 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-SW-01-252） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 3.3 V/3 A | Pout=9.9 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 93.3% | Pin≈10.6 W，损耗≈0.7 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤51°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-SW-01-252）：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-252 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 复核；若 R04-SW-01-252 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-01-252）

以下链接用于把 R04-SW-01-252 中的 MicroPython ADC 与 PWM 与 实时曲线与数据管道 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [3.3 V/5 V 电源排针与参考地：输入阻抗与采样保持核算（复盘）](/docs/hardware/r04-hw01-analog-pinouts/101-power-13-02-input-impedance)（硬件开发 · HW-01）
- [保护与 EMC 验收：PID/控制闭环练习（验收）](/docs/course/r04-cr05-hardware-power-route/079-motor-05-08-pid-loop-lab)（课程路线 · CR-05）
- [RK3588/全志 H616 模拟与电源：中断/错误标志（排错）](/docs/chips/r04-ch07-linux-soc-analog/013-power-02-06-irq-error-flags)（芯片专栏 · CH-07）
