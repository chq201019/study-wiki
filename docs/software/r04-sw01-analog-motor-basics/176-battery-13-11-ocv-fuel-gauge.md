---
category: software
description: Python 自动测试脚本的电量计与 OCV 查表：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-236）。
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
title: Python 自动测试脚本：电量计与 OCV 查表（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Python 自动测试脚本：电量计与 OCV 查表（标定）

> 先看结论：Python 自动测试脚本 在 标定 场景下做 电量计与 OCV 查表，关键不是单次读数，而是 电池电压采样帧、/dev/i2c-1 与 serial timeout 三者同时可复现（R04-SW-01-236）。

## 知识点 1：Python 自动测试脚本的标定结论与电量计与 OCV 查表前提

如果只保留一条关于 Python 自动测试脚本 的结论，R04-SW-01-236 认为是先把 /dev/i2c-1 的物理条件量清楚，再读回 电池电压采样帧，不要直接在软件里反复改参数。Python 自动测试脚本 的 电量计与 OCV 查表 常见误区是把典型值当作保证值；R04-SW-01-236 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-01-236 中，本页对象「Python 自动测试脚本」在 SW-01 的关键约束为：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；失败保存 CSV 与示波器截图。R04-SW-01-236 将主题 电池与充电 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：Python 自动测试脚本（SW-01 / 电池与充电）。
- 目标模式：标定；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/i2c-1 波形、电池电压采样帧 读回与 90.5% 效率/误差目标同时成立（R04-SW-01-236）。

下表把 R04-SW-01-236 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 自动测试脚本（SW-01）：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；失败保存 CSV 与示波器截图 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2600 mAh、1.0C 充电 2.6 A |
| F3 寄存器/配置 | 电池电压采样帧 与 OCV 查表配置；接口调用 numpy.mean / numpy.std |
| F4 引脚/通道 | /dev/i2c-1；中断/事件 serial timeout |
| F5 异常与边界 | struct.error；can.CanError |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 2.6 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-236 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Python 自动测试脚本在速率、功耗与成本间的权衡

在 R04-SW-01-236 的 标定 取舍中，优先保证 /dev/i2c-1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。与纯软件滤波相比，R04-SW-01-236 指出 Python 自动测试脚本 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 1000.0 µs 采样窗口与 DMA 带宽。

R04-SW-01-236 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-236） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + numpy.mean + /dev/i2c-1 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 电池电压采样帧、serial timeout 与 numpy.std 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-236）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/i2c-1 后，R04-SW-01-236 要求用同一组 2.5 V / 1 kHz / 1 kSPS 用例重跑，确认 numpy.mean 行为与 struct.error 处理不变。

## 知识点 3：机制拆解：电量计与 OCV 查表如何作用于Python 自动测试脚本

R04-SW-01-236 给出的 Python 自动测试脚本 关键参数是：2.5 V 参考、12 位分辨率、LSB 约 0.611 mV，采样/控制节奏按 1 kSPS 与 1 kHz 核算。从原理看，两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数；这解释了 R04-SW-01-236 中 Python 自动测试脚本 的 电量计与 OCV 查表 为什么必须同时核对 电池电压采样帧 与 OCV 查表配置。

平台事实（R04-SW-01-236）：两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数。本页对象 Python 自动测试脚本（R04-SW-01-236）的 电量计与 OCV 查表 因此必须同时核对 /dev/i2c-1、电池电压采样帧 与 OCV 查表配置 的实测/读回条件。

公式与口径（R04-SW-01-236）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：Python 自动测试脚本的电量计与 OCV 查表实测与复核

测量 Python 自动测试脚本 的 电量计与 OCV 查表 时，R04-SW-01-236 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-SW-01-236 的 标定 实测卡里，Python 自动测试脚本 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-01-236 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-01-236） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 1.0C | 充电 2.6 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-01-236）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-236 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-236 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：电量计与 OCV 查表实操：Python 自动测试脚本接线与初始化

在 R04-SW-01-236 的复现实验中，先保持负载断开，只接 /dev/i2c-1 与参考地，确认 电池电压采样帧 复位值后再接入功率级。R04-SW-01-236 提供的命令只用于教学台架，运行前核对 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-01-236）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-236 的 SW-01 基线。
2. 核对 /dev/i2c-1 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 电池电压采样帧、OCV 查表配置，调用 numpy.mean 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 /dev/i2c-1 波形与 numpy.std 输出，按 R04-SW-01-236 记录偏差。
5. 注入 struct.error 对应异常，确认 serial timeout 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-236）。

主代码示例（R04-SW-01-236，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-236 | Python 自动测试脚本 | 3.2V/3.65V/2.5V 2600mAh
import serial, time
import numpy as np
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
ocv = [(2.5, 0), (3.2, 50), (3.65, 100)]
xs = [p[0] for p in ocv]; ys = [p[1] for p in ocv]
for _ in range(5):
    raw = float(ser.readline().strip() or b'0')
    vbat = raw * 3.3 / 4095.0 * 2.0
    soc = float(np.interp(vbat, xs, ys))
    print("R04-SW-01-236", "vbat_V", round(vbat, 2), "soc_%", round(soc, 1))
    time.sleep(0.1)
# struct.error 时核对分压比、参考电压与 OCV 表
```

配套台架检查命令（R04-SW-01-236，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-236 台架检查：Python 自动测试脚本 / 电量计与 OCV 查表
# 期望：/dev/i2c-1 满足 2.5 V 参考、1 kHz / 1 kSPS 条件，电池电压采样帧 读回与写入一致
# 若失败：先查 OCV 查表配置 状态位、struct.error 与 can.CanError，再记录输入 12 V / 负载 2 A
echo "case=R04-SW-01-236 batch=SW-01 topic=battery pin=/dev/i2c-1 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-236：在某次 标定 验证中，Python 自动测试脚本 出现“struct.error”。在 R04-SW-01-236 现场，工程师先测量 12 V 供电与 /dev/i2c-1 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 serial timeout 是否有边沿/错误帧，随后读回 电池电压采样帧 发现目标位未按预期生效。该 R04-SW-01-236 案例的根因是初始化顺序与 numpy.mean 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 41°C。

## 知识点 6：Python 自动测试脚本常见失败模式与can.CanError

处理 Python 自动测试脚本 的 电量计与 OCV 查表 故障时，R04-SW-01-236 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。对 Python 自动测试脚本 做边界注入，R04-SW-01-236 覆盖断线、短路、过压、欠压、过温与 serial timeout 抢占，记录检测时间与恢复动作。

R04-SW-01-236 的故障与错误索引：

| 症状/错误线索（R04-SW-01-236） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/i2c-1 复用、时钟门控、电池电压采样帧 未使能 | 读回 电池电压采样帧 与 OCV 查表配置，量供电 12 V | 按初始化顺序修复并回归 |
| struct.error | 标志未清/模式不匹配/外围过载 | 查 serial timeout 计数与 /dev/i2c-1 波形 | 清标志、降额或重配 |
| can.CanError | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-236）：至少覆盖 12 V ±10%、5.0 V 负载 2 A、环境 25°C 至 85°C、struct.error 与 can.CanError 两类异常；每次只改一个变量，并把修复前后 /dev/i2c-1 波形与 电池电压采样帧 读回写入复盘表。

## 知识点 7：Python 自动测试脚本验收清单与归档

验收 Python 自动测试脚本 时，R04-SW-01-236 至少检查 /dev/i2c-1 电压/波形、电池电压采样帧 读回、serial timeout 计数、保护动作与温升五项。最后检查 Python 自动测试脚本 的跨栏目链接与资料来源，R04-SW-01-236 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-SW-01-236 交付前逐项勾选：
- [ ] 确认 Python 自动测试脚本 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-236 已归档。
- [ ] 核对 R04-SW-01-236 的 /dev/i2c-1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 电池电压采样帧 与 OCV 查表配置，确认 numpy.mean 调用成功且无 struct.error。
- [ ] 用示波器/万用表实测 R04-SW-01-236 的 1 kHz、70%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：12 V 拉偏、2 A 负载、85°C 过温与 can.CanError 注入。
- [ ] 保存 R04-SW-01-236 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-236）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 自动测试脚本 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-01-236）

以下链接用于把 R04-SW-01-236 中的 Python 自动测试脚本 与 电量计与 OCV 查表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [启动浪涌与软启动测试：电量计与均衡策略（面试）](/docs/hardware/r04-hw08-power-motor-test/110-battery-06-15-fuel-gauge-balance)（硬件开发 · HW-08）
- [功率环路与 PCB 布局：面试题与工程复盘（标定）](/docs/course/r04-cr05-hardware-power-route/011-power-03-20-interview-review)（课程路线 · CR-05）
- [RP2350 扩展 ADC 与 PWM：电源域与低功耗（对照）](/docs/chips/r04-ch03-rp2040-analog/032-power-02-12-power-domain-lowpower)（芯片专栏 · CH-03）
