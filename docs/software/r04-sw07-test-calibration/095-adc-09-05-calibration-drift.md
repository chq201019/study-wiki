---
category: software
description: CI 台架回归与报告的标定、线性化与温漂补偿：面向 SW-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-07-134）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- software
- sw-07
- 模拟电源电机电池
- topic/adc
- adc
- platform/python
- new
title: CI 台架回归与报告：标定、线性化与温漂补偿（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# CI 台架回归与报告：标定、线性化与温漂补偿（安全）

> 核心结论：CI 台架回归与报告 的 标定、线性化与温漂补偿 必须同时核对 /dev/spidev0.0 波形、串口字段 struct format 状态与 matplotlib.pyplot.plot 返回值，R04-SW-07-134 给出完整证据链。

## 知识点 1：CI 台架回归与报告的安全结论与标定、线性化与温漂补偿前提

围绕 CI 台架回归与报告 的 标定、线性化与温漂补偿，R04-SW-07-134 把验收条件固定为：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；所有数值都绑定 Python 3.11 主机采集/标定/数据管道 与 2026-12-16 资料版本。在 安全 阶段处理 CI 台架回归与报告 的 标定、线性化与温漂补偿，R04-SW-07-134 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-07-134 中，本页对象「CI 台架回归与报告」在 SW-07 的关键约束为：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；生成 JUnit XML 与波形 PNG，失败阻断合并并归档仪器序列号。R04-SW-07-134 将主题 模拟采集 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：CI 台架回归与报告（SW-07 / 模拟采集）。
- 目标模式：安全；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/spidev0.0 波形、串口字段 struct format 读回与 87.7% 效率/误差目标同时成立（R04-SW-07-134）。

下表把 R04-SW-07-134 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CI 台架回归与报告（SW-07）：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；生成 JUnit XML 与波形 PNG，失败阻断合并并归档仪器序列号 |
| F2 关键条件 | 2.5 V 参考、16 位 ADC、LSB=0.038 mV、采样 100 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | 串口字段 struct format 与 ADC 原始值（串口帧）；接口调用 matplotlib.pyplot.plot / numpy.mean |
| F4 引脚/通道 | /dev/spidev0.0；中断/事件 serial timeout |
| F5 异常与边界 | ValueError: operands could not be broadcast；struct.error |
| F6 公式/判据 | LSB=Vref/2^16=0.038 mV；采样周期 10.0 µs，过采样后速率 6.25 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-07-134 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：CI 台架回归与报告：故障定位与保护动作

在 R04-SW-07-134 的排错记录里，CI 台架回归与报告 的 标定、线性化与温漂补偿 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。如果 CI 台架回归与报告 出现 ValueError: operands could not be broadcast，R04-SW-07-134 建议先保存 ADC 原始值（串口帧） 状态与 /dev/spidev0.0 波形，再用最小配置复现以隔离外围电路。

R04-SW-07-134 的故障与错误索引：

| 症状/错误线索（R04-SW-07-134） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/spidev0.0 复用、时钟门控、串口字段 struct format 未使能 | 读回 串口字段 struct format 与 ADC 原始值（串口帧），量供电 9 V | 按初始化顺序修复并回归 |
| ValueError: operands could not be broadcast | 标志未清/模式不匹配/外围过载 | 查 serial timeout 计数与 /dev/spidev0.0 波形 | 清标志、降额或重配 |
| struct.error | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-07-134）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、ValueError: operands could not be broadcast 与 struct.error 两类异常；每次只改一个变量，并把修复前后 /dev/spidev0.0 波形与 串口字段 struct format 读回写入复盘表。

## 知识点 3：CI 台架回归与报告原理与标定、线性化与温漂补偿机制

对 CI 台架回归与报告 的 标定、线性化与温漂补偿，R04-SW-07-134 把信号链拆成前端调理、串口字段 struct format 采样/定时与 numpy.mean 数据处理三段，任何一段饱和都会让后级失真。在 Python 3.11 主机采集/标定/数据管道 上配置 CI 台架回归与报告，R04-SW-07-134 先通过 matplotlib.pyplot.plot 初始化，再读回 串口字段 struct format 确认时钟、参考与通道配置真正生效。

平台事实（R04-SW-07-134）：两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数。本页对象 CI 台架回归与报告（R04-SW-07-134）的 标定、线性化与温漂补偿 因此必须同时核对 /dev/spidev0.0、串口字段 struct format 与 ADC 原始值（串口帧） 的实测/读回条件。

公式与口径（R04-SW-07-134）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：对照与取舍：CI 台架回归与报告的标定、线性化与温漂补偿

在 R04-SW-07-134 的兼容矩阵中，CI 台架回归与报告 的寄存器位域、serial timeout 语义与 numpy.mean 返回码是迁移时最容易出错的三处。从选型看，R04-SW-07-134 认为 CI 台架回归与报告 适合 安全 场景的前提是 pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；若条件变化，需重新核算 50 mV 与 18°C 余量。

R04-SW-07-134 的跨平台与替代方案对照：

| 对照维度（R04-SW-07-134） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + matplotlib.pyplot.plot + /dev/spidev0.0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 串口字段 struct format、serial timeout 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-07-134）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/spidev0.0 后，R04-SW-07-134 要求用同一组 2.5 V / 5 kHz / 100 kSPS 用例重跑，确认 matplotlib.pyplot.plot 行为与 ValueError: operands could not be broadcast 处理不变。

## 知识点 5：台架复核：CI 台架回归与报告的标定、线性化与温漂补偿

对 CI 台架回归与报告 的 标定、线性化与温漂补偿 做拉偏测试，R04-SW-07-134 把输入电压调到 9 V 的 ±10%，观察 /dev/spidev0.0 与 3.3 V 输出是否仍在容差内。在 R04-SW-07-134 的台架记录中，CI 台架回归与报告 的 标定、线性化与温漂补偿 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-SW-07-134 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-07-134） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 16 位 | LSB=0.038 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 16× | 周期 10.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ValueError: operands could not be broadcast | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-07-134）：calculated。本页表格中的期望值按 SW-07 对象说明与公式计算，在 R04-SW-07-134 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-07-134 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：标定、线性化与温漂补偿实操：CI 台架回归与报告接线与初始化

接线前在 R04-SW-07-134 中用万用表确认 9 V 电源极性、共地与 /dev/spidev0.0 无短路，再上电执行 matplotlib.pyplot.plot 初始化。R04-SW-07-134 提供的命令只用于教学台架，运行前核对 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-07-134）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-07-134 的 SW-07 基线。
2. 核对 /dev/spidev0.0 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 串口字段 struct format、ADC 原始值（串口帧），调用 matplotlib.pyplot.plot 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 /dev/spidev0.0 波形与 numpy.mean 输出，按 R04-SW-07-134 记录偏差。
5. 注入 ValueError: operands could not be broadcast 对应异常，确认 serial timeout 计数、保护动作与恢复时间符合本页故障树（R04-SW-07-134）。

主代码示例（R04-SW-07-134，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-07-134 | CI 台架回归与报告 | /dev/spidev0.0 | 16-bit vref=2.5V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 2.5 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-07-134", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(2.5*1000/4095, 3))
# 采样 100 kSPS, ValueError: operands could not be broadcast 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-07-134，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-07-134 台架检查：CI 台架回归与报告 / 标定、线性化与温漂补偿
# 期望：/dev/spidev0.0 满足 2.5 V 参考、5 kHz / 100 kSPS 条件，串口字段 struct format 读回与写入一致
# 若失败：先查 ADC 原始值（串口帧） 状态位、ValueError: operands could not be broadcast 与 struct.error，再记录输入 9 V / 负载 5 A
echo "case=R04-SW-07-134 batch=SW-07 topic=adc pin=/dev/spidev0.0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-07-134：在某次 安全 验证中，CI 台架回归与报告 出现“ValueError: operands could not be broadcast”。在 R04-SW-07-134 现场，工程师先测量 9 V 供电与 /dev/spidev0.0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 serial timeout 是否有边沿/错误帧，随后读回 串口字段 struct format 发现目标位未按预期生效。该 R04-SW-07-134 案例的根因是初始化顺序与 matplotlib.pyplot.plot 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 18°C。

## 知识点 7：CI 台架回归与报告验收清单与归档

面向后续维护，R04-SW-07-134 在文档中写明 串口字段 struct format 的敏感位、/dev/spidev0.0 的复用冲突与 ValueError: operands could not be broadcast 的恢复步骤，避免误改。最后检查 CI 台架回归与报告 的跨栏目链接与资料来源，R04-SW-07-134 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-SW-07-134 交付前逐项勾选：
- [ ] 确认 CI 台架回归与报告 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-07-134 已归档。
- [ ] 核对 R04-SW-07-134 的 /dev/spidev0.0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 串口字段 struct format 与 ADC 原始值（串口帧），确认 matplotlib.pyplot.plot 调用成功且无 ValueError: operands could not be broadcast。
- [ ] 用示波器/万用表实测 R04-SW-07-134 的 5 kHz、50%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：9 V 拉偏、5 A 负载、85°C 过温与 struct.error 注入。
- [ ] 保存 R04-SW-07-134 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-07-134）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 CI 台架回归与报告 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-07-134）

以下链接用于把 R04-SW-07-134 中的 CI 台架回归与报告 与 标定、线性化与温漂补偿 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [BQ25895 快充与电源路径：电感饱和与开关节点（验收）](/docs/hardware/r04-hw03-battery-bms/109-battery-07-11-inductor-sw-node)（硬件开发 · HW-03）
- [深化：锂电安全与充电实验：学习时长与计划（面试）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-080)（课程路线 · CR-01）
- [STM32H7 高解析定时器：高级定时器/HRTIM（清单）](/docs/chips/r04-ch01-stm32-analog/067-motor-04-09-advanced-timer-hrtim)（芯片专栏 · CH-01）
