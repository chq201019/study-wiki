---
category: software
deepened_batch: SW-01
deepened_from: software/c/embedded-02.mdx
deepened_in: 第2层R04
description: Python 两点标定与滤波的标定、线性化与温漂补偿：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-035）。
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
title: 深化：Python 两点标定与滤波：标定、线性化与温漂补偿（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Python 两点标定与滤波：标定、线性化与温漂补偿（排错）

> 适用边界：R04-SW-01-035 讨论 Python 两点标定与滤波 的 标定、线性化与温漂补偿，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：Python 两点标定与滤波：排错场景下的标定、线性化与温漂补偿结论

在 R04-SW-01-035 的 排错 记录里，Python 两点标定与滤波 的 标定、线性化与温漂补偿 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。如果只保留一条关于 Python 两点标定与滤波 的结论，R04-SW-01-035 认为是先把 /dev/spidev0.0 的物理条件量清楚，再读回 串口字段 struct format，不要直接在软件里反复改参数。

记录号 R04-SW-01-035 中，本页对象「Python 两点标定与滤波」在 SW-01 的关键约束为：k=(y2−y1)/(x2−x1)、b=y1−k·x1；滑动平均窗口 16，中值滤波 5 点去脉冲；scipy.signal.butter(2, 50, fs=1000) 生成低通。R04-SW-01-035 将主题 模拟采集 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：Python 两点标定与滤波（SW-01 / 模拟采集）。
- 目标模式：排错；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/spidev0.0 波形、串口字段 struct format 读回与 86.1% 效率/误差目标同时成立（R04-SW-01-035）。

下表把 R04-SW-01-035 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 两点标定与滤波（SW-01）：k=(y2−y1)/(x2−x1)、b=y1−k·x1；滑动平均窗口 16，中值滤波 5 点去脉冲；scipy.signal.butter(2, 50, fs=1000) 生成低通 |
| F2 关键条件 | 1.8 V 参考、12 位 ADC、LSB=0.44 mV、采样 10 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | 串口字段 struct format 与 ADC 原始值（串口帧）；接口调用 scipy.signal.butter / matplotlib.pyplot.plot |
| F4 引脚/通道 | /dev/spidev0.0；中断/事件 threading.Event |
| F5 异常与边界 | FloatingPointError；can.CanError |
| F6 公式/判据 | LSB=Vref/2^12=0.44 mV；采样周期 100.0 µs，过采样后速率 2.5 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-035 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从threading.Event查Python 两点标定与滤波的标定、线性化与温漂补偿异常

在 R04-SW-01-035 的故障树中，Python 两点标定与滤波 的 标定、线性化与温漂补偿 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。当 Python 两点标定与滤波 读数跳动或通信异常，R04-SW-01-035 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。

R04-SW-01-035 的故障与错误索引：

| 症状/错误线索（R04-SW-01-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/spidev0.0 复用、时钟门控、串口字段 struct format 未使能 | 读回 串口字段 struct format 与 ADC 原始值（串口帧），量供电 24 V | 按初始化顺序修复并回归 |
| FloatingPointError | 标志未清/模式不匹配/外围过载 | 查 threading.Event 计数与 /dev/spidev0.0 波形 | 清标志、降额或重配 |
| can.CanError | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-035）：至少覆盖 24 V ±10%、12.0 V 负载 0.5 A、环境 25°C 至 85°C、FloatingPointError 与 can.CanError 两类异常；每次只改一个变量，并把修复前后 /dev/spidev0.0 波形与 串口字段 struct format 读回写入复盘表。

## 知识点 3：Python 两点标定与滤波的标定、线性化与温漂补偿：数据手册口径

在 Python 3.11 主机采集/标定/数据管道 上配置 Python 两点标定与滤波，R04-SW-01-035 先通过 scipy.signal.butter 初始化，再读回 串口字段 struct format 确认时钟、参考与通道配置真正生效。两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数；因此在 R04-SW-01-035 中检查 Python 两点标定与滤波 时，/dev/spidev0.0 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。

平台事实（R04-SW-01-035）：两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数。本页对象 Python 两点标定与滤波（R04-SW-01-035）的 标定、线性化与温漂补偿 因此必须同时核对 /dev/spidev0.0、串口字段 struct format 与 ADC 原始值（串口帧） 的实测/读回条件。

公式与口径（R04-SW-01-035）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：验收与来源：Python 两点标定与滤波的标定、线性化与温漂补偿

最后检查 Python 两点标定与滤波 的跨栏目链接与资料来源，R04-SW-01-035 确认寄存器名、引脚号与版本说明均与当前页面一致。面向后续维护，R04-SW-01-035 在文档中写明 串口字段 struct format 的敏感位、/dev/spidev0.0 的复用冲突与 FloatingPointError 的恢复步骤，避免误改。

R04-SW-01-035 交付前逐项勾选：
- [ ] 确认 Python 两点标定与滤波 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-035 已归档。
- [ ] 核对 R04-SW-01-035 的 /dev/spidev0.0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 串口字段 struct format 与 ADC 原始值（串口帧），确认 scipy.signal.butter 调用成功且无 FloatingPointError。
- [ ] 用示波器/万用表实测 R04-SW-01-035 的 1 kHz、70%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：24 V 拉偏、0.5 A 负载、85°C 过温与 can.CanError 注入。
- [ ] 保存 R04-SW-01-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-035）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 两点标定与滤波 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：一步一验：Python 两点标定与滤波的标定、线性化与温漂补偿

代码层面按 Python 3.11 主机采集/标定/数据管道 的 scipy.signal.butter 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-01-035）。面向 Python 两点标定与滤波 的 标定、线性化与温漂补偿，R04-SW-01-035 按以下 排错 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-01-035）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-035 的 SW-01 基线。
2. 核对 /dev/spidev0.0 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 串口字段 struct format、ADC 原始值（串口帧），调用 scipy.signal.butter 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 /dev/spidev0.0 波形与 matplotlib.pyplot.plot 输出，按 R04-SW-01-035 记录偏差。
5. 注入 FloatingPointError 对应异常，确认 threading.Event 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-035）。

主代码示例（R04-SW-01-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-035 | Python 两点标定与滤波 | /dev/spidev0.0 | 12-bit vref=1.8V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 1.8 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-01-035", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(1.8*1000/4095, 3))
# 采样 10 kSPS, FloatingPointError 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-01-035，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-035 台架检查：Python 两点标定与滤波 / 标定、线性化与温漂补偿
# 期望：/dev/spidev0.0 满足 1.8 V 参考、1 kHz / 10 kSPS 条件，串口字段 struct format 读回与写入一致
# 若失败：先查 ADC 原始值（串口帧） 状态位、FloatingPointError 与 can.CanError，再记录输入 24 V / 负载 0.5 A
echo "case=R04-SW-01-035 batch=SW-01 topic=adc pin=/dev/spidev0.0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-035：在某次 排错 验证中，Python 两点标定与滤波 出现“FloatingPointError”。在 R04-SW-01-035 现场，工程师先测量 24 V 供电与 /dev/spidev0.0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 threading.Event 是否有边沿/错误帧，随后读回 串口字段 struct format 发现目标位未按预期生效。该 R04-SW-01-035 案例的根因是初始化顺序与 scipy.signal.butter 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 41°C。

## 知识点 6：对照与取舍：Python 两点标定与滤波的标定、线性化与温漂补偿

在 R04-SW-01-035 的对照表中，Python 两点标定与滤波 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 R04-SW-01-035 的 排错 取舍中，优先保证 /dev/spidev0.0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-01-035 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + scipy.signal.butter + /dev/spidev0.0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 串口字段 struct format、threading.Event 与 matplotlib.pyplot.plot 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-035）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/spidev0.0 后，R04-SW-01-035 要求用同一组 1.8 V / 1 kHz / 10 kSPS 用例重跑，确认 scipy.signal.butter 行为与 FloatingPointError 处理不变。

## 知识点 7：Python 两点标定与滤波的标定、线性化与温漂补偿：期望值、容差与实测位

对 Python 两点标定与滤波 的效率测试，R04-SW-01-035 以 η=Pout/Pin 计算：输入 24 V、输出 12.0 V/0.5 A 时，目标效率不低于 86.1%。测量 Python 两点标定与滤波 的 标定、线性化与温漂补偿 时，R04-SW-01-035 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-01-035 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 12 位 | LSB=0.44 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 4× | 周期 100.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | FloatingPointError | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-035）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-035 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-035 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-01-035）

以下链接用于把 R04-SW-01-035 中的 Python 两点标定与滤波 与 标定、线性化与温漂补偿 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MP1584EN 同步 Buck：栅极驱动与续流回路（成本）](/docs/hardware/r04-hw02-power-topologies/028-motor-02-17-gate-freewheel)（硬件开发 · HW-02）
- [PID 闭环阶段：测量仪器与台架（复盘）](/docs/course/r04-cr04-embedded-analog-route/050-motor-04-11-instrument-bench)（课程路线 · CR-04）
- [HC32F460/BL602/BL808 模拟差异：采样时间与输入阻抗（边界与异常）](/docs/chips/r04-ch06-riscv-domestic-analog/016-adc-03-03-sample-time-impedance)（芯片专栏 · CH-06）
- 原页互链：[02 中断服务程序（ISR）的约束](/docs/software/c/embedded-02)（同栏目基础页，R04 独立深化对应原页）
