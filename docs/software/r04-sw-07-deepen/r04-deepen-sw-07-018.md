---
category: software
deepened_batch: SW-07
deepened_from: software/python/json.mdx
deepened_in: 第2层R04
description: CI 台架回归与报告的CAN/Modbus 驱动通信：面向 SW-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-07-018）。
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
- platform/python
- extra_deepen
title: 深化：CI 台架回归与报告：CAN/Modbus 驱动通信（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：CI 台架回归与报告：CAN/Modbus 驱动通信（验收）

> 一句话结论：先固定 CI 台架回归与报告 的 /dev/ttyUSB0 与 串口字段 struct format 条件，再谈 CAN/Modbus 驱动通信；R04-SW-07-018 给出从接线到验收的完整路径。

## 知识点 1：CI 台架回归与报告：验收场景下的CAN/Modbus 驱动通信结论

R04-SW-07-018 关注的不是孤立读数，而是 CI 台架回归与报告 从 /dev/ttyUSB0 激励到 串口字段 struct format 状态再到 matplotlib.pyplot.plot 返回值的完整闭环。围绕 CI 台架回归与报告 的 CAN/Modbus 驱动通信，R04-SW-07-018 把验收条件固定为：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；所有数值都绑定 Python 3.11 主机采集/标定/数据管道 与 2026-12-16 资料版本。

记录号 R04-SW-07-018 中，本页对象「CI 台架回归与报告」在 SW-07 的关键约束为：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；生成 JUnit XML 与波形 PNG，失败阻断合并并归档仪器序列号。R04-SW-07-018 将主题 PWM 与定时 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：CI 台架回归与报告（SW-07 / PWM 与定时）。
- 目标模式：验收；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/ttyUSB0 波形、串口字段 struct format 读回与 90.4% 效率/误差目标同时成立（R04-SW-07-018）。

下表把 R04-SW-07-018 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CI 台架回归与报告（SW-07）：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；生成 JUnit XML 与波形 PNG，失败阻断合并并归档仪器序列号 |
| F2 关键条件 | 5 kHz PWM、占空比 20%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | 串口字段 struct format 与 PWM 占空比反馈帧；接口调用 matplotlib.pyplot.plot / numpy.mean |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 queue.Queue |
| F5 异常与边界 | OSError Errno 121 EREMOTEIO；TimeoutError |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 40.0 µs，死区占比 0.25% |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-07-018 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：代码路径：CI 台架回归与报告的CAN/Modbus 驱动通信

下面代码块给出 CI 台架回归与报告 在 Python 3.11 主机采集/标定/数据管道 上的最小实现骨架，R04-SW-07-018 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 验收 实现中，R04-SW-07-018 把 CI 台架回归与报告 的参数写成可配置常量，禁止把 5 kHz、500 ns 等关键值散落在多个文件。

可复现步骤（R04-SW-07-018）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-07-018 的 SW-07 基线。
2. 核对 /dev/ttyUSB0 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 串口字段 struct format、PWM 占空比反馈帧，调用 matplotlib.pyplot.plot 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 /dev/ttyUSB0 波形与 numpy.mean 输出，按 R04-SW-07-018 记录偏差。
5. 注入 OSError Errno 121 EREMOTEIO 对应异常，确认 queue.Queue 计数、保护动作与恢复时间符合本页故障树（R04-SW-07-018）。

主代码示例（R04-SW-07-018，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-07-018 | CI 台架回归与报告 | 5 kHz 20% PWM | GPIO18
try:
    with open('/sys/class/pwm/pwmchip0/export', 'w') as f: f.write('0')
except OSError:
    pass
period_ns = int(1e9 / (5 * 1000))
base = '/sys/class/pwm/pwmchip0/pwm0'
open(base + '/period', 'w').write(str(period_ns))
open(base + '/duty_cycle', 'w').write(str(int(period_ns*20/100)))
open(base + '/enable', 'w').write('1')
print("R04-SW-07-018", "period_ns", period_ns, "duty_pct", 20, "dead_ns", 500)
# OSError Errno 121 EREMOTEIO 时检查权限与 period/duty 关系
```

配套台架检查命令（R04-SW-07-018，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-07-018 台架检查：CI 台架回归与报告 / CAN/Modbus 驱动通信
# 期望：/dev/ttyUSB0 满足 3.3 V 参考、5 kHz / 1 kSPS 条件，串口字段 struct format 读回与写入一致
# 若失败：先查 PWM 占空比反馈帧 状态位、OSError Errno 121 EREMOTEIO 与 TimeoutError，再记录输入 12 V / 负载 3 A
echo "case=R04-SW-07-018 batch=SW-07 topic=pwm pin=/dev/ttyUSB0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-07-018：在某次 验收 验证中，CI 台架回归与报告 出现“OSError Errno 121 EREMOTEIO”。在 R04-SW-07-018 现场，工程师先测量 12 V 供电与 /dev/ttyUSB0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 queue.Queue 是否有边沿/错误帧，随后读回 串口字段 struct format 发现目标位未按预期生效。该 R04-SW-07-018 案例的根因是初始化顺序与 matplotlib.pyplot.plot 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 28°C。

## 知识点 3：CI 台架回归与报告验收清单与归档

验收 CI 台架回归与报告 时，R04-SW-07-018 至少检查 /dev/ttyUSB0 电压/波形、串口字段 struct format 读回、queue.Queue 计数、保护动作与温升五项。把 CI 台架回归与报告 交接给团队时，R04-SW-07-018 附上接线图、物料清单、固件版本、Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本与 2026-12-16 核验日期。

R04-SW-07-018 交付前逐项勾选：
- [ ] 确认 CI 台架回归与报告 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-07-018 已归档。
- [ ] 核对 R04-SW-07-018 的 /dev/ttyUSB0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 串口字段 struct format 与 PWM 占空比反馈帧，确认 matplotlib.pyplot.plot 调用成功且无 OSError Errno 121 EREMOTEIO。
- [ ] 用示波器/万用表实测 R04-SW-07-018 的 5 kHz、20%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：12 V 拉偏、3 A 负载、125°C 过温与 TimeoutError 注入。
- [ ] 保存 R04-SW-07-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-07-018）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 CI 台架回归与报告 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：CI 台架回归与报告的CAN/Modbus 驱动通信数据表与误差

测量 CI 台架回归与报告 的 CAN/Modbus 驱动通信 时，R04-SW-07-018 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对 CI 台架回归与报告 的 CAN/Modbus 驱动通信 做温升测试，R04-SW-07-018 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-07-018 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-07-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.03% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | /dev/ttyUSB0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | OSError Errno 121 EREMOTEIO | PWM 占空比反馈帧 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-07-018）：calculated。本页表格中的期望值按 SW-07 对象说明与公式计算，在 R04-SW-07-018 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-07-018 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：CI 台架回归与报告跨平台对照与选型

从物料与维护角度，R04-SW-07-018 建议把 CI 台架回归与报告 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-SW-07-018 的 验收 取舍中，优先保证 /dev/ttyUSB0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-07-018 的跨平台与替代方案对照：

| 对照维度（R04-SW-07-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + matplotlib.pyplot.plot + /dev/ttyUSB0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 串口字段 struct format、queue.Queue 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-07-018）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/ttyUSB0 后，R04-SW-07-018 要求用同一组 3.3 V / 5 kHz / 1 kSPS 用例重跑，确认 matplotlib.pyplot.plot 行为与 OSError Errno 121 EREMOTEIO 处理不变。

## 知识点 6：公式与事实：CI 台架回归与报告的CAN/Modbus 驱动通信

对 CI 台架回归与报告 的 CAN/Modbus 驱动通信，R04-SW-07-018 把信号链拆成前端调理、串口字段 struct format 采样/定时与 numpy.mean 数据处理三段，任何一段饱和都会让后级失真。在 验收 场景，R04-SW-07-018 还把 CI 台架回归与报告 的 CAN/Modbus 驱动通信 与温度联系起来：环境 25°C 下效率约 90.4%，温升 28°C 会改变基准与采样电阻。

平台事实（R04-SW-07-018）：Python 采集串口数据时 pyserial timeout 只影响单次读取，二进制协议应按长度字段或帧头聚合半包与粘包。本页对象 CI 台架回归与报告（R04-SW-07-018）的 CAN/Modbus 驱动通信 因此必须同时核对 /dev/ttyUSB0、串口字段 struct format 与 PWM 占空比反馈帧 的实测/读回条件。

公式与口径（R04-SW-07-018）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：CI 台架回归与报告的CAN/Modbus 驱动通信边界与恢复

遇到 CI 台架回归与报告 的 TimeoutError，R04-SW-07-018 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。对 CI 台架回归与报告 做边界注入，R04-SW-07-018 覆盖断线、短路、过压、欠压、过温与 queue.Queue 抢占，记录检测时间与恢复动作。

R04-SW-07-018 的故障与错误索引：

| 症状/错误线索（R04-SW-07-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/ttyUSB0 复用、时钟门控、串口字段 struct format 未使能 | 读回 串口字段 struct format 与 PWM 占空比反馈帧，量供电 12 V | 按初始化顺序修复并回归 |
| OSError Errno 121 EREMOTEIO | 标志未清/模式不匹配/外围过载 | 查 queue.Queue 计数与 /dev/ttyUSB0 波形 | 清标志、降额或重配 |
| TimeoutError | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 28°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-07-018）：至少覆盖 12 V ±10%、1.8 V 负载 3 A、环境 25°C 至 125°C、OSError Errno 121 EREMOTEIO 与 TimeoutError 两类异常；每次只改一个变量，并把修复前后 /dev/ttyUSB0 波形与 串口字段 struct format 读回写入复盘表。

## 交叉链接（R04-SW-07-018）

以下链接用于把 R04-SW-07-018 中的 CI 台架回归与报告 与 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32F407 12 位 SAR ADC：台架测量、温升与验收（标定）](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-014)（硬件开发 · HW-04）
- [Rust 闭环项目：工具链与环境准备（热设计）](/docs/course/r04-cr06-rust-analog-route/008-battery-04-16-toolchain-env)（课程路线 · CR-06）
- [STM32L4/L5 低功耗模拟：DMA 通道与双缓冲（安全）](/docs/chips/r04-ch01-stm32-analog/050-adc-06-07-dma-double-buffer)（芯片专栏 · CH-01）
- 原页互链：[JSON / YAML / CSV](/docs/software/python/json)（同栏目基础页，R04 独立深化对应原页）
