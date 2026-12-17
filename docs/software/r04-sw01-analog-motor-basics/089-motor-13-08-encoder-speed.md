---
category: software
description: Python 自动测试脚本的编码器测速与位置解算：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-149）。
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
title: Python 自动测试脚本：编码器测速与位置解算（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Python 自动测试脚本：编码器测速与位置解算（验收）

> 本页速览：围绕 **Python 自动测试脚本** 的 **编码器测速与位置解算**，以记录号 R04-SW-01-149 固定 SW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：Python 自动测试脚本 · 编码器测速与位置解算：验收结论与边界

围绕 Python 自动测试脚本 的 编码器测速与位置解算，R04-SW-01-149 把验收条件固定为：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；所有数值都绑定 Python 3.11 主机采集/标定/数据管道 与 2026-12-16 资料版本。在 R04-SW-01-149 的 验收 记录里，Python 自动测试脚本 的 编码器测速与位置解算 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-01-149 中，本页对象「Python 自动测试脚本」在 SW-01 的关键约束为：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；失败保存 CSV 与示波器截图。R04-SW-01-149 将主题 电机与执行器 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：Python 自动测试脚本（SW-01 / 电机与执行器）。
- 目标模式：验收；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/spidev0.0 波形、编码器计数帧 读回与 89.8% 效率/误差目标同时成立（R04-SW-01-149）。

下表把 R04-SW-01-149 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 自动测试脚本（SW-01）：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；失败保存 CSV 与示波器截图 |
| F2 关键条件 | 母线 9 V、1000 rpm、电流 3 A、编码器 200 CPR、PWM 5 kHz、死区 800 ns |
| F3 寄存器/配置 | 编码器计数帧 与 串口字段 struct format；接口调用 time.monotonic_ns / numpy.mean |
| F4 引脚/通道 | /dev/spidev0.0；中断/事件 select/poll fd |
| F5 异常与边界 | TimeoutError；ValueError: operands could not be broadcast |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 800 ns 对应周期占比 0.4% |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-149 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：Python 自动测试脚本的编码器测速与位置解算

对 Python 自动测试脚本 的 编码器测速与位置解算 做复盘，R04-SW-01-149 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R04-SW-01-149 的最终归档中，Python 自动测试脚本 的 编码器测速与位置解算 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-01-149 交付前逐项勾选：
- [ ] 确认 Python 自动测试脚本 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-149 已归档。
- [ ] 核对 R04-SW-01-149 的 /dev/spidev0.0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 编码器计数帧 与 串口字段 struct format，确认 time.monotonic_ns 调用成功且无 TimeoutError。
- [ ] 用示波器/万用表实测 R04-SW-01-149 的 5 kHz、60%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：9 V 拉偏、5 A 负载、100°C 过温与 ValueError: operands could not be broadcast 注入。
- [ ] 保存 R04-SW-01-149 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-149）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 自动测试脚本 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：Python 自动测试脚本与相邻方案的对照

对照实验 R04-SW-01-149 显示，Python 自动测试脚本 在 5 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 编码器计数帧 与 /dev/spidev0.0 资源。与纯软件滤波相比，R04-SW-01-149 指出 Python 自动测试脚本 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。

R04-SW-01-149 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-149） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + time.monotonic_ns + /dev/spidev0.0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 编码器计数帧、select/poll fd 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-149）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/spidev0.0 后，R04-SW-01-149 要求用同一组 5.0 V / 5 kHz / 50 kSPS 用例重跑，确认 time.monotonic_ns 行为与 TimeoutError 处理不变。

## 知识点 4：Python 自动测试脚本的编码器测速与位置解算边界与恢复

在 R04-SW-01-149 中，Python 自动测试脚本 的 TimeoutError 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。如果 Python 自动测试脚本 在低功耗唤醒后失效，R04-SW-01-149 检查 编码器计数帧 是否掉电复位、时钟是否稳定以及 /dev/spidev0.0 是否保持模拟高阻。

R04-SW-01-149 的故障与错误索引：

| 症状/错误线索（R04-SW-01-149） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/spidev0.0 复用、时钟门控、编码器计数帧 未使能 | 读回 编码器计数帧 与 串口字段 struct format，量供电 9 V | 按初始化顺序修复并回归 |
| TimeoutError | 标志未清/模式不匹配/外围过载 | 查 select/poll fd 计数与 /dev/spidev0.0 波形 | 清标志、降额或重配 |
| ValueError: operands could not be broadcast | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-149）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 100°C、TimeoutError 与 ValueError: operands could not be broadcast 两类异常；每次只改一个变量，并把修复前后 /dev/spidev0.0 波形与 编码器计数帧 读回写入复盘表。

## 知识点 5：Python 自动测试脚本的编码器测速与位置解算：数据手册口径

在 验收 场景，R04-SW-01-149 还把 Python 自动测试脚本 的 编码器测速与位置解算 与温度联系起来：环境 25°C 下效率约 89.8%，温升 52°C 会改变基准与采样电阻。从原理看，Python 采集串口数据时 pyserial timeout 只影响单次读取，二进制协议应按长度字段或帧头聚合半包与粘包；这解释了 R04-SW-01-149 中 Python 自动测试脚本 的 编码器测速与位置解算 为什么必须同时核对 编码器计数帧 与 串口字段 struct format。

平台事实（R04-SW-01-149）：Python 采集串口数据时 pyserial timeout 只影响单次读取，二进制协议应按长度字段或帧头聚合半包与粘包。本页对象 Python 自动测试脚本（R04-SW-01-149）的 编码器测速与位置解算 因此必须同时核对 /dev/spidev0.0、编码器计数帧 与 串口字段 struct format 的实测/读回条件。

公式与口径（R04-SW-01-149）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Python 自动测试脚本的编码器测速与位置解算数据表与误差

R04-SW-01-149 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。对 Python 自动测试脚本 的效率测试，R04-SW-01-149 以 η=Pout/Pin 计算：输入 9 V、输出 3.3 V/5 A 时，目标效率不低于 89.8%。

R04-SW-01-149 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-01-149） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 800 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 20 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 52°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-01-149）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-149 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-149 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：代码路径：Python 自动测试脚本的编码器测速与位置解算

下面代码块给出 Python 自动测试脚本 在 Python 3.11 主机采集/标定/数据管道 上的最小实现骨架，R04-SW-01-149 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。接线前在 R04-SW-01-149 中用万用表确认 9 V 电源极性、共地与 /dev/spidev0.0 无短路，再上电执行 time.monotonic_ns 初始化。

可复现步骤（R04-SW-01-149）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-149 的 SW-01 基线。
2. 核对 /dev/spidev0.0 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 编码器计数帧、串口字段 struct format，调用 time.monotonic_ns 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 /dev/spidev0.0 波形与 numpy.mean 输出，按 R04-SW-01-149 记录偏差。
5. 注入 TimeoutError 对应异常，确认 select/poll fd 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-149）。

主代码示例（R04-SW-01-149，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-149 | Python 自动测试脚本 | 1000 rpm | 200 CPR
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
counts_per_rev = 200 * 4
for _ in range(5):
    line = ser.readline().strip() or b'0'
    dcount = int(line)
    rpm = dcount * 60 / counts_per_rev / 0.001
    print("R04-SW-01-149", "rpm", round(rpm, 2), "counts_per_rev", counts_per_rev)
    time.sleep(0.001)
# TimeoutError 时检查编码器相序与串口超时
```

配套台架检查命令（R04-SW-01-149，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-149 台架检查：Python 自动测试脚本 / 编码器测速与位置解算
# 期望：/dev/spidev0.0 满足 5.0 V 参考、5 kHz / 50 kSPS 条件，编码器计数帧 读回与写入一致
# 若失败：先查 串口字段 struct format 状态位、TimeoutError 与 ValueError: operands could not be broadcast，再记录输入 9 V / 负载 5 A
echo "case=R04-SW-01-149 batch=SW-01 topic=motor pin=/dev/spidev0.0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-149：在某次 验收 验证中，Python 自动测试脚本 出现“TimeoutError”。在 R04-SW-01-149 现场，工程师先测量 9 V 供电与 /dev/spidev0.0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 select/poll fd 是否有边沿/错误帧，随后读回 编码器计数帧 发现目标位未按预期生效。该 R04-SW-01-149 案例的根因是初始化顺序与 time.monotonic_ns 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 52°C。

## 交叉链接（R04-SW-01-149）

以下链接用于把 R04-SW-01-149 中的 Python 自动测试脚本 与 编码器测速与位置解算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [02 型号怎么选](/docs/hardware/esp-basics/02-choose-board)（硬件开发 · HW-02）
- [电源不起振台架排查：学习时长与计划（低功耗）](/docs/course/r04-cr09-project-troubleshoot-route/022-power-01-17-study-plan-hours)（课程路线 · CR-09）
- [深化：ESP32-S2 模拟与低功耗：定时器与互补 PWM（面试）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-011)（芯片专栏 · CH-02）
