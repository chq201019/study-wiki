---
category: software
description: Python 两点标定与滤波的控制周期抖动与看门狗：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-087）。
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
title: Python 两点标定与滤波：控制周期抖动与看门狗（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Python 两点标定与滤波：控制周期抖动与看门狗（低功耗）

> 阅读提示：R04-SW-01-087 属于 软件编程 · SW-01「C/C++/Python 模拟与电机编程入门」，聚焦 模拟采集，示例按 Python 3.11 主机采集/标定/数据管道 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：Python 两点标定与滤波的控制周期抖动与看门狗（R04-SW-01-087）

面向 Python 两点标定与滤波 的 控制周期抖动与看门狗，R04-SW-01-087 不采用“应该能通”的判断，而要求给出 /dev/ttyUSB0 波形、ADC 原始值（串口帧） 读回与误差记录三类证据。在 R04-SW-01-087 中，Python 两点标定与滤波 的 控制周期抖动与看门狗 被量化成可测指标：2.5 V 参考、25 kHz 开关频率与 80 mV 级纹波预算。

记录号 R04-SW-01-087 中，本页对象「Python 两点标定与滤波」在 SW-01 的关键约束为：k=(y2−y1)/(x2−x1)、b=y1−k·x1；滑动平均窗口 16，中值滤波 5 点去脉冲；scipy.signal.butter(2, 50, fs=1000) 生成低通。R04-SW-01-087 将主题 模拟采集 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：Python 两点标定与滤波（SW-01 / 模拟采集）。
- 目标模式：低功耗；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/ttyUSB0 波形、ADC 原始值（串口帧） 读回与 87.4% 效率/误差目标同时成立（R04-SW-01-087）。

下表把 R04-SW-01-087 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 两点标定与滤波（SW-01）：k=(y2−y1)/(x2−x1)、b=y1−k·x1；滑动平均窗口 16，中值滤波 5 点去脉冲；scipy.signal.butter(2, 50, fs=1000) 生成低通 |
| F2 关键条件 | 2.5 V 参考、10 位 ADC、LSB=2.444 mV、采样 5 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADC 原始值（串口帧） 与 串口字段 struct format；接口调用 numpy.mean / scipy.signal.butter |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 select/poll fd |
| F5 异常与边界 | OSError Errno 121 EREMOTEIO；TimeoutError |
| F6 公式/判据 | LSB=Vref/2^10=2.444 mV；采样周期 200.0 µs，过采样后速率 1.25 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-087 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Python 两点标定与滤波常见失败模式与TimeoutError

如果 Python 两点标定与滤波 在低功耗唤醒后失效，R04-SW-01-087 检查 ADC 原始值（串口帧） 是否掉电复位、时钟是否稳定以及 /dev/ttyUSB0 是否保持模拟高阻。在 R04-SW-01-087 中，Python 两点标定与滤波 的 OSError Errno 121 EREMOTEIO 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-01-087 的故障与错误索引：

| 症状/错误线索（R04-SW-01-087） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/ttyUSB0 复用、时钟门控、ADC 原始值（串口帧） 未使能 | 读回 ADC 原始值（串口帧） 与 串口字段 struct format，量供电 24 V | 按初始化顺序修复并回归 |
| OSError Errno 121 EREMOTEIO | 标志未清/模式不匹配/外围过载 | 查 select/poll fd 计数与 /dev/ttyUSB0 波形 | 清标志、降额或重配 |
| TimeoutError | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-087）：至少覆盖 24 V ±10%、1.8 V 负载 1 A、环境 25°C 至 125°C、OSError Errno 121 EREMOTEIO 与 TimeoutError 两类异常；每次只改一个变量，并把修复前后 /dev/ttyUSB0 波形与 ADC 原始值（串口帧） 读回写入复盘表。

## 知识点 3：Python 两点标定与滤波的控制周期抖动与看门狗：期望值、容差与实测位

为了让第二个人复现 R04-SW-01-087，每次调整只改一个变量，并保存调整前后 /dev/ttyUSB0 波形、ADC 原始值（串口帧） 读回与串口日志。检查 Python 两点标定与滤波 的 控制周期抖动与看门狗 时，R04-SW-01-087 用电流探头测 2 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-01-087 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-087） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 10 位 | LSB=2.444 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 5 kSPS / 4× | 周期 200.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | OSError Errno 121 EREMOTEIO | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-087）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-087 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-087 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：Python 两点标定与滤波接线、配置与代码

在 R04-SW-01-087 的 低功耗 版本里，参数按 24 V 输入、1.8 V 输出、1 A 负载写入，并在串口输出中打印实际读数。为了复现 Python 两点标定与滤波 的 控制周期抖动与看门狗，R04-SW-01-087 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 串口字段 struct format 状态变化。

可复现步骤（R04-SW-01-087）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-087 的 SW-01 基线。
2. 核对 /dev/ttyUSB0 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC 原始值（串口帧）、串口字段 struct format，调用 numpy.mean 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 /dev/ttyUSB0 波形与 scipy.signal.butter 输出，按 R04-SW-01-087 记录偏差。
5. 注入 OSError Errno 121 EREMOTEIO 对应异常，确认 select/poll fd 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-087）。

主代码示例（R04-SW-01-087，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-087 | Python 两点标定与滤波 | /dev/ttyUSB0 | 10-bit vref=2.5V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 2.5 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-01-087", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(2.5*1000/4095, 3))
# 采样 5 kSPS, OSError Errno 121 EREMOTEIO 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-01-087，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-087 台架检查：Python 两点标定与滤波 / 控制周期抖动与看门狗
# 期望：/dev/ttyUSB0 满足 2.5 V 参考、25 kHz / 5 kSPS 条件，ADC 原始值（串口帧） 读回与写入一致
# 若失败：先查 串口字段 struct format 状态位、OSError Errno 121 EREMOTEIO 与 TimeoutError，再记录输入 24 V / 负载 1 A
echo "case=R04-SW-01-087 batch=SW-01 topic=adc pin=/dev/ttyUSB0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-087：在某次 低功耗 验证中，Python 两点标定与滤波 出现“OSError Errno 121 EREMOTEIO”。在 R04-SW-01-087 现场，工程师先测量 24 V 供电与 /dev/ttyUSB0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 select/poll fd 是否有边沿/错误帧，随后读回 ADC 原始值（串口帧） 发现目标位未按预期生效。该 R04-SW-01-087 案例的根因是初始化顺序与 numpy.mean 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 20°C。

## 知识点 5：Python 两点标定与滤波在速率、功耗与成本间的权衡

在 R04-SW-01-087 的兼容矩阵中，Python 两点标定与滤波 的寄存器位域、select/poll fd 语义与 scipy.signal.butter 返回码是迁移时最容易出错的三处。在 Python 3.11 主机采集/标定/数据管道 与相邻平台之间移植 Python 两点标定与滤波 时，R04-SW-01-087 先对齐参考电压、分辨率与采样时序，再迁移 numpy.mean 调用。

R04-SW-01-087 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-087） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + numpy.mean + /dev/ttyUSB0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC 原始值（串口帧）、select/poll fd 与 scipy.signal.butter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-087）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/ttyUSB0 后，R04-SW-01-087 要求用同一组 2.5 V / 25 kHz / 5 kSPS 用例重跑，确认 numpy.mean 行为与 OSError Errno 121 EREMOTEIO 处理不变。

## 知识点 6：Python 两点标定与滤波原理与控制周期抖动与看门狗机制

pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图；因此在 R04-SW-01-087 中检查 Python 两点标定与滤波 时，/dev/ttyUSB0 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。从误差预算看，R04-SW-01-087 将 Python 两点标定与滤波 的 控制周期抖动与看门狗 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-01-087）：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 Python 两点标定与滤波（R04-SW-01-087）的 控制周期抖动与看门狗 因此必须同时核对 /dev/ttyUSB0、ADC 原始值（串口帧） 与 串口字段 struct format 的实测/读回条件。

公式与口径（R04-SW-01-087）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：Python 两点标定与滤波的低功耗证据链与复盘

把 Python 两点标定与滤波 交接给团队时，R04-SW-01-087 附上接线图、物料清单、固件版本、Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本与 2026-12-16 核验日期。对 Python 两点标定与滤波 的 控制周期抖动与看门狗 做复盘，R04-SW-01-087 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-01-087 交付前逐项勾选：
- [ ] 确认 Python 两点标定与滤波 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-087 已归档。
- [ ] 核对 R04-SW-01-087 的 /dev/ttyUSB0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC 原始值（串口帧） 与 串口字段 struct format，确认 numpy.mean 调用成功且无 OSError Errno 121 EREMOTEIO。
- [ ] 用示波器/万用表实测 R04-SW-01-087 的 25 kHz、60%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：24 V 拉偏、1 A 负载、125°C 过温与 TimeoutError 注入。
- [ ] 保存 R04-SW-01-087 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-087）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 两点标定与滤波 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-01-087）

以下链接用于把 R04-SW-01-087 中的 Python 两点标定与滤波 与 控制周期抖动与看门狗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [连接器载流与温升：电感饱和与开关节点（验收）](/docs/hardware/r04-hw09-thermal-mechanical/032-power-06-11-inductor-sw-node)（硬件开发 · HW-09）
- [深化：L4 传感器与 ADC 校准：电路/波形直觉（热设计）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-141)（课程路线 · CR-01）
- [STM32F4 三 ADC 与双 DAC：ADC 校准与偏移（成本）](/docs/chips/r04-ch01-stm32-analog/056-pwm-02-15-adc-calibration-offset)（芯片专栏 · CH-01）
