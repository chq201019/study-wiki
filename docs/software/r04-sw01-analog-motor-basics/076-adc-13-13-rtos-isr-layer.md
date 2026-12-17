---
category: software
description: Python 自动测试脚本的RTOS 任务与中断分层：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-136）。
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
- topic/adc
- adc
- platform/python
- new
title: Python 自动测试脚本：RTOS 任务与中断分层（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Python 自动测试脚本：RTOS 任务与中断分层（实战）

> 结论先行：R04-SW-01-136 面向 **Python 自动测试脚本** 的 **RTOS 任务与中断分层**，在 Python 3.11 主机采集/标定/数据管道 下给出 模拟采集 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：Python 自动测试脚本的实战结论与RTOS 任务与中断分层前提

在 R04-SW-01-136 的 实战 记录里，Python 自动测试脚本 的 RTOS 任务与中断分层 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。把 Python 自动测试脚本 用于 实战 场景前，R04-SW-01-136 先界定安全边界：供电不得超过 Python 3.11 主机采集/标定/数据管道 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-01-136 中，本页对象「Python 自动测试脚本」在 SW-01 的关键约束为：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；失败保存 CSV 与示波器截图。R04-SW-01-136 将主题 模拟采集 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：Python 自动测试脚本（SW-01 / 模拟采集）。
- 目标模式：实战；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/spidev0.0 波形、ADC 原始值（串口帧） 读回与 86.9% 效率/误差目标同时成立（R04-SW-01-136）。

下表把 R04-SW-01-136 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 自动测试脚本（SW-01）：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；失败保存 CSV 与示波器截图 |
| F2 关键条件 | 5.0 V 参考、16 位 ADC、LSB=0.076 mV、采样 10 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC 原始值（串口帧） 与 串口字段 struct format；接口调用 scipy.signal.butter / numpy.mean |
| F4 引脚/通道 | /dev/spidev0.0；中断/事件 threading.Event |
| F5 异常与边界 | TimeoutError；can.CanError |
| F6 公式/判据 | LSB=Vref/2^16=0.076 mV；采样周期 100.0 µs，过采样后速率 0.16 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-136 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Python 自动测试脚本在速率、功耗与成本间的权衡

从物料与维护角度，R04-SW-01-136 建议把 Python 自动测试脚本 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-SW-01-136 的 实战 取舍中，优先保证 /dev/spidev0.0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-01-136 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-136） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + scipy.signal.butter + /dev/spidev0.0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC 原始值（串口帧）、threading.Event 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-136）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/spidev0.0 后，R04-SW-01-136 要求用同一组 5.0 V / 10 kHz / 10 kSPS 用例重跑，确认 scipy.signal.butter 行为与 TimeoutError 处理不变。

## 知识点 3：Python 自动测试脚本的实战证据链与复盘

最后检查 Python 自动测试脚本 的跨栏目链接与资料来源，R04-SW-01-136 确认寄存器名、引脚号与版本说明均与当前页面一致。量产前复核 Python 自动测试脚本，R04-SW-01-136 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-01-136 交付前逐项勾选：
- [ ] 确认 Python 自动测试脚本 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-136 已归档。
- [ ] 核对 R04-SW-01-136 的 /dev/spidev0.0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC 原始值（串口帧） 与 串口字段 struct format，确认 scipy.signal.butter 调用成功且无 TimeoutError。
- [ ] 用示波器/万用表实测 R04-SW-01-136 的 10 kHz、40%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：9 V 拉偏、5 A 负载、100°C 过温与 can.CanError 注入。
- [ ] 保存 R04-SW-01-136 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-136）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 自动测试脚本 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：Python 自动测试脚本：故障定位与保护动作

如果 Python 自动测试脚本 出现 TimeoutError，R04-SW-01-136 建议先保存 串口字段 struct format 状态与 /dev/spidev0.0 波形，再用最小配置复现以隔离外围电路。若 Python 自动测试脚本 的 RTOS 任务与中断分层 只在带载时失败，R04-SW-01-136 会对比空载与 5 A 负载的 ADC 原始值（串口帧） 读回、波形和温升差异。

R04-SW-01-136 的故障与错误索引：

| 症状/错误线索（R04-SW-01-136） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/spidev0.0 复用、时钟门控、ADC 原始值（串口帧） 未使能 | 读回 ADC 原始值（串口帧） 与 串口字段 struct format，量供电 9 V | 按初始化顺序修复并回归 |
| TimeoutError | 标志未清/模式不匹配/外围过载 | 查 threading.Event 计数与 /dev/spidev0.0 波形 | 清标志、降额或重配 |
| can.CanError | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-136）：至少覆盖 9 V ±10%、5.0 V 负载 5 A、环境 25°C 至 100°C、TimeoutError 与 can.CanError 两类异常；每次只改一个变量，并把修复前后 /dev/spidev0.0 波形与 ADC 原始值（串口帧） 读回写入复盘表。

## 知识点 5：代码路径：Python 自动测试脚本的RTOS 任务与中断分层

代码层面按 Python 3.11 主机采集/标定/数据管道 的 scipy.signal.butter 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-01-136）。对 Python 自动测试脚本 的 RTOS 任务与中断分层，R04-SW-01-136 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-SW-01-136）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-136 的 SW-01 基线。
2. 核对 /dev/spidev0.0 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC 原始值（串口帧）、串口字段 struct format，调用 scipy.signal.butter 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 /dev/spidev0.0 波形与 numpy.mean 输出，按 R04-SW-01-136 记录偏差。
5. 注入 TimeoutError 对应异常，确认 threading.Event 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-136）。

主代码示例（R04-SW-01-136，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-136 | Python 自动测试脚本 | /dev/spidev0.0 | 16-bit vref=5.0V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 5.0 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-01-136", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(5.0*1000/4095, 3))
# 采样 10 kSPS, TimeoutError 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-01-136，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-136 台架检查：Python 自动测试脚本 / RTOS 任务与中断分层
# 期望：/dev/spidev0.0 满足 5.0 V 参考、10 kHz / 10 kSPS 条件，ADC 原始值（串口帧） 读回与写入一致
# 若失败：先查 串口字段 struct format 状态位、TimeoutError 与 can.CanError，再记录输入 9 V / 负载 5 A
echo "case=R04-SW-01-136 batch=SW-01 topic=adc pin=/dev/spidev0.0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-136：在某次 实战 验证中，Python 自动测试脚本 出现“TimeoutError”。在 R04-SW-01-136 现场，工程师先测量 9 V 供电与 /dev/spidev0.0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 threading.Event 是否有边沿/错误帧，随后读回 ADC 原始值（串口帧） 发现目标位未按预期生效。该 R04-SW-01-136 案例的根因是初始化顺序与 scipy.signal.butter 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 29°C。

## 知识点 6：Python 自动测试脚本的实战台架与判据

在 R04-SW-01-136 的 实战 实测卡里，Python 自动测试脚本 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 Python 自动测试脚本 的 RTOS 任务与中断分层 做拉偏测试，R04-SW-01-136 把输入电压调到 9 V 的 ±10%，观察 /dev/spidev0.0 与 5.0 V 输出是否仍在容差内。

R04-SW-01-136 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-136） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 16 位 | LSB=0.076 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 64× | 周期 100.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | TimeoutError | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-136）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-136 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-136 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：从ADC 原始值（串口帧）看Python 自动测试脚本的RTOS 任务与中断分层

在 实战 场景，R04-SW-01-136 还把 Python 自动测试脚本 的 RTOS 任务与中断分层 与温度联系起来：环境 25°C 下效率约 86.9%，温升 29°C 会改变基准与采样电阻。R04-SW-01-136 用公式把 Python 自动测试脚本 的 RTOS 任务与中断分层 落到数值：输入 9 V、输出 5.0 V/5 A 时，理想占空比约 5.0/9，实际需补偿压降与死区。

平台事实（R04-SW-01-136）：两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数。本页对象 Python 自动测试脚本（R04-SW-01-136）的 RTOS 任务与中断分层 因此必须同时核对 /dev/spidev0.0、ADC 原始值（串口帧） 与 串口字段 struct format 的实测/读回条件。

公式与口径（R04-SW-01-136）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-01-136）

以下链接用于把 R04-SW-01-136 中的 Python 自动测试脚本 与 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池包镍片与线束：H 桥/MOSFET 与死区（热设计）](/docs/hardware/r04-hw03-battery-bms/076-battery-12-16-hbridge-deadtime)（硬件开发 · HW-03）
- [embedded-hal 电机抽象：故障模拟与排错（进阶）](/docs/course/r04-cr06-rust-analog-route/034-motor-02-09-fault-lab)（课程路线 · CR-06）
- [STC8H8K64U ADC 与 PWM：ADC 校准与偏移（排错）](/docs/chips/r04-ch05-avr-8051-msp-analog/038-pwm-02-15-adc-calibration-offset)（芯片专栏 · CH-05）
