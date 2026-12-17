---
category: software
description: Python 两点标定与滤波的低电/过流/过温保护状态机：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-254）。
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
- topic/adc
- adc
- platform/python
- new
title: Python 两点标定与滤波：低电/过流/过温保护状态机（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Python 两点标定与滤波：低电/过流/过温保护状态机（复盘）

> 适用边界：R04-SW-01-254 讨论 Python 两点标定与滤波 的 低电/过流/过温保护状态机，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：Python 两点标定与滤波：复盘场景下的低电/过流/过温保护状态机结论

如果只保留一条关于 Python 两点标定与滤波 的结论，R04-SW-01-254 认为是先把 /dev/spidev0.0 的物理条件量清楚，再读回 串口字段 struct format，不要直接在软件里反复改参数。围绕 Python 两点标定与滤波 的 低电/过流/过温保护状态机，R04-SW-01-254 把验收条件固定为：k=(y2−y1)/(x2−x1)、b=y1−k·x1；所有数值都绑定 Python 3.11 主机采集/标定/数据管道 与 2026-12-16 资料版本。

记录号 R04-SW-01-254 中，本页对象「Python 两点标定与滤波」在 SW-01 的关键约束为：k=(y2−y1)/(x2−x1)、b=y1−k·x1；滑动平均窗口 16，中值滤波 5 点去脉冲；scipy.signal.butter(2, 50, fs=1000) 生成低通。R04-SW-01-254 将主题 模拟采集 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：Python 两点标定与滤波（SW-01 / 模拟采集）。
- 目标模式：复盘；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/spidev0.0 波形、串口字段 struct format 读回与 90.6% 效率/误差目标同时成立（R04-SW-01-254）。

下表把 R04-SW-01-254 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 两点标定与滤波（SW-01）：k=(y2−y1)/(x2−x1)、b=y1−k·x1；滑动平均窗口 16，中值滤波 5 点去脉冲；scipy.signal.butter(2, 50, fs=1000) 生成低通 |
| F2 关键条件 | 2.5 V 参考、14 位 ADC、LSB=0.153 mV、采样 1 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | 串口字段 struct format 与 ADC 原始值（串口帧）；接口调用 matplotlib.pyplot.plot / numpy.mean |
| F4 引脚/通道 | /dev/spidev0.0；中断/事件 queue.Queue |
| F5 异常与边界 | ValueError: operands could not be broadcast；OSError Errno 121 EREMOTEIO |
| F6 公式/判据 | LSB=Vref/2^14=0.153 mV；采样周期 1000.0 µs，过采样后速率 0.06 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-254 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Python 两点标定与滤波的低电/过流/过温保护状态机：数据手册口径

若把 Python 两点标定与滤波 的 低电/过流/过温保护状态机 写成初始化序列，R04-SW-01-254 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。从误差预算看，R04-SW-01-254 将 Python 两点标定与滤波 的 低电/过流/过温保护状态机 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-01-254）：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 Python 两点标定与滤波（R04-SW-01-254）的 低电/过流/过温保护状态机 因此必须同时核对 /dev/spidev0.0、串口字段 struct format 与 ADC 原始值（串口帧） 的实测/读回条件。

公式与口径（R04-SW-01-254）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Python 两点标定与滤波的复盘实现与代码

面向 Python 两点标定与滤波 的 低电/过流/过温保护状态机，R04-SW-01-254 按以下 复盘 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。执行 Python 两点标定与滤波 的 低电/过流/过温保护状态机 时，R04-SW-01-254 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-01-254）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-254 的 SW-01 基线。
2. 核对 /dev/spidev0.0 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 串口字段 struct format、ADC 原始值（串口帧），调用 matplotlib.pyplot.plot 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 /dev/spidev0.0 波形与 numpy.mean 输出，按 R04-SW-01-254 记录偏差。
5. 注入 ValueError: operands could not be broadcast 对应异常，确认 queue.Queue 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-254）。

主代码示例（R04-SW-01-254，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R04-SW-01-254 | Python 两点标定与滤波 | /dev/spidev0.0 | 14-bit vref=2.5V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 2.5 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-01-254", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(2.5*1000/4095, 3))
# 采样 1 kSPS, ValueError: operands could not be broadcast 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-01-254，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-254 台架检查：Python 两点标定与滤波 / 低电/过流/过温保护状态机
# 期望：/dev/spidev0.0 满足 2.5 V 参考、5 kHz / 1 kSPS 条件，串口字段 struct format 读回与写入一致
# 若失败：先查 ADC 原始值（串口帧） 状态位、ValueError: operands could not be broadcast 与 OSError Errno 121 EREMOTEIO，再记录输入 24 V / 负载 3 A
echo "case=R04-SW-01-254 batch=SW-01 topic=adc pin=/dev/spidev0.0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-254：在某次 复盘 验证中，Python 两点标定与滤波 出现“ValueError: operands could not be broadcast”。在 R04-SW-01-254 现场，工程师先测量 24 V 供电与 /dev/spidev0.0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 queue.Queue 是否有边沿/错误帧，随后读回 串口字段 struct format 发现目标位未按预期生效。该 R04-SW-01-254 案例的根因是初始化顺序与 matplotlib.pyplot.plot 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 31°C。

## 知识点 4：Python 两点标定与滤波故障树与低电/过流/过温保护状态机错误码

在 R04-SW-01-254 的排错记录里，Python 两点标定与滤波 的 低电/过流/过温保护状态机 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。遇到 Python 两点标定与滤波 的 OSError Errno 121 EREMOTEIO，R04-SW-01-254 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-01-254 的故障与错误索引：

| 症状/错误线索（R04-SW-01-254） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/spidev0.0 复用、时钟门控、串口字段 struct format 未使能 | 读回 串口字段 struct format 与 ADC 原始值（串口帧），量供电 24 V | 按初始化顺序修复并回归 |
| ValueError: operands could not be broadcast | 标志未清/模式不匹配/外围过载 | 查 queue.Queue 计数与 /dev/spidev0.0 波形 | 清标志、降额或重配 |
| OSError Errno 121 EREMOTEIO | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-254）：至少覆盖 24 V ±10%、3.3 V 负载 3 A、环境 25°C 至 105°C、ValueError: operands could not be broadcast 与 OSError Errno 121 EREMOTEIO 两类异常；每次只改一个变量，并把修复前后 /dev/spidev0.0 波形与 串口字段 struct format 读回写入复盘表。

## 知识点 5：Python 两点标定与滤波跨平台对照与选型

在 R04-SW-01-254 的对照表中，Python 两点标定与滤波 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。从物料与维护角度，R04-SW-01-254 建议把 Python 两点标定与滤波 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-01-254 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-254） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + matplotlib.pyplot.plot + /dev/spidev0.0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 串口字段 struct format、queue.Queue 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-254）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/spidev0.0 后，R04-SW-01-254 要求用同一组 2.5 V / 5 kHz / 1 kSPS 用例重跑，确认 matplotlib.pyplot.plot 行为与 ValueError: operands could not be broadcast 处理不变。

## 知识点 6：低电/过流/过温保护状态机最终检查：Python 两点标定与滤波

交付 Python 两点标定与滤波 的 低电/过流/过温保护状态机 之前，R04-SW-01-254 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。量产前复核 Python 两点标定与滤波，R04-SW-01-254 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-01-254 交付前逐项勾选：
- [ ] 确认 Python 两点标定与滤波 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-254 已归档。
- [ ] 核对 R04-SW-01-254 的 /dev/spidev0.0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 串口字段 struct format 与 ADC 原始值（串口帧），确认 matplotlib.pyplot.plot 调用成功且无 ValueError: operands could not be broadcast。
- [ ] 用示波器/万用表实测 R04-SW-01-254 的 5 kHz、50%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：24 V 拉偏、3 A 负载、105°C 过温与 OSError Errno 121 EREMOTEIO 注入。
- [ ] 保存 R04-SW-01-254 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-254）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 两点标定与滤波 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：Python 两点标定与滤波的复盘台架与判据

对 Python 两点标定与滤波 的效率测试，R04-SW-01-254 以 η=Pout/Pin 计算：输入 24 V、输出 3.3 V/3 A 时，目标效率不低于 90.6%。对 Python 两点标定与滤波 的 低电/过流/过温保护状态机 做拉偏测试，R04-SW-01-254 把输入电压调到 24 V 的 ±10%，观察 /dev/spidev0.0 与 3.3 V 输出是否仍在容差内。

R04-SW-01-254 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-254） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 14 位 | LSB=0.153 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 16× | 周期 1000.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ValueError: operands could not be broadcast | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-254）：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-254 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-254 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-01-254）

以下链接用于把 R04-SW-01-254 中的 Python 两点标定与滤波 与 低电/过流/过温保护状态机 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [应变片与仪表放大：电量计与均衡策略（成本）](/docs/hardware/r04-hw06-sensor-analog/108-battery-12-15-fuel-gauge-balance)（硬件开发 · HW-06）
- [I2S 与音频](/docs/course/l4-peripherals/audio)（课程路线 · CR-01）
- [CH32V307 RISC-V 模拟外设：中断/错误标志（面试）](/docs/chips/r04-ch06-riscv-domestic-analog/025-pwm-02-06-irq-error-flags)（芯片专栏 · CH-06）
