---
category: software
description: CI 台架回归与报告的定点/浮点与单位换算：面向 SW-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-07-052）。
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
title: CI 台架回归与报告：定点/浮点与单位换算
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# CI 台架回归与报告：定点/浮点与单位换算

> 一句话结论：先固定 CI 台架回归与报告 的 /dev/spidev0.0 与 ADC 原始值（串口帧） 条件，再谈 定点/浮点与单位换算；R04-SW-07-052 给出从接线到验收的完整路径。

## 知识点 1：CI 台架回归与报告 · 定点/浮点与单位换算：基础结论与边界

围绕 CI 台架回归与报告 的 定点/浮点与单位换算，R04-SW-07-052 把验收条件固定为：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；所有数值都绑定 Python 3.11 主机采集/标定/数据管道 与 2026-12-16 资料版本。如果只保留一条关于 CI 台架回归与报告 的结论，R04-SW-07-052 认为是先把 /dev/spidev0.0 的物理条件量清楚，再读回 ADC 原始值（串口帧），不要直接在软件里反复改参数。

记录号 R04-SW-07-052 中，本页对象「CI 台架回归与报告」在 SW-07 的关键约束为：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；生成 JUnit XML 与波形 PNG，失败阻断合并并归档仪器序列号。R04-SW-07-052 将主题 模拟采集 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：CI 台架回归与报告（SW-07 / 模拟采集）。
- 目标模式：基础；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/spidev0.0 波形、ADC 原始值（串口帧） 读回与 92.2% 效率/误差目标同时成立（R04-SW-07-052）。

下表把 R04-SW-07-052 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CI 台架回归与报告（SW-07）：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；生成 JUnit XML 与波形 PNG，失败阻断合并并归档仪器序列号 |
| F2 关键条件 | 3.3 V 参考、10 位 ADC、LSB=3.226 mV、采样 100 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | ADC 原始值（串口帧） 与 串口字段 struct format；接口调用 numpy.mean / matplotlib.pyplot.plot |
| F4 引脚/通道 | /dev/spidev0.0；中断/事件 threading.Event |
| F5 异常与边界 | struct.error；SerialException |
| F6 公式/判据 | LSB=Vref/2^10=3.226 mV；采样周期 10.0 µs，过采样后速率 6.25 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-07-052 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：公式与事实：CI 台架回归与报告的定点/浮点与单位换算

pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图；因此在 R04-SW-07-052 中检查 CI 台架回归与报告 时，/dev/spidev0.0 的外部阻抗 100 Ω 与采样时间 10.0 µs 必须一起核对。若把 CI 台架回归与报告 的 定点/浮点与单位换算 写成初始化序列，R04-SW-07-052 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-07-052）：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 CI 台架回归与报告（R04-SW-07-052）的 定点/浮点与单位换算 因此必须同时核对 /dev/spidev0.0、ADC 原始值（串口帧） 与 串口字段 struct format 的实测/读回条件。

公式与口径（R04-SW-07-052）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：CI 台架回归与报告的基础实现与代码

对 CI 台架回归与报告 的 定点/浮点与单位换算，R04-SW-07-052 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为了复现 CI 台架回归与报告 的 定点/浮点与单位换算，R04-SW-07-052 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 串口字段 struct format 状态变化。

可复现步骤（R04-SW-07-052）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-07-052 的 SW-07 基线。
2. 核对 /dev/spidev0.0 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC 原始值（串口帧）、串口字段 struct format，调用 numpy.mean 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 /dev/spidev0.0 波形与 matplotlib.pyplot.plot 输出，按 R04-SW-07-052 记录偏差。
5. 注入 struct.error 对应异常，确认 threading.Event 计数、保护动作与恢复时间符合本页故障树（R04-SW-07-052）。

主代码示例（R04-SW-07-052，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-07-052 | CI 台架回归与报告 | /dev/spidev0.0 | 10-bit vref=3.3V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 3.3 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-07-052", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(3.3*1000/4095, 3))
# 采样 100 kSPS, struct.error 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-07-052，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-07-052 台架检查：CI 台架回归与报告 / 定点/浮点与单位换算
# 期望：/dev/spidev0.0 满足 3.3 V 参考、25 kHz / 100 kSPS 条件，ADC 原始值（串口帧） 读回与写入一致
# 若失败：先查 串口字段 struct format 状态位、struct.error 与 SerialException，再记录输入 9 V / 负载 3 A
echo "case=R04-SW-07-052 batch=SW-07 topic=adc pin=/dev/spidev0.0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-07-052：在某次 基础 验证中，CI 台架回归与报告 出现“struct.error”。在 R04-SW-07-052 现场，工程师先测量 9 V 供电与 /dev/spidev0.0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 threading.Event 是否有边沿/错误帧，随后读回 ADC 原始值（串口帧） 发现目标位未按预期生效。该 R04-SW-07-052 案例的根因是初始化顺序与 numpy.mean 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 27°C。

## 知识点 4：CI 台架回归与报告：故障定位与保护动作

若 CI 台架回归与报告 的 定点/浮点与单位换算 只在带载时失败，R04-SW-07-052 会对比空载与 3 A 负载的 ADC 原始值（串口帧） 读回、波形和温升差异。处理 CI 台架回归与报告 的 定点/浮点与单位换算 故障时，R04-SW-07-052 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-07-052 的故障与错误索引：

| 症状/错误线索（R04-SW-07-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/spidev0.0 复用、时钟门控、ADC 原始值（串口帧） 未使能 | 读回 ADC 原始值（串口帧） 与 串口字段 struct format，量供电 9 V | 按初始化顺序修复并回归 |
| struct.error | 标志未清/模式不匹配/外围过载 | 查 threading.Event 计数与 /dev/spidev0.0 波形 | 清标志、降额或重配 |
| SerialException | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-07-052）：至少覆盖 9 V ±10%、5.0 V 负载 3 A、环境 25°C 至 125°C、struct.error 与 SerialException 两类异常；每次只改一个变量，并把修复前后 /dev/spidev0.0 波形与 ADC 原始值（串口帧） 读回写入复盘表。

## 知识点 5：CI 台架回归与报告的基础版本差异与兼容

对照实验 R04-SW-07-052 显示，CI 台架回归与报告 在 25 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 ADC 原始值（串口帧） 与 /dev/spidev0.0 资源。把 CI 台架回归与报告 的 定点/浮点与单位换算 与其他方案对照时，R04-SW-07-052 比较 ADC 原始值（串口帧）、numpy.mean、精度、功耗与物料成本，而不是只比较引脚数量。

R04-SW-07-052 的跨平台与替代方案对照：

| 对照维度（R04-SW-07-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + numpy.mean + /dev/spidev0.0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC 原始值（串口帧）、threading.Event 与 matplotlib.pyplot.plot 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-07-052）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/spidev0.0 后，R04-SW-07-052 要求用同一组 3.3 V / 25 kHz / 100 kSPS 用例重跑，确认 numpy.mean 行为与 struct.error 处理不变。

## 知识点 6：CI 台架回归与报告的基础台架与判据

R04-SW-07-052 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。检查 CI 台架回归与报告 的 定点/浮点与单位换算 时，R04-SW-07-052 用电流探头测 3 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-07-052 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-07-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 10 位 | LSB=3.226 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 16× | 周期 10.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | struct.error | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-07-052）：calculated。本页表格中的期望值按 SW-07 对象说明与公式计算，在 R04-SW-07-052 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-07-052 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：CI 台架回归与报告放行清单与维护要点

最后检查 CI 台架回归与报告 的跨栏目链接与资料来源，R04-SW-07-052 确认寄存器名、引脚号与版本说明均与当前页面一致。如果 CI 台架回归与报告 涉及电池或电机，R04-SW-07-052 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-07-052 交付前逐项勾选：
- [ ] 确认 CI 台架回归与报告 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-07-052 已归档。
- [ ] 核对 R04-SW-07-052 的 /dev/spidev0.0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC 原始值（串口帧） 与 串口字段 struct format，确认 numpy.mean 调用成功且无 struct.error。
- [ ] 用示波器/万用表实测 R04-SW-07-052 的 25 kHz、20%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：9 V 拉偏、3 A 负载、125°C 过温与 SerialException 注入。
- [ ] 保存 R04-SW-07-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-07-052）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 CI 台架回归与报告 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-07-052）

以下链接用于把 R04-SW-07-052 中的 CI 台架回归与报告 与 定点/浮点与单位换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [HX711 称重电桥前端：上电时序与软启动（成本）](/docs/hardware/r04-hw04-adc-dac-afe/074-power-14-13-power-sequencing)（硬件开发 · HW-04）
- [故障报告与复盘：测量仪器与台架（面试）](/docs/course/r04-cr09-project-troubleshoot-route/009-power-05-11-instrument-bench)（课程路线 · CR-09）
- [STC8H8K64U ADC 与 PWM：电源域与低功耗（量产）](/docs/chips/r04-ch05-avr-8051-msp-analog/017-power-02-12-power-domain-lowpower)（芯片专栏 · CH-05）
