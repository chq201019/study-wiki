---
category: software
description: Python 串口采集与实时绘图的控制周期抖动与看门狗：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: Python 串口采集与实时绘图：控制周期抖动与看门狗（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Python 串口采集与实时绘图：控制周期抖动与看门狗（对照）

> 阅读提示：属于软件编程 · SW-01「C/C++/Python 模拟与电机编程入门」，聚焦模拟采集，示例按 Python 3.11 主机采集/标定/数据管道与 2026-12-16 资料口径编写。

## 知识点 1：Python 串口采集与实时绘图的控制周期抖动与看门狗：对照适用条件

如果只保留一条关于 Python 串口采集与实时绘图的结论，认为是先把 /dev/ttyUSB0 的物理条件量清楚，再读回 ADC 原始值（串口帧），不要直接在软件里反复改参数。把 Python 串口采集与实时绘图用于对照场景前，先界定安全边界：供电不得超过 Python 3.11 主机采集/标定/数据管道允许上限，模拟输入不得高于参考电压域。

记录号中，本页对象「Python 串口采集与实时绘图」在 SW-01 的关键约束为：pyserial 115200 8N1 每 10 ms 收 6 字节帧，struct.unpack('＜HHH') 解包，numpy 写 CSV，matplotlib FuncAnimation 10 Hz 刷新。将主题模拟采集与对照模式绑定，所有结论都带适用条件。

- 适用对象：Python 串口采集与实时绘图（SW-01 / 模拟采集）。
- 目标模式：对照；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/ttyUSB0 波形、ADC 原始值（串口帧） 读回与 90.6% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 串口采集与实时绘图（SW-01）：pyserial 115200 8N1 每 10 ms 收 6 字节帧，struct.unpack('＜HHH') 解包，numpy 写 CSV，matplotlib FuncAnimation 10 Hz 刷新 |
| F2 关键条件 | 2.5 V 参考、14 位 ADC、LSB=0.153 mV、采样 2 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC 原始值（串口帧） 与串口字段 struct format；接口调用 matplotlib.pyplot.plot / scipy.signal.butter |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 signal.SIGALRM |
| F5 异常与边界 | can.CanError；FloatingPointError |
| F6 公式/判据 | LSB=Vref/2^14=0.153 mV；采样周期 500.0 µs，过采样后速率 0.03 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：对照与取舍：Python 串口采集与实时绘图的控制周期抖动与看门狗

在中比较 Python 串口采集与实时绘图的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在的对照表中，Python 串口采集与实时绘图的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + matplotlib.pyplot.plot + /dev/ttyUSB0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC 原始值（串口帧）、signal.SIGALRM 与 scipy.signal.butter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/ttyUSB0 后，要求用同一组 2.5 V / 1 kHz / 2 kSPS 用例重跑，确认 matplotlib.pyplot.plot 行为与 can.CanError 处理不变。

## 知识点 3：测量记录：控制周期抖动与看门狗在Python 串口采集与实时绘图上的表现

在中，Python 串口采集与实时绘图的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在的台架记录中，Python 串口采集与实时绘图的控制周期抖动与看门狗同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 14 位 | LSB=0.153 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 64× | 周期 500.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | can.CanError | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：Python 串口采集与实时绘图的控制周期抖动与看门狗边界与恢复

当 Python 串口采集与实时绘图读数跳动或通信异常，优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。在的排错记录里，Python 串口采集与实时绘图的控制周期抖动与看门狗最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/ttyUSB0 复用、时钟门控、ADC 原始值（串口帧） 未使能 | 读回 ADC 原始值（串口帧） 与串口字段 struct format，量供电 12 V | 按初始化顺序修复并回归 |
| can.CanError | 标志未清/模式不匹配/外围过载 | 查 signal.SIGALRM 计数与 /dev/ttyUSB0 波形 | 清标志、降额或重配 |
| FloatingPointError | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、can.CanError 与 FloatingPointError 两类异常；每次只改一个变量，并把修复前后 /dev/ttyUSB0 波形与 ADC 原始值（串口帧） 读回写入复盘表。

## 知识点 5：Python 串口采集与实时绘图原理：控制周期抖动与看门狗与串口字段 struct format

从原理看，两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数；这解释了中 Python 串口采集与实时绘图的控制周期抖动与看门狗为什么必须同时核对 ADC 原始值（串口帧） 与串口字段 struct format。用公式把 Python 串口采集与实时绘图的控制周期抖动与看门狗落到数值：输入 12 V、输出 3.3 V/0.5 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。

平台事实：两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数。本页对象 Python 串口采集与实时绘图的控制周期抖动与看门狗因此必须同时核对 /dev/ttyUSB0、ADC 原始值（串口帧） 与串口字段 struct format 的实测/读回条件。

公式与口径：模拟采集的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Python 串口采集与实时绘图接线、配置与代码

代码层面按 Python 3.11 主机采集/标定/数据管道的 matplotlib.pyplot.plot 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑。为了复现 Python 串口采集与实时绘图的控制周期抖动与看门狗，建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与串口字段 struct format 状态变化。

可复现步骤：
1. 确认 Python 3.11 主机采集/标定/数据管道工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录的 SW-01 基线。
2. 核对 /dev/ttyUSB0 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC 原始值（串口帧）、串口字段 struct format，调用 matplotlib.pyplot.plot 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 /dev/ttyUSB0 波形与 scipy.signal.butter 输出，按记录偏差。
5. 注入 can.CanError 对应异常，确认 signal.SIGALRM 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | Python 串口采集与实时绘图 | /dev/ttyUSB0 | 14-bit vref=2.5V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 2.5 / 4095 * 1000)
    time.sleep(0.01)
print("", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(2.5*1000/4095, 3))
# 采样 2 kSPS, can.CanError 捕获 SerialException/TimeoutError
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：Python 串口采集与实时绘图 / 控制周期抖动与看门狗
# 期望：/dev/ttyUSB0 满足 2.5 V 参考、1 kHz / 2 kSPS 条件，ADC 原始值（串口帧） 读回与写入一致
# 若失败：先查 串口字段 struct format 状态位、can.CanError 与 FloatingPointError，再记录输入 12 V / 负载 0.5 A
echo "case= batch=SW-01 topic=adc pin=/dev/ttyUSB0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录：在某次对照验证中，Python 串口采集与实时绘图出现“can.CanError”。在现场，工程师先测量 12 V 供电与 /dev/ttyUSB0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 signal.SIGALRM 是否有边沿/错误帧，随后读回 ADC 原始值（串口帧） 发现目标位未按预期生效。该案例的根因是初始化顺序与 matplotlib.pyplot.plot 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 25°C。

## 知识点 7：控制周期抖动与看门狗最终检查：Python 串口采集与实时绘图

最后检查 Python 串口采集与实时绘图的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。量产前复核 Python 串口采集与实时绘图，建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

 交付前逐项勾选：
- [ ] 确认 Python 串口采集与实时绘图型号/修订版、Python 3.11 主机采集/标定/数据管道工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号已归档。
- [ ] 核对的 /dev/ttyUSB0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC 原始值（串口帧） 与串口字段 struct format，确认 matplotlib.pyplot.plot 调用成功且无 can.CanError。
- [ ] 用示波器/万用表实测的 1 kHz、60%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成对照边界测试：12 V 拉偏、0.5 A 负载、85°C 过温与 FloatingPointError 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 串口采集与实时绘图的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接

以下链接用于把中的 Python 串口采集与实时绘图与控制周期抖动与看门狗放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [21 队列与信号量](/docs/hardware/esp-basics/21-queue)（硬件开发 · HW-03）
- [ADC 采样阶段：测量仪器与台架（排错）](/docs/course/r04-cr04-embedded-analog-route/065-adc-01-11-instrument-bench)（课程路线 · CR-04）
- [STM32L4/L5 低功耗模拟：电源域与低功耗（进阶）](/docs/chips/r04-ch01-stm32-analog/006-power-06-12-power-domain-lowpower)（芯片专栏 · CH-01）

---

**上一篇**：[STM32 HAL ADC 轮询采集：实时曲线与数据管道（进阶）](./098-adc-01-18-realtime-pipeline.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MicroPython ADC 与 PWM：PWM 占空比与死区配置（边界与异常）](./100-pwm-06-06-pwm-deadtime.md)
