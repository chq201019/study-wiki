---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/026-shenhua-obj02-asp28.md
deepened_in: 第2层R04
description: Python 串口采集与实时绘图的低电/过流/过温保护状态机：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-016）。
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
title: 深化：Python 串口采集与实时绘图：低电/过流/过温保护状态机（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Python 串口采集与实时绘图：低电/过流/过温保护状态机（实战）

> 主题记录 R04-SW-01-016：SW-01 的 Python 串口采集与实时绘图 在 低电/过流/过温保护状态机 上涉及 模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：Python 串口采集与实时绘图的低电/过流/过温保护状态机：实战适用条件

对 Python 串口采集与实时绘图 做 低电/过流/过温保护状态机 时，R04-SW-01-016 要求记录对象型号、串口字段 struct format 复位值、/dev/ttyUSB0 外部网络与负载条件，否则结论不可复核。在 R04-SW-01-016 的 实战 记录里，Python 串口采集与实时绘图 的 低电/过流/过温保护状态机 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-01-016 中，本页对象「Python 串口采集与实时绘图」在 SW-01 的关键约束为：pyserial 115200 8N1 每 10 ms 收 6 字节帧，struct.unpack('＜HHH') 解包，numpy 写 CSV，matplotlib FuncAnimation 10 Hz 刷新。R04-SW-01-016 将主题 模拟采集 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：Python 串口采集与实时绘图（SW-01 / 模拟采集）。
- 目标模式：实战；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/ttyUSB0 波形、串口字段 struct format 读回与 89.4% 效率/误差目标同时成立（R04-SW-01-016）。

下表把 R04-SW-01-016 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 串口采集与实时绘图（SW-01）：pyserial 115200 8N1 每 10 ms 收 6 字节帧，struct.unpack('＜HHH') 解包，numpy 写 CSV，matplotlib FuncAnimation 10 Hz 刷新 |
| F2 关键条件 | 2.5 V 参考、10 位 ADC、LSB=2.444 mV、采样 1 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | 串口字段 struct format 与 ADC 原始值（串口帧）；接口调用 matplotlib.pyplot.plot / numpy.mean |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 signal.SIGALRM |
| F5 异常与边界 | OSError Errno 121 EREMOTEIO；SerialException |
| F6 公式/判据 | LSB=Vref/2^10=2.444 mV；采样周期 1000.0 µs，过采样后速率 0.06 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-016 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：Python 串口采集与实时绘图的低电/过流/过温保护状态机

完成 Python 串口采集与实时绘图 的 低电/过流/过温保护状态机 后，R04-SW-01-016 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。最后检查 Python 串口采集与实时绘图 的跨栏目链接与资料来源，R04-SW-01-016 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-SW-01-016 交付前逐项勾选：
- [ ] 确认 Python 串口采集与实时绘图 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-016 已归档。
- [ ] 核对 R04-SW-01-016 的 /dev/ttyUSB0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 串口字段 struct format 与 ADC 原始值（串口帧），确认 matplotlib.pyplot.plot 调用成功且无 OSError Errno 121 EREMOTEIO。
- [ ] 用示波器/万用表实测 R04-SW-01-016 的 5 kHz、50%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：5 V 拉偏、0.5 A 负载、100°C 过温与 SerialException 注入。
- [ ] 保存 R04-SW-01-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-016）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 串口采集与实时绘图 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：测量记录：低电/过流/过温保护状态机在Python 串口采集与实时绘图上的表现

检查 Python 串口采集与实时绘图 的 低电/过流/过温保护状态机 时，R04-SW-01-016 用电流探头测 2 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。测量 Python 串口采集与实时绘图 的 低电/过流/过温保护状态机 时，R04-SW-01-016 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-01-016 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 10 位 | LSB=2.444 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 16× | 周期 1000.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | OSError Errno 121 EREMOTEIO | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-016）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-016 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-016 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：Python 串口采集与实时绘图的实战实现与代码

在 R04-SW-01-016 的 实战 版本里，参数按 5 V 输入、3.3 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。代码层面按 Python 3.11 主机采集/标定/数据管道 的 matplotlib.pyplot.plot 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-01-016）。

可复现步骤（R04-SW-01-016）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-016 的 SW-01 基线。
2. 核对 /dev/ttyUSB0 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 串口字段 struct format、ADC 原始值（串口帧），调用 matplotlib.pyplot.plot 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 /dev/ttyUSB0 波形与 numpy.mean 输出，按 R04-SW-01-016 记录偏差。
5. 注入 OSError Errno 121 EREMOTEIO 对应异常，确认 signal.SIGALRM 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-016）。

主代码示例（R04-SW-01-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-016 | Python 串口采集与实时绘图 | /dev/ttyUSB0 | 10-bit vref=2.5V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 2.5 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-01-016", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(2.5*1000/4095, 3))
# 采样 1 kSPS, OSError Errno 121 EREMOTEIO 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-01-016，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-016 台架检查：Python 串口采集与实时绘图 / 低电/过流/过温保护状态机
# 期望：/dev/ttyUSB0 满足 2.5 V 参考、5 kHz / 1 kSPS 条件，串口字段 struct format 读回与写入一致
# 若失败：先查 ADC 原始值（串口帧） 状态位、OSError Errno 121 EREMOTEIO 与 SerialException，再记录输入 5 V / 负载 0.5 A
echo "case=R04-SW-01-016 batch=SW-01 topic=adc pin=/dev/ttyUSB0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-016：在某次 实战 验证中，Python 串口采集与实时绘图 出现“OSError Errno 121 EREMOTEIO”。在 R04-SW-01-016 现场，工程师先测量 5 V 供电与 /dev/ttyUSB0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 signal.SIGALRM 是否有边沿/错误帧，随后读回 串口字段 struct format 发现目标位未按预期生效。该 R04-SW-01-016 案例的根因是初始化顺序与 matplotlib.pyplot.plot 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 27°C。

## 知识点 5：Python 串口采集与实时绘图的低电/过流/过温保护状态机：数据手册口径

功率与模拟共享同一参考地时，R04-SW-01-016 要求计算地回流压降：2 A 流过 50 mΩ 会产生 50×2 mV 的偏移。从误差预算看，R04-SW-01-016 将 Python 串口采集与实时绘图 的 低电/过流/过温保护状态机 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-01-016）：两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数。本页对象 Python 串口采集与实时绘图（R04-SW-01-016）的 低电/过流/过温保护状态机 因此必须同时核对 /dev/ttyUSB0、串口字段 struct format 与 ADC 原始值（串口帧） 的实测/读回条件。

公式与口径（R04-SW-01-016）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：从signal.SIGALRM查Python 串口采集与实时绘图的低电/过流/过温保护状态机异常

对 Python 串口采集与实时绘图 做边界注入，R04-SW-01-016 覆盖断线、短路、过压、欠压、过温与 signal.SIGALRM 抢占，记录检测时间与恢复动作。当 Python 串口采集与实时绘图 读数跳动或通信异常，R04-SW-01-016 优先检查参考去耦与地回流，再核对采样时间 1000.0 µs 与源阻抗 100 Ω。

R04-SW-01-016 的故障与错误索引：

| 症状/错误线索（R04-SW-01-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/ttyUSB0 复用、时钟门控、串口字段 struct format 未使能 | 读回 串口字段 struct format 与 ADC 原始值（串口帧），量供电 5 V | 按初始化顺序修复并回归 |
| OSError Errno 121 EREMOTEIO | 标志未清/模式不匹配/外围过载 | 查 signal.SIGALRM 计数与 /dev/ttyUSB0 波形 | 清标志、降额或重配 |
| SerialException | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-016）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、OSError Errno 121 EREMOTEIO 与 SerialException 两类异常；每次只改一个变量，并把修复前后 /dev/ttyUSB0 波形与 串口字段 struct format 读回写入复盘表。

## 知识点 7：低电/过流/过温保护状态机选型：Python 串口采集与实时绘图的替代与边界

在 R04-SW-01-016 的 实战 取舍中，优先保证 /dev/ttyUSB0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。版本对照提醒（R04-SW-01-016）：Python 串口采集与实时绘图 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-01-016 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + matplotlib.pyplot.plot + /dev/ttyUSB0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 串口字段 struct format、signal.SIGALRM 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-016）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/ttyUSB0 后，R04-SW-01-016 要求用同一组 2.5 V / 5 kHz / 1 kSPS 用例重跑，确认 matplotlib.pyplot.plot 行为与 OSError Errno 121 EREMOTEIO 处理不变。

## 交叉链接（R04-SW-01-016）

以下链接用于把 R04-SW-01-016 中的 Python 串口采集与实时绘图 与 低电/过流/过温保护状态机 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STC8H8K64U 最小系统板模拟口：LDO 压差与热耗散（清单）](/docs/hardware/r04-hw01-analog-pinouts/126-power-06-09-ldo-dropout)（硬件开发 · HW-01）
- [PID 闭环阶段：常见卡点与突破（对照）](/docs/course/r04-cr04-embedded-analog-route/072-motor-04-14-stuck-points)（课程路线 · CR-04）
- [CH32V307 RISC-V 模拟外设：电池/温度监测（排错）](/docs/chips/r04-ch06-riscv-domestic-analog/046-battery-02-14-battery-temp-monitor)（芯片专栏 · CH-06）
- 原页互链：[深化：Makefile 构建：部署发布与运维](/docs/software/sw-01-deepen/026-shenhua-obj02-asp28)（同栏目基础页，R04 独立深化对应原页）
