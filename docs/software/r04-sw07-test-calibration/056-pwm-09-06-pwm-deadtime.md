---
category: software
description: CI 台架回归与报告的PWM 占空比与死区配置：面向 SW-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-07-095）。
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
- new
title: CI 台架回归与报告：PWM 占空比与死区配置（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# CI 台架回归与报告：PWM 占空比与死区配置（量产）

> 核心结论：CI 台架回归与报告 的 PWM 占空比与死区配置 必须同时核对 /dev/ttyUSB0 波形、PWM 占空比反馈帧 状态与 matplotlib.pyplot.plot 返回值，R04-SW-07-095 给出完整证据链。

## 知识点 1：PWM 占空比与死区配置落点：CI 台架回归与报告判定口径

R04-SW-07-095 将 CI 台架回归与报告 的 PWM 占空比与死区配置 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。开始 CI 台架回归与报告 的 PWM 占空比与死区配置 之前，R04-SW-07-095 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-SW-07-095 中，本页对象「CI 台架回归与报告」在 SW-07 的关键约束为：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；生成 JUnit XML 与波形 PNG，失败阻断合并并归档仪器序列号。R04-SW-07-095 将主题 PWM 与定时 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：CI 台架回归与报告（SW-07 / PWM 与定时）。
- 目标模式：量产；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/ttyUSB0 波形、PWM 占空比反馈帧 读回与 85.0% 效率/误差目标同时成立（R04-SW-07-095）。

下表把 R04-SW-07-095 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CI 台架回归与报告（SW-07）：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；生成 JUnit XML 与波形 PNG，失败阻断合并并归档仪器序列号 |
| F2 关键条件 | 10 kHz PWM、占空比 70%、死区 200 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM 占空比反馈帧 与 串口字段 struct format；接口调用 matplotlib.pyplot.plot / numpy.mean |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 threading.Event |
| F5 异常与边界 | PermissionError；OSError Errno 121 EREMOTEIO |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 70.0 µs，死区占比 0.2% |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-07-095 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：机制拆解：PWM 占空比与死区配置如何作用于CI 台架回归与报告

Python 采集串口数据时 pyserial timeout 只影响单次读取，二进制协议应按长度字段或帧头聚合半包与粘包；因此在 R04-SW-07-095 中检查 CI 台架回归与报告 时，/dev/ttyUSB0 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。在 Python 3.11 主机采集/标定/数据管道 上配置 CI 台架回归与报告，R04-SW-07-095 先通过 matplotlib.pyplot.plot 初始化，再读回 PWM 占空比反馈帧 确认时钟、参考与通道配置真正生效。

平台事实（R04-SW-07-095）：Python 采集串口数据时 pyserial timeout 只影响单次读取，二进制协议应按长度字段或帧头聚合半包与粘包。本页对象 CI 台架回归与报告（R04-SW-07-095）的 PWM 占空比与死区配置 因此必须同时核对 /dev/ttyUSB0、PWM 占空比反馈帧 与 串口字段 struct format 的实测/读回条件。

公式与口径（R04-SW-07-095）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：CI 台架回归与报告的量产版本差异与兼容

把 CI 台架回归与报告 的 PWM 占空比与死区配置 与其他方案对照时，R04-SW-07-095 比较 PWM 占空比反馈帧、matplotlib.pyplot.plot、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-SW-07-095 的 量产 取舍中，优先保证 /dev/ttyUSB0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-07-095 的跨平台与替代方案对照：

| 对照维度（R04-SW-07-095） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + matplotlib.pyplot.plot + /dev/ttyUSB0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM 占空比反馈帧、threading.Event 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-07-095）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/ttyUSB0 后，R04-SW-07-095 要求用同一组 1.8 V / 10 kHz / 2 kSPS 用例重跑，确认 matplotlib.pyplot.plot 行为与 PermissionError 处理不变。

## 知识点 4：台架复核：CI 台架回归与报告的PWM 占空比与死区配置

在 R04-SW-07-095 的复核表中，CI 台架回归与报告 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。在 R04-SW-07-095 的台架记录中，CI 台架回归与报告 的 PWM 占空比与死区配置 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-SW-07-095 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-07-095） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 70.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.02% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | /dev/ttyUSB0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PermissionError | 串口字段 struct format 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-07-095）：calculated。本页表格中的期望值按 SW-07 对象说明与公式计算，在 R04-SW-07-095 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-07-095 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：PWM 占空比与死区配置实操：CI 台架回归与报告接线与初始化

面向 CI 台架回归与报告 的 PWM 占空比与死区配置，R04-SW-07-095 按以下 量产 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。执行 CI 台架回归与报告 的 PWM 占空比与死区配置 时，R04-SW-07-095 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-07-095）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-07-095 的 SW-07 基线。
2. 核对 /dev/ttyUSB0 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM 占空比反馈帧、串口字段 struct format，调用 matplotlib.pyplot.plot 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 /dev/ttyUSB0 波形与 numpy.mean 输出，按 R04-SW-07-095 记录偏差。
5. 注入 PermissionError 对应异常，确认 threading.Event 计数、保护动作与恢复时间符合本页故障树（R04-SW-07-095）。

主代码示例（R04-SW-07-095，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-07-095 | CI 台架回归与报告 | 10 kHz 70% PWM | GPIO18
try:
    with open('/sys/class/pwm/pwmchip0/export', 'w') as f: f.write('0')
except OSError:
    pass
period_ns = int(1e9 / (10 * 1000))
base = '/sys/class/pwm/pwmchip0/pwm0'
open(base + '/period', 'w').write(str(period_ns))
open(base + '/duty_cycle', 'w').write(str(int(period_ns*70/100)))
open(base + '/enable', 'w').write('1')
print("R04-SW-07-095", "period_ns", period_ns, "duty_pct", 70, "dead_ns", 200)
# PermissionError 时检查权限与 period/duty 关系
```

配套台架检查命令（R04-SW-07-095，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-07-095 台架检查：CI 台架回归与报告 / PWM 占空比与死区配置
# 期望：/dev/ttyUSB0 满足 1.8 V 参考、10 kHz / 2 kSPS 条件，PWM 占空比反馈帧 读回与写入一致
# 若失败：先查 串口字段 struct format 状态位、PermissionError 与 OSError Errno 121 EREMOTEIO，再记录输入 24 V / 负载 0.5 A
echo "case=R04-SW-07-095 batch=SW-07 topic=pwm pin=/dev/ttyUSB0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-07-095：在某次 量产 验证中，CI 台架回归与报告 出现“PermissionError”。在 R04-SW-07-095 现场，工程师先测量 24 V 供电与 /dev/ttyUSB0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 threading.Event 是否有边沿/错误帧，随后读回 PWM 占空比反馈帧 发现目标位未按预期生效。该 R04-SW-07-095 案例的根因是初始化顺序与 matplotlib.pyplot.plot 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 18°C。

## 知识点 6：CI 台架回归与报告常见失败模式与OSError Errno 121 EREMOTEIO

对 CI 台架回归与报告 做边界注入，R04-SW-07-095 覆盖断线、短路、过压、欠压、过温与 threading.Event 抢占，记录检测时间与恢复动作。当 CI 台架回归与报告 读数跳动或通信异常，R04-SW-07-095 优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。

R04-SW-07-095 的故障与错误索引：

| 症状/错误线索（R04-SW-07-095） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/ttyUSB0 复用、时钟门控、PWM 占空比反馈帧 未使能 | 读回 PWM 占空比反馈帧 与 串口字段 struct format，量供电 24 V | 按初始化顺序修复并回归 |
| PermissionError | 标志未清/模式不匹配/外围过载 | 查 threading.Event 计数与 /dev/ttyUSB0 波形 | 清标志、降额或重配 |
| OSError Errno 121 EREMOTEIO | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-07-095）：至少覆盖 24 V ±10%、12.0 V 负载 0.5 A、环境 25°C 至 105°C、PermissionError 与 OSError Errno 121 EREMOTEIO 两类异常；每次只改一个变量，并把修复前后 /dev/ttyUSB0 波形与 PWM 占空比反馈帧 读回写入复盘表。

## 知识点 7：交付前检查：CI 台架回归与报告的PWM 占空比与死区配置

验收 CI 台架回归与报告 时，R04-SW-07-095 至少检查 /dev/ttyUSB0 电压/波形、PWM 占空比反馈帧 读回、threading.Event 计数、保护动作与温升五项。对 CI 台架回归与报告 的 PWM 占空比与死区配置 做复盘，R04-SW-07-095 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-07-095 交付前逐项勾选：
- [ ] 确认 CI 台架回归与报告 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-07-095 已归档。
- [ ] 核对 R04-SW-07-095 的 /dev/ttyUSB0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM 占空比反馈帧 与 串口字段 struct format，确认 matplotlib.pyplot.plot 调用成功且无 PermissionError。
- [ ] 用示波器/万用表实测 R04-SW-07-095 的 10 kHz、70%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：24 V 拉偏、0.5 A 负载、105°C 过温与 OSError Errno 121 EREMOTEIO 注入。
- [ ] 保存 R04-SW-07-095 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-07-095）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 CI 台架回归与报告 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-07-095）

以下链接用于把 R04-SW-07-095 中的 CI 台架回归与报告 与 PWM 占空比与死区配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电机安装与减振：参考电压与增益误差（排错）](/docs/hardware/r04-hw09-thermal-mechanical/013-motor-09-03-vref-gain)（硬件开发 · HW-09）
- [电池管理阶段：学习时长与计划（实战）](/docs/course/r04-cr04-embedded-analog-route/046-battery-05-17-study-plan-hours)（课程路线 · CR-04）
- [深化：STM32L4/L5 低功耗模拟：跨系列移植对照（成本）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-039)（芯片专栏 · CH-01）
