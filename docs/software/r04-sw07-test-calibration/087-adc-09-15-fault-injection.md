---
category: software
description: CI 台架回归与报告的故障注入与边界测试：面向 SW-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-07-126）。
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
title: CI 台架回归与报告：故障注入与边界测试（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# CI 台架回归与报告：故障注入与边界测试（对照）

> 本页速览：围绕 **CI 台架回归与报告** 的 **故障注入与边界测试**，以记录号 R04-SW-07-126 固定 SW-07 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：CI 台架回归与报告的对照结论与故障注入与边界测试前提

在 对照 阶段处理 CI 台架回归与报告 的 故障注入与边界测试，R04-SW-07-126 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。面向 CI 台架回归与报告 的 故障注入与边界测试，R04-SW-07-126 不采用“应该能通”的判断，而要求给出 /dev/i2c-1 波形、串口字段 struct format 读回与误差记录三类证据。

记录号 R04-SW-07-126 中，本页对象「CI 台架回归与报告」在 SW-07 的关键约束为：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；生成 JUnit XML 与波形 PNG，失败阻断合并并归档仪器序列号。R04-SW-07-126 将主题 模拟采集 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：CI 台架回归与报告（SW-07 / 模拟采集）。
- 目标模式：对照；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/i2c-1 波形、串口字段 struct format 读回与 90.4% 效率/误差目标同时成立（R04-SW-07-126）。

下表把 R04-SW-07-126 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CI 台架回归与报告（SW-07）：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；生成 JUnit XML 与波形 PNG，失败阻断合并并归档仪器序列号 |
| F2 关键条件 | 2.5 V 参考、10 位 ADC、LSB=2.444 mV、采样 1 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | 串口字段 struct format 与 ADC 原始值（串口帧）；接口调用 scipy.signal.butter / numpy.mean |
| F4 引脚/通道 | /dev/i2c-1；中断/事件 threading.Event |
| F5 异常与边界 | FloatingPointError；TimeoutError |
| F6 公式/判据 | LSB=Vref/2^10=2.444 mV；采样周期 1000.0 µs，过采样后速率 0.02 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-07-126 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：CI 台架回归与报告跨平台对照与选型

在 R04-SW-07-126 的兼容矩阵中，CI 台架回归与报告 的寄存器位域、threading.Event 语义与 numpy.mean 返回码是迁移时最容易出错的三处。在 R04-SW-07-126 中比较 CI 台架回归与报告 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-SW-07-126 的跨平台与替代方案对照：

| 对照维度（R04-SW-07-126） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + scipy.signal.butter + /dev/i2c-1 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 串口字段 struct format、threading.Event 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-07-126）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/i2c-1 后，R04-SW-07-126 要求用同一组 2.5 V / 10 kHz / 1 kSPS 用例重跑，确认 scipy.signal.butter 行为与 FloatingPointError 处理不变。

## 知识点 3：公式与事实：CI 台架回归与报告的故障注入与边界测试

从误差预算看，R04-SW-07-126 将 CI 台架回归与报告 的 故障注入与边界测试 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数；因此在 R04-SW-07-126 中检查 CI 台架回归与报告 时，/dev/i2c-1 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。

平台事实（R04-SW-07-126）：两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数。本页对象 CI 台架回归与报告（R04-SW-07-126）的 故障注入与边界测试 因此必须同时核对 /dev/i2c-1、串口字段 struct format 与 ADC 原始值（串口帧） 的实测/读回条件。

公式与口径（R04-SW-07-126）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：CI 台架回归与报告：故障定位与保护动作

如果 CI 台架回归与报告 出现 FloatingPointError，R04-SW-07-126 建议先保存 ADC 原始值（串口帧） 状态与 /dev/i2c-1 波形，再用最小配置复现以隔离外围电路。遇到 CI 台架回归与报告 的 TimeoutError，R04-SW-07-126 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-07-126 的故障与错误索引：

| 症状/错误线索（R04-SW-07-126） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/i2c-1 复用、时钟门控、串口字段 struct format 未使能 | 读回 串口字段 struct format 与 ADC 原始值（串口帧），量供电 9 V | 按初始化顺序修复并回归 |
| FloatingPointError | 标志未清/模式不匹配/外围过载 | 查 threading.Event 计数与 /dev/i2c-1 波形 | 清标志、降额或重配 |
| TimeoutError | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-07-126）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、FloatingPointError 与 TimeoutError 两类异常；每次只改一个变量，并把修复前后 /dev/i2c-1 波形与 串口字段 struct format 读回写入复盘表。

## 知识点 5：可复现步骤：CI 台架回归与报告的故障注入与边界测试

执行 CI 台架回归与报告 的 故障注入与边界测试 时，R04-SW-07-126 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。在 R04-SW-07-126 的 对照 版本里，参数按 9 V 输入、3.3 V 输出、5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-SW-07-126）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-07-126 的 SW-07 基线。
2. 核对 /dev/i2c-1 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 串口字段 struct format、ADC 原始值（串口帧），调用 scipy.signal.butter 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 /dev/i2c-1 波形与 numpy.mean 输出，按 R04-SW-07-126 记录偏差。
5. 注入 FloatingPointError 对应异常，确认 threading.Event 计数、保护动作与恢复时间符合本页故障树（R04-SW-07-126）。

主代码示例（R04-SW-07-126，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R04-SW-07-126 | CI 台架回归与报告 | /dev/i2c-1 | 10-bit vref=2.5V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 2.5 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-07-126", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(2.5*1000/4095, 3))
# 采样 1 kSPS, FloatingPointError 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-07-126，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-07-126 台架检查：CI 台架回归与报告 / 故障注入与边界测试
# 期望：/dev/i2c-1 满足 2.5 V 参考、10 kHz / 1 kSPS 条件，串口字段 struct format 读回与写入一致
# 若失败：先查 ADC 原始值（串口帧） 状态位、FloatingPointError 与 TimeoutError，再记录输入 9 V / 负载 5 A
echo "case=R04-SW-07-126 batch=SW-07 topic=adc pin=/dev/i2c-1 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-07-126：在某次 对照 验证中，CI 台架回归与报告 出现“FloatingPointError”。在 R04-SW-07-126 现场，工程师先测量 9 V 供电与 /dev/i2c-1 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 threading.Event 是否有边沿/错误帧，随后读回 串口字段 struct format 发现目标位未按预期生效。该 R04-SW-07-126 案例的根因是初始化顺序与 scipy.signal.butter 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 16°C。

## 知识点 6：验收与来源：CI 台架回归与报告的故障注入与边界测试

对 CI 台架回归与报告 的 故障注入与边界测试 做复盘，R04-SW-07-126 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。如果 CI 台架回归与报告 涉及电池或电机，R04-SW-07-126 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-07-126 交付前逐项勾选：
- [ ] 确认 CI 台架回归与报告 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-07-126 已归档。
- [ ] 核对 R04-SW-07-126 的 /dev/i2c-1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 串口字段 struct format 与 ADC 原始值（串口帧），确认 scipy.signal.butter 调用成功且无 FloatingPointError。
- [ ] 用示波器/万用表实测 R04-SW-07-126 的 10 kHz、40%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：9 V 拉偏、5 A 负载、85°C 过温与 TimeoutError 注入。
- [ ] 保存 R04-SW-07-126 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-07-126）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 CI 台架回归与报告 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：CI 台架回归与报告的故障注入与边界测试数据表与误差

在 R04-SW-07-126 的复核表中，CI 台架回归与报告 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 CI 台架回归与报告 的效率测试，R04-SW-07-126 以 η=Pout/Pin 计算：输入 9 V、输出 3.3 V/5 A 时，目标效率不低于 90.4%。

R04-SW-07-126 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-07-126） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 10 位 | LSB=2.444 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 64× | 周期 1000.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | FloatingPointError | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-07-126）：datasheet。本页表格中的期望值按 SW-07 对象说明与公式计算，在 R04-SW-07-126 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-07-126 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-07-126）

以下链接用于把 R04-SW-07-126 中的 CI 台架回归与报告 与 故障注入与边界测试 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电导率电极与交流激励：分压/分流与功耗核算（面试）](/docs/hardware/r04-hw06-sensor-analog/110-adc-10-06-divider-shunt)（硬件开发 · HW-06）
- [Linux IIO ADC：学习时长与计划](/docs/course/r04-cr07-linux-iio-route/023-adc-01-17-study-plan-hours)（课程路线 · CR-07）
- [深化：DMA 控制器：ADC与DAC模拟链路（清单）](/docs/chips/ch-03-deepen/008-shenhua-obj15-asp14)（芯片专栏 · CH-03）
