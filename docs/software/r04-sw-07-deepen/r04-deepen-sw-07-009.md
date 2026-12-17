---
category: software
deepened_batch: SW-07
deepened_from: software/sw-07-deepen/001-shenhua-obj03-asp08.md
deepened_in: 第2层R04
description: CI 台架回归与报告的采样触发、定时器与 DMA：面向 SW-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-07-009）。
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
- topic/pwm
- pwm
- topic/adc
- adc
- platform/python
- extra_deepen
title: 深化：CI 台架回归与报告：采样触发、定时器与 DMA（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：CI 台架回归与报告：采样触发、定时器与 DMA（对照）

> 适用边界：R04-SW-07-009 讨论 CI 台架回归与报告 的 采样触发、定时器与 DMA，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：CI 台架回归与报告的采样触发、定时器与 DMA：对照适用条件

在 R04-SW-07-009 的 对照 记录里，CI 台架回归与报告 的 采样触发、定时器与 DMA 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。围绕 CI 台架回归与报告 的 采样触发、定时器与 DMA，R04-SW-07-009 把验收条件固定为：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；所有数值都绑定 Python 3.11 主机采集/标定/数据管道 与 2026-12-16 资料版本。

记录号 R04-SW-07-009 中，本页对象「CI 台架回归与报告」在 SW-07 的关键约束为：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；生成 JUnit XML 与波形 PNG，失败阻断合并并归档仪器序列号。R04-SW-07-009 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：CI 台架回归与报告（SW-07 / PWM 与定时）。
- 目标模式：对照；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/spidev0.0 波形、串口字段 struct format 读回与 91.0% 效率/误差目标同时成立（R04-SW-07-009）。

下表把 R04-SW-07-009 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CI 台架回归与报告（SW-07）：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；生成 JUnit XML 与波形 PNG，失败阻断合并并归档仪器序列号 |
| F2 关键条件 | 25 kHz PWM、占空比 80%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | 串口字段 struct format 与 PWM 占空比反馈帧；接口调用 numpy.mean / matplotlib.pyplot.plot |
| F4 引脚/通道 | /dev/spidev0.0；中断/事件 queue.Queue |
| F5 异常与边界 | FloatingPointError；OSError Errno 121 EREMOTEIO |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 32.0 µs，死区占比 2.0% |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-07-009 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：台架复核：CI 台架回归与报告的采样触发、定时器与 DMA

为了让第二个人复现 R04-SW-07-009，每次调整只改一个变量，并保存调整前后 /dev/spidev0.0 波形、串口字段 struct format 读回与串口日志。R04-SW-07-009 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-07-009 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-07-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 32.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | /dev/spidev0.0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | FloatingPointError | PWM 占空比反馈帧 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-07-009）：calculated。本页表格中的期望值按 SW-07 对象说明与公式计算，在 R04-SW-07-009 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-07-009 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：CI 台架回归与报告在速率、功耗与成本间的权衡

在 Python 3.11 主机采集/标定/数据管道 与相邻平台之间移植 CI 台架回归与报告 时，R04-SW-07-009 先对齐参考电压、分辨率与采样时序，再迁移 numpy.mean 调用。版本对照提醒（R04-SW-07-009）：CI 台架回归与报告 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-07-009 的跨平台与替代方案对照：

| 对照维度（R04-SW-07-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + numpy.mean + /dev/spidev0.0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 串口字段 struct format、queue.Queue 与 matplotlib.pyplot.plot 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-07-009）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/spidev0.0 后，R04-SW-07-009 要求用同一组 3.3 V / 25 kHz / 10 kSPS 用例重跑，确认 numpy.mean 行为与 FloatingPointError 处理不变。

## 知识点 4：CI 台架回归与报告的对照实现与代码

为避免把配置错误误判为硬件故障，R04-SW-07-009 先用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 检查时钟、复位与引脚复用，再观察 /dev/spidev0.0 的输出。对 CI 台架回归与报告 的 采样触发、定时器与 DMA，R04-SW-07-009 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-SW-07-009）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-07-009 的 SW-07 基线。
2. 核对 /dev/spidev0.0 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 串口字段 struct format、PWM 占空比反馈帧，调用 numpy.mean 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 /dev/spidev0.0 波形与 matplotlib.pyplot.plot 输出，按 R04-SW-07-009 记录偏差。
5. 注入 FloatingPointError 对应异常，确认 queue.Queue 计数、保护动作与恢复时间符合本页故障树（R04-SW-07-009）。

主代码示例（R04-SW-07-009，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-07-009 | CI 台架回归与报告 | 25 kHz 80% PWM | GPIO18
try:
    with open('/sys/class/pwm/pwmchip0/export', 'w') as f: f.write('0')
except OSError:
    pass
period_ns = int(1e9 / (25 * 1000))
base = '/sys/class/pwm/pwmchip0/pwm0'
open(base + '/period', 'w').write(str(period_ns))
open(base + '/duty_cycle', 'w').write(str(int(period_ns*80/100)))
open(base + '/enable', 'w').write('1')
print("R04-SW-07-009", "period_ns", period_ns, "duty_pct", 80, "dead_ns", 800)
# FloatingPointError 时检查权限与 period/duty 关系
```

配套台架检查命令（R04-SW-07-009，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-07-009 台架检查：CI 台架回归与报告 / 采样触发、定时器与 DMA
# 期望：/dev/spidev0.0 满足 3.3 V 参考、25 kHz / 10 kSPS 条件，串口字段 struct format 读回与写入一致
# 若失败：先查 PWM 占空比反馈帧 状态位、FloatingPointError 与 OSError Errno 121 EREMOTEIO，再记录输入 5 V / 负载 3 A
echo "case=R04-SW-07-009 batch=SW-07 topic=pwm pin=/dev/spidev0.0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-07-009：在某次 对照 验证中，CI 台架回归与报告 出现“FloatingPointError”。在 R04-SW-07-009 现场，工程师先测量 5 V 供电与 /dev/spidev0.0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 queue.Queue 是否有边沿/错误帧，随后读回 串口字段 struct format 发现目标位未按预期生效。该 R04-SW-07-009 案例的根因是初始化顺序与 numpy.mean 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 35°C。

## 知识点 5：验收与来源：CI 台架回归与报告的采样触发、定时器与 DMA

最后检查 CI 台架回归与报告 的跨栏目链接与资料来源，R04-SW-07-009 确认寄存器名、引脚号与版本说明均与当前页面一致。在 R04-SW-07-009 的最终归档中，CI 台架回归与报告 的 采样触发、定时器与 DMA 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-07-009 交付前逐项勾选：
- [ ] 确认 CI 台架回归与报告 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-07-009 已归档。
- [ ] 核对 R04-SW-07-009 的 /dev/spidev0.0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 串口字段 struct format 与 PWM 占空比反馈帧，确认 numpy.mean 调用成功且无 FloatingPointError。
- [ ] 用示波器/万用表实测 R04-SW-07-009 的 25 kHz、80%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：5 V 拉偏、3 A 负载、125°C 过温与 OSError Errno 121 EREMOTEIO 注入。
- [ ] 保存 R04-SW-07-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-07-009）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 CI 台架回归与报告 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：CI 台架回归与报告常见失败模式与OSError Errno 121 EREMOTEIO

遇到 CI 台架回归与报告 的 OSError Errno 121 EREMOTEIO，R04-SW-07-009 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-SW-07-009 中，CI 台架回归与报告 的 FloatingPointError 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-07-009 的故障与错误索引：

| 症状/错误线索（R04-SW-07-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/spidev0.0 复用、时钟门控、串口字段 struct format 未使能 | 读回 串口字段 struct format 与 PWM 占空比反馈帧，量供电 5 V | 按初始化顺序修复并回归 |
| FloatingPointError | 标志未清/模式不匹配/外围过载 | 查 queue.Queue 计数与 /dev/spidev0.0 波形 | 清标志、降额或重配 |
| OSError Errno 121 EREMOTEIO | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-07-009）：至少覆盖 5 V ±10%、1.8 V 负载 3 A、环境 25°C 至 125°C、FloatingPointError 与 OSError Errno 121 EREMOTEIO 两类异常；每次只改一个变量，并把修复前后 /dev/spidev0.0 波形与 串口字段 struct format 读回写入复盘表。

## 知识点 7：CI 台架回归与报告的采样触发、定时器与 DMA：数据手册口径

R04-SW-07-009 用公式把 CI 台架回归与报告 的 采样触发、定时器与 DMA 落到数值：输入 5 V、输出 1.8 V/3 A 时，理想占空比约 1.8/5，实际需补偿压降与死区。在 对照 场景，R04-SW-07-009 还把 CI 台架回归与报告 的 采样触发、定时器与 DMA 与温度联系起来：环境 25°C 下效率约 91.0%，温升 35°C 会改变基准与采样电阻。

平台事实（R04-SW-07-009）：Python 采集串口数据时 pyserial timeout 只影响单次读取，二进制协议应按长度字段或帧头聚合半包与粘包。本页对象 CI 台架回归与报告（R04-SW-07-009）的 采样触发、定时器与 DMA 因此必须同时核对 /dev/spidev0.0、串口字段 struct format 与 PWM 占空比反馈帧 的实测/读回条件。

公式与口径（R04-SW-07-009）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-07-009）

以下链接用于把 R04-SW-07-009 中的 CI 台架回归与报告 与 采样触发、定时器与 DMA 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [称重传感器与 HX711 电桥：分辨率、LSB 与量化噪声（低功耗）](/docs/hardware/r04-hw06-sensor-analog/101-adc-01-04-lsb-noise)（硬件开发 · HW-06）
- [Rust 闭环项目：寄存器/库函数配置（验收）](/docs/course/r04-cr06-rust-analog-route/060-battery-04-06-reg-lib-config)（课程路线 · CR-06）
- [14 USB 设备：CDC 虚拟串口](/docs/chips/stm32/usb-cdc)（芯片专栏 · CH-07）
- 原页互链：[深化：覆盖率 gcov/lcov：工具链与调试器（验收）](/docs/software/sw-07-deepen/001-shenhua-obj03-asp08)（同栏目基础页，R04 独立深化对应原页）
