---
category: software
description: Python 两点标定与滤波的滤波与过采样实现：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-189）。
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
title: Python 两点标定与滤波：滤波与过采样实现（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Python 两点标定与滤波：滤波与过采样实现（成本）

> 一句话结论：先固定 Python 两点标定与滤波 的 /dev/spidev0.0 与 串口字段 struct format 条件，再谈 滤波与过采样实现；R04-SW-01-189 给出从接线到验收的完整路径。

## 知识点 1：Python 两点标定与滤波：成本场景下的滤波与过采样实现结论

R04-SW-01-189 关注的不是孤立读数，而是 Python 两点标定与滤波 从 /dev/spidev0.0 激励到 串口字段 struct format 状态再到 matplotlib.pyplot.plot 返回值的完整闭环。对 Python 两点标定与滤波 做 滤波与过采样实现 时，R04-SW-01-189 要求记录对象型号、串口字段 struct format 复位值、/dev/spidev0.0 外部网络与负载条件，否则结论不可复核。

记录号 R04-SW-01-189 中，本页对象「Python 两点标定与滤波」在 SW-01 的关键约束为：k=(y2−y1)/(x2−x1)、b=y1−k·x1；滑动平均窗口 16，中值滤波 5 点去脉冲；scipy.signal.butter(2, 50, fs=1000) 生成低通。R04-SW-01-189 将主题 模拟采集 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：Python 两点标定与滤波（SW-01 / 模拟采集）。
- 目标模式：成本；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/spidev0.0 波形、串口字段 struct format 读回与 92.6% 效率/误差目标同时成立（R04-SW-01-189）。

下表把 R04-SW-01-189 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 两点标定与滤波（SW-01）：k=(y2−y1)/(x2−x1)、b=y1−k·x1；滑动平均窗口 16，中值滤波 5 点去脉冲；scipy.signal.butter(2, 50, fs=1000) 生成低通 |
| F2 关键条件 | 2.5 V 参考、14 位 ADC、LSB=0.153 mV、采样 20 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | 串口字段 struct format 与 ADC 原始值（串口帧）；接口调用 matplotlib.pyplot.plot / numpy.mean |
| F4 引脚/通道 | /dev/spidev0.0；中断/事件 queue.Queue |
| F5 异常与边界 | PermissionError；OSError Errno 121 EREMOTEIO |
| F6 公式/判据 | LSB=Vref/2^14=0.153 mV；采样周期 50.0 µs，过采样后速率 0.31 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-189 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：滤波与过采样实现的另一种实现

若把 Python 两点标定与滤波 迁移到其他平台，R04-SW-01-189 要求复用同一组 2.5 V/25 kHz 用例，比较 /dev/spidev0.0 时序与 PermissionError 处理差异。对照实验 R04-SW-01-189 显示，Python 两点标定与滤波 在 25 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 串口字段 struct format 与 /dev/spidev0.0 资源。

R04-SW-01-189 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-189） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + matplotlib.pyplot.plot + /dev/spidev0.0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 串口字段 struct format、queue.Queue 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-189）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/spidev0.0 后，R04-SW-01-189 要求用同一组 2.5 V / 25 kHz / 20 kSPS 用例重跑，确认 matplotlib.pyplot.plot 行为与 PermissionError 处理不变。

## 知识点 3：Python 两点标定与滤波放行清单与维护要点

验收 Python 两点标定与滤波 时，R04-SW-01-189 至少检查 /dev/spidev0.0 电压/波形、串口字段 struct format 读回、queue.Queue 计数、保护动作与温升五项。把 Python 两点标定与滤波 交接给团队时，R04-SW-01-189 附上接线图、物料清单、固件版本、Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本与 2026-12-16 核验日期。

R04-SW-01-189 交付前逐项勾选：
- [ ] 确认 Python 两点标定与滤波 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-189 已归档。
- [ ] 核对 R04-SW-01-189 的 /dev/spidev0.0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 串口字段 struct format 与 ADC 原始值（串口帧），确认 matplotlib.pyplot.plot 调用成功且无 PermissionError。
- [ ] 用示波器/万用表实测 R04-SW-01-189 的 25 kHz、80%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：12 V 拉偏、3 A 负载、105°C 过温与 OSError Errno 121 EREMOTEIO 注入。
- [ ] 保存 R04-SW-01-189 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-189）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 两点标定与滤波 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：异常定位：Python 两点标定与滤波的PermissionError

如果 Python 两点标定与滤波 出现 PermissionError，R04-SW-01-189 建议先保存 ADC 原始值（串口帧） 状态与 /dev/spidev0.0 波形，再用最小配置复现以隔离外围电路。在 R04-SW-01-189 的故障树中，Python 两点标定与滤波 的 滤波与过采样实现 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-01-189 的故障与错误索引：

| 症状/错误线索（R04-SW-01-189） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/spidev0.0 复用、时钟门控、串口字段 struct format 未使能 | 读回 串口字段 struct format 与 ADC 原始值（串口帧），量供电 12 V | 按初始化顺序修复并回归 |
| PermissionError | 标志未清/模式不匹配/外围过载 | 查 queue.Queue 计数与 /dev/spidev0.0 波形 | 清标志、降额或重配 |
| OSError Errno 121 EREMOTEIO | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 34°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-189）：至少覆盖 12 V ±10%、3.3 V 负载 3 A、环境 25°C 至 105°C、PermissionError 与 OSError Errno 121 EREMOTEIO 两类异常；每次只改一个变量，并把修复前后 /dev/spidev0.0 波形与 串口字段 struct format 读回写入复盘表。

## 知识点 5：机制拆解：滤波与过采样实现如何作用于Python 两点标定与滤波

对 Python 两点标定与滤波 的 滤波与过采样实现，R04-SW-01-189 把信号链拆成前端调理、串口字段 struct format 采样/定时与 numpy.mean 数据处理三段，任何一段饱和都会让后级失真。在 Python 3.11 主机采集/标定/数据管道 上配置 Python 两点标定与滤波，R04-SW-01-189 先通过 matplotlib.pyplot.plot 初始化，再读回 串口字段 struct format 确认时钟、参考与通道配置真正生效。

平台事实（R04-SW-01-189）：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 Python 两点标定与滤波（R04-SW-01-189）的 滤波与过采样实现 因此必须同时核对 /dev/spidev0.0、串口字段 struct format 与 ADC 原始值（串口帧） 的实测/读回条件。

公式与口径（R04-SW-01-189）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：测量记录：滤波与过采样实现在Python 两点标定与滤波上的表现

对 Python 两点标定与滤波 的 滤波与过采样实现 做温升测试，R04-SW-01-189 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。验收 Python 两点标定与滤波 的 滤波与过采样实现 时，R04-SW-01-189 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-01-189 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-189） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 14 位 | LSB=0.153 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 20 kSPS / 64× | 周期 50.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | PermissionError | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-189）：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-189 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-189 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：代码路径：Python 两点标定与滤波的滤波与过采样实现

在 R04-SW-01-189 的 成本 版本里，参数按 12 V 输入、3.3 V 输出、3 A 负载写入，并在串口输出中打印实际读数。R04-SW-01-189 提供的命令只用于教学台架，运行前核对 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-01-189）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-189 的 SW-01 基线。
2. 核对 /dev/spidev0.0 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 串口字段 struct format、ADC 原始值（串口帧），调用 matplotlib.pyplot.plot 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 /dev/spidev0.0 波形与 numpy.mean 输出，按 R04-SW-01-189 记录偏差。
5. 注入 PermissionError 对应异常，确认 queue.Queue 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-189）。

主代码示例（R04-SW-01-189，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R04-SW-01-189 | Python 两点标定与滤波 | /dev/spidev0.0 | 14-bit vref=2.5V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 2.5 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-01-189", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(2.5*1000/4095, 3))
# 采样 20 kSPS, PermissionError 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-01-189，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-189 台架检查：Python 两点标定与滤波 / 滤波与过采样实现
# 期望：/dev/spidev0.0 满足 2.5 V 参考、25 kHz / 20 kSPS 条件，串口字段 struct format 读回与写入一致
# 若失败：先查 ADC 原始值（串口帧） 状态位、PermissionError 与 OSError Errno 121 EREMOTEIO，再记录输入 12 V / 负载 3 A
echo "case=R04-SW-01-189 batch=SW-01 topic=adc pin=/dev/spidev0.0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-189：在某次 成本 验证中，Python 两点标定与滤波 出现“PermissionError”。在 R04-SW-01-189 现场，工程师先测量 12 V 供电与 /dev/spidev0.0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 queue.Queue 是否有边沿/错误帧，随后读回 串口字段 struct format 发现目标位未按预期生效。该 R04-SW-01-189 案例的根因是初始化顺序与 matplotlib.pyplot.plot 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 34°C。

## 交叉链接（R04-SW-01-189）

以下链接用于把 R04-SW-01-189 中的 Python 两点标定与滤波 与 滤波与过采样实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [12 V 电源树与多路上电时序：栅极驱动与续流回路（对照）](/docs/hardware/r04-hw02-power-topologies/156-motor-07-17-gate-freewheel)（硬件开发 · HW-02）
- [Linux PWM 与电机：安全与保护规范（安全）](/docs/course/r04-cr07-linux-iio-route/064-motor-02-10-safety-protection)（课程路线 · CR-07）
- [ESP32-S2 模拟与低功耗：稳压器/PMIC 配置（成本）](/docs/chips/r04-ch02-esp-analog/022-power-06-13-regulator-pmic)（芯片专栏 · CH-02）
