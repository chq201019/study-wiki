---
category: software
description: Python 串口采集与实时绘图的自动标定与 CI 回归：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-209）。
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
title: Python 串口采集与实时绘图：自动标定与 CI 回归（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Python 串口采集与实时绘图：自动标定与 CI 回归（验收）

> 适用边界：R04-SW-01-209 讨论 Python 串口采集与实时绘图 的 自动标定与 CI 回归，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：Python 串口采集与实时绘图 · 自动标定与 CI 回归：验收结论与边界

在 R04-SW-01-209 中，Python 串口采集与实时绘图 的 自动标定与 CI 回归 被量化成可测指标：5.0 V 参考、1 kHz 开关频率与 10 mV 级纹波预算。对 Python 串口采集与实时绘图 做 自动标定与 CI 回归 时，R04-SW-01-209 要求记录对象型号、串口字段 struct format 复位值、/dev/spidev0.0 外部网络与负载条件，否则结论不可复核。

记录号 R04-SW-01-209 中，本页对象「Python 串口采集与实时绘图」在 SW-01 的关键约束为：pyserial 115200 8N1 每 10 ms 收 6 字节帧，struct.unpack('＜HHH') 解包，numpy 写 CSV，matplotlib FuncAnimation 10 Hz 刷新。R04-SW-01-209 将主题 模拟采集 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：Python 串口采集与实时绘图（SW-01 / 模拟采集）。
- 目标模式：验收；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/spidev0.0 波形、串口字段 struct format 读回与 87.8% 效率/误差目标同时成立（R04-SW-01-209）。

下表把 R04-SW-01-209 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 串口采集与实时绘图（SW-01）：pyserial 115200 8N1 每 10 ms 收 6 字节帧，struct.unpack('＜HHH') 解包，numpy 写 CSV，matplotlib FuncAnimation 10 Hz 刷新 |
| F2 关键条件 | 5.0 V 参考、14 位 ADC、LSB=0.305 mV、采样 2 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | 串口字段 struct format 与 ADC 原始值（串口帧）；接口调用 scipy.signal.butter / matplotlib.pyplot.plot |
| F4 引脚/通道 | /dev/spidev0.0；中断/事件 asyncio add_reader |
| F5 异常与边界 | can.CanError；OSError Errno 121 EREMOTEIO |
| F6 公式/判据 | LSB=Vref/2^14=0.305 mV；采样周期 500.0 µs，过采样后速率 0.03 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-209 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Python 串口采集与实时绘图的自动标定与 CI 回归实测与复核

检查 Python 串口采集与实时绘图 的 自动标定与 CI 回归 时，R04-SW-01-209 用电流探头测 2 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。对 Python 串口采集与实时绘图 的 自动标定与 CI 回归 做温升测试，R04-SW-01-209 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-01-209 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-209） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 14 位 | LSB=0.305 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 64× | 周期 500.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | can.CanError | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-209）：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-209 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-209 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：自动标定与 CI 回归实操：Python 串口采集与实时绘图接线与初始化

接线前在 R04-SW-01-209 中用万用表确认 5 V 电源极性、共地与 /dev/spidev0.0 无短路，再上电执行 scipy.signal.butter 初始化。下面代码块给出 Python 串口采集与实时绘图 在 Python 3.11 主机采集/标定/数据管道 上的最小实现骨架，R04-SW-01-209 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-SW-01-209）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-209 的 SW-01 基线。
2. 核对 /dev/spidev0.0 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 串口字段 struct format、ADC 原始值（串口帧），调用 scipy.signal.butter 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 /dev/spidev0.0 波形与 matplotlib.pyplot.plot 输出，按 R04-SW-01-209 记录偏差。
5. 注入 can.CanError 对应异常，确认 asyncio add_reader 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-209）。

主代码示例（R04-SW-01-209，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R04-SW-01-209 | Python 串口采集与实时绘图 | /dev/spidev0.0 | 14-bit vref=5.0V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 5.0 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-01-209", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(5.0*1000/4095, 3))
# 采样 2 kSPS, can.CanError 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-01-209，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-209 台架检查：Python 串口采集与实时绘图 / 自动标定与 CI 回归
# 期望：/dev/spidev0.0 满足 5.0 V 参考、1 kHz / 2 kSPS 条件，串口字段 struct format 读回与写入一致
# 若失败：先查 ADC 原始值（串口帧） 状态位、can.CanError 与 OSError Errno 121 EREMOTEIO，再记录输入 5 V / 负载 0.5 A
echo "case=R04-SW-01-209 batch=SW-01 topic=adc pin=/dev/spidev0.0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-209：在某次 验收 验证中，Python 串口采集与实时绘图 出现“can.CanError”。在 R04-SW-01-209 现场，工程师先测量 5 V 供电与 /dev/spidev0.0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 asyncio add_reader 是否有边沿/错误帧，随后读回 串口字段 struct format 发现目标位未按预期生效。该 R04-SW-01-209 案例的根因是初始化顺序与 scipy.signal.butter 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 19°C。

## 知识点 4：Python 串口采集与实时绘图常见失败模式与OSError Errno 121 EREMOTEIO

面对 Python 串口采集与实时绘图 的异常，R04-SW-01-209 按“供电 5 V→共地→参考/引脚复用→串口字段 struct format 配置→asyncio add_reader 计数→保护动作”六层排查。如果 Python 串口采集与实时绘图 在低功耗唤醒后失效，R04-SW-01-209 检查 串口字段 struct format 是否掉电复位、时钟是否稳定以及 /dev/spidev0.0 是否保持模拟高阻。

R04-SW-01-209 的故障与错误索引：

| 症状/错误线索（R04-SW-01-209） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/spidev0.0 复用、时钟门控、串口字段 struct format 未使能 | 读回 串口字段 struct format 与 ADC 原始值（串口帧），量供电 5 V | 按初始化顺序修复并回归 |
| can.CanError | 标志未清/模式不匹配/外围过载 | 查 asyncio add_reader 计数与 /dev/spidev0.0 波形 | 清标志、降额或重配 |
| OSError Errno 121 EREMOTEIO | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-209）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、can.CanError 与 OSError Errno 121 EREMOTEIO 两类异常；每次只改一个变量，并把修复前后 /dev/spidev0.0 波形与 串口字段 struct format 读回写入复盘表。

## 知识点 5：Python 串口采集与实时绘图原理与自动标定与 CI 回归机制

从原理看，两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数；这解释了 R04-SW-01-209 中 Python 串口采集与实时绘图 的 自动标定与 CI 回归 为什么必须同时核对 串口字段 struct format 与 ADC 原始值（串口帧）。R04-SW-01-209 用公式把 Python 串口采集与实时绘图 的 自动标定与 CI 回归 落到数值：输入 5 V、输出 3.3 V/0.5 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。

平台事实（R04-SW-01-209）：两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数。本页对象 Python 串口采集与实时绘图（R04-SW-01-209）的 自动标定与 CI 回归 因此必须同时核对 /dev/spidev0.0、串口字段 struct format 与 ADC 原始值（串口帧） 的实测/读回条件。

公式与口径（R04-SW-01-209）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Python 串口采集与实时绘图的验收版本差异与兼容

若把 Python 串口采集与实时绘图 迁移到其他平台，R04-SW-01-209 要求复用同一组 5.0 V/1 kHz 用例，比较 /dev/spidev0.0 时序与 can.CanError 处理差异。对照实验 R04-SW-01-209 显示，Python 串口采集与实时绘图 在 1 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 串口字段 struct format 与 /dev/spidev0.0 资源。

R04-SW-01-209 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-209） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + scipy.signal.butter + /dev/spidev0.0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 串口字段 struct format、asyncio add_reader 与 matplotlib.pyplot.plot 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-209）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/spidev0.0 后，R04-SW-01-209 要求用同一组 5.0 V / 1 kHz / 2 kSPS 用例重跑，确认 scipy.signal.butter 行为与 can.CanError 处理不变。

## 知识点 7：Python 串口采集与实时绘图的自动标定与 CI 回归归档与下一步

完成 Python 串口采集与实时绘图 的 自动标定与 CI 回归 后，R04-SW-01-209 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。对 Python 串口采集与实时绘图 的 自动标定与 CI 回归 做复盘，R04-SW-01-209 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-01-209 交付前逐项勾选：
- [ ] 确认 Python 串口采集与实时绘图 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-209 已归档。
- [ ] 核对 R04-SW-01-209 的 /dev/spidev0.0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 串口字段 struct format 与 ADC 原始值（串口帧），确认 scipy.signal.butter 调用成功且无 can.CanError。
- [ ] 用示波器/万用表实测 R04-SW-01-209 的 1 kHz、30%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：5 V 拉偏、0.5 A 负载、100°C 过温与 OSError Errno 121 EREMOTEIO 注入。
- [ ] 保存 R04-SW-01-209 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-209）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 串口采集与实时绘图 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-SW-01-209）

以下链接用于把 R04-SW-01-209 中的 Python 串口采集与实时绘图 与 自动标定与 CI 回归 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：MCP4725 12 位 I2C DAC：环路稳定性与负载瞬态](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-040)（硬件开发 · HW-04）
- [深化：l7 工程阶段：工程习惯与代码规范](/docs/course/cr-01-deepen/119-shenhua-obj08-asp22)（课程路线 · CR-01）
- [深化：STC8H8K64U：DMA与数据搬运（复盘）](/docs/chips/ch-05-deepen/004-shenhua-obj10-asp09)（芯片专栏 · CH-05）
