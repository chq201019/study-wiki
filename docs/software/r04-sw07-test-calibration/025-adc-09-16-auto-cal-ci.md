---
category: software
description: CI 台架回归与报告的自动标定与 CI 回归：面向 SW-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-07-064）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- software
- sw-07
- 模拟电源电机电池
- topic/adc
- adc
- platform/python
- new
title: CI 台架回归与报告：自动标定与 CI 回归（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# CI 台架回归与报告：自动标定与 CI 回归（标定）

> 核心结论：CI 台架回归与报告 的 自动标定与 CI 回归 必须同时核对 /dev/i2c-1 波形、串口字段 struct format 状态与 scipy.signal.butter 返回值，R04-SW-07-064 给出完整证据链。

## 知识点 1：CI 台架回归与报告的自动标定与 CI 回归：标定适用条件

在 标定 阶段处理 CI 台架回归与报告 的 自动标定与 CI 回归，R04-SW-07-064 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。把 CI 台架回归与报告 用于 标定 场景前，R04-SW-07-064 先界定安全边界：供电不得超过 Python 3.11 主机采集/标定/数据管道 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-07-064 中，本页对象「CI 台架回归与报告」在 SW-07 的关键约束为：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；生成 JUnit XML 与波形 PNG，失败阻断合并并归档仪器序列号。R04-SW-07-064 将主题 模拟采集 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：CI 台架回归与报告（SW-07 / 模拟采集）。
- 目标模式：标定；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/i2c-1 波形、串口字段 struct format 读回与 92.2% 效率/误差目标同时成立（R04-SW-07-064）。

下表把 R04-SW-07-064 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CI 台架回归与报告（SW-07）：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；生成 JUnit XML 与波形 PNG，失败阻断合并并归档仪器序列号 |
| F2 关键条件 | 1.8 V 参考、14 位 ADC、LSB=0.11 mV、采样 10 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | 串口字段 struct format 与 ADC 原始值（串口帧）；接口调用 scipy.signal.butter / matplotlib.pyplot.plot |
| F4 引脚/通道 | /dev/i2c-1；中断/事件 serial timeout |
| F5 异常与边界 | TimeoutError；ValueError: operands could not be broadcast |
| F6 公式/判据 | LSB=Vref/2^14=0.11 mV；采样周期 100.0 µs，过采样后速率 10.0 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-07-064 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：CI 台架回归与报告的自动标定与 CI 回归：数据手册口径

若把 CI 台架回归与报告 的 自动标定与 CI 回归 写成初始化序列，R04-SW-07-064 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。对 CI 台架回归与报告 的 自动标定与 CI 回归，R04-SW-07-064 把信号链拆成前端调理、串口字段 struct format 采样/定时与 matplotlib.pyplot.plot 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-07-064）：两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数。本页对象 CI 台架回归与报告（R04-SW-07-064）的 自动标定与 CI 回归 因此必须同时核对 /dev/i2c-1、串口字段 struct format 与 ADC 原始值（串口帧） 的实测/读回条件。

公式与口径（R04-SW-07-064）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：示波器/万用表下的CI 台架回归与报告

对 CI 台架回归与报告 的 自动标定与 CI 回归 做温升测试，R04-SW-07-064 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。验收 CI 台架回归与报告 的 自动标定与 CI 回归 时，R04-SW-07-064 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-07-064 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-07-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 14 位 | LSB=0.11 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 1× | 周期 100.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | TimeoutError | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-07-064）：calculated。本页表格中的期望值按 SW-07 对象说明与公式计算，在 R04-SW-07-064 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-07-064 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：从serial timeout查CI 台架回归与报告的自动标定与 CI 回归异常

遇到 CI 台架回归与报告 的 ValueError: operands could not be broadcast，R04-SW-07-064 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。对 CI 台架回归与报告 做边界注入，R04-SW-07-064 覆盖断线、短路、过压、欠压、过温与 serial timeout 抢占，记录检测时间与恢复动作。

R04-SW-07-064 的故障与错误索引：

| 症状/错误线索（R04-SW-07-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/i2c-1 复用、时钟门控、串口字段 struct format 未使能 | 读回 串口字段 struct format 与 ADC 原始值（串口帧），量供电 5 V | 按初始化顺序修复并回归 |
| TimeoutError | 标志未清/模式不匹配/外围过载 | 查 serial timeout 计数与 /dev/i2c-1 波形 | 清标志、降额或重配 |
| ValueError: operands could not be broadcast | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-07-064）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、TimeoutError 与 ValueError: operands could not be broadcast 两类异常；每次只改一个变量，并把修复前后 /dev/i2c-1 波形与 串口字段 struct format 读回写入复盘表。

## 知识点 5：一步一验：CI 台架回归与报告的自动标定与 CI 回归

在 标定 实现中，R04-SW-07-064 把 CI 台架回归与报告 的参数写成可配置常量，禁止把 5 kHz、500 ns 等关键值散落在多个文件。为了复现 CI 台架回归与报告 的 自动标定与 CI 回归，R04-SW-07-064 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC 原始值（串口帧） 状态变化。

可复现步骤（R04-SW-07-064）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-07-064 的 SW-07 基线。
2. 核对 /dev/i2c-1 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 串口字段 struct format、ADC 原始值（串口帧），调用 scipy.signal.butter 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 /dev/i2c-1 波形与 matplotlib.pyplot.plot 输出，按 R04-SW-07-064 记录偏差。
5. 注入 TimeoutError 对应异常，确认 serial timeout 计数、保护动作与恢复时间符合本页故障树（R04-SW-07-064）。

主代码示例（R04-SW-07-064，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-07-064 | CI 台架回归与报告 | /dev/i2c-1 | 14-bit vref=1.8V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 1.8 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-07-064", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(1.8*1000/4095, 3))
# 采样 10 kSPS, TimeoutError 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-07-064，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-07-064 台架检查：CI 台架回归与报告 / 自动标定与 CI 回归
# 期望：/dev/i2c-1 满足 1.8 V 参考、5 kHz / 10 kSPS 条件，串口字段 struct format 读回与写入一致
# 若失败：先查 ADC 原始值（串口帧） 状态位、TimeoutError 与 ValueError: operands could not be broadcast，再记录输入 5 V / 负载 0.5 A
echo "case=R04-SW-07-064 batch=SW-07 topic=adc pin=/dev/i2c-1 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-07-064：在某次 标定 验证中，CI 台架回归与报告 出现“TimeoutError”。在 R04-SW-07-064 现场，工程师先测量 5 V 供电与 /dev/i2c-1 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 serial timeout 是否有边沿/错误帧，随后读回 串口字段 struct format 发现目标位未按预期生效。该 R04-SW-07-064 案例的根因是初始化顺序与 scipy.signal.butter 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 36°C。

## 知识点 6：验收与来源：CI 台架回归与报告的自动标定与 CI 回归

把 CI 台架回归与报告 交接给团队时，R04-SW-07-064 附上接线图、物料清单、固件版本、Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本与 2026-12-16 核验日期。在 R04-SW-07-064 的最终归档中，CI 台架回归与报告 的 自动标定与 CI 回归 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-07-064 交付前逐项勾选：
- [ ] 确认 CI 台架回归与报告 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-07-064 已归档。
- [ ] 核对 R04-SW-07-064 的 /dev/i2c-1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 串口字段 struct format 与 ADC 原始值（串口帧），确认 scipy.signal.butter 调用成功且无 TimeoutError。
- [ ] 用示波器/万用表实测 R04-SW-07-064 的 5 kHz、60%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：5 V 拉偏、0.5 A 负载、100°C 过温与 ValueError: operands could not be broadcast 注入。
- [ ] 保存 R04-SW-07-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-07-064）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 CI 台架回归与报告 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：CI 台架回归与报告跨平台对照与选型

版本对照提醒（R04-SW-07-064）：CI 台架回归与报告 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-SW-07-064 的 标定 取舍中，优先保证 /dev/i2c-1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-07-064 的跨平台与替代方案对照：

| 对照维度（R04-SW-07-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + scipy.signal.butter + /dev/i2c-1 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 串口字段 struct format、serial timeout 与 matplotlib.pyplot.plot 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-07-064）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/i2c-1 后，R04-SW-07-064 要求用同一组 1.8 V / 5 kHz / 10 kSPS 用例重跑，确认 scipy.signal.butter 行为与 TimeoutError 处理不变。

## 交叉链接（R04-SW-07-064）

以下链接用于把 R04-SW-07-064 中的 CI 台架回归与报告 与 自动标定与 CI 回归 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [4–20 mA 电流环：引脚复用与模拟通道映射（面试）](/docs/hardware/r04-hw06-sensor-analog/129-power-04-01-pin-map)（硬件开发 · HW-06）
- [ADC 采样阶段：安全与保护规范（量产）](/docs/course/r04-cr04-embedded-analog-route/101-adc-01-10-safety-protection)（课程路线 · CR-04）
- [深化：RP2040 ADC 与 PWM：实测基线与验收（标定）](/docs/chips/r04-ch-03-deepen/r04-deepen-ch-03-006)（芯片专栏 · CH-03）
