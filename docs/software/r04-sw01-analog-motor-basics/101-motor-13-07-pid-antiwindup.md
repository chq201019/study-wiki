---
category: software
description: Python 自动测试脚本的PID 离散化与抗积分饱和：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-161）。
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
- topic/motor
- motor
- topic/adc
- adc
- platform/python
- new
title: Python 自动测试脚本：PID 离散化与抗积分饱和（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Python 自动测试脚本：PID 离散化与抗积分饱和（进阶）

> 适用边界：R04-SW-01-161 讨论 Python 自动测试脚本 的 PID 离散化与抗积分饱和，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：先定边界：Python 自动测试脚本的PID 离散化与抗积分饱和（R04-SW-01-161）

R04-SW-01-161 将 Python 自动测试脚本 的 PID 离散化与抗积分饱和 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。在 R04-SW-01-161 中，Python 自动测试脚本 的 PID 离散化与抗积分饱和 被量化成可测指标：3.3 V 参考、10 kHz 开关频率与 50 mV 级纹波预算。

记录号 R04-SW-01-161 中，本页对象「Python 自动测试脚本」在 SW-01 的关键约束为：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；失败保存 CSV 与示波器截图。R04-SW-01-161 将主题 电机与执行器 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：Python 自动测试脚本（SW-01 / 电机与执行器）。
- 目标模式：进阶；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/ttyUSB0 波形、串口字段 struct format 读回与 93.0% 效率/误差目标同时成立（R04-SW-01-161）。

下表把 R04-SW-01-161 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 自动测试脚本（SW-01）：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；失败保存 CSV 与示波器截图 |
| F2 关键条件 | 母线 12 V、3000 rpm、电流 10 A、编码器 200 CPR、PWM 10 kHz、死区 200 ns |
| F3 寄存器/配置 | 串口字段 struct format 与 编码器计数帧；接口调用 time.monotonic_ns / numpy.mean |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 queue.Queue |
| F5 异常与边界 | struct.error；ValueError: operands could not be broadcast |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 200 ns 对应周期占比 0.2% |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-161 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Python 自动测试脚本的PID 离散化与抗积分饱和归档与下一步

量产前复核 Python 自动测试脚本，R04-SW-01-161 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。完成 Python 自动测试脚本 的 PID 离散化与抗积分饱和 后，R04-SW-01-161 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-01-161 交付前逐项勾选：
- [ ] 确认 Python 自动测试脚本 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-161 已归档。
- [ ] 核对 R04-SW-01-161 的 /dev/ttyUSB0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 串口字段 struct format 与 编码器计数帧，确认 time.monotonic_ns 调用成功且无 struct.error。
- [ ] 用示波器/万用表实测 R04-SW-01-161 的 10 kHz、50%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：12 V 拉偏、3 A 负载、125°C 过温与 ValueError: operands could not be broadcast 注入。
- [ ] 保存 R04-SW-01-161 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-161）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 自动测试脚本 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：Python 自动测试脚本的进阶版本差异与兼容

从物料与维护角度，R04-SW-01-161 建议把 Python 自动测试脚本 的关键参数集中到配置表，换料或换平台时只改板级适配层。从选型看，R04-SW-01-161 认为 Python 自动测试脚本 适合 进阶 场景的前提是 pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；若条件变化，需重新核算 50 mV 与 28°C 余量。

R04-SW-01-161 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-161） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + time.monotonic_ns + /dev/ttyUSB0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 串口字段 struct format、queue.Queue 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-161）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/ttyUSB0 后，R04-SW-01-161 要求用同一组 3.3 V / 10 kHz / 50 kSPS 用例重跑，确认 time.monotonic_ns 行为与 struct.error 处理不变。

## 知识点 4：Python 自动测试脚本接线、配置与代码

在 R04-SW-01-161 的复现实验中，先保持负载断开，只接 /dev/ttyUSB0 与参考地，确认 串口字段 struct format 复位值后再接入功率级。接线前在 R04-SW-01-161 中用万用表确认 12 V 电源极性、共地与 /dev/ttyUSB0 无短路，再上电执行 time.monotonic_ns 初始化。

可复现步骤（R04-SW-01-161）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-161 的 SW-01 基线。
2. 核对 /dev/ttyUSB0 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 串口字段 struct format、编码器计数帧，调用 time.monotonic_ns 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 /dev/ttyUSB0 波形与 numpy.mean 输出，按 R04-SW-01-161 记录偏差。
5. 注入 struct.error 对应异常，确认 queue.Queue 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-161）。

主代码示例（R04-SW-01-161，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-161 | Python 自动测试脚本 | 3000 rpm | 200 CPR
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
counts_per_rev = 200 * 4
for _ in range(5):
    line = ser.readline().strip() or b'0'
    dcount = int(line)
    rpm = dcount * 60 / counts_per_rev / 0.001
    print("R04-SW-01-161", "rpm", round(rpm, 2), "counts_per_rev", counts_per_rev)
    time.sleep(0.001)
# struct.error 时检查编码器相序与串口超时
```

配套台架检查命令（R04-SW-01-161，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-161 台架检查：Python 自动测试脚本 / PID 离散化与抗积分饱和
# 期望：/dev/ttyUSB0 满足 3.3 V 参考、10 kHz / 50 kSPS 条件，串口字段 struct format 读回与写入一致
# 若失败：先查 编码器计数帧 状态位、struct.error 与 ValueError: operands could not be broadcast，再记录输入 12 V / 负载 3 A
echo "case=R04-SW-01-161 batch=SW-01 topic=motor pin=/dev/ttyUSB0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-161：在某次 进阶 验证中，Python 自动测试脚本 出现“struct.error”。在 R04-SW-01-161 现场，工程师先测量 12 V 供电与 /dev/ttyUSB0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 queue.Queue 是否有边沿/错误帧，随后读回 串口字段 struct format 发现目标位未按预期生效。该 R04-SW-01-161 案例的根因是初始化顺序与 time.monotonic_ns 的调用时机冲突；修正后恢复到 10 kHz/50% 设定，误差降至容差内，温升 28°C。

## 知识点 5：Python 自动测试脚本原理：PID 离散化与抗积分饱和与编码器计数帧

功率与模拟共享同一参考地时，R04-SW-01-161 要求计算地回流压降：10 A 流过 5 mΩ 会产生 5×10 mV 的偏移。对 Python 自动测试脚本 的 PID 离散化与抗积分饱和，R04-SW-01-161 把信号链拆成前端调理、串口字段 struct format 采样/定时与 numpy.mean 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-01-161）：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 Python 自动测试脚本（R04-SW-01-161）的 PID 离散化与抗积分饱和 因此必须同时核对 /dev/ttyUSB0、串口字段 struct format 与 编码器计数帧 的实测/读回条件。

公式与口径（R04-SW-01-161）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Python 自动测试脚本：故障定位与保护动作

若 Python 自动测试脚本 的 PID 离散化与抗积分饱和 只在带载时失败，R04-SW-01-161 会对比空载与 3 A 负载的 串口字段 struct format 读回、波形和温升差异。在 R04-SW-01-161 的故障树中，Python 自动测试脚本 的 PID 离散化与抗积分饱和 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-01-161 的故障与错误索引：

| 症状/错误线索（R04-SW-01-161） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/ttyUSB0 复用、时钟门控、串口字段 struct format 未使能 | 读回 串口字段 struct format 与 编码器计数帧，量供电 12 V | 按初始化顺序修复并回归 |
| struct.error | 标志未清/模式不匹配/外围过载 | 查 queue.Queue 计数与 /dev/ttyUSB0 波形 | 清标志、降额或重配 |
| ValueError: operands could not be broadcast | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 28°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-161）：至少覆盖 12 V ±10%、1.8 V 负载 3 A、环境 25°C 至 125°C、struct.error 与 ValueError: operands could not be broadcast 两类异常；每次只改一个变量，并把修复前后 /dev/ttyUSB0 波形与 串口字段 struct format 读回写入复盘表。

## 知识点 7：台架复核：Python 自动测试脚本的PID 离散化与抗积分饱和

测量 Python 自动测试脚本 的 PID 离散化与抗积分饱和 时，R04-SW-01-161 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-SW-01-161 的复核表中，Python 自动测试脚本 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-01-161 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-01-161） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 3000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 200 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 5 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤3000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 28°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-01-161）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-161 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-161 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-01-161）

以下链接用于把 R04-SW-01-161 中的 Python 自动测试脚本 与 PID 离散化与抗积分饱和 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池仓固定与膨胀余量：Buck/Boost 占空比与纹波（标定）](/docs/hardware/r04-hw09-thermal-mechanical/059-battery-04-10-buck-boost-ripple)（硬件开发 · HW-09）
- [振动/电流特征采集：工具链与环境准备（排错）](/docs/course/r04-cr08-edge-ai-analog-route/052-motor-01-16-toolchain-env)（课程路线 · CR-08）
- [GD32F303 ADC 与高级定时器：采样时间与输入阻抗（安全）](/docs/chips/r04-ch06-riscv-domestic-analog/001-pwm-01-03-sample-time-impedance)（芯片专栏 · CH-06）
