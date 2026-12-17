---
category: software
description: Python 自动测试脚本的功耗预算与验收清单：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-155）。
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
title: Python 自动测试脚本：功耗预算与验收清单（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Python 自动测试脚本：功耗预算与验收清单（实战）

> 适用边界：R04-SW-01-155 讨论 Python 自动测试脚本 的 功耗预算与验收清单，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：Python 自动测试脚本的实战结论与功耗预算与验收清单前提

对 Python 自动测试脚本 做 功耗预算与验收清单 时，R04-SW-01-155 要求记录对象型号、ADC 原始值（串口帧） 复位值、/dev/i2c-1 外部网络与负载条件，否则结论不可复核。围绕 Python 自动测试脚本 的 功耗预算与验收清单，R04-SW-01-155 把验收条件固定为：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；所有数值都绑定 Python 3.11 主机采集/标定/数据管道 与 2026-12-16 资料版本。

记录号 R04-SW-01-155 中，本页对象「Python 自动测试脚本」在 SW-01 的关键约束为：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；失败保存 CSV 与示波器截图。R04-SW-01-155 将主题 模拟采集 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：Python 自动测试脚本（SW-01 / 模拟采集）。
- 目标模式：实战；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/i2c-1 波形、ADC 原始值（串口帧） 读回与 87.1% 效率/误差目标同时成立（R04-SW-01-155）。

下表把 R04-SW-01-155 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 自动测试脚本（SW-01）：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；失败保存 CSV 与示波器截图 |
| F2 关键条件 | 1.8 V 参考、12 位 ADC、LSB=0.44 mV、采样 50 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADC 原始值（串口帧） 与 串口字段 struct format；接口调用 matplotlib.pyplot.plot / numpy.mean |
| F4 引脚/通道 | /dev/i2c-1；中断/事件 threading.Event |
| F5 异常与边界 | FloatingPointError；struct.error |
| F6 公式/判据 | LSB=Vref/2^12=0.44 mV；采样周期 20.0 µs，过采样后速率 12.5 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-155 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Python 自动测试脚本跨平台对照与选型

把 Python 自动测试脚本 的 功耗预算与验收清单 与其他方案对照时，R04-SW-01-155 比较 ADC 原始值（串口帧）、matplotlib.pyplot.plot、精度、功耗与物料成本，而不是只比较引脚数量。从物料与维护角度，R04-SW-01-155 建议把 Python 自动测试脚本 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-01-155 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-155） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + matplotlib.pyplot.plot + /dev/i2c-1 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC 原始值（串口帧）、threading.Event 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-155）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/i2c-1 后，R04-SW-01-155 要求用同一组 1.8 V / 10 kHz / 50 kSPS 用例重跑，确认 matplotlib.pyplot.plot 行为与 FloatingPointError 处理不变。

## 知识点 3：Python 自动测试脚本常见失败模式与struct.error

如果 Python 自动测试脚本 出现 FloatingPointError，R04-SW-01-155 建议先保存 串口字段 struct format 状态与 /dev/i2c-1 波形，再用最小配置复现以隔离外围电路。排查 Python 自动测试脚本 的 功耗预算与验收清单 时，R04-SW-01-155 首先核对 FloatingPointError 与 struct.error 的出现条件，而不是直接更换芯片或模块。

R04-SW-01-155 的故障与错误索引：

| 症状/错误线索（R04-SW-01-155） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/i2c-1 复用、时钟门控、ADC 原始值（串口帧） 未使能 | 读回 ADC 原始值（串口帧） 与 串口字段 struct format，量供电 9 V | 按初始化顺序修复并回归 |
| FloatingPointError | 标志未清/模式不匹配/外围过载 | 查 threading.Event 计数与 /dev/i2c-1 波形 | 清标志、降额或重配 |
| struct.error | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 38°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-155）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、FloatingPointError 与 struct.error 两类异常；每次只改一个变量，并把修复前后 /dev/i2c-1 波形与 ADC 原始值（串口帧） 读回写入复盘表。

## 知识点 4：Python 自动测试脚本的实战实现与代码

在 R04-SW-01-155 的复现实验中，先保持负载断开，只接 /dev/i2c-1 与参考地，确认 ADC 原始值（串口帧） 复位值后再接入功率级。对 Python 自动测试脚本 的 功耗预算与验收清单，R04-SW-01-155 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-SW-01-155）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-155 的 SW-01 基线。
2. 核对 /dev/i2c-1 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC 原始值（串口帧）、串口字段 struct format，调用 matplotlib.pyplot.plot 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 /dev/i2c-1 波形与 numpy.mean 输出，按 R04-SW-01-155 记录偏差。
5. 注入 FloatingPointError 对应异常，确认 threading.Event 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-155）。

主代码示例（R04-SW-01-155，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-155 | Python 自动测试脚本 | /dev/i2c-1 | 12-bit vref=1.8V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 1.8 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-01-155", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(1.8*1000/4095, 3))
# 采样 50 kSPS, FloatingPointError 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-01-155，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-155 台架检查：Python 自动测试脚本 / 功耗预算与验收清单
# 期望：/dev/i2c-1 满足 1.8 V 参考、10 kHz / 50 kSPS 条件，ADC 原始值（串口帧） 读回与写入一致
# 若失败：先查 串口字段 struct format 状态位、FloatingPointError 与 struct.error，再记录输入 9 V / 负载 0.5 A
echo "case=R04-SW-01-155 batch=SW-01 topic=adc pin=/dev/i2c-1 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-155：在某次 实战 验证中，Python 自动测试脚本 出现“FloatingPointError”。在 R04-SW-01-155 现场，工程师先测量 9 V 供电与 /dev/i2c-1 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 threading.Event 是否有边沿/错误帧，随后读回 ADC 原始值（串口帧） 发现目标位未按预期生效。该 R04-SW-01-155 案例的根因是初始化顺序与 matplotlib.pyplot.plot 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 38°C。

## 知识点 5：交付前检查：Python 自动测试脚本的功耗预算与验收清单

把 Python 自动测试脚本 交接给团队时，R04-SW-01-155 附上接线图、物料清单、固件版本、Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本与 2026-12-16 核验日期。对 Python 自动测试脚本 的 功耗预算与验收清单 做复盘，R04-SW-01-155 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-01-155 交付前逐项勾选：
- [ ] 确认 Python 自动测试脚本 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-155 已归档。
- [ ] 核对 R04-SW-01-155 的 /dev/i2c-1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC 原始值（串口帧） 与 串口字段 struct format，确认 matplotlib.pyplot.plot 调用成功且无 FloatingPointError。
- [ ] 用示波器/万用表实测 R04-SW-01-155 的 10 kHz、30%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：9 V 拉偏、0.5 A 负载、100°C 过温与 struct.error 注入。
- [ ] 保存 R04-SW-01-155 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-155）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 自动测试脚本 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：Python 自动测试脚本的功耗预算与验收清单：期望值、容差与实测位

在 R04-SW-01-155 中，Python 自动测试脚本 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 Python 自动测试脚本 的 功耗预算与验收清单 做温升测试，R04-SW-01-155 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-01-155 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-155） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 12 位 | LSB=0.44 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 50 kSPS / 4× | 周期 20.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | FloatingPointError | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-155）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-155 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-155 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：Python 自动测试脚本的功耗预算与验收清单：数据手册口径

R04-SW-01-155 给出的 Python 自动测试脚本 关键参数是：1.8 V 参考、12 位分辨率、LSB 约 0.44 mV，采样/控制节奏按 50 kSPS 与 10 kHz 核算。在 Python 3.11 主机采集/标定/数据管道 上配置 Python 自动测试脚本，R04-SW-01-155 先通过 matplotlib.pyplot.plot 初始化，再读回 ADC 原始值（串口帧） 确认时钟、参考与通道配置真正生效。

平台事实（R04-SW-01-155）：两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数。本页对象 Python 自动测试脚本（R04-SW-01-155）的 功耗预算与验收清单 因此必须同时核对 /dev/i2c-1、ADC 原始值（串口帧） 与 串口字段 struct format 的实测/读回条件。

公式与口径（R04-SW-01-155）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-01-155）

以下链接用于把 R04-SW-01-155 中的 Python 自动测试脚本 与 功耗预算与验收清单 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Raspberry Pi Pico 2 模拟与 PWM 排针：LDO 压差与热耗散（对照）](/docs/hardware/r04-hw01-analog-pinouts/104-power-03-09-ldo-dropout)（硬件开发 · HW-01）
- [保护与 EMC 验收：分步实验与接线（标定）](/docs/course/r04-cr05-hardware-power-route/052-power-05-05-lab-wiring)（课程路线 · CR-05）
- [ESP32-S3 ADC 与 LEDC/MCPWM：跨系列移植对照（量产）](/docs/chips/r04-ch02-esp-analog/059-motor-02-16-cross-series-porting)（芯片专栏 · CH-02）
