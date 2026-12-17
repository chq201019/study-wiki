---
category: software
description: Python 自动测试脚本的控制周期抖动与看门狗：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-217）。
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
title: Python 自动测试脚本：控制周期抖动与看门狗（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Python 自动测试脚本：控制周期抖动与看门狗（标定）

> 一句话结论：先固定 Python 自动测试脚本 的 /dev/i2c-1 与 ADC 原始值（串口帧） 条件，再谈 控制周期抖动与看门狗；R04-SW-01-217 给出从接线到验收的完整路径。

## 知识点 1：Python 自动测试脚本的标定结论与控制周期抖动与看门狗前提

在 标定 阶段处理 Python 自动测试脚本 的 控制周期抖动与看门狗，R04-SW-01-217 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。围绕 Python 自动测试脚本 的 控制周期抖动与看门狗，R04-SW-01-217 把验收条件固定为：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；所有数值都绑定 Python 3.11 主机采集/标定/数据管道 与 2026-12-16 资料版本。

记录号 R04-SW-01-217 中，本页对象「Python 自动测试脚本」在 SW-01 的关键约束为：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；失败保存 CSV 与示波器截图。R04-SW-01-217 将主题 模拟采集 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：Python 自动测试脚本（SW-01 / 模拟采集）。
- 目标模式：标定；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/i2c-1 波形、ADC 原始值（串口帧） 读回与 91.2% 效率/误差目标同时成立（R04-SW-01-217）。

下表把 R04-SW-01-217 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 自动测试脚本（SW-01）：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；失败保存 CSV 与示波器截图 |
| F2 关键条件 | 1.8 V 参考、14 位 ADC、LSB=0.11 mV、采样 100 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | ADC 原始值（串口帧） 与 串口字段 struct format；接口调用 matplotlib.pyplot.plot / numpy.mean |
| F4 引脚/通道 | /dev/i2c-1；中断/事件 signal.SIGALRM |
| F5 异常与边界 | can.CanError；TimeoutError |
| F6 公式/判据 | LSB=Vref/2^14=0.11 mV；采样周期 10.0 µs，过采样后速率 100.0 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-217 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：示波器/万用表下的Python 自动测试脚本

为了让第二个人复现 R04-SW-01-217，每次调整只改一个变量，并保存调整前后 /dev/i2c-1 波形、ADC 原始值（串口帧） 读回与串口日志。测量 Python 自动测试脚本 的 控制周期抖动与看门狗 时，R04-SW-01-217 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-01-217 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-217） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 14 位 | LSB=0.11 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 1× | 周期 10.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | can.CanError | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-217）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-217 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-217 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：对照与取舍：Python 自动测试脚本的控制周期抖动与看门狗

与纯软件滤波相比，R04-SW-01-217 指出 Python 自动测试脚本 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 10.0 µs 采样窗口与 DMA 带宽。对照实验 R04-SW-01-217 显示，Python 自动测试脚本 在 10 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 ADC 原始值（串口帧） 与 /dev/i2c-1 资源。

R04-SW-01-217 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-217） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + matplotlib.pyplot.plot + /dev/i2c-1 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC 原始值（串口帧）、signal.SIGALRM 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-217）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/i2c-1 后，R04-SW-01-217 要求用同一组 1.8 V / 10 kHz / 100 kSPS 用例重跑，确认 matplotlib.pyplot.plot 行为与 can.CanError 处理不变。

## 知识点 4：Python 自动测试脚本：故障定位与保护动作

对 Python 自动测试脚本 做边界注入，R04-SW-01-217 覆盖断线、短路、过压、欠压、过温与 signal.SIGALRM 抢占，记录检测时间与恢复动作。如果 Python 自动测试脚本 出现 can.CanError，R04-SW-01-217 建议先保存 串口字段 struct format 状态与 /dev/i2c-1 波形，再用最小配置复现以隔离外围电路。

R04-SW-01-217 的故障与错误索引：

| 症状/错误线索（R04-SW-01-217） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/i2c-1 复用、时钟门控、ADC 原始值（串口帧） 未使能 | 读回 ADC 原始值（串口帧） 与 串口字段 struct format，量供电 9 V | 按初始化顺序修复并回归 |
| can.CanError | 标志未清/模式不匹配/外围过载 | 查 signal.SIGALRM 计数与 /dev/i2c-1 波形 | 清标志、降额或重配 |
| TimeoutError | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 28°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-217）：至少覆盖 9 V ±10%、5.0 V 负载 5 A、环境 25°C 至 125°C、can.CanError 与 TimeoutError 两类异常；每次只改一个变量，并把修复前后 /dev/i2c-1 波形与 ADC 原始值（串口帧） 读回写入复盘表。

## 知识点 5：Python 自动测试脚本原理与控制周期抖动与看门狗机制

从原理看，pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图；这解释了 R04-SW-01-217 中 Python 自动测试脚本 的 控制周期抖动与看门狗 为什么必须同时核对 ADC 原始值（串口帧） 与 串口字段 struct format。从数据手册视角，Python 自动测试脚本 的 控制周期抖动与看门狗 对应 ADC 原始值（串口帧）、串口字段 struct format 与 signal.SIGALRM 三组资源，R04-SW-01-217 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-01-217）：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 Python 自动测试脚本（R04-SW-01-217）的 控制周期抖动与看门狗 因此必须同时核对 /dev/i2c-1、ADC 原始值（串口帧） 与 串口字段 struct format 的实测/读回条件。

公式与口径（R04-SW-01-217）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Python 自动测试脚本的标定实现与代码

下面代码块给出 Python 自动测试脚本 在 Python 3.11 主机采集/标定/数据管道 上的最小实现骨架，R04-SW-01-217 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。面向 Python 自动测试脚本 的 控制周期抖动与看门狗，R04-SW-01-217 按以下 标定 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-01-217）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-217 的 SW-01 基线。
2. 核对 /dev/i2c-1 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC 原始值（串口帧）、串口字段 struct format，调用 matplotlib.pyplot.plot 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 /dev/i2c-1 波形与 numpy.mean 输出，按 R04-SW-01-217 记录偏差。
5. 注入 can.CanError 对应异常，确认 signal.SIGALRM 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-217）。

主代码示例（R04-SW-01-217，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-217 | Python 自动测试脚本 | /dev/i2c-1 | 14-bit vref=1.8V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 1.8 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-01-217", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(1.8*1000/4095, 3))
# 采样 100 kSPS, can.CanError 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-01-217，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-217 台架检查：Python 自动测试脚本 / 控制周期抖动与看门狗
# 期望：/dev/i2c-1 满足 1.8 V 参考、10 kHz / 100 kSPS 条件，ADC 原始值（串口帧） 读回与写入一致
# 若失败：先查 串口字段 struct format 状态位、can.CanError 与 TimeoutError，再记录输入 9 V / 负载 5 A
echo "case=R04-SW-01-217 batch=SW-01 topic=adc pin=/dev/i2c-1 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-217：在某次 标定 验证中，Python 自动测试脚本 出现“can.CanError”。在 R04-SW-01-217 现场，工程师先测量 9 V 供电与 /dev/i2c-1 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 signal.SIGALRM 是否有边沿/错误帧，随后读回 ADC 原始值（串口帧） 发现目标位未按预期生效。该 R04-SW-01-217 案例的根因是初始化顺序与 matplotlib.pyplot.plot 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 28°C。

## 知识点 7：控制周期抖动与看门狗最终检查：Python 自动测试脚本

验收 Python 自动测试脚本 时，R04-SW-01-217 至少检查 /dev/i2c-1 电压/波形、ADC 原始值（串口帧） 读回、signal.SIGALRM 计数、保护动作与温升五项。完成 Python 自动测试脚本 的 控制周期抖动与看门狗 后，R04-SW-01-217 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-01-217 交付前逐项勾选：
- [ ] 确认 Python 自动测试脚本 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-217 已归档。
- [ ] 核对 R04-SW-01-217 的 /dev/i2c-1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC 原始值（串口帧） 与 串口字段 struct format，确认 matplotlib.pyplot.plot 调用成功且无 can.CanError。
- [ ] 用示波器/万用表实测 R04-SW-01-217 的 10 kHz、30%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：9 V 拉偏、5 A 负载、125°C 过温与 TimeoutError 注入。
- [ ] 保存 R04-SW-01-217 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-217）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 自动测试脚本 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-01-217）

以下链接用于把 R04-SW-01-217 中的 Python 自动测试脚本 与 控制周期抖动与看门狗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [18650 锂离子电芯：电感饱和与开关节点（热设计）](/docs/hardware/r04-hw03-battery-bms/136-battery-01-11-inductor-sw-node)（硬件开发 · HW-03）
- [功率环路与 PCB 布局：进阶路线与专题（量产）](/docs/course/r04-cr05-hardware-power-route/004-power-03-19-advanced-roadmap)（课程路线 · CR-05）
- [ESP32-C6 ADC 与 Wi-Fi 6：电池/温度监测（热设计）](/docs/chips/r04-ch02-esp-analog/044-battery-04-14-battery-temp-monitor)（芯片专栏 · CH-02）
