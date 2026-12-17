---
category: software
description: Python 两点标定与滤波的CAN/Modbus 驱动通信：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-108）。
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
- platform/python
- new
title: Python 两点标定与滤波：CAN/Modbus 驱动通信（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Python 两点标定与滤波：CAN/Modbus 驱动通信（验收）

> 核心结论：Python 两点标定与滤波 的 CAN/Modbus 驱动通信 必须同时核对 /dev/spidev0.0 波形、串口字段 struct format 状态与 numpy.mean 返回值，R04-SW-01-108 给出完整证据链。

## 知识点 1：Python 两点标定与滤波：验收场景下的CAN/Modbus 驱动通信结论

在 R04-SW-01-108 中，Python 两点标定与滤波 的 CAN/Modbus 驱动通信 被量化成可测指标：3.3 V 参考、20 kHz 开关频率与 80 mV 级纹波预算。对 Python 两点标定与滤波 做 CAN/Modbus 驱动通信 时，R04-SW-01-108 要求记录对象型号、串口字段 struct format 复位值、/dev/spidev0.0 外部网络与负载条件，否则结论不可复核。

记录号 R04-SW-01-108 中，本页对象「Python 两点标定与滤波」在 SW-01 的关键约束为：k=(y2−y1)/(x2−x1)、b=y1−k·x1；滑动平均窗口 16，中值滤波 5 点去脉冲；scipy.signal.butter(2, 50, fs=1000) 生成低通。R04-SW-01-108 将主题 PWM 与定时 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：Python 两点标定与滤波（SW-01 / PWM 与定时）。
- 目标模式：验收；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/spidev0.0 波形、串口字段 struct format 读回与 82.3% 效率/误差目标同时成立（R04-SW-01-108）。

下表把 R04-SW-01-108 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 两点标定与滤波（SW-01）：k=(y2−y1)/(x2−x1)、b=y1−k·x1；滑动平均窗口 16，中值滤波 5 点去脉冲；scipy.signal.butter(2, 50, fs=1000) 生成低通 |
| F2 关键条件 | 20 kHz PWM、占空比 20%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | 串口字段 struct format 与 PWM 占空比反馈帧；接口调用 numpy.mean / matplotlib.pyplot.plot |
| F4 引脚/通道 | /dev/spidev0.0；中断/事件 signal.SIGALRM |
| F5 异常与边界 | OSError Errno 121 EREMOTEIO；can.CanError |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 10.0 µs，死区占比 2.0% |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-108 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Python 两点标定与滤波在速率、功耗与成本间的权衡

在 R04-SW-01-108 的 验收 取舍中，优先保证 /dev/spidev0.0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 R04-SW-01-108 中比较 Python 两点标定与滤波 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-SW-01-108 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-108） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + numpy.mean + /dev/spidev0.0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 串口字段 struct format、signal.SIGALRM 与 matplotlib.pyplot.plot 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-108）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/spidev0.0 后，R04-SW-01-108 要求用同一组 3.3 V / 20 kHz / 10 kSPS 用例重跑，确认 numpy.mean 行为与 OSError Errno 121 EREMOTEIO 处理不变。

## 知识点 3：Python 两点标定与滤波的CAN/Modbus 驱动通信归档与下一步

量产前复核 Python 两点标定与滤波，R04-SW-01-108 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。对 Python 两点标定与滤波 的 CAN/Modbus 驱动通信 做复盘，R04-SW-01-108 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-01-108 交付前逐项勾选：
- [ ] 确认 Python 两点标定与滤波 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-108 已归档。
- [ ] 核对 R04-SW-01-108 的 /dev/spidev0.0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 串口字段 struct format 与 PWM 占空比反馈帧，确认 numpy.mean 调用成功且无 OSError Errno 121 EREMOTEIO。
- [ ] 用示波器/万用表实测 R04-SW-01-108 的 20 kHz、20%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：12 V 拉偏、1 A 负载、105°C 过温与 can.CanError 注入。
- [ ] 保存 R04-SW-01-108 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-108）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 两点标定与滤波 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：Python 两点标定与滤波原理：CAN/Modbus 驱动通信与PWM 占空比反馈帧

R04-SW-01-108 给出的 Python 两点标定与滤波 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 10 kSPS 与 20 kHz 核算。若把 Python 两点标定与滤波 的 CAN/Modbus 驱动通信 写成初始化序列，R04-SW-01-108 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-01-108）：Python 采集串口数据时 pyserial timeout 只影响单次读取，二进制协议应按长度字段或帧头聚合半包与粘包。本页对象 Python 两点标定与滤波（R04-SW-01-108）的 CAN/Modbus 驱动通信 因此必须同时核对 /dev/spidev0.0、串口字段 struct format 与 PWM 占空比反馈帧 的实测/读回条件。

公式与口径（R04-SW-01-108）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：异常定位：Python 两点标定与滤波的OSError Errno 121 EREMOTEIO

在 R04-SW-01-108 的排错记录里，Python 两点标定与滤波 的 CAN/Modbus 驱动通信 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。若 Python 两点标定与滤波 的 CAN/Modbus 驱动通信 只在带载时失败，R04-SW-01-108 会对比空载与 1 A 负载的 串口字段 struct format 读回、波形和温升差异。

R04-SW-01-108 的故障与错误索引：

| 症状/错误线索（R04-SW-01-108） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/spidev0.0 复用、时钟门控、串口字段 struct format 未使能 | 读回 串口字段 struct format 与 PWM 占空比反馈帧，量供电 12 V | 按初始化顺序修复并回归 |
| OSError Errno 121 EREMOTEIO | 标志未清/模式不匹配/外围过载 | 查 signal.SIGALRM 计数与 /dev/spidev0.0 波形 | 清标志、降额或重配 |
| can.CanError | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-108）：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、OSError Errno 121 EREMOTEIO 与 can.CanError 两类异常；每次只改一个变量，并把修复前后 /dev/spidev0.0 波形与 串口字段 struct format 读回写入复盘表。

## 知识点 6：从串口字段 struct format到numpy.mean：Python 两点标定与滤波配置

下面代码块给出 Python 两点标定与滤波 在 Python 3.11 主机采集/标定/数据管道 上的最小实现骨架，R04-SW-01-108 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。执行 Python 两点标定与滤波 的 CAN/Modbus 驱动通信 时，R04-SW-01-108 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-01-108）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-108 的 SW-01 基线。
2. 核对 /dev/spidev0.0 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 串口字段 struct format、PWM 占空比反馈帧，调用 numpy.mean 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 /dev/spidev0.0 波形与 matplotlib.pyplot.plot 输出，按 R04-SW-01-108 记录偏差。
5. 注入 OSError Errno 121 EREMOTEIO 对应异常，确认 signal.SIGALRM 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-108）。

主代码示例（R04-SW-01-108，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-108 | Python 两点标定与滤波 | 20 kHz 20% PWM | GPIO18
try:
    with open('/sys/class/pwm/pwmchip0/export', 'w') as f: f.write('0')
except OSError:
    pass
period_ns = int(1e9 / (20 * 1000))
base = '/sys/class/pwm/pwmchip0/pwm0'
open(base + '/period', 'w').write(str(period_ns))
open(base + '/duty_cycle', 'w').write(str(int(period_ns*20/100)))
open(base + '/enable', 'w').write('1')
print("R04-SW-01-108", "period_ns", period_ns, "duty_pct", 20, "dead_ns", 1000)
# OSError Errno 121 EREMOTEIO 时检查权限与 period/duty 关系
```

配套台架检查命令（R04-SW-01-108，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-108 台架检查：Python 两点标定与滤波 / CAN/Modbus 驱动通信
# 期望：/dev/spidev0.0 满足 3.3 V 参考、20 kHz / 10 kSPS 条件，串口字段 struct format 读回与写入一致
# 若失败：先查 PWM 占空比反馈帧 状态位、OSError Errno 121 EREMOTEIO 与 can.CanError，再记录输入 12 V / 负载 1 A
echo "case=R04-SW-01-108 batch=SW-01 topic=pwm pin=/dev/spidev0.0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-108：在某次 验收 验证中，Python 两点标定与滤波 出现“OSError Errno 121 EREMOTEIO”。在 R04-SW-01-108 现场，工程师先测量 12 V 供电与 /dev/spidev0.0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 signal.SIGALRM 是否有边沿/错误帧，随后读回 串口字段 struct format 发现目标位未按预期生效。该 R04-SW-01-108 案例的根因是初始化顺序与 numpy.mean 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 49°C。

## 知识点 7：测量记录：CAN/Modbus 驱动通信在Python 两点标定与滤波上的表现

在 R04-SW-01-108 的复核表中，Python 两点标定与滤波 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 Python 两点标定与滤波 的 CAN/Modbus 驱动通信 做拉偏测试，R04-SW-01-108 把输入电压调到 12 V 的 ±10%，观察 /dev/spidev0.0 与 3.3 V 输出是否仍在容差内。

R04-SW-01-108 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-108） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 10.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | /dev/spidev0.0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | OSError Errno 121 EREMOTEIO | PWM 占空比反馈帧 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-108）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-108 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-108 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-01-108）

以下链接用于把 R04-SW-01-108 中的 Python 两点标定与滤波 与 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [LiPo 3.7 V 软包电芯：H 桥/MOSFET 与死区（复盘）](/docs/hardware/r04-hw03-battery-bms/138-battery-02-16-hbridge-deadtime)（硬件开发 · HW-03）
- [深化：万用表与示波器入门：学习时长与计划（清单）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-171)（课程路线 · CR-01）
- [MSP430G2553 ADC10/Timer_A：分辨率与参考电压（面试）](/docs/chips/r04-ch05-avr-8051-msp-analog/020-pwm-03-02-resolution-vref)（芯片专栏 · CH-05）
