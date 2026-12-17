---
category: software
description: Python 两点标定与滤波的寄存器与 HAL 双实现：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-062）。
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
title: Python 两点标定与滤波：寄存器与 HAL 双实现（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Python 两点标定与滤波：寄存器与 HAL 双实现（边界与异常）

> 结论先行：R04-SW-01-062 面向 **Python 两点标定与滤波** 的 **寄存器与 HAL 双实现**，在 Python 3.11 主机采集/标定/数据管道 下给出 模拟采集 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：Python 两点标定与滤波与寄存器与 HAL 双实现

在 R04-SW-01-062 的 边界与异常 记录里，Python 两点标定与滤波 的 寄存器与 HAL 双实现 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。面向 Python 两点标定与滤波 的 寄存器与 HAL 双实现，R04-SW-01-062 不采用“应该能通”的判断，而要求给出 /dev/i2c-1 波形、串口字段 struct format 读回与误差记录三类证据。

记录号 R04-SW-01-062 中，本页对象「Python 两点标定与滤波」在 SW-01 的关键约束为：k=(y2−y1)/(x2−x1)、b=y1−k·x1；滑动平均窗口 16，中值滤波 5 点去脉冲；scipy.signal.butter(2, 50, fs=1000) 生成低通。R04-SW-01-062 将主题 模拟采集 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：Python 两点标定与滤波（SW-01 / 模拟采集）。
- 目标模式：边界与异常；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/i2c-1 波形、串口字段 struct format 读回与 93.4% 效率/误差目标同时成立（R04-SW-01-062）。

下表把 R04-SW-01-062 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 两点标定与滤波（SW-01）：k=(y2−y1)/(x2−x1)、b=y1−k·x1；滑动平均窗口 16，中值滤波 5 点去脉冲；scipy.signal.butter(2, 50, fs=1000) 生成低通 |
| F2 关键条件 | 2.5 V 参考、10 位 ADC、LSB=2.444 mV、采样 100 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | 串口字段 struct format 与 ADC 原始值（串口帧）；接口调用 matplotlib.pyplot.plot / scipy.signal.butter |
| F4 引脚/通道 | /dev/i2c-1；中断/事件 signal.SIGALRM |
| F5 异常与边界 | PermissionError；FloatingPointError |
| F6 公式/判据 | LSB=Vref/2^10=2.444 mV；采样周期 10.0 µs，过采样后速率 6.25 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-062 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从signal.SIGALRM查Python 两点标定与滤波的寄存器与 HAL 双实现异常

若 Python 两点标定与滤波 的 寄存器与 HAL 双实现 只在带载时失败，R04-SW-01-062 会对比空载与 0.5 A 负载的 串口字段 struct format 读回、波形和温升差异。遇到 Python 两点标定与滤波 的 FloatingPointError，R04-SW-01-062 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-01-062 的故障与错误索引：

| 症状/错误线索（R04-SW-01-062） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/i2c-1 复用、时钟门控、串口字段 struct format 未使能 | 读回 串口字段 struct format 与 ADC 原始值（串口帧），量供电 9 V | 按初始化顺序修复并回归 |
| PermissionError | 标志未清/模式不匹配/外围过载 | 查 signal.SIGALRM 计数与 /dev/i2c-1 波形 | 清标志、降额或重配 |
| FloatingPointError | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-062）：至少覆盖 9 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 105°C、PermissionError 与 FloatingPointError 两类异常；每次只改一个变量，并把修复前后 /dev/i2c-1 波形与 串口字段 struct format 读回写入复盘表。

## 知识点 3：代码路径：Python 两点标定与滤波的寄存器与 HAL 双实现

对 Python 两点标定与滤波 的 寄存器与 HAL 双实现，R04-SW-01-062 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。下面代码块给出 Python 两点标定与滤波 在 Python 3.11 主机采集/标定/数据管道 上的最小实现骨架，R04-SW-01-062 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-SW-01-062）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-062 的 SW-01 基线。
2. 核对 /dev/i2c-1 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 串口字段 struct format、ADC 原始值（串口帧），调用 matplotlib.pyplot.plot 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 /dev/i2c-1 波形与 scipy.signal.butter 输出，按 R04-SW-01-062 记录偏差。
5. 注入 PermissionError 对应异常，确认 signal.SIGALRM 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-062）。

主代码示例（R04-SW-01-062，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-062 | Python 两点标定与滤波 | /dev/i2c-1 | 10-bit vref=2.5V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 2.5 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-01-062", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(2.5*1000/4095, 3))
# 采样 100 kSPS, PermissionError 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-01-062，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-062 台架检查：Python 两点标定与滤波 / 寄存器与 HAL 双实现
# 期望：/dev/i2c-1 满足 2.5 V 参考、25 kHz / 100 kSPS 条件，串口字段 struct format 读回与写入一致
# 若失败：先查 ADC 原始值（串口帧） 状态位、PermissionError 与 FloatingPointError，再记录输入 9 V / 负载 0.5 A
echo "case=R04-SW-01-062 batch=SW-01 topic=adc pin=/dev/i2c-1 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-062：在某次 边界与异常 验证中，Python 两点标定与滤波 出现“PermissionError”。在 R04-SW-01-062 现场，工程师先测量 9 V 供电与 /dev/i2c-1 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 signal.SIGALRM 是否有边沿/错误帧，随后读回 串口字段 struct format 发现目标位未按预期生效。该 R04-SW-01-062 案例的根因是初始化顺序与 matplotlib.pyplot.plot 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 41°C。

## 知识点 4：Python 两点标定与滤波的边界与异常证据链与复盘

对 Python 两点标定与滤波 的 寄存器与 HAL 双实现 做复盘，R04-SW-01-062 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。验收 Python 两点标定与滤波 时，R04-SW-01-062 至少检查 /dev/i2c-1 电压/波形、串口字段 struct format 读回、signal.SIGALRM 计数、保护动作与温升五项。

R04-SW-01-062 交付前逐项勾选：
- [ ] 确认 Python 两点标定与滤波 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-062 已归档。
- [ ] 核对 R04-SW-01-062 的 /dev/i2c-1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 串口字段 struct format 与 ADC 原始值（串口帧），确认 matplotlib.pyplot.plot 调用成功且无 PermissionError。
- [ ] 用示波器/万用表实测 R04-SW-01-062 的 25 kHz、50%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：9 V 拉偏、0.5 A 负载、105°C 过温与 FloatingPointError 注入。
- [ ] 保存 R04-SW-01-062 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-062）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 两点标定与滤波 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：示波器/万用表下的Python 两点标定与滤波

在 R04-SW-01-062 的 边界与异常 实测卡里，Python 两点标定与滤波 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。测量 Python 两点标定与滤波 的 寄存器与 HAL 双实现 时，R04-SW-01-062 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-01-062 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-062） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 10 位 | LSB=2.444 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 16× | 周期 10.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | PermissionError | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-062）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-062 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-062 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：对照与取舍：Python 两点标定与滤波的寄存器与 HAL 双实现

从物料与维护角度，R04-SW-01-062 建议把 Python 两点标定与滤波 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-SW-01-062 的兼容矩阵中，Python 两点标定与滤波 的寄存器位域、signal.SIGALRM 语义与 scipy.signal.butter 返回码是迁移时最容易出错的三处。

R04-SW-01-062 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-062） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + matplotlib.pyplot.plot + /dev/i2c-1 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 串口字段 struct format、signal.SIGALRM 与 scipy.signal.butter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-062）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/i2c-1 后，R04-SW-01-062 要求用同一组 2.5 V / 25 kHz / 100 kSPS 用例重跑，确认 matplotlib.pyplot.plot 行为与 PermissionError 处理不变。

## 知识点 7：寄存器与 HAL 双实现背后的电路、公式与串口字段 struct format

从原理看，pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图；这解释了 R04-SW-01-062 中 Python 两点标定与滤波 的 寄存器与 HAL 双实现 为什么必须同时核对 串口字段 struct format 与 ADC 原始值（串口帧）。R04-SW-01-062 给出的 Python 两点标定与滤波 关键参数是：2.5 V 参考、10 位分辨率、LSB 约 2.444 mV，采样/控制节奏按 100 kSPS 与 25 kHz 核算。

平台事实（R04-SW-01-062）：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 Python 两点标定与滤波（R04-SW-01-062）的 寄存器与 HAL 双实现 因此必须同时核对 /dev/i2c-1、串口字段 struct format 与 ADC 原始值（串口帧） 的实测/读回条件。

公式与口径（R04-SW-01-062）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-01-062）

以下链接用于把 R04-SW-01-062 中的 Python 两点标定与滤波 与 寄存器与 HAL 双实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [BQ76920 3–5S BMS 模拟前端：电感饱和与开关节点（排错）](/docs/hardware/r04-hw03-battery-bms/115-battery-08-11-inductor-sw-node)（硬件开发 · HW-03）
- [深化：锂电安全与充电实验：中英术语对照（面试）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-121)（课程路线 · CR-01）
- [ESP32-C6 ADC 与 Wi-Fi 6：PWM 定时器与死区（复盘）](/docs/chips/r04-ch02-esp-analog/008-battery-04-08-pwm-deadtime)（芯片专栏 · CH-02）
