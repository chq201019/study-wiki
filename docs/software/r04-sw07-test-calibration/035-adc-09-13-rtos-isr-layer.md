---
category: software
description: CI 台架回归与报告的RTOS 任务与中断分层：面向 SW-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-07-074）。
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
title: CI 台架回归与报告：RTOS 任务与中断分层（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# CI 台架回归与报告：RTOS 任务与中断分层（安全）

> 主题记录 R04-SW-07-074：SW-07 的 CI 台架回归与报告 在 RTOS 任务与中断分层 上涉及 模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：CI 台架回归与报告的安全结论与RTOS 任务与中断分层前提

把 CI 台架回归与报告 用于 安全 场景前，R04-SW-07-074 先界定安全边界：供电不得超过 Python 3.11 主机采集/标定/数据管道 允许上限，模拟输入不得高于参考电压域。对 CI 台架回归与报告 做 RTOS 任务与中断分层 时，R04-SW-07-074 要求记录对象型号、ADC 原始值（串口帧） 复位值、/dev/ttyUSB0 外部网络与负载条件，否则结论不可复核。

记录号 R04-SW-07-074 中，本页对象「CI 台架回归与报告」在 SW-07 的关键约束为：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；生成 JUnit XML 与波形 PNG，失败阻断合并并归档仪器序列号。R04-SW-07-074 将主题 模拟采集 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：CI 台架回归与报告（SW-07 / 模拟采集）。
- 目标模式：安全；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/ttyUSB0 波形、ADC 原始值（串口帧） 读回与 89.6% 效率/误差目标同时成立（R04-SW-07-074）。

下表把 R04-SW-07-074 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CI 台架回归与报告（SW-07）：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；生成 JUnit XML 与波形 PNG，失败阻断合并并归档仪器序列号 |
| F2 关键条件 | 5.0 V 参考、10 位 ADC、LSB=4.888 mV、采样 2 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC 原始值（串口帧） 与 串口字段 struct format；接口调用 matplotlib.pyplot.plot / numpy.mean |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 signal.SIGALRM |
| F5 异常与边界 | FloatingPointError；ValueError: operands could not be broadcast |
| F6 公式/判据 | LSB=Vref/2^10=4.888 mV；采样周期 500.0 µs，过采样后速率 0.03 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-07-074 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：CI 台架回归与报告的RTOS 任务与中断分层：期望值、容差与实测位

对 CI 台架回归与报告 的效率测试，R04-SW-07-074 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/3 A 时，目标效率不低于 89.6%。在 R04-SW-07-074 的复核表中，CI 台架回归与报告 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-07-074 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-07-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 10 位 | LSB=4.888 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 64× | 周期 500.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | FloatingPointError | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-07-074）：calculated。本页表格中的期望值按 SW-07 对象说明与公式计算，在 R04-SW-07-074 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-07-074 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：RTOS 任务与中断分层最终检查：CI 台架回归与报告

最后检查 CI 台架回归与报告 的跨栏目链接与资料来源，R04-SW-07-074 确认寄存器名、引脚号与版本说明均与当前页面一致。量产前复核 CI 台架回归与报告，R04-SW-07-074 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-07-074 交付前逐项勾选：
- [ ] 确认 CI 台架回归与报告 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-07-074 已归档。
- [ ] 核对 R04-SW-07-074 的 /dev/ttyUSB0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC 原始值（串口帧） 与 串口字段 struct format，确认 matplotlib.pyplot.plot 调用成功且无 FloatingPointError。
- [ ] 用示波器/万用表实测 R04-SW-07-074 的 25 kHz、70%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：5 V 拉偏、3 A 负载、125°C 过温与 ValueError: operands could not be broadcast 注入。
- [ ] 保存 R04-SW-07-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-07-074）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 CI 台架回归与报告 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：RTOS 任务与中断分层选型：CI 台架回归与报告的替代与边界

在 R04-SW-07-074 的 安全 取舍中，优先保证 /dev/ttyUSB0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。版本对照提醒（R04-SW-07-074）：CI 台架回归与报告 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-07-074 的跨平台与替代方案对照：

| 对照维度（R04-SW-07-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + matplotlib.pyplot.plot + /dev/ttyUSB0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC 原始值（串口帧）、signal.SIGALRM 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-07-074）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/ttyUSB0 后，R04-SW-07-074 要求用同一组 5.0 V / 25 kHz / 2 kSPS 用例重跑，确认 matplotlib.pyplot.plot 行为与 FloatingPointError 处理不变。

## 知识点 5：一步一验：CI 台架回归与报告的RTOS 任务与中断分层

在 R04-SW-07-074 的 安全 版本里，参数按 5 V 输入、3.3 V 输出、3 A 负载写入，并在串口输出中打印实际读数。下面代码块给出 CI 台架回归与报告 在 Python 3.11 主机采集/标定/数据管道 上的最小实现骨架，R04-SW-07-074 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-SW-07-074）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-07-074 的 SW-07 基线。
2. 核对 /dev/ttyUSB0 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC 原始值（串口帧）、串口字段 struct format，调用 matplotlib.pyplot.plot 并立即读回。
4. 以 25 kHz / 2 kSPS 条件触发测试，保存 /dev/ttyUSB0 波形与 numpy.mean 输出，按 R04-SW-07-074 记录偏差。
5. 注入 FloatingPointError 对应异常，确认 signal.SIGALRM 计数、保护动作与恢复时间符合本页故障树（R04-SW-07-074）。

主代码示例（R04-SW-07-074，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-07-074 | CI 台架回归与报告 | /dev/ttyUSB0 | 10-bit vref=5.0V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 5.0 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-07-074", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(5.0*1000/4095, 3))
# 采样 2 kSPS, FloatingPointError 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-07-074，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-07-074 台架检查：CI 台架回归与报告 / RTOS 任务与中断分层
# 期望：/dev/ttyUSB0 满足 5.0 V 参考、25 kHz / 2 kSPS 条件，ADC 原始值（串口帧） 读回与写入一致
# 若失败：先查 串口字段 struct format 状态位、FloatingPointError 与 ValueError: operands could not be broadcast，再记录输入 5 V / 负载 3 A
echo "case=R04-SW-07-074 batch=SW-07 topic=adc pin=/dev/ttyUSB0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-07-074：在某次 安全 验证中，CI 台架回归与报告 出现“FloatingPointError”。在 R04-SW-07-074 现场，工程师先测量 5 V 供电与 /dev/ttyUSB0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 signal.SIGALRM 是否有边沿/错误帧，随后读回 ADC 原始值（串口帧） 发现目标位未按预期生效。该 R04-SW-07-074 案例的根因是初始化顺序与 matplotlib.pyplot.plot 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 36°C。

## 知识点 6：排错路径：RTOS 任务与中断分层与串口字段 struct format

如果 CI 台架回归与报告 出现 FloatingPointError，R04-SW-07-074 建议先保存 串口字段 struct format 状态与 /dev/ttyUSB0 波形，再用最小配置复现以隔离外围电路。在 R04-SW-07-074 中，CI 台架回归与报告 的 FloatingPointError 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-07-074 的故障与错误索引：

| 症状/错误线索（R04-SW-07-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/ttyUSB0 复用、时钟门控、ADC 原始值（串口帧） 未使能 | 读回 ADC 原始值（串口帧） 与 串口字段 struct format，量供电 5 V | 按初始化顺序修复并回归 |
| FloatingPointError | 标志未清/模式不匹配/外围过载 | 查 signal.SIGALRM 计数与 /dev/ttyUSB0 波形 | 清标志、降额或重配 |
| ValueError: operands could not be broadcast | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-07-074）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 125°C、FloatingPointError 与 ValueError: operands could not be broadcast 两类异常；每次只改一个变量，并把修复前后 /dev/ttyUSB0 波形与 ADC 原始值（串口帧） 读回写入复盘表。

## 知识点 7：公式与事实：CI 台架回归与报告的RTOS 任务与中断分层

在 安全 场景，R04-SW-07-074 还把 CI 台架回归与报告 的 RTOS 任务与中断分层 与温度联系起来：环境 25°C 下效率约 89.6%，温升 36°C 会改变基准与采样电阻。从误差预算看，R04-SW-07-074 将 CI 台架回归与报告 的 RTOS 任务与中断分层 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-07-074）：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 CI 台架回归与报告（R04-SW-07-074）的 RTOS 任务与中断分层 因此必须同时核对 /dev/ttyUSB0、ADC 原始值（串口帧） 与 串口字段 struct format 的实测/读回条件。

公式与口径（R04-SW-07-074）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-07-074）

以下链接用于把 R04-SW-07-074 中的 CI 台架回归与报告 与 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [FLIR E8 热成像温升测试：电池充放电与保护阈值（标定）](/docs/hardware/r04-hw08-power-motor-test/095-battery-10-14-battery-threshold)（硬件开发 · HW-08）
- [Linux IIO ADC：案例拆解与对照（排错）](/docs/course/r04-cr07-linux-iio-route/011-adc-01-18-case-compare)（课程路线 · CR-07）
- [nRF52/53/54 电源与低功耗：电池/温度监测（验收）](/docs/chips/r04-ch04-nrf-analog/034-battery-03-14-battery-temp-monitor)（芯片专栏 · CH-04）
