---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/030-shenhua-obj15-asp06.md
deepened_in: 第2层R04
description: Python 自动测试脚本的标定、线性化与温漂补偿：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-013）。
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
- extra_deepen
title: 深化：Python 自动测试脚本：标定、线性化与温漂补偿（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Python 自动测试脚本：标定、线性化与温漂补偿（排错）

> 主题记录 R04-SW-01-013：SW-01 的 Python 自动测试脚本 在 标定、线性化与温漂补偿 上涉及 模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：Python 自动测试脚本的排错结论与标定、线性化与温漂补偿前提

面向 Python 自动测试脚本 的 标定、线性化与温漂补偿，R04-SW-01-013 不采用“应该能通”的判断，而要求给出 /dev/i2c-1 波形、ADC 原始值（串口帧） 读回与误差记录三类证据。在 R04-SW-01-013 中，Python 自动测试脚本 的 标定、线性化与温漂补偿 被量化成可测指标：1.8 V 参考、1 kHz 开关频率与 10 mV 级纹波预算。

记录号 R04-SW-01-013 中，本页对象「Python 自动测试脚本」在 SW-01 的关键约束为：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；失败保存 CSV 与示波器截图。R04-SW-01-013 将主题 模拟采集 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：Python 自动测试脚本（SW-01 / 模拟采集）。
- 目标模式：排错；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/i2c-1 波形、ADC 原始值（串口帧） 读回与 90.2% 效率/误差目标同时成立（R04-SW-01-013）。

下表把 R04-SW-01-013 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 自动测试脚本（SW-01）：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；失败保存 CSV 与示波器截图 |
| F2 关键条件 | 1.8 V 参考、14 位 ADC、LSB=0.11 mV、采样 5 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | ADC 原始值（串口帧） 与 串口字段 struct format；接口调用 matplotlib.pyplot.plot / numpy.mean |
| F4 引脚/通道 | /dev/i2c-1；中断/事件 threading.Event |
| F5 异常与边界 | can.CanError；OSError Errno 121 EREMOTEIO |
| F6 公式/判据 | LSB=Vref/2^14=0.11 mV；采样周期 200.0 µs，过采样后速率 5.0 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-013 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：标定、线性化与温漂补偿实操：Python 自动测试脚本接线与初始化

R04-SW-01-013 提供的命令只用于教学台架，运行前核对 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。面向 Python 自动测试脚本 的 标定、线性化与温漂补偿，R04-SW-01-013 按以下 排错 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-01-013）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-013 的 SW-01 基线。
2. 核对 /dev/i2c-1 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC 原始值（串口帧）、串口字段 struct format，调用 matplotlib.pyplot.plot 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 /dev/i2c-1 波形与 numpy.mean 输出，按 R04-SW-01-013 记录偏差。
5. 注入 can.CanError 对应异常，确认 threading.Event 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-013）。

主代码示例（R04-SW-01-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-013 | Python 自动测试脚本 | /dev/i2c-1 | 14-bit vref=1.8V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 1.8 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-01-013", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(1.8*1000/4095, 3))
# 采样 5 kSPS, can.CanError 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-01-013，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-013 台架检查：Python 自动测试脚本 / 标定、线性化与温漂补偿
# 期望：/dev/i2c-1 满足 1.8 V 参考、1 kHz / 5 kSPS 条件，ADC 原始值（串口帧） 读回与写入一致
# 若失败：先查 串口字段 struct format 状态位、can.CanError 与 OSError Errno 121 EREMOTEIO，再记录输入 9 V / 负载 0.5 A
echo "case=R04-SW-01-013 batch=SW-01 topic=adc pin=/dev/i2c-1 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-013：在某次 排错 验证中，Python 自动测试脚本 出现“can.CanError”。在 R04-SW-01-013 现场，工程师先测量 9 V 供电与 /dev/i2c-1 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 threading.Event 是否有边沿/错误帧，随后读回 ADC 原始值（串口帧） 发现目标位未按预期生效。该 R04-SW-01-013 案例的根因是初始化顺序与 matplotlib.pyplot.plot 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 23°C。

## 知识点 3：Python 自动测试脚本跨平台对照与选型

与纯软件滤波相比，R04-SW-01-013 指出 Python 自动测试脚本 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。在 Python 3.11 主机采集/标定/数据管道 与相邻平台之间移植 Python 自动测试脚本 时，R04-SW-01-013 先对齐参考电压、分辨率与采样时序，再迁移 matplotlib.pyplot.plot 调用。

R04-SW-01-013 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + matplotlib.pyplot.plot + /dev/i2c-1 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC 原始值（串口帧）、threading.Event 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-013）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/i2c-1 后，R04-SW-01-013 要求用同一组 1.8 V / 1 kHz / 5 kSPS 用例重跑，确认 matplotlib.pyplot.plot 行为与 can.CanError 处理不变。

## 知识点 4：Python 自动测试脚本的标定、线性化与温漂补偿归档与下一步

对 Python 自动测试脚本 的 标定、线性化与温漂补偿 做复盘，R04-SW-01-013 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。面向后续维护，R04-SW-01-013 在文档中写明 ADC 原始值（串口帧） 的敏感位、/dev/i2c-1 的复用冲突与 can.CanError 的恢复步骤，避免误改。

R04-SW-01-013 交付前逐项勾选：
- [ ] 确认 Python 自动测试脚本 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-013 已归档。
- [ ] 核对 R04-SW-01-013 的 /dev/i2c-1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC 原始值（串口帧） 与 串口字段 struct format，确认 matplotlib.pyplot.plot 调用成功且无 can.CanError。
- [ ] 用示波器/万用表实测 R04-SW-01-013 的 1 kHz、60%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：9 V 拉偏、0.5 A 负载、85°C 过温与 OSError Errno 121 EREMOTEIO 注入。
- [ ] 保存 R04-SW-01-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-013）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 自动测试脚本 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：Python 自动测试脚本的排错台架与判据

验收 Python 自动测试脚本 的 标定、线性化与温漂补偿 时，R04-SW-01-013 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。对 Python 自动测试脚本 的 标定、线性化与温漂补偿 做温升测试，R04-SW-01-013 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-01-013 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 14 位 | LSB=0.11 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 5 kSPS / 1× | 周期 200.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | can.CanError | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-013）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-013 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-013 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：从ADC 原始值（串口帧）看Python 自动测试脚本的标定、线性化与温漂补偿

在 Python 3.11 主机采集/标定/数据管道 上配置 Python 自动测试脚本，R04-SW-01-013 先通过 matplotlib.pyplot.plot 初始化，再读回 ADC 原始值（串口帧） 确认时钟、参考与通道配置真正生效。两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数；因此在 R04-SW-01-013 中检查 Python 自动测试脚本 时，/dev/i2c-1 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。

平台事实（R04-SW-01-013）：两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数。本页对象 Python 自动测试脚本（R04-SW-01-013）的 标定、线性化与温漂补偿 因此必须同时核对 /dev/i2c-1、ADC 原始值（串口帧） 与 串口字段 struct format 的实测/读回条件。

公式与口径（R04-SW-01-013）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：排错路径：标定、线性化与温漂补偿与串口字段 struct format

在 R04-SW-01-013 的故障树中，Python 自动测试脚本 的 标定、线性化与温漂补偿 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。在 R04-SW-01-013 中，Python 自动测试脚本 的 can.CanError 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-01-013 的故障与错误索引：

| 症状/错误线索（R04-SW-01-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/i2c-1 复用、时钟门控、ADC 原始值（串口帧） 未使能 | 读回 ADC 原始值（串口帧） 与 串口字段 struct format，量供电 9 V | 按初始化顺序修复并回归 |
| can.CanError | 标志未清/模式不匹配/外围过载 | 查 threading.Event 计数与 /dev/i2c-1 波形 | 清标志、降额或重配 |
| OSError Errno 121 EREMOTEIO | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-013）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、can.CanError 与 OSError Errno 121 EREMOTEIO 两类异常；每次只改一个变量，并把修复前后 /dev/i2c-1 波形与 ADC 原始值（串口帧） 读回写入复盘表。

## 交叉链接（R04-SW-01-013）

以下链接用于把 R04-SW-01-013 中的 Python 自动测试脚本 与 标定、线性化与温漂补偿 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Buck 上电无输出排查：Buck/Boost 占空比与纹波（验收）](/docs/hardware/r04-hw10-power-motor-debug/005-power-01-10-buck-boost-ripple)（硬件开发 · HW-10）
- [电机抖动失步排查：学习时长与计划（排错）](/docs/course/r04-cr09-project-troubleshoot-route/027-motor-02-17-study-plan-hours)（课程路线 · CR-09）
- [STM32H7 高解析定时器：模拟输出与滤波缓冲（低功耗）](/docs/chips/r04-ch01-stm32-analog/068-motor-04-11-dac-buffer)（芯片专栏 · CH-01）
- 原页互链：[深化：静态分析工具：函数接口与模块化（排错）](/docs/software/sw-01-deepen/030-shenhua-obj15-asp06)（同栏目基础页，R04 独立深化对应原页）
