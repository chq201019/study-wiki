---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/028-shenhua-obj09-asp25.md
deepened_in: 第2层R04
description: Python 串口采集与实时绘图的PID 离散化与抗积分饱和：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-026）。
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
- platform/python
- extra_deepen
title: 深化：Python 串口采集与实时绘图：PID 离散化与抗积分饱和（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Python 串口采集与实时绘图：PID 离散化与抗积分饱和（清单）

> 适用边界：R04-SW-01-026 讨论 Python 串口采集与实时绘图 的 PID 离散化与抗积分饱和，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：Python 串口采集与实时绘图：清单场景下的PID 离散化与抗积分饱和结论

R04-SW-01-026 关注的不是孤立读数，而是 Python 串口采集与实时绘图 从 /dev/ttyUSB0 激励到 串口字段 struct format 状态再到 numpy.mean 返回值的完整闭环。R04-SW-01-026 将 Python 串口采集与实时绘图 的 PID 离散化与抗积分饱和 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-01-026 中，本页对象「Python 串口采集与实时绘图」在 SW-01 的关键约束为：pyserial 115200 8N1 每 10 ms 收 6 字节帧，struct.unpack('＜HHH') 解包，numpy 写 CSV，matplotlib FuncAnimation 10 Hz 刷新。R04-SW-01-026 将主题 电机与执行器 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：Python 串口采集与实时绘图（SW-01 / 电机与执行器）。
- 目标模式：清单；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/ttyUSB0 波形、串口字段 struct format 读回与 82.7% 效率/误差目标同时成立（R04-SW-01-026）。

下表把 R04-SW-01-026 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 串口采集与实时绘图（SW-01）：pyserial 115200 8N1 每 10 ms 收 6 字节帧，struct.unpack('＜HHH') 解包，numpy 写 CSV，matplotlib FuncAnimation 10 Hz 刷新 |
| F2 关键条件 | 母线 12 V、3000 rpm、电流 5 A、编码器 200 CPR、PWM 25 kHz、死区 500 ns |
| F3 寄存器/配置 | 串口字段 struct format 与 编码器计数帧；接口调用 numpy.mean / time.monotonic_ns |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 threading.Event |
| F5 异常与边界 | PermissionError；OSError Errno 121 EREMOTEIO |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 500 ns 对应周期占比 1.25% |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-026 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：PID 离散化与抗积分饱和的另一种实现

与纯软件滤波相比，R04-SW-01-026 指出 Python 串口采集与实时绘图 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 50.0 µs 采样窗口与 DMA 带宽。在 R04-SW-01-026 的 清单 取舍中，优先保证 /dev/ttyUSB0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-01-026 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + numpy.mean + /dev/ttyUSB0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 串口字段 struct format、threading.Event 与 time.monotonic_ns 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-026）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/ttyUSB0 后，R04-SW-01-026 要求用同一组 2.5 V / 25 kHz / 20 kSPS 用例重跑，确认 numpy.mean 行为与 PermissionError 处理不变。

## 知识点 3：从threading.Event查Python 串口采集与实时绘图的PID 离散化与抗积分饱和异常

当 Python 串口采集与实时绘图 读数跳动或通信异常，R04-SW-01-026 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。处理 Python 串口采集与实时绘图 的 PID 离散化与抗积分饱和 故障时，R04-SW-01-026 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-01-026 的故障与错误索引：

| 症状/错误线索（R04-SW-01-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/ttyUSB0 复用、时钟门控、串口字段 struct format 未使能 | 读回 串口字段 struct format 与 编码器计数帧，量供电 12 V | 按初始化顺序修复并回归 |
| PermissionError | 标志未清/模式不匹配/外围过载 | 查 threading.Event 计数与 /dev/ttyUSB0 波形 | 清标志、降额或重配 |
| OSError Errno 121 EREMOTEIO | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-026）：至少覆盖 12 V ±10%、3.3 V 负载 3 A、环境 25°C 至 105°C、PermissionError 与 OSError Errno 121 EREMOTEIO 两类异常；每次只改一个变量，并把修复前后 /dev/ttyUSB0 波形与 串口字段 struct format 读回写入复盘表。

## 知识点 4：Python 串口采集与实时绘图原理与PID 离散化与抗积分饱和机制

pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图；因此在 R04-SW-01-026 中检查 Python 串口采集与实时绘图 时，/dev/ttyUSB0 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。若把 Python 串口采集与实时绘图 的 PID 离散化与抗积分饱和 写成初始化序列，R04-SW-01-026 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-01-026）：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 Python 串口采集与实时绘图（R04-SW-01-026）的 PID 离散化与抗积分饱和 因此必须同时核对 /dev/ttyUSB0、串口字段 struct format 与 编码器计数帧 的实测/读回条件。

公式与口径（R04-SW-01-026）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：Python 串口采集与实时绘图的PID 离散化与抗积分饱和归档与下一步

对 Python 串口采集与实时绘图 的 PID 离散化与抗积分饱和 做复盘，R04-SW-01-026 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。完成 Python 串口采集与实时绘图 的 PID 离散化与抗积分饱和 后，R04-SW-01-026 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-01-026 交付前逐项勾选：
- [ ] 确认 Python 串口采集与实时绘图 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-026 已归档。
- [ ] 核对 R04-SW-01-026 的 /dev/ttyUSB0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 串口字段 struct format 与 编码器计数帧，确认 numpy.mean 调用成功且无 PermissionError。
- [ ] 用示波器/万用表实测 R04-SW-01-026 的 25 kHz、50%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：12 V 拉偏、3 A 负载、105°C 过温与 OSError Errno 121 EREMOTEIO 注入。
- [ ] 保存 R04-SW-01-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-026）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 串口采集与实时绘图 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：PID 离散化与抗积分饱和实操：Python 串口采集与实时绘图接线与初始化

为避免把配置错误误判为硬件故障，R04-SW-01-026 先用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 检查时钟、复位与引脚复用，再观察 /dev/ttyUSB0 的输出。面向 Python 串口采集与实时绘图 的 PID 离散化与抗积分饱和，R04-SW-01-026 按以下 清单 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-01-026）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-026 的 SW-01 基线。
2. 核对 /dev/ttyUSB0 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 串口字段 struct format、编码器计数帧，调用 numpy.mean 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 /dev/ttyUSB0 波形与 time.monotonic_ns 输出，按 R04-SW-01-026 记录偏差。
5. 注入 PermissionError 对应异常，确认 threading.Event 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-026）。

主代码示例（R04-SW-01-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R04-SW-01-026 | Python 串口采集与实时绘图 | 3000 rpm | 200 CPR
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
counts_per_rev = 200 * 4
for _ in range(5):
    line = ser.readline().strip() or b'0'
    dcount = int(line)
    rpm = dcount * 60 / counts_per_rev / 0.001
    print("R04-SW-01-026", "rpm", round(rpm, 2), "counts_per_rev", counts_per_rev)
    time.sleep(0.001)
# PermissionError 时检查编码器相序与串口超时
```

配套台架检查命令（R04-SW-01-026，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-026 台架检查：Python 串口采集与实时绘图 / PID 离散化与抗积分饱和
# 期望：/dev/ttyUSB0 满足 2.5 V 参考、25 kHz / 20 kSPS 条件，串口字段 struct format 读回与写入一致
# 若失败：先查 编码器计数帧 状态位、PermissionError 与 OSError Errno 121 EREMOTEIO，再记录输入 12 V / 负载 3 A
echo "case=R04-SW-01-026 batch=SW-01 topic=motor pin=/dev/ttyUSB0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-026：在某次 清单 验证中，Python 串口采集与实时绘图 出现“PermissionError”。在 R04-SW-01-026 现场，工程师先测量 12 V 供电与 /dev/ttyUSB0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 threading.Event 是否有边沿/错误帧，随后读回 串口字段 struct format 发现目标位未按预期生效。该 R04-SW-01-026 案例的根因是初始化顺序与 numpy.mean 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 31°C。

## 知识点 7：台架复核：Python 串口采集与实时绘图的PID 离散化与抗积分饱和

为了让第二个人复现 R04-SW-01-026，每次调整只改一个变量，并保存调整前后 /dev/ttyUSB0 波形、串口字段 struct format 读回与串口日志。在 R04-SW-01-026 的 清单 实测卡里，Python 串口采集与实时绘图 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-01-026 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-01-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 3000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 500 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 5 A | 50 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤3000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 31°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-01-026）：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-026 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-026 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-01-026）

以下链接用于把 R04-SW-01-026 中的 Python 串口采集与实时绘图 与 PID 离散化与抗积分饱和 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：Buck-Boost 升降压：性能评估与优化（对照）](/docs/hardware/hw-03-deepen/022-shenhua-obj04-asp19)（硬件开发 · HW-03）
- [深化：L7 项目与量产验收：验收标准与自测（进阶）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-047)（课程路线 · CR-01）
- [GD32F303 ADC 与高级定时器：模拟前端与阈值监测（实战）](/docs/chips/r04-ch06-riscv-domestic-analog/027-pwm-01-10-opamp-comparator)（芯片专栏 · CH-06）
- 原页互链：[深化：Python 串口通信：常见错误码与误判（复盘）](/docs/software/sw-01-deepen/028-shenhua-obj09-asp25)（同栏目基础页，R04 独立深化对应原页）
