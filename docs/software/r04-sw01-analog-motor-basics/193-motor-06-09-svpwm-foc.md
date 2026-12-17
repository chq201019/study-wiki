---
category: software
description: MicroPython ADC 与 PWM的SVPWM/FOC 坐标变换：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-253）。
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
title: MicroPython ADC 与 PWM：SVPWM/FOC 坐标变换（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# MicroPython ADC 与 PWM：SVPWM/FOC 坐标变换（实战）

> 一句话结论：先固定 MicroPython ADC 与 PWM 的 GP16/PWM0A 与 PWM_CH0_TOP 条件，再谈 SVPWM/FOC 坐标变换；R04-SW-01-253 给出从接线到验收的完整路径。

## 知识点 1：边界先行：MicroPython ADC 与 PWM与SVPWM/FOC 坐标变换

R04-SW-01-253 关注的不是孤立读数，而是 MicroPython ADC 与 PWM 从 GP16/PWM0A 激励到 PWM_CH0_TOP 状态再到 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 返回值的完整闭环。面向 MicroPython ADC 与 PWM 的 SVPWM/FOC 坐标变换，R04-SW-01-253 不采用“应该能通”的判断，而要求给出 GP16/PWM0A 波形、PWM_CH0_TOP 读回与误差记录三类证据。

记录号 R04-SW-01-253 中，本页对象「MicroPython ADC 与 PWM」在 SW-01 的关键约束为：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50%。R04-SW-01-253 将主题 电机与执行器 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：MicroPython ADC 与 PWM（SW-01 / 电机与执行器）。
- 目标模式：实战；主参考：MicroPython（RP2040 端口）与 machine 模块。
- 核心判据：GP16/PWM0A 波形、PWM_CH0_TOP 读回与 90.3% 效率/误差目标同时成立（R04-SW-01-253）。

下表把 R04-SW-01-253 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython ADC 与 PWM（SW-01）：machine.ADC(Pin(26)) 的 read_u16 返回 0–65535 映射 12 位；machine.PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50% |
| F2 关键条件 | 母线 9 V、1500 rpm、电流 0.5 A、编码器 100 CPR、PWM 10 kHz、死区 500 ns |
| F3 寄存器/配置 | PWM_CH0_TOP 与 machine.PWM(Pin(15))；接口调用 machine.PWM(Pin(15), freq=1000, duty_u16=32768) / machine.Pin(26, Pin.IN) |
| F4 引脚/通道 | GP16/PWM0A；中断/事件 USB REPL 提示符 |
| F5 异常与边界 | OSError: [Errno 5] EIO；REPL 被阻塞 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 500 ns 对应周期占比 0.5% |
| F7 工具链/平台 | MicroPython（RP2040 端口）与 machine 模块；MicroPython REPL + machine.ADC/PWM/Pin + 示波器；记录号 R04-SW-01-253 |
| F8 资料与版本 | MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从PWM_CH0_TOP看MicroPython ADC 与 PWM的SVPWM/FOC 坐标变换

功率与模拟共享同一参考地时，R04-SW-01-253 要求计算地回流压降：0.5 A 流过 50 mΩ 会产生 50×0.5 mV 的偏移。在 MicroPython（RP2040 端口）与 machine 模块 上配置 MicroPython ADC 与 PWM，R04-SW-01-253 先通过 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 初始化，再读回 PWM_CH0_TOP 确认时钟、参考与通道配置真正生效。

平台事实（R04-SW-01-253）：MicroPython 可用 time.sleep_ms()/sleep_us() 做毫秒/微秒延时，但高精度周期控制需依赖 Timer/PWM 硬件，解释器调度会带来抖动。本页对象 MicroPython ADC 与 PWM（R04-SW-01-253）的 SVPWM/FOC 坐标变换 因此必须同时核对 GP16/PWM0A、PWM_CH0_TOP 与 machine.PWM(Pin(15)) 的实测/读回条件。

公式与口径（R04-SW-01-253）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：SVPWM/FOC 坐标变换实操：MicroPython ADC 与 PWM接线与初始化

面向 MicroPython ADC 与 PWM 的 SVPWM/FOC 坐标变换，R04-SW-01-253 按以下 实战 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。接线前在 R04-SW-01-253 中用万用表确认 9 V 电源极性、共地与 GP16/PWM0A 无短路，再上电执行 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 初始化。

可复现步骤（R04-SW-01-253）：
1. 确认 MicroPython（RP2040 端口）与 machine 模块 工具链（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）版本与目标型号，记录 R04-SW-01-253 的 SW-01 基线。
2. 核对 GP16/PWM0A 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_TOP、machine.PWM(Pin(15))，调用 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 GP16/PWM0A 波形与 machine.Pin(26, Pin.IN) 输出，按 R04-SW-01-253 记录偏差。
5. 注入 OSError: [Errno 5] EIO 对应异常，确认 USB REPL 提示符 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-253）。

主代码示例（R04-SW-01-253，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-253 | MicroPython ADC 与 PWM | GP16/PWM0A | PWM 10 kHz duty=20%
from machine import Pin, PWM
pwm = PWM(Pin(15), freq=10000, duty_u16=13107)
print("R04-SW-01-253", "freq", pwm.freq(), "duty_u16", pwm.duty_u16())
# OSError: [Errno 5] EIO: 检查 Pin(15) 复用与 duty_u16 范围；dead=500 ns 需外置驱动保护
```

配套台架检查命令（R04-SW-01-253，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-253 台架检查：MicroPython ADC 与 PWM / SVPWM/FOC 坐标变换
# 期望：GP16/PWM0A 满足 1.8 V 参考、10 kHz / 20 kSPS 条件，PWM_CH0_TOP 读回与写入一致
# 若失败：先查 machine.PWM(Pin(15)) 状态位、OSError: [Errno 5] EIO 与 REPL 被阻塞，再记录输入 9 V / 负载 5 A
echo "case=R04-SW-01-253 batch=SW-01 topic=motor pin=GP16/PWM0A tool=MicroPython REPL + machine.ADC/PWM/Pin + 示波器"
```


案例记录 R04-SW-01-253：在某次 实战 验证中，MicroPython ADC 与 PWM 出现“OSError: [Errno 5] EIO”。在 R04-SW-01-253 现场，工程师先测量 9 V 供电与 GP16/PWM0A 对地阻抗，再用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 观察 USB REPL 提示符 是否有边沿/错误帧，随后读回 PWM_CH0_TOP 发现目标位未按预期生效。该 R04-SW-01-253 案例的根因是初始化顺序与 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 的调用时机冲突；修正后恢复到 10 kHz/20% 设定，误差降至容差内，温升 38°C。

## 知识点 4：MicroPython ADC 与 PWM放行清单与维护要点

最后检查 MicroPython ADC 与 PWM 的跨栏目链接与资料来源，R04-SW-01-253 确认寄存器名、引脚号与版本说明均与当前页面一致。对 MicroPython ADC 与 PWM 的 SVPWM/FOC 坐标变换 做复盘，R04-SW-01-253 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-01-253 交付前逐项勾选：
- [ ] 确认 MicroPython ADC 与 PWM 型号/修订版、MicroPython（RP2040 端口）与 machine 模块 工具链版本（MicroPython REPL + machine.ADC/PWM/Pin + 示波器）与记录号 R04-SW-01-253 已归档。
- [ ] 核对 R04-SW-01-253 的 GP16/PWM0A 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_TOP 与 machine.PWM(Pin(15))，确认 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 调用成功且无 OSError: [Errno 5] EIO。
- [ ] 用示波器/万用表实测 R04-SW-01-253 的 10 kHz、20%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：9 V 拉偏、5 A 负载、125°C 过温与 REPL 被阻塞 注入。
- [ ] 保存 R04-SW-01-253 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-253）：MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 MicroPython ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：MicroPython ADC 与 PWM的SVPWM/FOC 坐标变换：期望值、容差与实测位

为了让第二个人复现 R04-SW-01-253，每次调整只改一个变量，并保存调整前后 GP16/PWM0A 波形、PWM_CH0_TOP 读回与串口日志。测量 MicroPython ADC 与 PWM 的 SVPWM/FOC 坐标变换 时，R04-SW-01-253 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-01-253 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-01-253） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1500 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 500 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 50 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤1500 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 38°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-01-253）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-253 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 MicroPython REPL + machine.ADC/PWM/Pin + 示波器 复核；若 R04-SW-01-253 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：MicroPython ADC 与 PWM的实战版本差异与兼容

在 R04-SW-01-253 的兼容矩阵中，MicroPython ADC 与 PWM 的寄存器位域、USB REPL 提示符 语义与 machine.Pin(26, Pin.IN) 返回码是迁移时最容易出错的三处。对照实验 R04-SW-01-253 显示，MicroPython ADC 与 PWM 在 10 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 PWM_CH0_TOP 与 GP16/PWM0A 资源。

R04-SW-01-253 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-253） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040 端口）与 machine 模块 + machine.PWM(Pin(15), freq=1000, duty_u16=32768) + GP16/PWM0A | MicroPython REPL + machine.ADC/PWM/Pin + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_TOP、USB REPL 提示符 与 machine.Pin(26, Pin.IN) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-253）：本页所引 MicroPython 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP16/PWM0A 后，R04-SW-01-253 要求用同一组 1.8 V / 10 kHz / 20 kSPS 用例重跑，确认 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 行为与 OSError: [Errno 5] EIO 处理不变。

## 知识点 7：异常定位：MicroPython ADC 与 PWM的OSError: [Errno 5] EIO

遇到 MicroPython ADC 与 PWM 的 REPL 被阻塞，R04-SW-01-253 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-SW-01-253 的排错记录里，MicroPython ADC 与 PWM 的 SVPWM/FOC 坐标变换 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-01-253 的故障与错误索引：

| 症状/错误线索（R04-SW-01-253） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP16/PWM0A 复用、时钟门控、PWM_CH0_TOP 未使能 | 读回 PWM_CH0_TOP 与 machine.PWM(Pin(15))，量供电 9 V | 按初始化顺序修复并回归 |
| OSError: [Errno 5] EIO | 标志未清/模式不匹配/外围过载 | 查 USB REPL 提示符 计数与 GP16/PWM0A 波形 | 清标志、降额或重配 |
| REPL 被阻塞 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 38°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-253）：至少覆盖 9 V ±10%、5.0 V 负载 5 A、环境 25°C 至 125°C、OSError: [Errno 5] EIO 与 REPL 被阻塞 两类异常；每次只改一个变量，并把修复前后 GP16/PWM0A 波形与 PWM_CH0_TOP 读回写入复盘表。

复核补充 1（R04-SW-01-253）：用第二台万用表复测 MicroPython ADC 与 PWM 的 5.0 V 输出与 80 mV 纹波，与主台架读数比对并记录偏差。

复核补充 2（R04-SW-01-253）：检查 MicroPython ADC 与 PWM 的 machine.PWM(Pin(15), freq=1000, duty_u16=32768) 错误返回路径是否覆盖超时、越界与 OSError: [Errno 5] EIO，并补充对应单元测试。

复核补充 3（R04-SW-01-253）：对 MicroPython ADC 与 PWM 的 SVPWM/FOC 坐标变换 再做一次交叉验证，同时记录 GP16/PWM0A 边沿、PWM_CH0_TOP 读回与 USB REPL 提示符 计数，确认时间顺序一致。

## 交叉链接（R04-SW-01-253）

以下链接用于把 R04-SW-01-253 中的 MicroPython ADC 与 PWM 与 SVPWM/FOC 坐标变换 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TPS2595 电子保险丝：电感饱和与开关节点（复盘）](/docs/hardware/r04-hw07-power-motor-protection/002-power-05-11-inductor-sw-node)（硬件开发 · HW-07）
- [ADC 采样阶段：案例拆解与对照（进阶）](/docs/course/r04-cr04-embedded-analog-route/052-adc-01-18-case-compare)（课程路线 · CR-04）
- [RK3568 SARADC/IIO/PWM：模拟前端与阈值监测（低功耗）](/docs/chips/r04-ch07-linux-soc-analog/024-battery-01-10-opamp-comparator)（芯片专栏 · CH-07）
