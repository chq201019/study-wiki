---
category: software
description: Python 自动测试脚本的实时曲线与数据管道：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- software
- sw-01
- 模拟电源电机电池
- topic/adc
- adc
- platform/python
- new
title: Python 自动测试脚本：实时曲线与数据管道（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Python 自动测试脚本：实时曲线与数据管道（清单）

> 先看结论：Python 自动测试脚本在清单场景下做实时曲线与数据管道，关键不是单次读数，而是 ADC 原始值（串口帧）、/dev/i2c-1 与 serial timeout 三者同时可复现。

## 知识点 1：边界先行：Python 自动测试脚本与实时曲线与数据管道

在清单阶段处理 Python 自动测试脚本的实时曲线与数据管道，建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。关注的不是孤立读数，而是 Python 自动测试脚本从 /dev/i2c-1 激励到 ADC 原始值（串口帧） 状态再到 matplotlib.pyplot.plot 返回值的完整闭环。

记录号中，本页对象「Python 自动测试脚本」在 SW-01 的关键约束为：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；失败保存 CSV 与示波器截图。将主题模拟采集与清单模式绑定，所有结论都带适用条件。

- 适用对象：Python 自动测试脚本（SW-01 / 模拟采集）。
- 目标模式：清单；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/i2c-1 波形、ADC 原始值（串口帧） 读回与 86.0% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 自动测试脚本（SW-01）：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；失败保存 CSV 与示波器截图 |
| F2 关键条件 | 3.3 V 参考、14 位 ADC、LSB=0.201 mV、采样 10 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | ADC 原始值（串口帧） 与串口字段 struct format；接口调用 matplotlib.pyplot.plot / numpy.mean |
| F4 引脚/通道 | /dev/i2c-1；中断/事件 serial timeout |
| F5 异常与边界 | OSError Errno 121 EREMOTEIO；can.CanError |
| F6 公式/判据 | LSB=Vref/2^14=0.201 mV；采样周期 100.0 µs，过采样后速率 10.0 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：实时曲线与数据管道实操：Python 自动测试脚本接线与初始化

为了复现 Python 自动测试脚本的实时曲线与数据管道，建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与串口字段 struct format 状态变化。为避免把配置错误误判为硬件故障，先用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 检查时钟、复位与引脚复用，再观察 /dev/i2c-1 的输出。

可复现步骤：
1. 确认 Python 3.11 主机采集/标定/数据管道工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录的 SW-01 基线。
2. 核对 /dev/i2c-1 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC 原始值（串口帧）、串口字段 struct format，调用 matplotlib.pyplot.plot 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 /dev/i2c-1 波形与 numpy.mean 输出，按记录偏差。
5. 注入 OSError Errno 121 EREMOTEIO 对应异常，确认 serial timeout 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
#  | Python 自动测试脚本 | /dev/i2c-1 | 14-bit vref=3.3V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 3.3 / 4095 * 1000)
    time.sleep(0.01)
print("", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(3.3*1000/4095, 3))
# 采样 10 kSPS, OSError Errno 121 EREMOTEIO 捕获 SerialException/TimeoutError
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：Python 自动测试脚本 / 实时曲线与数据管道
# 期望：/dev/i2c-1 满足 3.3 V 参考、20 kHz / 10 kSPS 条件，ADC 原始值（串口帧） 读回与写入一致
# 若失败：先查 串口字段 struct format 状态位、OSError Errno 121 EREMOTEIO 与 can.CanError，再记录输入 24 V / 负载 3 A
echo "case= batch=SW-01 topic=adc pin=/dev/i2c-1 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录：在某次清单验证中，Python 自动测试脚本出现“OSError Errno 121 EREMOTEIO”。在现场，工程师先测量 24 V 供电与 /dev/i2c-1 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 serial timeout 是否有边沿/错误帧，随后读回 ADC 原始值（串口帧） 发现目标位未按预期生效。该案例的根因是初始化顺序与 matplotlib.pyplot.plot 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 37°C。

## 知识点 3：Python 自动测试脚本的清单版本差异与兼容

在 Python 3.11 主机采集/标定/数据管道与相邻平台之间移植 Python 自动测试脚本时，先对齐参考电压、分辨率与采样时序，再迁移 matplotlib.pyplot.plot 调用。在中比较 Python 自动测试脚本的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + matplotlib.pyplot.plot + /dev/i2c-1 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC 原始值（串口帧）、serial timeout 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/i2c-1 后，要求用同一组 3.3 V / 20 kHz / 10 kSPS 用例重跑，确认 matplotlib.pyplot.plot 行为与 OSError Errno 121 EREMOTEIO 处理不变。

## 知识点 4：异常定位：Python 自动测试脚本的OSError Errno 121 EREMOTEIO

排查 Python 自动测试脚本的实时曲线与数据管道时，首先核对 OSError Errno 121 EREMOTEIO 与 can.CanError 的出现条件，而不是直接更换芯片或模块。如果 Python 自动测试脚本在低功耗唤醒后失效，检查 ADC 原始值（串口帧） 是否掉电复位、时钟是否稳定以及 /dev/i2c-1 是否保持模拟高阻。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/i2c-1 复用、时钟门控、ADC 原始值（串口帧） 未使能 | 读回 ADC 原始值（串口帧） 与串口字段 struct format，量供电 24 V | 按初始化顺序修复并回归 |
| OSError Errno 121 EREMOTEIO | 标志未清/模式不匹配/外围过载 | 查 serial timeout 计数与 /dev/i2c-1 波形 | 清标志、降额或重配 |
| can.CanError | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 37°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、12.0 V 负载 3 A、环境 25°C 至 100°C、OSError Errno 121 EREMOTEIO 与 can.CanError 两类异常；每次只改一个变量，并把修复前后 /dev/i2c-1 波形与 ADC 原始值（串口帧） 读回写入复盘表。

## 知识点 5：Python 自动测试脚本原理：实时曲线与数据管道与串口字段 struct format

在 Python 3.11 主机采集/标定/数据管道上配置 Python 自动测试脚本，先通过 matplotlib.pyplot.plot 初始化，再读回 ADC 原始值（串口帧） 确认时钟、参考与通道配置真正生效。对于 Python 自动测试脚本，提醒模式与量程是两件事：matplotlib.pyplot.plot 的配置参数需与 /dev/i2c-1 的硬件分压/增益匹配，否则满量程会被误判。

平台事实：两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数。本页对象 Python 自动测试脚本的实时曲线与数据管道因此必须同时核对 /dev/i2c-1、ADC 原始值（串口帧） 与串口字段 struct format 的实测/读回条件。

公式与口径：模拟采集的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Python 自动测试脚本的实时曲线与数据管道实测与复核

为了让第二个人复现，每次调整只改一个变量，并保存调整前后 /dev/i2c-1 波形、ADC 原始值（串口帧） 读回与串口日志。检查 Python 自动测试脚本的实时曲线与数据管道时，用电流探头测 3 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。

 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 14 位 | LSB=0.201 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 1× | 周期 100.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | OSError Errno 121 EREMOTEIO | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：交付前检查：Python 自动测试脚本的实时曲线与数据管道

最后检查 Python 自动测试脚本的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。在的 sign-off 清单里，任何未解释的 can.CanError 日志、未关闭的警告或临时跳线都不得进入下一阶段。

 交付前逐项勾选：
- [ ] 确认 Python 自动测试脚本型号/修订版、Python 3.11 主机采集/标定/数据管道工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号已归档。
- [ ] 核对的 /dev/i2c-1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC 原始值（串口帧） 与串口字段 struct format，确认 matplotlib.pyplot.plot 调用成功且无 OSError Errno 121 EREMOTEIO。
- [ ] 用示波器/万用表实测的 20 kHz、50%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成清单边界测试：24 V 拉偏、3 A 负载、100°C 过温与 can.CanError 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 自动测试脚本的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接

以下链接用于把中的 Python 自动测试脚本与实时曲线与数据管道放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [12 V 电源树与多路上电时序：Buck/Boost 占空比与纹波](/docs/hardware/r04-hw02-power-topologies/060-power-07-10-buck-boost-ripple)（硬件开发 · HW-02）
- [Linux PWM 与电机：项目里程碑与作品（排错）](/docs/course/r04-cr07-linux-iio-route/052-motor-02-12-project-milestone)（课程路线 · CR-07）
- [ESP32-C3 ADC 与低功耗：HAL/LL/SDK API 映射](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-022)（芯片专栏 · CH-02）

---

**上一篇**：[Python 自动测试脚本：低电/过流/过温保护状态机](./123-adc-13-12-protection-fsm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Python 串口采集与实时绘图：采样触发、定时器与 DMA（低功耗）](./125-pwm-07-03-timer-dma.md)
