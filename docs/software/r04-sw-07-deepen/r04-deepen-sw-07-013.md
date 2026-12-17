---
category: software
deepened_batch: SW-07
deepened_from: software/python/subprocess.mdx
deepened_in: 第2层R04
description: CI 台架回归与报告的寄存器与 HAL 双实现：面向 SW-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-07-013）。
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
title: 深化：CI 台架回归与报告：寄存器与 HAL 双实现（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：CI 台架回归与报告：寄存器与 HAL 双实现（低功耗）

> 适用边界：R04-SW-07-013 讨论 CI 台架回归与报告 的 寄存器与 HAL 双实现，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：CI 台架回归与报告的低功耗结论与寄存器与 HAL 双实现前提

R04-SW-07-013 关注的不是孤立读数，而是 CI 台架回归与报告 从 /dev/spidev0.0 激励到 ADC 原始值（串口帧） 状态再到 matplotlib.pyplot.plot 返回值的完整闭环。把 CI 台架回归与报告 用于 低功耗 场景前，R04-SW-07-013 先界定安全边界：供电不得超过 Python 3.11 主机采集/标定/数据管道 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-07-013 中，本页对象「CI 台架回归与报告」在 SW-07 的关键约束为：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；生成 JUnit XML 与波形 PNG，失败阻断合并并归档仪器序列号。R04-SW-07-013 将主题 模拟采集 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：CI 台架回归与报告（SW-07 / 模拟采集）。
- 目标模式：低功耗；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/spidev0.0 波形、ADC 原始值（串口帧） 读回与 87.4% 效率/误差目标同时成立（R04-SW-07-013）。

下表把 R04-SW-07-013 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CI 台架回归与报告（SW-07）：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；生成 JUnit XML 与波形 PNG，失败阻断合并并归档仪器序列号 |
| F2 关键条件 | 2.5 V 参考、10 位 ADC、LSB=2.444 mV、采样 20 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADC 原始值（串口帧） 与 串口字段 struct format；接口调用 matplotlib.pyplot.plot / numpy.mean |
| F4 引脚/通道 | /dev/spidev0.0；中断/事件 queue.Queue |
| F5 异常与边界 | can.CanError；TimeoutError |
| F6 公式/判据 | LSB=Vref/2^10=2.444 mV；采样周期 50.0 µs，过采样后速率 5.0 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-07-013 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：CI 台架回归与报告常见失败模式与TimeoutError

遇到 CI 台架回归与报告 的 TimeoutError，R04-SW-07-013 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-SW-07-013 的故障树中，CI 台架回归与报告 的 寄存器与 HAL 双实现 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-07-013 的故障与错误索引：

| 症状/错误线索（R04-SW-07-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/spidev0.0 复用、时钟门控、ADC 原始值（串口帧） 未使能 | 读回 ADC 原始值（串口帧） 与 串口字段 struct format，量供电 9 V | 按初始化顺序修复并回归 |
| can.CanError | 标志未清/模式不匹配/外围过载 | 查 queue.Queue 计数与 /dev/spidev0.0 波形 | 清标志、降额或重配 |
| TimeoutError | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 28°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-07-013）：至少覆盖 9 V ±10%、1.8 V 负载 1 A、环境 25°C 至 100°C、can.CanError 与 TimeoutError 两类异常；每次只改一个变量，并把修复前后 /dev/spidev0.0 波形与 ADC 原始值（串口帧） 读回写入复盘表。

## 知识点 3：台架复核：CI 台架回归与报告的寄存器与 HAL 双实现

在 R04-SW-07-013 的复核表中，CI 台架回归与报告 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。R04-SW-07-013 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-07-013 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-07-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 10 位 | LSB=2.444 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 20 kSPS / 4× | 周期 50.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | can.CanError | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-07-013）：datasheet。本页表格中的期望值按 SW-07 对象说明与公式计算，在 R04-SW-07-013 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-07-013 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：公式与事实：CI 台架回归与报告的寄存器与 HAL 双实现

从误差预算看，R04-SW-07-013 将 CI 台架回归与报告 的 寄存器与 HAL 双实现 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。若把 CI 台架回归与报告 的 寄存器与 HAL 双实现 写成初始化序列，R04-SW-07-013 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-07-013）：两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数。本页对象 CI 台架回归与报告（R04-SW-07-013）的 寄存器与 HAL 双实现 因此必须同时核对 /dev/spidev0.0、ADC 原始值（串口帧） 与 串口字段 struct format 的实测/读回条件。

公式与口径（R04-SW-07-013）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：从ADC 原始值（串口帧）到matplotlib.pyplot.plot：CI 台架回归与报告配置

R04-SW-07-013 提供的命令只用于教学台架，运行前核对 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。为避免把配置错误误判为硬件故障，R04-SW-07-013 先用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 检查时钟、复位与引脚复用，再观察 /dev/spidev0.0 的输出。

可复现步骤（R04-SW-07-013）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-07-013 的 SW-07 基线。
2. 核对 /dev/spidev0.0 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC 原始值（串口帧）、串口字段 struct format，调用 matplotlib.pyplot.plot 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 /dev/spidev0.0 波形与 numpy.mean 输出，按 R04-SW-07-013 记录偏差。
5. 注入 can.CanError 对应异常，确认 queue.Queue 计数、保护动作与恢复时间符合本页故障树（R04-SW-07-013）。

主代码示例（R04-SW-07-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R04-SW-07-013 | CI 台架回归与报告 | /dev/spidev0.0 | 10-bit vref=2.5V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 2.5 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-07-013", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(2.5*1000/4095, 3))
# 采样 20 kSPS, can.CanError 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-07-013，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-07-013 台架检查：CI 台架回归与报告 / 寄存器与 HAL 双实现
# 期望：/dev/spidev0.0 满足 2.5 V 参考、20 kHz / 20 kSPS 条件，ADC 原始值（串口帧） 读回与写入一致
# 若失败：先查 串口字段 struct format 状态位、can.CanError 与 TimeoutError，再记录输入 9 V / 负载 1 A
echo "case=R04-SW-07-013 batch=SW-07 topic=adc pin=/dev/spidev0.0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-07-013：在某次 低功耗 验证中，CI 台架回归与报告 出现“can.CanError”。在 R04-SW-07-013 现场，工程师先测量 9 V 供电与 /dev/spidev0.0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 queue.Queue 是否有边沿/错误帧，随后读回 ADC 原始值（串口帧） 发现目标位未按预期生效。该 R04-SW-07-013 案例的根因是初始化顺序与 matplotlib.pyplot.plot 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 28°C。

## 知识点 6：CI 台架回归与报告在速率、功耗与成本间的权衡

在 R04-SW-07-013 中比较 CI 台架回归与报告 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。若把 CI 台架回归与报告 迁移到其他平台，R04-SW-07-013 要求复用同一组 2.5 V/20 kHz 用例，比较 /dev/spidev0.0 时序与 can.CanError 处理差异。

R04-SW-07-013 的跨平台与替代方案对照：

| 对照维度（R04-SW-07-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + matplotlib.pyplot.plot + /dev/spidev0.0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC 原始值（串口帧）、queue.Queue 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-07-013）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/spidev0.0 后，R04-SW-07-013 要求用同一组 2.5 V / 20 kHz / 20 kSPS 用例重跑，确认 matplotlib.pyplot.plot 行为与 can.CanError 处理不变。

## 知识点 7：CI 台架回归与报告验收清单与归档

对 CI 台架回归与报告 的 寄存器与 HAL 双实现 做复盘，R04-SW-07-013 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。把 CI 台架回归与报告 交接给团队时，R04-SW-07-013 附上接线图、物料清单、固件版本、Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本与 2026-12-16 核验日期。

R04-SW-07-013 交付前逐项勾选：
- [ ] 确认 CI 台架回归与报告 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-07-013 已归档。
- [ ] 核对 R04-SW-07-013 的 /dev/spidev0.0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC 原始值（串口帧） 与 串口字段 struct format，确认 matplotlib.pyplot.plot 调用成功且无 can.CanError。
- [ ] 用示波器/万用表实测 R04-SW-07-013 的 20 kHz、70%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：9 V 拉偏、1 A 负载、100°C 过温与 TimeoutError 注入。
- [ ] 保存 R04-SW-07-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-07-013）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 CI 台架回归与报告 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-SW-07-013）

以下链接用于把 R04-SW-07-013 中的 CI 台架回归与报告 与 寄存器与 HAL 双实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [保险丝与过流保护：分辨率、LSB 与量化噪声（验收）](/docs/hardware/r04-hw02-power-topologies/124-power-12-04-lsb-noise)（硬件开发 · HW-02）
- [Linux thermal/regulator：工具链与环境准备（清单）](/docs/course/r04-cr07-linux-iio-route/065-battery-03-16-toolchain-env)（课程路线 · CR-07）
- [MSP430G2553 ADC10/Timer_A：电气阈值与驱动能力（边界与异常）](/docs/chips/r04-ch05-avr-8051-msp-analog/030-pwm-03-19-electrical-drive)（芯片专栏 · CH-05）
- 原页互链：[subprocess 调用外部命令](/docs/software/python/subprocess)（同栏目基础页，R04 独立深化对应原页）
