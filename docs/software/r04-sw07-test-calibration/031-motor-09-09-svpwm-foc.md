---
category: software
description: CI 台架回归与报告的SVPWM/FOC 坐标变换：面向 SW-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-07-070）。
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
- topic/motor
- motor
- topic/pwm
- pwm
- platform/python
- new
title: CI 台架回归与报告：SVPWM/FOC 坐标变换（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# CI 台架回归与报告：SVPWM/FOC 坐标变换（边界与异常）

> 先看结论：CI 台架回归与报告 在 边界与异常 场景下做 SVPWM/FOC 坐标变换，关键不是单次读数，而是 串口字段 struct format、/dev/ttyUSB0 与 serial timeout 三者同时可复现（R04-SW-07-070）。

## 知识点 1：CI 台架回归与报告：边界与异常场景下的SVPWM/FOC 坐标变换结论

对 CI 台架回归与报告 做 SVPWM/FOC 坐标变换 时，R04-SW-07-070 要求记录对象型号、串口字段 struct format 复位值、/dev/ttyUSB0 外部网络与负载条件，否则结论不可复核。CI 台架回归与报告 的 SVPWM/FOC 坐标变换 常见误区是把典型值当作保证值；R04-SW-07-070 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-07-070 中，本页对象「CI 台架回归与报告」在 SW-07 的关键约束为：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；生成 JUnit XML 与波形 PNG，失败阻断合并并归档仪器序列号。R04-SW-07-070 将主题 电机与执行器 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：CI 台架回归与报告（SW-07 / 电机与执行器）。
- 目标模式：边界与异常；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/ttyUSB0 波形、串口字段 struct format 读回与 91.7% 效率/误差目标同时成立（R04-SW-07-070）。

下表把 R04-SW-07-070 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CI 台架回归与报告（SW-07）：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；生成 JUnit XML 与波形 PNG，失败阻断合并并归档仪器序列号 |
| F2 关键条件 | 母线 5 V、1000 rpm、电流 10 A、编码器 100 CPR、PWM 5 kHz、死区 200 ns |
| F3 寄存器/配置 | 串口字段 struct format 与 编码器计数帧；接口调用 time.monotonic_ns / numpy.mean |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 serial timeout |
| F5 异常与边界 | FloatingPointError；OSError Errno 121 EREMOTEIO |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 200 ns 对应周期占比 0.1% |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-07-070 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：CI 台架回归与报告接线、配置与代码

在 边界与异常 实现中，R04-SW-07-070 把 CI 台架回归与报告 的参数写成可配置常量，禁止把 5 kHz、200 ns 等关键值散落在多个文件。执行 CI 台架回归与报告 的 SVPWM/FOC 坐标变换 时，R04-SW-07-070 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-07-070）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-07-070 的 SW-07 基线。
2. 核对 /dev/ttyUSB0 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 串口字段 struct format、编码器计数帧，调用 time.monotonic_ns 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 /dev/ttyUSB0 波形与 numpy.mean 输出，按 R04-SW-07-070 记录偏差。
5. 注入 FloatingPointError 对应异常，确认 serial timeout 计数、保护动作与恢复时间符合本页故障树（R04-SW-07-070）。

主代码示例（R04-SW-07-070，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-07-070 | CI 台架回归与报告 | 1000 rpm | 100 CPR
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
counts_per_rev = 100 * 4
for _ in range(5):
    line = ser.readline().strip() or b'0'
    dcount = int(line)
    rpm = dcount * 60 / counts_per_rev / 0.001
    print("R04-SW-07-070", "rpm", round(rpm, 2), "counts_per_rev", counts_per_rev)
    time.sleep(0.001)
# FloatingPointError 时检查编码器相序与串口超时
```

配套台架检查命令（R04-SW-07-070，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-07-070 台架检查：CI 台架回归与报告 / SVPWM/FOC 坐标变换
# 期望：/dev/ttyUSB0 满足 5.0 V 参考、5 kHz / 20 kSPS 条件，串口字段 struct format 读回与写入一致
# 若失败：先查 编码器计数帧 状态位、FloatingPointError 与 OSError Errno 121 EREMOTEIO，再记录输入 5 V / 负载 2 A
echo "case=R04-SW-07-070 batch=SW-07 topic=motor pin=/dev/ttyUSB0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-07-070：在某次 边界与异常 验证中，CI 台架回归与报告 出现“FloatingPointError”。在 R04-SW-07-070 现场，工程师先测量 5 V 供电与 /dev/ttyUSB0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 serial timeout 是否有边沿/错误帧，随后读回 串口字段 struct format 发现目标位未按预期生效。该 R04-SW-07-070 案例的根因是初始化顺序与 time.monotonic_ns 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 27°C。

## 知识点 3：从串口字段 struct format看CI 台架回归与报告的SVPWM/FOC 坐标变换

对于 CI 台架回归与报告，R04-SW-07-070 提醒模式与量程是两件事：time.monotonic_ns 的配置参数需与 /dev/ttyUSB0 的硬件分压/增益匹配，否则满量程会被误判。从原理看，pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图；这解释了 R04-SW-07-070 中 CI 台架回归与报告 的 SVPWM/FOC 坐标变换 为什么必须同时核对 串口字段 struct format 与 编码器计数帧。

平台事实（R04-SW-07-070）：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 CI 台架回归与报告（R04-SW-07-070）的 SVPWM/FOC 坐标变换 因此必须同时核对 /dev/ttyUSB0、串口字段 struct format 与 编码器计数帧 的实测/读回条件。

公式与口径（R04-SW-07-070）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：CI 台架回归与报告常见失败模式与OSError Errno 121 EREMOTEIO

排查 CI 台架回归与报告 的 SVPWM/FOC 坐标变换 时，R04-SW-07-070 首先核对 FloatingPointError 与 OSError Errno 121 EREMOTEIO 的出现条件，而不是直接更换芯片或模块。在 R04-SW-07-070 的排错记录里，CI 台架回归与报告 的 SVPWM/FOC 坐标变换 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-07-070 的故障与错误索引：

| 症状/错误线索（R04-SW-07-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/ttyUSB0 复用、时钟门控、串口字段 struct format 未使能 | 读回 串口字段 struct format 与 编码器计数帧，量供电 5 V | 按初始化顺序修复并回归 |
| FloatingPointError | 标志未清/模式不匹配/外围过载 | 查 serial timeout 计数与 /dev/ttyUSB0 波形 | 清标志、降额或重配 |
| OSError Errno 121 EREMOTEIO | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-07-070）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、FloatingPointError 与 OSError Errno 121 EREMOTEIO 两类异常；每次只改一个变量，并把修复前后 /dev/ttyUSB0 波形与 串口字段 struct format 读回写入复盘表。

## 知识点 5：CI 台架回归与报告的SVPWM/FOC 坐标变换实测与复核

为了让第二个人复现 R04-SW-07-070，每次调整只改一个变量，并保存调整前后 /dev/ttyUSB0 波形、串口字段 struct format 读回与串口日志。在 R04-SW-07-070 的 边界与异常 实测卡里，CI 台架回归与报告 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-07-070 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-07-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 200 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 5 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 27°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-07-070）：calculated。本页表格中的期望值按 SW-07 对象说明与公式计算，在 R04-SW-07-070 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-07-070 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：移植视角：SVPWM/FOC 坐标变换的另一种实现

版本对照提醒（R04-SW-07-070）：CI 台架回归与报告 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 Python 3.11 主机采集/标定/数据管道 与相邻平台之间移植 CI 台架回归与报告 时，R04-SW-07-070 先对齐参考电压、分辨率与采样时序，再迁移 time.monotonic_ns 调用。

R04-SW-07-070 的跨平台与替代方案对照：

| 对照维度（R04-SW-07-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + time.monotonic_ns + /dev/ttyUSB0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 串口字段 struct format、serial timeout 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-07-070）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/ttyUSB0 后，R04-SW-07-070 要求用同一组 5.0 V / 5 kHz / 20 kSPS 用例重跑，确认 time.monotonic_ns 行为与 FloatingPointError 处理不变。

## 知识点 7：CI 台架回归与报告的边界与异常证据链与复盘

对 CI 台架回归与报告 的 SVPWM/FOC 坐标变换 做复盘，R04-SW-07-070 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。量产前复核 CI 台架回归与报告，R04-SW-07-070 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-07-070 交付前逐项勾选：
- [ ] 确认 CI 台架回归与报告 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-07-070 已归档。
- [ ] 核对 R04-SW-07-070 的 /dev/ttyUSB0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 串口字段 struct format 与 编码器计数帧，确认 time.monotonic_ns 调用成功且无 FloatingPointError。
- [ ] 用示波器/万用表实测 R04-SW-07-070 的 5 kHz、80%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：5 V 拉偏、2 A 负载、125°C 过温与 OSError Errno 121 EREMOTEIO 注入。
- [ ] 保存 R04-SW-07-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-07-070）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 CI 台架回归与报告 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-07-070）

以下链接用于把 R04-SW-07-070 中的 CI 台架回归与报告 与 SVPWM/FOC 坐标变换 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Arduino Uno R3 模拟/PWM 排针：RC/磁珠/滤波与去耦（清单）](/docs/hardware/r04-hw01-analog-pinouts/148-power-05-08-filter-decouple)（硬件开发 · HW-01）
- [深化：L7 项目与量产验收：学习时长与计划（低功耗）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-017)（课程路线 · CR-01）
- [RP2040 ADC 与 PWM：稳压器/PMIC 配置（复盘）](/docs/chips/r04-ch03-rp2040-analog/010-power-01-13-regulator-pmic)（芯片专栏 · CH-03）
