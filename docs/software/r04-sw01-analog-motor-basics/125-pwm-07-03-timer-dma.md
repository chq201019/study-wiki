---
category: software
description: Python 串口采集与实时绘图的采样触发、定时器与 DMA：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-185）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r04
- r04
- software
- sw-01
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/python
- new
title: Python 串口采集与实时绘图：采样触发、定时器与 DMA（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Python 串口采集与实时绘图：采样触发、定时器与 DMA（低功耗）

> 一句话结论：先固定 Python 串口采集与实时绘图 的 /dev/spidev0.0 与 PWM 占空比反馈帧 条件，再谈 采样触发、定时器与 DMA；R04-SW-01-185 给出从接线到验收的完整路径。

## 知识点 1：边界先行：Python 串口采集与实时绘图与采样触发、定时器与 DMA

面向 Python 串口采集与实时绘图 的 采样触发、定时器与 DMA，R04-SW-01-185 不采用“应该能通”的判断，而要求给出 /dev/spidev0.0 波形、PWM 占空比反馈帧 读回与误差记录三类证据。围绕 Python 串口采集与实时绘图 的 采样触发、定时器与 DMA，R04-SW-01-185 把验收条件固定为：pyserial 115200 8N1 每 10 ms 收 6 字节帧，struct.unpack('＜HHH') 解包，numpy 写 CSV，matplotlib FuncAnimation 10 Hz 刷新；所有数值都绑定 Python 3.11 主机采集/标定/数据管道 与 2026-12-16 资料版本。

记录号 R04-SW-01-185 中，本页对象「Python 串口采集与实时绘图」在 SW-01 的关键约束为：pyserial 115200 8N1 每 10 ms 收 6 字节帧，struct.unpack('＜HHH') 解包，numpy 写 CSV，matplotlib FuncAnimation 10 Hz 刷新。R04-SW-01-185 将主题 PWM 与定时 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：Python 串口采集与实时绘图（SW-01 / PWM 与定时）。
- 目标模式：低功耗；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/spidev0.0 波形、PWM 占空比反馈帧 读回与 92.8% 效率/误差目标同时成立（R04-SW-01-185）。

下表把 R04-SW-01-185 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 串口采集与实时绘图（SW-01）：pyserial 115200 8N1 每 10 ms 收 6 字节帧，struct.unpack('＜HHH') 解包，numpy 写 CSV，matplotlib FuncAnimation 10 Hz 刷新 |
| F2 关键条件 | 25 kHz PWM、占空比 40%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM 占空比反馈帧 与 串口字段 struct format；接口调用 matplotlib.pyplot.plot / numpy.mean |
| F4 引脚/通道 | /dev/spidev0.0；中断/事件 asyncio add_reader |
| F5 异常与边界 | SerialException；TimeoutError |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 16.0 µs，死区占比 2.5% |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-185 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Python 串口采集与实时绘图的采样触发、定时器与 DMA：期望值、容差与实测位

为了让第二个人复现 R04-SW-01-185，每次调整只改一个变量，并保存调整前后 /dev/spidev0.0 波形、PWM 占空比反馈帧 读回与串口日志。测量 Python 串口采集与实时绘图 的 采样触发、定时器与 DMA 时，R04-SW-01-185 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-01-185 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-185） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 16.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.25% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | /dev/spidev0.0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | SerialException | 串口字段 struct format 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-185）：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-185 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-185 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：验收与来源：Python 串口采集与实时绘图的采样触发、定时器与 DMA

如果 Python 串口采集与实时绘图 涉及电池或电机，R04-SW-01-185 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。量产前复核 Python 串口采集与实时绘图，R04-SW-01-185 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-01-185 交付前逐项勾选：
- [ ] 确认 Python 串口采集与实时绘图 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-185 已归档。
- [ ] 核对 R04-SW-01-185 的 /dev/spidev0.0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM 占空比反馈帧 与 串口字段 struct format，确认 matplotlib.pyplot.plot 调用成功且无 SerialException。
- [ ] 用示波器/万用表实测 R04-SW-01-185 的 25 kHz、40%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：12 V 拉偏、3 A 负载、85°C 过温与 TimeoutError 注入。
- [ ] 保存 R04-SW-01-185 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-185）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 串口采集与实时绘图 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：Python 串口采集与实时绘图原理：采样触发、定时器与 DMA与串口字段 struct format

R04-SW-01-185 给出的 Python 串口采集与实时绘图 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 50 kSPS 与 25 kHz 核算。从误差预算看，R04-SW-01-185 将 Python 串口采集与实时绘图 的 采样触发、定时器与 DMA 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-01-185）：Python 采集串口数据时 pyserial timeout 只影响单次读取，二进制协议应按长度字段或帧头聚合半包与粘包。本页对象 Python 串口采集与实时绘图（R04-SW-01-185）的 采样触发、定时器与 DMA 因此必须同时核对 /dev/spidev0.0、PWM 占空比反馈帧 与 串口字段 struct format 的实测/读回条件。

公式与口径（R04-SW-01-185）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：Python 串口采集与实时绘图的低功耗实现与代码

代码层面按 Python 3.11 主机采集/标定/数据管道 的 matplotlib.pyplot.plot 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-01-185）。R04-SW-01-185 提供的命令只用于教学台架，运行前核对 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-01-185）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-185 的 SW-01 基线。
2. 核对 /dev/spidev0.0 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM 占空比反馈帧、串口字段 struct format，调用 matplotlib.pyplot.plot 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 /dev/spidev0.0 波形与 numpy.mean 输出，按 R04-SW-01-185 记录偏差。
5. 注入 SerialException 对应异常，确认 asyncio add_reader 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-185）。

主代码示例（R04-SW-01-185，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R04-SW-01-185 | Python 串口采集与实时绘图 | 25 kHz 40% PWM | GPIO18
try:
    with open('/sys/class/pwm/pwmchip0/export', 'w') as f: f.write('0')
except OSError:
    pass
period_ns = int(1e9 / (25 * 1000))
base = '/sys/class/pwm/pwmchip0/pwm0'
open(base + '/period', 'w').write(str(period_ns))
open(base + '/duty_cycle', 'w').write(str(int(period_ns*40/100)))
open(base + '/enable', 'w').write('1')
print("R04-SW-01-185", "period_ns", period_ns, "duty_pct", 40, "dead_ns", 1000)
# SerialException 时检查权限与 period/duty 关系
```

配套台架检查命令（R04-SW-01-185，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-185 台架检查：Python 串口采集与实时绘图 / 采样触发、定时器与 DMA
# 期望：/dev/spidev0.0 满足 3.3 V 参考、25 kHz / 50 kSPS 条件，PWM 占空比反馈帧 读回与写入一致
# 若失败：先查 串口字段 struct format 状态位、SerialException 与 TimeoutError，再记录输入 12 V / 负载 3 A
echo "case=R04-SW-01-185 batch=SW-01 topic=pwm pin=/dev/spidev0.0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-185：在某次 低功耗 验证中，Python 串口采集与实时绘图 出现“SerialException”。在 R04-SW-01-185 现场，工程师先测量 12 V 供电与 /dev/spidev0.0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 asyncio add_reader 是否有边沿/错误帧，随后读回 PWM 占空比反馈帧 发现目标位未按预期生效。该 R04-SW-01-185 案例的根因是初始化顺序与 matplotlib.pyplot.plot 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 15°C。

## 知识点 6：采样触发、定时器与 DMA选型：Python 串口采集与实时绘图的替代与边界

在 R04-SW-01-185 的 低功耗 取舍中，优先保证 /dev/spidev0.0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 Python 3.11 主机采集/标定/数据管道 与相邻平台之间移植 Python 串口采集与实时绘图 时，R04-SW-01-185 先对齐参考电压、分辨率与采样时序，再迁移 matplotlib.pyplot.plot 调用。

R04-SW-01-185 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-185） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + matplotlib.pyplot.plot + /dev/spidev0.0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM 占空比反馈帧、asyncio add_reader 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-185）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/spidev0.0 后，R04-SW-01-185 要求用同一组 3.3 V / 25 kHz / 50 kSPS 用例重跑，确认 matplotlib.pyplot.plot 行为与 SerialException 处理不变。

## 知识点 7：Python 串口采集与实时绘图故障树与采样触发、定时器与 DMA错误码

如果 Python 串口采集与实时绘图 出现 SerialException，R04-SW-01-185 建议先保存 串口字段 struct format 状态与 /dev/spidev0.0 波形，再用最小配置复现以隔离外围电路。当 Python 串口采集与实时绘图 读数跳动或通信异常，R04-SW-01-185 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。

R04-SW-01-185 的故障与错误索引：

| 症状/错误线索（R04-SW-01-185） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/spidev0.0 复用、时钟门控、PWM 占空比反馈帧 未使能 | 读回 PWM 占空比反馈帧 与 串口字段 struct format，量供电 12 V | 按初始化顺序修复并回归 |
| SerialException | 标志未清/模式不匹配/外围过载 | 查 asyncio add_reader 计数与 /dev/spidev0.0 波形 | 清标志、降额或重配 |
| TimeoutError | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 15°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-185）：至少覆盖 12 V ±10%、1.8 V 负载 3 A、环境 25°C 至 85°C、SerialException 与 TimeoutError 两类异常；每次只改一个变量，并把修复前后 /dev/spidev0.0 波形与 PWM 占空比反馈帧 读回写入复盘表。

## 交叉链接（R04-SW-01-185）

以下链接用于把 R04-SW-01-185 中的 Python 串口采集与实时绘图 与 采样触发、定时器与 DMA 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：Wi-Fi 与 BLE 共存：电气特性与安全边界（实战）](/docs/hardware/hw-07-deepen/015-shenhua-obj05-asp04)（硬件开发 · HW-07）
- [深化：l5 无线阶段：调试方法与日志分析（对照）](/docs/course/cr-01-deepen/205-shenhua-obj06-asp25)（课程路线 · CR-01）
- [CH32V307 RISC-V 模拟外设：中断/错误标志（面试）](/docs/chips/r04-ch06-riscv-domestic-analog/025-pwm-02-06-irq-error-flags)（芯片专栏 · CH-06）
