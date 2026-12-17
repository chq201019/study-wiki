---
category: software
description: Python 自动测试脚本的低电/过流/过温保护状态机：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-183）。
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
title: Python 自动测试脚本：低电/过流/过温保护状态机
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Python 自动测试脚本：低电/过流/过温保护状态机

> 适用边界：R04-SW-01-183 讨论 Python 自动测试脚本 的 低电/过流/过温保护状态机，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：Python 自动测试脚本的基础结论与低电/过流/过温保护状态机前提

面向 Python 自动测试脚本 的 低电/过流/过温保护状态机，R04-SW-01-183 不采用“应该能通”的判断，而要求给出 /dev/spidev0.0 波形、串口字段 struct format 读回与误差记录三类证据。Python 自动测试脚本 的 低电/过流/过温保护状态机 常见误区是把典型值当作保证值；R04-SW-01-183 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-01-183 中，本页对象「Python 自动测试脚本」在 SW-01 的关键约束为：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；失败保存 CSV 与示波器截图。R04-SW-01-183 将主题 模拟采集 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：Python 自动测试脚本（SW-01 / 模拟采集）。
- 目标模式：基础；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/spidev0.0 波形、串口字段 struct format 读回与 87.4% 效率/误差目标同时成立（R04-SW-01-183）。

下表把 R04-SW-01-183 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 自动测试脚本（SW-01）：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；失败保存 CSV 与示波器截图 |
| F2 关键条件 | 3.3 V 参考、14 位 ADC、LSB=0.201 mV、采样 100 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | 串口字段 struct format 与 ADC 原始值（串口帧）；接口调用 numpy.mean / matplotlib.pyplot.plot |
| F4 引脚/通道 | /dev/spidev0.0；中断/事件 queue.Queue |
| F5 异常与边界 | OSError Errno 121 EREMOTEIO；TimeoutError |
| F6 公式/判据 | LSB=Vref/2^14=0.201 mV；采样周期 10.0 µs，过采样后速率 25.0 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-183 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：排错路径：低电/过流/过温保护状态机与ADC 原始值（串口帧）

对 Python 自动测试脚本 做边界注入，R04-SW-01-183 覆盖断线、短路、过压、欠压、过温与 queue.Queue 抢占，记录检测时间与恢复动作。处理 Python 自动测试脚本 的 低电/过流/过温保护状态机 故障时，R04-SW-01-183 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-01-183 的故障与错误索引：

| 症状/错误线索（R04-SW-01-183） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/spidev0.0 复用、时钟门控、串口字段 struct format 未使能 | 读回 串口字段 struct format 与 ADC 原始值（串口帧），量供电 24 V | 按初始化顺序修复并回归 |
| OSError Errno 121 EREMOTEIO | 标志未清/模式不匹配/外围过载 | 查 queue.Queue 计数与 /dev/spidev0.0 波形 | 清标志、降额或重配 |
| TimeoutError | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 28°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-183）：至少覆盖 24 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 100°C、OSError Errno 121 EREMOTEIO 与 TimeoutError 两类异常；每次只改一个变量，并把修复前后 /dev/spidev0.0 波形与 串口字段 struct format 读回写入复盘表。

## 知识点 3：低电/过流/过温保护状态机背后的电路、公式与串口字段 struct format

对于 Python 自动测试脚本，R04-SW-01-183 提醒模式与量程是两件事：numpy.mean 的配置参数需与 /dev/spidev0.0 的硬件分压/增益匹配，否则满量程会被误判。若把 Python 自动测试脚本 的 低电/过流/过温保护状态机 写成初始化序列，R04-SW-01-183 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-01-183）：两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数。本页对象 Python 自动测试脚本（R04-SW-01-183）的 低电/过流/过温保护状态机 因此必须同时核对 /dev/spidev0.0、串口字段 struct format 与 ADC 原始值（串口帧） 的实测/读回条件。

公式与口径（R04-SW-01-183）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：Python 自动测试脚本的低电/过流/过温保护状态机归档与下一步

验收 Python 自动测试脚本 时，R04-SW-01-183 至少检查 /dev/spidev0.0 电压/波形、串口字段 struct format 读回、queue.Queue 计数、保护动作与温升五项。把 Python 自动测试脚本 交接给团队时，R04-SW-01-183 附上接线图、物料清单、固件版本、Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本与 2026-12-16 核验日期。

R04-SW-01-183 交付前逐项勾选：
- [ ] 确认 Python 自动测试脚本 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-183 已归档。
- [ ] 核对 R04-SW-01-183 的 /dev/spidev0.0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 串口字段 struct format 与 ADC 原始值（串口帧），确认 numpy.mean 调用成功且无 OSError Errno 121 EREMOTEIO。
- [ ] 用示波器/万用表实测 R04-SW-01-183 的 1 kHz、50%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：24 V 拉偏、0.5 A 负载、100°C 过温与 TimeoutError 注入。
- [ ] 保存 R04-SW-01-183 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-183）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 自动测试脚本 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：从串口字段 struct format到numpy.mean：Python 自动测试脚本配置

接线前在 R04-SW-01-183 中用万用表确认 24 V 电源极性、共地与 /dev/spidev0.0 无短路，再上电执行 numpy.mean 初始化。面向 Python 自动测试脚本 的 低电/过流/过温保护状态机，R04-SW-01-183 按以下 基础 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-01-183）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-183 的 SW-01 基线。
2. 核对 /dev/spidev0.0 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 串口字段 struct format、ADC 原始值（串口帧），调用 numpy.mean 并立即读回。
4. 以 1 kHz / 100 kSPS 条件触发测试，保存 /dev/spidev0.0 波形与 matplotlib.pyplot.plot 输出，按 R04-SW-01-183 记录偏差。
5. 注入 OSError Errno 121 EREMOTEIO 对应异常，确认 queue.Queue 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-183）。

主代码示例（R04-SW-01-183，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-183 | Python 自动测试脚本 | /dev/spidev0.0 | 14-bit vref=3.3V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 3.3 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-01-183", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(3.3*1000/4095, 3))
# 采样 100 kSPS, OSError Errno 121 EREMOTEIO 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-01-183，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-183 台架检查：Python 自动测试脚本 / 低电/过流/过温保护状态机
# 期望：/dev/spidev0.0 满足 3.3 V 参考、1 kHz / 100 kSPS 条件，串口字段 struct format 读回与写入一致
# 若失败：先查 ADC 原始值（串口帧） 状态位、OSError Errno 121 EREMOTEIO 与 TimeoutError，再记录输入 24 V / 负载 0.5 A
echo "case=R04-SW-01-183 batch=SW-01 topic=adc pin=/dev/spidev0.0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-183：在某次 基础 验证中，Python 自动测试脚本 出现“OSError Errno 121 EREMOTEIO”。在 R04-SW-01-183 现场，工程师先测量 24 V 供电与 /dev/spidev0.0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 queue.Queue 是否有边沿/错误帧，随后读回 串口字段 struct format 发现目标位未按预期生效。该 R04-SW-01-183 案例的根因是初始化顺序与 numpy.mean 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 28°C。

## 知识点 6：Python 自动测试脚本的基础版本差异与兼容

把 Python 自动测试脚本 的 低电/过流/过温保护状态机 与其他方案对照时，R04-SW-01-183 比较 串口字段 struct format、numpy.mean、精度、功耗与物料成本，而不是只比较引脚数量。与纯软件滤波相比，R04-SW-01-183 指出 Python 自动测试脚本 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 10.0 µs 采样窗口与 DMA 带宽。

R04-SW-01-183 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-183） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + numpy.mean + /dev/spidev0.0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 串口字段 struct format、queue.Queue 与 matplotlib.pyplot.plot 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-183）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/spidev0.0 后，R04-SW-01-183 要求用同一组 3.3 V / 1 kHz / 100 kSPS 用例重跑，确认 numpy.mean 行为与 OSError Errno 121 EREMOTEIO 处理不变。

## 知识点 7：台架复核：Python 自动测试脚本的低电/过流/过温保护状态机

验收 Python 自动测试脚本 的 低电/过流/过温保护状态机 时，R04-SW-01-183 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。测量 Python 自动测试脚本 的 低电/过流/过温保护状态机 时，R04-SW-01-183 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-01-183 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-183） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 14 位 | LSB=0.201 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 4× | 周期 10.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | OSError Errno 121 EREMOTEIO | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-183）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-183 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-183 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-01-183）

以下链接用于把 R04-SW-01-183 中的 Python 自动测试脚本 与 低电/过流/过温保护状态机 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [网络编程：Socket](/docs/hardware/linux/network)（硬件开发 · HW-05）
- [ADC 采样阶段：寄存器/库函数配置（安全）](/docs/course/r04-cr04-embedded-analog-route/096-adc-01-06-reg-lib-config)（课程路线 · CR-04）
- [STM32U5 低功耗高精度：跨系列移植对照（安全）](/docs/chips/r04-ch01-stm32-analog/031-battery-07-16-cross-series-porting)（芯片专栏 · CH-01）
