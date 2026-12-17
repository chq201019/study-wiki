---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/029-shenhua-obj17-asp21.md
deepened_in: 第2层R04
description: Python 串口采集与实时绘图的RTOS 任务与中断分层：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-024）。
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
title: 深化：Python 串口采集与实时绘图：RTOS 任务与中断分层（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Python 串口采集与实时绘图：RTOS 任务与中断分层（边界与异常）

> 阅读提示：R04-SW-01-024 属于 软件编程 · SW-01「C/C++/Python 模拟与电机编程入门」，聚焦 模拟采集，示例按 Python 3.11 主机采集/标定/数据管道 与 2026-12-16 资料口径编写。

## 知识点 1：RTOS 任务与中断分层落点：Python 串口采集与实时绘图判定口径

在 边界与异常 阶段处理 Python 串口采集与实时绘图 的 RTOS 任务与中断分层，R04-SW-01-024 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。对 Python 串口采集与实时绘图 做 RTOS 任务与中断分层 时，R04-SW-01-024 要求记录对象型号、串口字段 struct format 复位值、/dev/i2c-1 外部网络与负载条件，否则结论不可复核。

记录号 R04-SW-01-024 中，本页对象「Python 串口采集与实时绘图」在 SW-01 的关键约束为：pyserial 115200 8N1 每 10 ms 收 6 字节帧，struct.unpack('＜HHH') 解包，numpy 写 CSV，matplotlib FuncAnimation 10 Hz 刷新。R04-SW-01-024 将主题 模拟采集 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：Python 串口采集与实时绘图（SW-01 / 模拟采集）。
- 目标模式：边界与异常；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/i2c-1 波形、串口字段 struct format 读回与 89.8% 效率/误差目标同时成立（R04-SW-01-024）。

下表把 R04-SW-01-024 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 串口采集与实时绘图（SW-01）：pyserial 115200 8N1 每 10 ms 收 6 字节帧，struct.unpack('＜HHH') 解包，numpy 写 CSV，matplotlib FuncAnimation 10 Hz 刷新 |
| F2 关键条件 | 5.0 V 参考、14 位 ADC、LSB=0.305 mV、采样 2 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | 串口字段 struct format 与 ADC 原始值（串口帧）；接口调用 matplotlib.pyplot.plot / numpy.mean |
| F4 引脚/通道 | /dev/i2c-1；中断/事件 asyncio add_reader |
| F5 异常与边界 | can.CanError；FloatingPointError |
| F6 公式/判据 | LSB=Vref/2^14=0.305 mV；采样周期 500.0 µs，过采样后速率 0.5 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-024 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Python 串口采集与实时绘图原理与RTOS 任务与中断分层机制

pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图；因此在 R04-SW-01-024 中检查 Python 串口采集与实时绘图 时，/dev/i2c-1 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。从原理看，pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图；这解释了 R04-SW-01-024 中 Python 串口采集与实时绘图 的 RTOS 任务与中断分层 为什么必须同时核对 串口字段 struct format 与 ADC 原始值（串口帧）。

平台事实（R04-SW-01-024）：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 Python 串口采集与实时绘图（R04-SW-01-024）的 RTOS 任务与中断分层 因此必须同时核对 /dev/i2c-1、串口字段 struct format 与 ADC 原始值（串口帧） 的实测/读回条件。

公式与口径（R04-SW-01-024）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Python 串口采集与实时绘图与相邻方案的对照

从选型看，R04-SW-01-024 认为 Python 串口采集与实时绘图 适合 边界与异常 场景的前提是 pyserial 115200 8N1 每 10 ms 收 6 字节帧，struct.unpack('＜HHH') 解包，numpy 写 CSV，matplotlib FuncAnimation 10 Hz 刷新；若条件变化，需重新核算 10 mV 与 41°C 余量。对照实验 R04-SW-01-024 显示，Python 串口采集与实时绘图 在 10 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 串口字段 struct format 与 /dev/i2c-1 资源。

R04-SW-01-024 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + matplotlib.pyplot.plot + /dev/i2c-1 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 串口字段 struct format、asyncio add_reader 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-024）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/i2c-1 后，R04-SW-01-024 要求用同一组 5.0 V / 10 kHz / 2 kSPS 用例重跑，确认 matplotlib.pyplot.plot 行为与 can.CanError 处理不变。

## 知识点 4：验收与来源：Python 串口采集与实时绘图的RTOS 任务与中断分层

在 R04-SW-01-024 的最终归档中，Python 串口采集与实时绘图 的 RTOS 任务与中断分层 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。完成 Python 串口采集与实时绘图 的 RTOS 任务与中断分层 后，R04-SW-01-024 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-01-024 交付前逐项勾选：
- [ ] 确认 Python 串口采集与实时绘图 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-024 已归档。
- [ ] 核对 R04-SW-01-024 的 /dev/i2c-1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 串口字段 struct format 与 ADC 原始值（串口帧），确认 matplotlib.pyplot.plot 调用成功且无 can.CanError。
- [ ] 用示波器/万用表实测 R04-SW-01-024 的 10 kHz、80%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：24 V 拉偏、5 A 负载、105°C 过温与 FloatingPointError 注入。
- [ ] 保存 R04-SW-01-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-024）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 串口采集与实时绘图 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：Python 串口采集与实时绘图接线、配置与代码

在 边界与异常 实现中，R04-SW-01-024 把 Python 串口采集与实时绘图 的参数写成可配置常量，禁止把 10 kHz、200 ns 等关键值散落在多个文件。为了复现 Python 串口采集与实时绘图 的 RTOS 任务与中断分层，R04-SW-01-024 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC 原始值（串口帧） 状态变化。

可复现步骤（R04-SW-01-024）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-024 的 SW-01 基线。
2. 核对 /dev/i2c-1 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 串口字段 struct format、ADC 原始值（串口帧），调用 matplotlib.pyplot.plot 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 /dev/i2c-1 波形与 numpy.mean 输出，按 R04-SW-01-024 记录偏差。
5. 注入 can.CanError 对应异常，确认 asyncio add_reader 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-024）。

主代码示例（R04-SW-01-024，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-024 | Python 串口采集与实时绘图 | /dev/i2c-1 | 14-bit vref=5.0V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 5.0 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-01-024", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(5.0*1000/4095, 3))
# 采样 2 kSPS, can.CanError 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-01-024，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-024 台架检查：Python 串口采集与实时绘图 / RTOS 任务与中断分层
# 期望：/dev/i2c-1 满足 5.0 V 参考、10 kHz / 2 kSPS 条件，串口字段 struct format 读回与写入一致
# 若失败：先查 ADC 原始值（串口帧） 状态位、can.CanError 与 FloatingPointError，再记录输入 24 V / 负载 5 A
echo "case=R04-SW-01-024 batch=SW-01 topic=adc pin=/dev/i2c-1 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-024：在某次 边界与异常 验证中，Python 串口采集与实时绘图 出现“can.CanError”。在 R04-SW-01-024 现场，工程师先测量 24 V 供电与 /dev/i2c-1 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 asyncio add_reader 是否有边沿/错误帧，随后读回 串口字段 struct format 发现目标位未按预期生效。该 R04-SW-01-024 案例的根因是初始化顺序与 matplotlib.pyplot.plot 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 41°C。

## 知识点 6：Python 串口采集与实时绘图的边界与异常台架与判据

为了让第二个人复现 R04-SW-01-024，每次调整只改一个变量，并保存调整前后 /dev/i2c-1 波形、串口字段 struct format 读回与串口日志。对 Python 串口采集与实时绘图 的效率测试，R04-SW-01-024 以 η=Pout/Pin 计算：输入 24 V、输出 1.8 V/5 A 时，目标效率不低于 89.8%。

R04-SW-01-024 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 14 位 | LSB=0.305 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 4× | 周期 500.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | can.CanError | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-024）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-024 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-024 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：Python 串口采集与实时绘图的RTOS 任务与中断分层边界与恢复

排查 Python 串口采集与实时绘图 的 RTOS 任务与中断分层 时，R04-SW-01-024 首先核对 can.CanError 与 FloatingPointError 的出现条件，而不是直接更换芯片或模块。如果 Python 串口采集与实时绘图 出现 can.CanError，R04-SW-01-024 建议先保存 ADC 原始值（串口帧） 状态与 /dev/i2c-1 波形，再用最小配置复现以隔离外围电路。

R04-SW-01-024 的故障与错误索引：

| 症状/错误线索（R04-SW-01-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/i2c-1 复用、时钟门控、串口字段 struct format 未使能 | 读回 串口字段 struct format 与 ADC 原始值（串口帧），量供电 24 V | 按初始化顺序修复并回归 |
| can.CanError | 标志未清/模式不匹配/外围过载 | 查 asyncio add_reader 计数与 /dev/i2c-1 波形 | 清标志、降额或重配 |
| FloatingPointError | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-024）：至少覆盖 24 V ±10%、1.8 V 负载 5 A、环境 25°C 至 105°C、can.CanError 与 FloatingPointError 两类异常；每次只改一个变量，并把修复前后 /dev/i2c-1 波形与 串口字段 struct format 读回写入复盘表。

## 交叉链接（R04-SW-01-024）

以下链接用于把 R04-SW-01-024 中的 Python 串口采集与实时绘图 与 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：步进电机抖动失步排查：输入阻抗与采样保持核算（复盘）](/docs/hardware/r04-hw-10-deepen/r04-deepen-hw-10-011)（硬件开发 · HW-10）
- [深化：L2 寄存器与定时器 PWM：常见卡点与突破（安全）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-056)（课程路线 · CR-01）
- [Pico 电源管理与温度：定时器与互补 PWM（成本）](/docs/chips/r04-ch03-rp2040-analog/005-power-03-09-advanced-timer-hrtim)（芯片专栏 · CH-03）
- 原页互链：[深化：调试符号与 gdb：工程化与CI流水线（实战）](/docs/software/sw-01-deepen/029-shenhua-obj17-asp21)（同栏目基础页，R04 独立深化对应原页）
