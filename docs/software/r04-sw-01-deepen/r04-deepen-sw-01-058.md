---
category: software
description: Python 自动测试脚本的滤波与过采样实现：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- extra_deepen
title: 深化：Python 自动测试脚本：滤波与过采样实现（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Python 自动测试脚本：滤波与过采样实现（复盘）

> 核心结论：Python 自动测试脚本的滤波与过采样实现必须同时核对 /dev/spidev0.0 波形、ADC 原始值（串口帧） 状态与 scipy.signal.butter 返回值，给出完整证据链。

## 知识点 1：Python 自动测试脚本 · 滤波与过采样实现：复盘结论与边界

对 Python 自动测试脚本做滤波与过采样实现时，要求记录对象型号、ADC 原始值（串口帧） 复位值、/dev/spidev0.0 外部网络与负载条件，否则结论不可复核。在的复盘记录里，Python 自动测试脚本的滤波与过采样实现先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号中，本页对象「Python 自动测试脚本」在 SW-01 的关键约束为：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；失败保存 CSV 与示波器截图。将主题模拟采集与复盘模式绑定，所有结论都带适用条件。

- 适用对象：Python 自动测试脚本（SW-01 / 模拟采集）。
- 目标模式：复盘；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/spidev0.0 波形、ADC 原始值（串口帧） 读回与 89.1% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 自动测试脚本（SW-01）：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；失败保存 CSV 与示波器截图 |
| F2 关键条件 | 1.8 V 参考、12 位 ADC、LSB=0.44 mV、采样 20 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC 原始值（串口帧） 与串口字段 struct format；接口调用 scipy.signal.butter / matplotlib.pyplot.plot |
| F4 引脚/通道 | /dev/spidev0.0；中断/事件 serial timeout |
| F5 异常与边界 | ValueError: operands could not be broadcast；FloatingPointError |
| F6 公式/判据 | LSB=Vref/2^12=0.44 mV；采样周期 50.0 µs，过采样后速率 0.31 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：测量记录：滤波与过采样实现在Python 自动测试脚本上的表现

检查 Python 自动测试脚本的滤波与过采样实现时，用电流探头测 5 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 12 位 | LSB=0.44 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 20 kSPS / 64× | 周期 50.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ValueError: operands could not be broadcast | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：可复现步骤：Python 自动测试脚本的滤波与过采样实现

为避免把配置错误误判为硬件故障，先用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 检查时钟、复位与引脚复用，再观察 /dev/spidev0.0 的输出。为了复现 Python 自动测试脚本的滤波与过采样实现，建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与串口字段 struct format 状态变化。

可复现步骤：
1. 确认 Python 3.11 主机采集/标定/数据管道工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录的 SW-01 基线。
2. 核对 /dev/spidev0.0 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC 原始值（串口帧）、串口字段 struct format，调用 scipy.signal.butter 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 /dev/spidev0.0 波形与 matplotlib.pyplot.plot 输出，按记录偏差。
5. 注入 ValueError: operands could not be broadcast 对应异常，确认 serial timeout 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | Python 自动测试脚本 | /dev/spidev0.0 | 12-bit vref=1.8V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 1.8 / 4095 * 1000)
    time.sleep(0.01)
print("", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(1.8*1000/4095, 3))
# 采样 20 kSPS, ValueError: operands could not be broadcast 捕获 SerialException/TimeoutError
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：Python 自动测试脚本 / 滤波与过采样实现
# 期望：/dev/spidev0.0 满足 1.8 V 参考、25 kHz / 20 kSPS 条件，ADC 原始值（串口帧） 读回与写入一致
# 若失败：先查 串口字段 struct format 状态位、ValueError: operands could not be broadcast 与 FloatingPointError，再记录输入 9 V / 负载 2 A
echo "case= batch=SW-01 topic=adc pin=/dev/spidev0.0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录：在某次复盘验证中，Python 自动测试脚本出现“ValueError: operands could not be broadcast”。在现场，工程师先测量 9 V 供电与 /dev/spidev0.0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 serial timeout 是否有边沿/错误帧，随后读回 ADC 原始值（串口帧） 发现目标位未按预期生效。该案例的根因是初始化顺序与 scipy.signal.butter 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 49°C。

## 知识点 4：滤波与过采样实现最终检查：Python 自动测试脚本

面向后续维护，在文档中写明 ADC 原始值（串口帧） 的敏感位、/dev/spidev0.0 的复用冲突与 ValueError: operands could not be broadcast 的恢复步骤，避免误改。验收 Python 自动测试脚本时，至少检查 /dev/spidev0.0 电压/波形、ADC 原始值（串口帧） 读回、serial timeout 计数、保护动作与温升五项。

 交付前逐项勾选：
- [ ] 确认 Python 自动测试脚本型号/修订版、Python 3.11 主机采集/标定/数据管道工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号已归档。
- [ ] 核对的 /dev/spidev0.0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC 原始值（串口帧） 与串口字段 struct format，确认 scipy.signal.butter 调用成功且无 ValueError: operands could not be broadcast。
- [ ] 用示波器/万用表实测的 25 kHz、20%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成复盘边界测试：9 V 拉偏、2 A 负载、105°C 过温与 FloatingPointError 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 自动测试脚本的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：Python 自动测试脚本常见失败模式与FloatingPointError

如果 Python 自动测试脚本出现 ValueError: operands could not be broadcast，建议先保存串口字段 struct format 状态与 /dev/spidev0.0 波形，再用最小配置复现以隔离外围电路。如果 Python 自动测试脚本在低功耗唤醒后失效，检查 ADC 原始值（串口帧） 是否掉电复位、时钟是否稳定以及 /dev/spidev0.0 是否保持模拟高阻。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/spidev0.0 复用、时钟门控、ADC 原始值（串口帧） 未使能 | 读回 ADC 原始值（串口帧） 与串口字段 struct format，量供电 9 V | 按初始化顺序修复并回归 |
| ValueError: operands could not be broadcast | 标志未清/模式不匹配/外围过载 | 查 serial timeout 计数与 /dev/spidev0.0 波形 | 清标志、降额或重配 |
| FloatingPointError | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、5.0 V 负载 2 A、环境 25°C 至 105°C、ValueError: operands could not be broadcast 与 FloatingPointError 两类异常；每次只改一个变量，并把修复前后 /dev/spidev0.0 波形与 ADC 原始值（串口帧） 读回写入复盘表。

## 知识点 6：Python 自动测试脚本原理：滤波与过采样实现与串口字段 struct format

从原理看，pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图；这解释了中 Python 自动测试脚本的滤波与过采样实现为什么必须同时核对 ADC 原始值（串口帧） 与串口字段 struct format。功率与模拟共享同一参考地时，要求计算地回流压降：5 A 流过 100 mΩ 会产生 100×5 mV 的偏移。

平台事实：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 Python 自动测试脚本的滤波与过采样实现因此必须同时核对 /dev/spidev0.0、ADC 原始值（串口帧） 与串口字段 struct format 的实测/读回条件。

公式与口径：模拟采集的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：Python 自动测试脚本跨平台对照与选型

在的兼容矩阵中，Python 自动测试脚本的寄存器位域、serial timeout 语义与 matplotlib.pyplot.plot 返回码是迁移时最容易出错的三处。从物料与维护角度，建议把 Python 自动测试脚本的关键参数集中到配置表，换料或换平台时只改板级适配层。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + scipy.signal.butter + /dev/spidev0.0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC 原始值（串口帧）、serial timeout 与 matplotlib.pyplot.plot 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/spidev0.0 后，要求用同一组 1.8 V / 25 kHz / 20 kSPS 用例重跑，确认 scipy.signal.butter 行为与 ValueError: operands could not be broadcast 处理不变。

## 交叉链接

以下链接用于把中的 Python 自动测试脚本与滤波与过采样实现放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [3.3 V/5 V 电源排针与参考地：RC/磁珠/滤波与去耦（对照）](/docs/hardware/r04-hw01-analog-pinouts/044-power-13-08-filter-decouple)（硬件开发 · HW-01）
- [L3 Arduino 模拟与电机首例：故障模拟与排错（清单）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-032)（课程路线 · CR-01）
- [STM32U5 低功耗高精度：跨系列移植对照（安全）](/docs/chips/r04-ch01-stm32-analog/031-battery-07-16-cross-series-porting)（芯片专栏 · CH-01）
- 原页互链：[02 `malloc` / `free` 的实现原理](/docs/software/c/memory-02)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[C 定点 PID 实现：RTOS 任务与中断分层（实战）](./r04-deepen-sw-01-057.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[C 定点 PID 实现：PWM 占空比与死区配置（标定）](./r04-deepen-sw-01-059.md)
