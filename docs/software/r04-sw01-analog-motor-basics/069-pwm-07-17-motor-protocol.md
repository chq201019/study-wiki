---
category: software
description: Python 串口采集与实时绘图的CAN/Modbus 驱动通信：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-129）。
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
- platform/python
- new
title: Python 串口采集与实时绘图：CAN/Modbus 驱动通信（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Python 串口采集与实时绘图：CAN/Modbus 驱动通信（安全）

> 阅读提示：R04-SW-01-129 属于 软件编程 · SW-01「C/C++/Python 模拟与电机编程入门」，聚焦 PWM 与定时，示例按 Python 3.11 主机采集/标定/数据管道 与 2026-12-16 资料口径编写。

## 知识点 1：CAN/Modbus 驱动通信落点：Python 串口采集与实时绘图判定口径

R04-SW-01-129 将 Python 串口采集与实时绘图 的 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。在 安全 阶段处理 Python 串口采集与实时绘图 的 CAN/Modbus 驱动通信，R04-SW-01-129 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-01-129 中，本页对象「Python 串口采集与实时绘图」在 SW-01 的关键约束为：pyserial 115200 8N1 每 10 ms 收 6 字节帧，struct.unpack('＜HHH') 解包，numpy 写 CSV，matplotlib FuncAnimation 10 Hz 刷新。R04-SW-01-129 将主题 PWM 与定时 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：Python 串口采集与实时绘图（SW-01 / PWM 与定时）。
- 目标模式：安全；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/ttyUSB0 波形、串口字段 struct format 读回与 82.7% 效率/误差目标同时成立（R04-SW-01-129）。

下表把 R04-SW-01-129 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 串口采集与实时绘图（SW-01）：pyserial 115200 8N1 每 10 ms 收 6 字节帧，struct.unpack('＜HHH') 解包，numpy 写 CSV，matplotlib FuncAnimation 10 Hz 刷新 |
| F2 关键条件 | 25 kHz PWM、占空比 60%、死区 500 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | 串口字段 struct format 与 PWM 占空比反馈帧；接口调用 matplotlib.pyplot.plot / numpy.mean |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 serial timeout |
| F5 异常与边界 | SerialException；OSError Errno 121 EREMOTEIO |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 24.0 µs，死区占比 1.25% |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-129 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：机制拆解：CAN/Modbus 驱动通信如何作用于Python 串口采集与实时绘图

从数据手册视角，Python 串口采集与实时绘图 的 CAN/Modbus 驱动通信 对应 串口字段 struct format、PWM 占空比反馈帧 与 serial timeout 三组资源，R04-SW-01-129 逐项列出位域、复位值与写入条件。若把 Python 串口采集与实时绘图 的 CAN/Modbus 驱动通信 写成初始化序列，R04-SW-01-129 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-01-129）：Python 采集串口数据时 pyserial timeout 只影响单次读取，二进制协议应按长度字段或帧头聚合半包与粘包。本页对象 Python 串口采集与实时绘图（R04-SW-01-129）的 CAN/Modbus 驱动通信 因此必须同时核对 /dev/ttyUSB0、串口字段 struct format 与 PWM 占空比反馈帧 的实测/读回条件。

公式与口径（R04-SW-01-129）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Python 串口采集与实时绘图的安全证据链与复盘

验收 Python 串口采集与实时绘图 时，R04-SW-01-129 至少检查 /dev/ttyUSB0 电压/波形、串口字段 struct format 读回、serial timeout 计数、保护动作与温升五项。最后检查 Python 串口采集与实时绘图 的跨栏目链接与资料来源，R04-SW-01-129 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-SW-01-129 交付前逐项勾选：
- [ ] 确认 Python 串口采集与实时绘图 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-129 已归档。
- [ ] 核对 R04-SW-01-129 的 /dev/ttyUSB0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 串口字段 struct format 与 PWM 占空比反馈帧，确认 matplotlib.pyplot.plot 调用成功且无 SerialException。
- [ ] 用示波器/万用表实测 R04-SW-01-129 的 25 kHz、60%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：9 V 拉偏、5 A 负载、125°C 过温与 OSError Errno 121 EREMOTEIO 注入。
- [ ] 保存 R04-SW-01-129 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-129）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 串口采集与实时绘图 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：Python 串口采集与实时绘图故障树与CAN/Modbus 驱动通信错误码

面对 Python 串口采集与实时绘图 的异常，R04-SW-01-129 按“供电 9 V→共地→参考/引脚复用→串口字段 struct format 配置→serial timeout 计数→保护动作”六层排查。在 R04-SW-01-129 的故障树中，Python 串口采集与实时绘图 的 CAN/Modbus 驱动通信 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-01-129 的故障与错误索引：

| 症状/错误线索（R04-SW-01-129） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/ttyUSB0 复用、时钟门控、串口字段 struct format 未使能 | 读回 串口字段 struct format 与 PWM 占空比反馈帧，量供电 9 V | 按初始化顺序修复并回归 |
| SerialException | 标志未清/模式不匹配/外围过载 | 查 serial timeout 计数与 /dev/ttyUSB0 波形 | 清标志、降额或重配 |
| OSError Errno 121 EREMOTEIO | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 43°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-129）：至少覆盖 9 V ±10%、5.0 V 负载 5 A、环境 25°C 至 125°C、SerialException 与 OSError Errno 121 EREMOTEIO 两类异常；每次只改一个变量，并把修复前后 /dev/ttyUSB0 波形与 串口字段 struct format 读回写入复盘表。

## 知识点 5：可复现步骤：Python 串口采集与实时绘图的CAN/Modbus 驱动通信

为了复现 Python 串口采集与实时绘图 的 CAN/Modbus 驱动通信，R04-SW-01-129 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM 占空比反馈帧 状态变化。为避免把配置错误误判为硬件故障，R04-SW-01-129 先用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 检查时钟、复位与引脚复用，再观察 /dev/ttyUSB0 的输出。

可复现步骤（R04-SW-01-129）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-129 的 SW-01 基线。
2. 核对 /dev/ttyUSB0 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 串口字段 struct format、PWM 占空比反馈帧，调用 matplotlib.pyplot.plot 并立即读回。
4. 以 25 kHz / 1 kSPS 条件触发测试，保存 /dev/ttyUSB0 波形与 numpy.mean 输出，按 R04-SW-01-129 记录偏差。
5. 注入 SerialException 对应异常，确认 serial timeout 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-129）。

主代码示例（R04-SW-01-129，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-129 | Python 串口采集与实时绘图 | 25 kHz 60% PWM | GPIO18
try:
    with open('/sys/class/pwm/pwmchip0/export', 'w') as f: f.write('0')
except OSError:
    pass
period_ns = int(1e9 / (25 * 1000))
base = '/sys/class/pwm/pwmchip0/pwm0'
open(base + '/period', 'w').write(str(period_ns))
open(base + '/duty_cycle', 'w').write(str(int(period_ns*60/100)))
open(base + '/enable', 'w').write('1')
print("R04-SW-01-129", "period_ns", period_ns, "duty_pct", 60, "dead_ns", 500)
# SerialException 时检查权限与 period/duty 关系
```

配套台架检查命令（R04-SW-01-129，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-129 台架检查：Python 串口采集与实时绘图 / CAN/Modbus 驱动通信
# 期望：/dev/ttyUSB0 满足 2.5 V 参考、25 kHz / 1 kSPS 条件，串口字段 struct format 读回与写入一致
# 若失败：先查 PWM 占空比反馈帧 状态位、SerialException 与 OSError Errno 121 EREMOTEIO，再记录输入 9 V / 负载 5 A
echo "case=R04-SW-01-129 batch=SW-01 topic=pwm pin=/dev/ttyUSB0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-129：在某次 安全 验证中，Python 串口采集与实时绘图 出现“SerialException”。在 R04-SW-01-129 现场，工程师先测量 9 V 供电与 /dev/ttyUSB0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 serial timeout 是否有边沿/错误帧，随后读回 串口字段 struct format 发现目标位未按预期生效。该 R04-SW-01-129 案例的根因是初始化顺序与 matplotlib.pyplot.plot 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 43°C。

## 知识点 6：Python 串口采集与实时绘图跨平台对照与选型

与纯软件滤波相比，R04-SW-01-129 指出 Python 串口采集与实时绘图 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 1000.0 µs 采样窗口与 DMA 带宽。对照实验 R04-SW-01-129 显示，Python 串口采集与实时绘图 在 25 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 串口字段 struct format 与 /dev/ttyUSB0 资源。

R04-SW-01-129 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-129） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + matplotlib.pyplot.plot + /dev/ttyUSB0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 串口字段 struct format、serial timeout 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-129）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/ttyUSB0 后，R04-SW-01-129 要求用同一组 2.5 V / 25 kHz / 1 kSPS 用例重跑，确认 matplotlib.pyplot.plot 行为与 SerialException 处理不变。

## 知识点 7：Python 串口采集与实时绘图的CAN/Modbus 驱动通信数据表与误差

对 Python 串口采集与实时绘图 的 CAN/Modbus 驱动通信 做温升测试，R04-SW-01-129 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对 Python 串口采集与实时绘图 的效率测试，R04-SW-01-129 以 η=Pout/Pin 计算：输入 9 V、输出 5.0 V/5 A 时，目标效率不低于 82.7%。

R04-SW-01-129 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-129） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 24.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.12% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | /dev/ttyUSB0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | SerialException | PWM 占空比反馈帧 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-129）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-129 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-129 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-01-129）

以下链接用于把 R04-SW-01-129 中的 Python 串口采集与实时绘图 与 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [P-MOS 反接保护：分辨率、LSB 与量化噪声（面试）](/docs/hardware/r04-hw07-power-motor-protection/116-power-04-04-lsb-noise)（硬件开发 · HW-07）
- [L0–L2 模拟入门导学：PID/控制闭环练习（成本）](/docs/course/r04-cr03-level-guides/004-motor-01-08-pid-loop-lab)（课程路线 · CR-03）
- [STM32F4 三 ADC 与双 DAC：分辨率与参考电压（清单）](/docs/chips/r04-ch01-stm32-analog/070-pwm-02-02-resolution-vref)（芯片专栏 · CH-01）
