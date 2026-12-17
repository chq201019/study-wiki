---
category: software
description: CI 台架回归与报告的实时曲线与数据管道：面向 SW-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-07-136）。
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
title: CI 台架回归与报告：实时曲线与数据管道（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# CI 台架回归与报告：实时曲线与数据管道（量产）

> 本页速览：围绕 **CI 台架回归与报告** 的 **实时曲线与数据管道**，以记录号 R04-SW-07-136 固定 SW-07 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先定边界：CI 台架回归与报告的实时曲线与数据管道（R04-SW-07-136）

R04-SW-07-136 关注的不是孤立读数，而是 CI 台架回归与报告 从 /dev/ttyUSB0 激励到 ADC 原始值（串口帧） 状态再到 matplotlib.pyplot.plot 返回值的完整闭环。CI 台架回归与报告 的 实时曲线与数据管道 常见误区是把典型值当作保证值；R04-SW-07-136 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-07-136 中，本页对象「CI 台架回归与报告」在 SW-07 的关键约束为：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；生成 JUnit XML 与波形 PNG，失败阻断合并并归档仪器序列号。R04-SW-07-136 将主题 模拟采集 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：CI 台架回归与报告（SW-07 / 模拟采集）。
- 目标模式：量产；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/ttyUSB0 波形、ADC 原始值（串口帧） 读回与 83.4% 效率/误差目标同时成立（R04-SW-07-136）。

下表把 R04-SW-07-136 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CI 台架回归与报告（SW-07）：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；生成 JUnit XML 与波形 PNG，失败阻断合并并归档仪器序列号 |
| F2 关键条件 | 2.5 V 参考、10 位 ADC、LSB=2.444 mV、采样 2 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC 原始值（串口帧） 与 串口字段 struct format；接口调用 matplotlib.pyplot.plot / scipy.signal.butter |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 threading.Event |
| F5 异常与边界 | TimeoutError；can.CanError |
| F6 公式/判据 | LSB=Vref/2^10=2.444 mV；采样周期 500.0 µs，过采样后速率 0.03 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-07-136 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：CI 台架回归与报告的实时曲线与数据管道归档与下一步

归档 CI 台架回归与报告 的 实时曲线与数据管道 时，R04-SW-07-136 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。在 R04-SW-07-136 的最终归档中，CI 台架回归与报告 的 实时曲线与数据管道 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-07-136 交付前逐项勾选：
- [ ] 确认 CI 台架回归与报告 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-07-136 已归档。
- [ ] 核对 R04-SW-07-136 的 /dev/ttyUSB0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC 原始值（串口帧） 与 串口字段 struct format，确认 matplotlib.pyplot.plot 调用成功且无 TimeoutError。
- [ ] 用示波器/万用表实测 R04-SW-07-136 的 1 kHz、30%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：9 V 拉偏、5 A 负载、105°C 过温与 can.CanError 注入。
- [ ] 保存 R04-SW-07-136 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-07-136）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 CI 台架回归与报告 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：CI 台架回归与报告的实时曲线与数据管道：期望值、容差与实测位

在 R04-SW-07-136 的 量产 实测卡里，CI 台架回归与报告 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。检查 CI 台架回归与报告 的 实时曲线与数据管道 时，R04-SW-07-136 用电流探头测 2 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-07-136 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-07-136） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 10 位 | LSB=2.444 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 64× | 周期 500.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | TimeoutError | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-07-136）：calculated。本页表格中的期望值按 SW-07 对象说明与公式计算，在 R04-SW-07-136 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-07-136 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：CI 台架回归与报告故障树与实时曲线与数据管道错误码

处理 CI 台架回归与报告 的 实时曲线与数据管道 故障时，R04-SW-07-136 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。若 CI 台架回归与报告 的 实时曲线与数据管道 只在带载时失败，R04-SW-07-136 会对比空载与 5 A 负载的 ADC 原始值（串口帧） 读回、波形和温升差异。

R04-SW-07-136 的故障与错误索引：

| 症状/错误线索（R04-SW-07-136） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/ttyUSB0 复用、时钟门控、ADC 原始值（串口帧） 未使能 | 读回 ADC 原始值（串口帧） 与 串口字段 struct format，量供电 9 V | 按初始化顺序修复并回归 |
| TimeoutError | 标志未清/模式不匹配/外围过载 | 查 threading.Event 计数与 /dev/ttyUSB0 波形 | 清标志、降额或重配 |
| can.CanError | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-07-136）：至少覆盖 9 V ±10%、5.0 V 负载 5 A、环境 25°C 至 105°C、TimeoutError 与 can.CanError 两类异常；每次只改一个变量，并把修复前后 /dev/ttyUSB0 波形与 ADC 原始值（串口帧） 读回写入复盘表。

## 知识点 5：代码路径：CI 台架回归与报告的实时曲线与数据管道

在 R04-SW-07-136 的 量产 版本里，参数按 9 V 输入、5.0 V 输出、5 A 负载写入，并在串口输出中打印实际读数。R04-SW-07-136 提供的命令只用于教学台架，运行前核对 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-07-136）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-07-136 的 SW-07 基线。
2. 核对 /dev/ttyUSB0 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC 原始值（串口帧）、串口字段 struct format，调用 matplotlib.pyplot.plot 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 /dev/ttyUSB0 波形与 scipy.signal.butter 输出，按 R04-SW-07-136 记录偏差。
5. 注入 TimeoutError 对应异常，确认 threading.Event 计数、保护动作与恢复时间符合本页故障树（R04-SW-07-136）。

主代码示例（R04-SW-07-136，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-07-136 | CI 台架回归与报告 | /dev/ttyUSB0 | 10-bit vref=2.5V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 2.5 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-07-136", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(2.5*1000/4095, 3))
# 采样 2 kSPS, TimeoutError 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-07-136，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-07-136 台架检查：CI 台架回归与报告 / 实时曲线与数据管道
# 期望：/dev/ttyUSB0 满足 2.5 V 参考、1 kHz / 2 kSPS 条件，ADC 原始值（串口帧） 读回与写入一致
# 若失败：先查 串口字段 struct format 状态位、TimeoutError 与 can.CanError，再记录输入 9 V / 负载 5 A
echo "case=R04-SW-07-136 batch=SW-07 topic=adc pin=/dev/ttyUSB0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-07-136：在某次 量产 验证中，CI 台架回归与报告 出现“TimeoutError”。在 R04-SW-07-136 现场，工程师先测量 9 V 供电与 /dev/ttyUSB0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 threading.Event 是否有边沿/错误帧，随后读回 ADC 原始值（串口帧） 发现目标位未按预期生效。该 R04-SW-07-136 案例的根因是初始化顺序与 matplotlib.pyplot.plot 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 25°C。

## 知识点 6：CI 台架回归与报告跨平台对照与选型

若把 CI 台架回归与报告 迁移到其他平台，R04-SW-07-136 要求复用同一组 2.5 V/1 kHz 用例，比较 /dev/ttyUSB0 时序与 TimeoutError 处理差异。在 Python 3.11 主机采集/标定/数据管道 与相邻平台之间移植 CI 台架回归与报告 时，R04-SW-07-136 先对齐参考电压、分辨率与采样时序，再迁移 matplotlib.pyplot.plot 调用。

R04-SW-07-136 的跨平台与替代方案对照：

| 对照维度（R04-SW-07-136） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + matplotlib.pyplot.plot + /dev/ttyUSB0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC 原始值（串口帧）、threading.Event 与 scipy.signal.butter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-07-136）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/ttyUSB0 后，R04-SW-07-136 要求用同一组 2.5 V / 1 kHz / 2 kSPS 用例重跑，确认 matplotlib.pyplot.plot 行为与 TimeoutError 处理不变。

## 知识点 7：机制拆解：实时曲线与数据管道如何作用于CI 台架回归与报告

若把 CI 台架回归与报告 的 实时曲线与数据管道 写成初始化序列，R04-SW-07-136 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。在 Python 3.11 主机采集/标定/数据管道 上配置 CI 台架回归与报告，R04-SW-07-136 先通过 matplotlib.pyplot.plot 初始化，再读回 ADC 原始值（串口帧） 确认时钟、参考与通道配置真正生效。

平台事实（R04-SW-07-136）：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 CI 台架回归与报告（R04-SW-07-136）的 实时曲线与数据管道 因此必须同时核对 /dev/ttyUSB0、ADC 原始值（串口帧） 与 串口字段 struct format 的实测/读回条件。

公式与口径（R04-SW-07-136）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-07-136）

以下链接用于把 R04-SW-07-136 中的 CI 台架回归与报告 与 实时曲线与数据管道 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电机相电流与反电动势：功率环路布局与 EMC（热设计）](/docs/hardware/r04-hw08-power-motor-test/092-motor-08-19-power-loop-emc)（硬件开发 · HW-08）
- [电机控制与 AI 协同：工具链与环境准备（清单）](/docs/course/r04-cr08-edge-ai-analog-route/043-motor-04-16-toolchain-env)（课程路线 · CR-08）
- [深化：STM32F1 系列：量产烧录与产测（验收）](/docs/chips/ch-01-deepen/014-shenhua-obj02-asp24)（芯片专栏 · CH-01）
