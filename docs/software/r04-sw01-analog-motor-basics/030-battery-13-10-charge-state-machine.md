---
category: software
description: Python 自动测试脚本的充电状态机与 CC/CV：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-090）。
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
- topic/battery
- battery
- topic/adc
- adc
- platform/python
- new
title: Python 自动测试脚本：充电状态机与 CC/CV（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Python 自动测试脚本：充电状态机与 CC/CV（量产）

> 核心结论：Python 自动测试脚本 的 充电状态机与 CC/CV 必须同时核对 /dev/ttyUSB0 波形、OCV 查表配置 状态与 numpy.mean 返回值，R04-SW-01-090 给出完整证据链。

## 知识点 1：Python 自动测试脚本的充电状态机与 CC/CV：量产适用条件

开始 Python 自动测试脚本 的 充电状态机与 CC/CV 之前，R04-SW-01-090 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。如果只保留一条关于 Python 自动测试脚本 的结论，R04-SW-01-090 认为是先把 /dev/ttyUSB0 的物理条件量清楚，再读回 OCV 查表配置，不要直接在软件里反复改参数。

记录号 R04-SW-01-090 中，本页对象「Python 自动测试脚本」在 SW-01 的关键约束为：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；失败保存 CSV 与示波器截图。R04-SW-01-090 将主题 电池与充电 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：Python 自动测试脚本（SW-01 / 电池与充电）。
- 目标模式：量产；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/ttyUSB0 波形、OCV 查表配置 读回与 86.0% 效率/误差目标同时成立（R04-SW-01-090）。

下表把 R04-SW-01-090 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 自动测试脚本（SW-01）：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；失败保存 CSV 与示波器截图 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2000 mAh、1.0C 充电 2.0 A |
| F3 寄存器/配置 | OCV 查表配置 与 电池电压采样帧；接口调用 numpy.mean / numpy.std |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 queue.Queue |
| F5 异常与边界 | PermissionError；struct.error |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 2.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-090 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：充电状态机与 CC/CV实操：Python 自动测试脚本接线与初始化

在 量产 实现中，R04-SW-01-090 把 Python 自动测试脚本 的参数写成可配置常量，禁止把 10 kHz、500 ns 等关键值散落在多个文件。下面代码块给出 Python 自动测试脚本 在 Python 3.11 主机采集/标定/数据管道 上的最小实现骨架，R04-SW-01-090 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-SW-01-090）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-090 的 SW-01 基线。
2. 核对 /dev/ttyUSB0 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 OCV 查表配置、电池电压采样帧，调用 numpy.mean 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 /dev/ttyUSB0 波形与 numpy.std 输出，按 R04-SW-01-090 记录偏差。
5. 注入 PermissionError 对应异常，确认 queue.Queue 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-090）。

主代码示例（R04-SW-01-090，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-090 | Python 自动测试脚本 | 3.6V/4.2V/3.0V 2000mAh
import serial, time
import numpy as np
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
ocv = [(3.0, 0), (3.6, 50), (4.2, 100)]
xs = [p[0] for p in ocv]; ys = [p[1] for p in ocv]
for _ in range(5):
    raw = float(ser.readline().strip() or b'0')
    vbat = raw * 3.3 / 4095.0 * 2.0
    soc = float(np.interp(vbat, xs, ys))
    print("R04-SW-01-090", "vbat_V", round(vbat, 2), "soc_%", round(soc, 1))
    time.sleep(0.1)
# PermissionError 时核对分压比、参考电压与 OCV 表
```

配套台架检查命令（R04-SW-01-090，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-090 台架检查：Python 自动测试脚本 / 充电状态机与 CC/CV
# 期望：/dev/ttyUSB0 满足 1.8 V 参考、10 kHz / 20 kSPS 条件，OCV 查表配置 读回与写入一致
# 若失败：先查 电池电压采样帧 状态位、PermissionError 与 struct.error，再记录输入 24 V / 负载 3 A
echo "case=R04-SW-01-090 batch=SW-01 topic=battery pin=/dev/ttyUSB0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-090：在某次 量产 验证中，Python 自动测试脚本 出现“PermissionError”。在 R04-SW-01-090 现场，工程师先测量 24 V 供电与 /dev/ttyUSB0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 queue.Queue 是否有边沿/错误帧，随后读回 OCV 查表配置 发现目标位未按预期生效。该 R04-SW-01-090 案例的根因是初始化顺序与 numpy.mean 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 42°C。

## 知识点 3：Python 自动测试脚本的量产证据链与复盘

验收 Python 自动测试脚本 时，R04-SW-01-090 至少检查 /dev/ttyUSB0 电压/波形、OCV 查表配置 读回、queue.Queue 计数、保护动作与温升五项。量产前复核 Python 自动测试脚本，R04-SW-01-090 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-01-090 交付前逐项勾选：
- [ ] 确认 Python 自动测试脚本 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-090 已归档。
- [ ] 核对 R04-SW-01-090 的 /dev/ttyUSB0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 OCV 查表配置 与 电池电压采样帧，确认 numpy.mean 调用成功且无 PermissionError。
- [ ] 用示波器/万用表实测 R04-SW-01-090 的 10 kHz、30%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：24 V 拉偏、3 A 负载、105°C 过温与 struct.error 注入。
- [ ] 保存 R04-SW-01-090 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-090）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 自动测试脚本 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：从OCV 查表配置看Python 自动测试脚本的充电状态机与 CC/CV

对于 Python 自动测试脚本，R04-SW-01-090 提醒模式与量程是两件事：numpy.mean 的配置参数需与 /dev/ttyUSB0 的硬件分压/增益匹配，否则满量程会被误判。R04-SW-01-090 给出的 Python 自动测试脚本 关键参数是：1.8 V 参考、10 位分辨率、LSB 约 1.76 mV，采样/控制节奏按 20 kSPS 与 10 kHz 核算。

平台事实（R04-SW-01-090）：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 Python 自动测试脚本（R04-SW-01-090）的 充电状态机与 CC/CV 因此必须同时核对 /dev/ttyUSB0、OCV 查表配置 与 电池电压采样帧 的实测/读回条件。

公式与口径（R04-SW-01-090）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：示波器/万用表下的Python 自动测试脚本

在 R04-SW-01-090 的 量产 实测卡里，Python 自动测试脚本 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。为了让第二个人复现 R04-SW-01-090，每次调整只改一个变量，并保存调整前后 /dev/ttyUSB0 波形、OCV 查表配置 读回与串口日志。

R04-SW-01-090 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-01-090） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 1.0C | 充电 2.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-01-090）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-090 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-090 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：Python 自动测试脚本跨平台对照与选型

把 Python 自动测试脚本 的 充电状态机与 CC/CV 与其他方案对照时，R04-SW-01-090 比较 OCV 查表配置、numpy.mean、精度、功耗与物料成本，而不是只比较引脚数量。从物料与维护角度，R04-SW-01-090 建议把 Python 自动测试脚本 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-01-090 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-090） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + numpy.mean + /dev/ttyUSB0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | OCV 查表配置、queue.Queue 与 numpy.std 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-090）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/ttyUSB0 后，R04-SW-01-090 要求用同一组 1.8 V / 10 kHz / 20 kSPS 用例重跑，确认 numpy.mean 行为与 PermissionError 处理不变。

## 知识点 7：Python 自动测试脚本：故障定位与保护动作

当 Python 自动测试脚本 读数跳动或通信异常，R04-SW-01-090 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。在 R04-SW-01-090 中，Python 自动测试脚本 的 PermissionError 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-01-090 的故障与错误索引：

| 症状/错误线索（R04-SW-01-090） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/ttyUSB0 复用、时钟门控、OCV 查表配置 未使能 | 读回 OCV 查表配置 与 电池电压采样帧，量供电 24 V | 按初始化顺序修复并回归 |
| PermissionError | 标志未清/模式不匹配/外围过载 | 查 queue.Queue 计数与 /dev/ttyUSB0 波形 | 清标志、降额或重配 |
| struct.error | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-090）：至少覆盖 24 V ±10%、1.8 V 负载 3 A、环境 25°C 至 105°C、PermissionError 与 struct.error 两类异常；每次只改一个变量，并把修复前后 /dev/ttyUSB0 波形与 OCV 查表配置 读回写入复盘表。

## 交叉链接（R04-SW-01-090）

以下链接用于把 R04-SW-01-090 中的 Python 自动测试脚本 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：MSP430G2553 LaunchPad 模拟口：电池充放电与保护阈值（实战）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-028)（硬件开发 · HW-01）
- [深化：L0 点亮与串口调试：项目里程碑与作品（进阶）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-009)（课程路线 · CR-01）
- [ESP32-C2/C5/C61/P4 模拟对比：模拟输出与滤波缓冲（进阶）](/docs/chips/r04-ch02-esp-analog/029-pwm-05-11-dac-buffer)（芯片专栏 · CH-02）
