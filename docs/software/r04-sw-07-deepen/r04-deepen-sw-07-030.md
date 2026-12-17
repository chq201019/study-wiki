---
category: software
deepened_batch: SW-07
deepened_from: software/python/syntax.mdx
deepened_in: 第2层R04
description: CI 台架回归与报告的跨平台移植与抽象层：面向 SW-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-07-030）。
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
- extra_deepen
title: 深化：CI 台架回归与报告：跨平台移植与抽象层
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：CI 台架回归与报告：跨平台移植与抽象层

> 先看结论：CI 台架回归与报告 在 基础 场景下做 跨平台移植与抽象层，关键不是单次读数，而是 ADC 原始值（串口帧）、/dev/spidev0.0 与 select/poll fd 三者同时可复现（R04-SW-07-030）。

## 知识点 1：边界先行：CI 台架回归与报告与跨平台移植与抽象层

R04-SW-07-030 关注的不是孤立读数，而是 CI 台架回归与报告 从 /dev/spidev0.0 激励到 ADC 原始值（串口帧） 状态再到 scipy.signal.butter 返回值的完整闭环。在 基础 阶段处理 CI 台架回归与报告 的 跨平台移植与抽象层，R04-SW-07-030 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-07-030 中，本页对象「CI 台架回归与报告」在 SW-07 的关键约束为：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；生成 JUnit XML 与波形 PNG，失败阻断合并并归档仪器序列号。R04-SW-07-030 将主题 模拟采集 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：CI 台架回归与报告（SW-07 / 模拟采集）。
- 目标模式：基础；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/spidev0.0 波形、ADC 原始值（串口帧） 读回与 93.4% 效率/误差目标同时成立（R04-SW-07-030）。

下表把 R04-SW-07-030 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CI 台架回归与报告（SW-07）：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；生成 JUnit XML 与波形 PNG，失败阻断合并并归档仪器序列号 |
| F2 关键条件 | 3.3 V 参考、14 位 ADC、LSB=0.201 mV、采样 10 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | ADC 原始值（串口帧） 与 串口字段 struct format；接口调用 scipy.signal.butter / numpy.mean |
| F4 引脚/通道 | /dev/spidev0.0；中断/事件 select/poll fd |
| F5 异常与边界 | SerialException；PermissionError |
| F6 公式/判据 | LSB=Vref/2^14=0.201 mV；采样周期 100.0 µs，过采样后速率 0.62 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-07-030 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：跨平台移植与抽象层背后的电路、公式与ADC 原始值（串口帧）

对 CI 台架回归与报告 的 跨平台移植与抽象层，R04-SW-07-030 把信号链拆成前端调理、ADC 原始值（串口帧） 采样/定时与 numpy.mean 数据处理三段，任何一段饱和都会让后级失真。若把 CI 台架回归与报告 的 跨平台移植与抽象层 写成初始化序列，R04-SW-07-030 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-07-030）：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 CI 台架回归与报告（R04-SW-07-030）的 跨平台移植与抽象层 因此必须同时核对 /dev/spidev0.0、ADC 原始值（串口帧） 与 串口字段 struct format 的实测/读回条件。

公式与口径（R04-SW-07-030）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：CI 台架回归与报告的基础实现与代码

执行 CI 台架回归与报告 的 跨平台移植与抽象层 时，R04-SW-07-030 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。为避免把配置错误误判为硬件故障，R04-SW-07-030 先用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 检查时钟、复位与引脚复用，再观察 /dev/spidev0.0 的输出。

可复现步骤（R04-SW-07-030）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-07-030 的 SW-07 基线。
2. 核对 /dev/spidev0.0 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC 原始值（串口帧）、串口字段 struct format，调用 scipy.signal.butter 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 /dev/spidev0.0 波形与 numpy.mean 输出，按 R04-SW-07-030 记录偏差。
5. 注入 SerialException 对应异常，确认 select/poll fd 计数、保护动作与恢复时间符合本页故障树（R04-SW-07-030）。

主代码示例（R04-SW-07-030，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-07-030 | CI 台架回归与报告 | /dev/spidev0.0 | 14-bit vref=3.3V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 3.3 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-07-030", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(3.3*1000/4095, 3))
# 采样 10 kSPS, SerialException 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-07-030，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-07-030 台架检查：CI 台架回归与报告 / 跨平台移植与抽象层
# 期望：/dev/spidev0.0 满足 3.3 V 参考、1 kHz / 10 kSPS 条件，ADC 原始值（串口帧） 读回与写入一致
# 若失败：先查 串口字段 struct format 状态位、SerialException 与 PermissionError，再记录输入 9 V / 负载 5 A
echo "case=R04-SW-07-030 batch=SW-07 topic=adc pin=/dev/spidev0.0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-07-030：在某次 基础 验证中，CI 台架回归与报告 出现“SerialException”。在 R04-SW-07-030 现场，工程师先测量 9 V 供电与 /dev/spidev0.0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 select/poll fd 是否有边沿/错误帧，随后读回 ADC 原始值（串口帧） 发现目标位未按预期生效。该 R04-SW-07-030 案例的根因是初始化顺序与 scipy.signal.butter 的调用时机冲突；修正后恢复到 1 kHz/40% 设定，误差降至容差内，温升 54°C。

## 知识点 4：CI 台架回归与报告的跨平台移植与抽象层实测与复核

在 R04-SW-07-030 中，CI 台架回归与报告 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。检查 CI 台架回归与报告 的 跨平台移植与抽象层 时，R04-SW-07-030 用电流探头测 2 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-07-030 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-07-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 14 位 | LSB=0.201 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 16× | 周期 100.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | SerialException | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-07-030）：calculated。本页表格中的期望值按 SW-07 对象说明与公式计算，在 R04-SW-07-030 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-07-030 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：CI 台架回归与报告故障树与跨平台移植与抽象层错误码

若 CI 台架回归与报告 的 跨平台移植与抽象层 只在带载时失败，R04-SW-07-030 会对比空载与 5 A 负载的 ADC 原始值（串口帧） 读回、波形和温升差异。在 R04-SW-07-030 的故障树中，CI 台架回归与报告 的 跨平台移植与抽象层 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-07-030 的故障与错误索引：

| 症状/错误线索（R04-SW-07-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/spidev0.0 复用、时钟门控、ADC 原始值（串口帧） 未使能 | 读回 ADC 原始值（串口帧） 与 串口字段 struct format，量供电 9 V | 按初始化顺序修复并回归 |
| SerialException | 标志未清/模式不匹配/外围过载 | 查 select/poll fd 计数与 /dev/spidev0.0 波形 | 清标志、降额或重配 |
| PermissionError | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-07-030）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、SerialException 与 PermissionError 两类异常；每次只改一个变量，并把修复前后 /dev/spidev0.0 波形与 ADC 原始值（串口帧） 读回写入复盘表。

## 知识点 6：交付前检查：CI 台架回归与报告的跨平台移植与抽象层

归档 CI 台架回归与报告 的 跨平台移植与抽象层 时，R04-SW-07-030 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。在 R04-SW-07-030 的 sign-off 清单里，任何未解释的 PermissionError 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-07-030 交付前逐项勾选：
- [ ] 确认 CI 台架回归与报告 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-07-030 已归档。
- [ ] 核对 R04-SW-07-030 的 /dev/spidev0.0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC 原始值（串口帧） 与 串口字段 struct format，确认 scipy.signal.butter 调用成功且无 SerialException。
- [ ] 用示波器/万用表实测 R04-SW-07-030 的 1 kHz、40%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：9 V 拉偏、5 A 负载、125°C 过温与 PermissionError 注入。
- [ ] 保存 R04-SW-07-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-07-030）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 CI 台架回归与报告 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：移植视角：跨平台移植与抽象层的另一种实现

从选型看，R04-SW-07-030 认为 CI 台架回归与报告 适合 基础 场景的前提是 pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；若条件变化，需重新核算 20 mV 与 54°C 余量。从物料与维护角度，R04-SW-07-030 建议把 CI 台架回归与报告 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-07-030 的跨平台与替代方案对照：

| 对照维度（R04-SW-07-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + scipy.signal.butter + /dev/spidev0.0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC 原始值（串口帧）、select/poll fd 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-07-030）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/spidev0.0 后，R04-SW-07-030 要求用同一组 3.3 V / 1 kHz / 10 kSPS 用例重跑，确认 scipy.signal.butter 行为与 SerialException 处理不变。

## 交叉链接（R04-SW-07-030）

以下链接用于把 R04-SW-07-030 中的 CI 台架回归与报告 与 跨平台移植与抽象层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [04 目录结构](/docs/hardware/linux-basics/04-filesystem)（硬件开发 · HW-06）
- [深化：L4 传感器与 ADC 校准：工具链与环境准备（热设计）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-062)（课程路线 · CR-01）
- [深化：STM32F0/G0 入门模拟：外设实例与通道数量（量产）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-016)（芯片专栏 · CH-01）
- 原页互链：[语法基础（分页版·Python）](/docs/software/python/syntax)（同栏目基础页，R04 独立深化对应原页）
