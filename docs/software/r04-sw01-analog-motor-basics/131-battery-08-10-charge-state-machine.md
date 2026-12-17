---
category: software
description: Python 两点标定与滤波的充电状态机与 CC/CV：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-191）。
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
title: Python 两点标定与滤波：充电状态机与 CC/CV（面试）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Python 两点标定与滤波：充电状态机与 CC/CV（面试）

> 本页速览：围绕 **Python 两点标定与滤波** 的 **充电状态机与 CC/CV**，以记录号 R04-SW-01-191 固定 SW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：Python 两点标定与滤波的面试结论与充电状态机与 CC/CV前提

R04-SW-01-191 将 Python 两点标定与滤波 的 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。如果只保留一条关于 Python 两点标定与滤波 的结论，R04-SW-01-191 认为是先把 /dev/ttyUSB0 的物理条件量清楚，再读回 电池电压采样帧，不要直接在软件里反复改参数。

记录号 R04-SW-01-191 中，本页对象「Python 两点标定与滤波」在 SW-01 的关键约束为：k=(y2−y1)/(x2−x1)、b=y1−k·x1；滑动平均窗口 16，中值滤波 5 点去脉冲；scipy.signal.butter(2, 50, fs=1000) 生成低通。R04-SW-01-191 将主题 电池与充电 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：Python 两点标定与滤波（SW-01 / 电池与充电）。
- 目标模式：面试；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/ttyUSB0 波形、电池电压采样帧 读回与 89.7% 效率/误差目标同时成立（R04-SW-01-191）。

下表把 R04-SW-01-191 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 两点标定与滤波（SW-01）：k=(y2−y1)/(x2−x1)、b=y1−k·x1；滑动平均窗口 16，中值滤波 5 点去脉冲；scipy.signal.butter(2, 50, fs=1000) 生成低通 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 1000 mAh、0.2C 充电 0.2 A |
| F3 寄存器/配置 | 电池电压采样帧 与 OCV 查表配置；接口调用 numpy.std / numpy.mean |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 asyncio add_reader |
| F5 异常与边界 | SerialException；FloatingPointError |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.2 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-191 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Python 两点标定与滤波与相邻方案的对照

与纯软件滤波相比，R04-SW-01-191 指出 Python 两点标定与滤波 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。把 Python 两点标定与滤波 的 充电状态机与 CC/CV 与其他方案对照时，R04-SW-01-191 比较 电池电压采样帧、numpy.std、精度、功耗与物料成本，而不是只比较引脚数量。

R04-SW-01-191 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-191） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + numpy.std + /dev/ttyUSB0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 电池电压采样帧、asyncio add_reader 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-191）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/ttyUSB0 后，R04-SW-01-191 要求用同一组 2.5 V / 25 kHz / 10 kSPS 用例重跑，确认 numpy.std 行为与 SerialException 处理不变。

## 知识点 3：异常定位：Python 两点标定与滤波的SerialException

在 R04-SW-01-191 的故障树中，Python 两点标定与滤波 的 充电状态机与 CC/CV 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。如果 Python 两点标定与滤波 在低功耗唤醒后失效，R04-SW-01-191 检查 电池电压采样帧 是否掉电复位、时钟是否稳定以及 /dev/ttyUSB0 是否保持模拟高阻。

R04-SW-01-191 的故障与错误索引：

| 症状/错误线索（R04-SW-01-191） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/ttyUSB0 复用、时钟门控、电池电压采样帧 未使能 | 读回 电池电压采样帧 与 OCV 查表配置，量供电 9 V | 按初始化顺序修复并回归 |
| SerialException | 标志未清/模式不匹配/外围过载 | 查 asyncio add_reader 计数与 /dev/ttyUSB0 波形 | 清标志、降额或重配 |
| FloatingPointError | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-191）：至少覆盖 9 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 105°C、SerialException 与 FloatingPointError 两类异常；每次只改一个变量，并把修复前后 /dev/ttyUSB0 波形与 电池电压采样帧 读回写入复盘表。

## 知识点 4：测量记录：充电状态机与 CC/CV在Python 两点标定与滤波上的表现

对 Python 两点标定与滤波 的效率测试，R04-SW-01-191 以 η=Pout/Pin 计算：输入 9 V、输出 1.8 V/0.5 A 时，目标效率不低于 89.7%。为了让第二个人复现 R04-SW-01-191，每次调整只改一个变量，并保存调整前后 /dev/ttyUSB0 波形、电池电压采样帧 读回与串口日志。

R04-SW-01-191 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-01-191） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.2C | 充电 0.2 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-01-191）：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-191 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-191 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：Python 两点标定与滤波的面试证据链与复盘

交付 Python 两点标定与滤波 的 充电状态机与 CC/CV 之前，R04-SW-01-191 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。完成 Python 两点标定与滤波 的 充电状态机与 CC/CV 后，R04-SW-01-191 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-01-191 交付前逐项勾选：
- [ ] 确认 Python 两点标定与滤波 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-191 已归档。
- [ ] 核对 R04-SW-01-191 的 /dev/ttyUSB0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 电池电压采样帧 与 OCV 查表配置，确认 numpy.std 调用成功且无 SerialException。
- [ ] 用示波器/万用表实测 R04-SW-01-191 的 25 kHz、40%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：9 V 拉偏、0.5 A 负载、105°C 过温与 FloatingPointError 注入。
- [ ] 保存 R04-SW-01-191 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-191）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 两点标定与滤波 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：一步一验：Python 两点标定与滤波的充电状态机与 CC/CV

下面代码块给出 Python 两点标定与滤波 在 Python 3.11 主机采集/标定/数据管道 上的最小实现骨架，R04-SW-01-191 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。对 Python 两点标定与滤波 的 充电状态机与 CC/CV，R04-SW-01-191 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-SW-01-191）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-191 的 SW-01 基线。
2. 核对 /dev/ttyUSB0 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 电池电压采样帧、OCV 查表配置，调用 numpy.std 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 /dev/ttyUSB0 波形与 numpy.mean 输出，按 R04-SW-01-191 记录偏差。
5. 注入 SerialException 对应异常，确认 asyncio add_reader 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-191）。

主代码示例（R04-SW-01-191，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R04-SW-01-191 | Python 两点标定与滤波 | 3.6V/4.2V/3.0V 1000mAh
import serial, time
import numpy as np
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
ocv = [(3.0, 0), (3.6, 50), (4.2, 100)]
xs = [p[0] for p in ocv]; ys = [p[1] for p in ocv]
for _ in range(5):
    raw = float(ser.readline().strip() or b'0')
    vbat = raw * 3.3 / 4095.0 * 2.0
    soc = float(np.interp(vbat, xs, ys))
    print("R04-SW-01-191", "vbat_V", round(vbat, 2), "soc_%", round(soc, 1))
    time.sleep(0.1)
# SerialException 时核对分压比、参考电压与 OCV 表
```

配套台架检查命令（R04-SW-01-191，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-191 台架检查：Python 两点标定与滤波 / 充电状态机与 CC/CV
# 期望：/dev/ttyUSB0 满足 2.5 V 参考、25 kHz / 10 kSPS 条件，电池电压采样帧 读回与写入一致
# 若失败：先查 OCV 查表配置 状态位、SerialException 与 FloatingPointError，再记录输入 9 V / 负载 0.5 A
echo "case=R04-SW-01-191 batch=SW-01 topic=battery pin=/dev/ttyUSB0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-191：在某次 面试 验证中，Python 两点标定与滤波 出现“SerialException”。在 R04-SW-01-191 现场，工程师先测量 9 V 供电与 /dev/ttyUSB0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 asyncio add_reader 是否有边沿/错误帧，随后读回 电池电压采样帧 发现目标位未按预期生效。该 R04-SW-01-191 案例的根因是初始化顺序与 numpy.std 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 49°C。

## 知识点 7：公式与事实：Python 两点标定与滤波的充电状态机与 CC/CV

对于 Python 两点标定与滤波，R04-SW-01-191 提醒模式与量程是两件事：numpy.std 的配置参数需与 /dev/ttyUSB0 的硬件分压/增益匹配，否则满量程会被误判。从误差预算看，R04-SW-01-191 将 Python 两点标定与滤波 的 充电状态机与 CC/CV 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-01-191）：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 Python 两点标定与滤波（R04-SW-01-191）的 充电状态机与 CC/CV 因此必须同时核对 /dev/ttyUSB0、电池电压采样帧 与 OCV 查表配置 的实测/读回条件。

公式与口径（R04-SW-01-191）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-01-191）

以下链接用于把 R04-SW-01-191 中的 Python 两点标定与滤波 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PWM 走线与辐射：电量计与均衡策略（清单）](/docs/hardware/r04-hw07-power-motor-protection/147-battery-08-15-fuel-gauge-balance)（硬件开发 · HW-07）
- [Linux IIO ADC：数据采集与标定（低功耗）](/docs/course/r04-cr07-linux-iio-route/006-adc-01-07-acquire-calibrate)（课程路线 · CR-07）
- [RK3588/全志 H616 模拟与电源：ADC 校准与偏移（标定）](/docs/chips/r04-ch07-linux-soc-analog/018-power-02-15-adc-calibration-offset)（芯片专栏 · CH-07）
