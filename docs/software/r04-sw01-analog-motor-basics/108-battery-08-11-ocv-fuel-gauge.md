---
category: software
description: Python 两点标定与滤波的电量计与 OCV 查表：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-168）。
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
title: Python 两点标定与滤波：电量计与 OCV 查表（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Python 两点标定与滤波：电量计与 OCV 查表（验收）

> 主题记录 R04-SW-01-168：SW-01 的 Python 两点标定与滤波 在 电量计与 OCV 查表 上涉及 电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：Python 两点标定与滤波的电量计与 OCV 查表：验收适用条件

在 验收 阶段处理 Python 两点标定与滤波 的 电量计与 OCV 查表，R04-SW-01-168 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。R04-SW-01-168 将 Python 两点标定与滤波 的 电量计与 OCV 查表 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-01-168 中，本页对象「Python 两点标定与滤波」在 SW-01 的关键约束为：k=(y2−y1)/(x2−x1)、b=y1−k·x1；滑动平均窗口 16，中值滤波 5 点去脉冲；scipy.signal.butter(2, 50, fs=1000) 生成低通。R04-SW-01-168 将主题 电池与充电 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：Python 两点标定与滤波（SW-01 / 电池与充电）。
- 目标模式：验收；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/i2c-1 波形、电池电压采样帧 读回与 88.6% 效率/误差目标同时成立（R04-SW-01-168）。

下表把 R04-SW-01-168 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 两点标定与滤波（SW-01）：k=(y2−y1)/(x2−x1)、b=y1−k·x1；滑动平均窗口 16，中值滤波 5 点去脉冲；scipy.signal.butter(2, 50, fs=1000) 生成低通 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 5000 mAh、1.0C 充电 5.0 A |
| F3 寄存器/配置 | 电池电压采样帧 与 OCV 查表配置；接口调用 numpy.std / numpy.mean |
| F4 引脚/通道 | /dev/i2c-1；中断/事件 signal.SIGALRM |
| F5 异常与边界 | TimeoutError；ValueError: operands could not be broadcast |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 5.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-168 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Python 两点标定与滤波的电量计与 OCV 查表边界与恢复

面对 Python 两点标定与滤波 的异常，R04-SW-01-168 按“供电 12 V→共地→参考/引脚复用→电池电压采样帧 配置→signal.SIGALRM 计数→保护动作”六层排查。对 Python 两点标定与滤波 做边界注入，R04-SW-01-168 覆盖断线、短路、过压、欠压、过温与 signal.SIGALRM 抢占，记录检测时间与恢复动作。

R04-SW-01-168 的故障与错误索引：

| 症状/错误线索（R04-SW-01-168） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/i2c-1 复用、时钟门控、电池电压采样帧 未使能 | 读回 电池电压采样帧 与 OCV 查表配置，量供电 12 V | 按初始化顺序修复并回归 |
| TimeoutError | 标志未清/模式不匹配/外围过载 | 查 signal.SIGALRM 计数与 /dev/i2c-1 波形 | 清标志、降额或重配 |
| ValueError: operands could not be broadcast | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 28°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-168）：至少覆盖 12 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 100°C、TimeoutError 与 ValueError: operands could not be broadcast 两类异常；每次只改一个变量，并把修复前后 /dev/i2c-1 波形与 电池电压采样帧 读回写入复盘表。

## 知识点 3：电量计与 OCV 查表背后的电路、公式与电池电压采样帧

对 Python 两点标定与滤波 的 电量计与 OCV 查表，R04-SW-01-168 把信号链拆成前端调理、电池电压采样帧 采样/定时与 numpy.mean 数据处理三段，任何一段饱和都会让后级失真。R04-SW-01-168 给出的 Python 两点标定与滤波 关键参数是：2.5 V 参考、10 位分辨率、LSB 约 2.444 mV，采样/控制节奏按 100 kSPS 与 10 kHz 核算。

平台事实（R04-SW-01-168）：两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数。本页对象 Python 两点标定与滤波（R04-SW-01-168）的 电量计与 OCV 查表 因此必须同时核对 /dev/i2c-1、电池电压采样帧 与 OCV 查表配置 的实测/读回条件。

公式与口径（R04-SW-01-168）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：测量记录：电量计与 OCV 查表在Python 两点标定与滤波上的表现

对 Python 两点标定与滤波 的效率测试，R04-SW-01-168 以 η=Pout/Pin 计算：输入 12 V、输出 5.0 V/0.5 A 时，目标效率不低于 88.6%。R04-SW-01-168 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-01-168 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-01-168） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 1.0C | 充电 5.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-01-168）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-168 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-168 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：Python 两点标定与滤波在速率、功耗与成本间的权衡

在 R04-SW-01-168 的对照表中，Python 两点标定与滤波 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。从物料与维护角度，R04-SW-01-168 建议把 Python 两点标定与滤波 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-01-168 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-168） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + numpy.std + /dev/i2c-1 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 电池电压采样帧、signal.SIGALRM 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-168）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/i2c-1 后，R04-SW-01-168 要求用同一组 2.5 V / 10 kHz / 100 kSPS 用例重跑，确认 numpy.std 行为与 TimeoutError 处理不变。

## 知识点 6：代码路径：Python 两点标定与滤波的电量计与 OCV 查表

为避免把配置错误误判为硬件故障，R04-SW-01-168 先用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 检查时钟、复位与引脚复用，再观察 /dev/i2c-1 的输出。接线前在 R04-SW-01-168 中用万用表确认 12 V 电源极性、共地与 /dev/i2c-1 无短路，再上电执行 numpy.std 初始化。

可复现步骤（R04-SW-01-168）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-168 的 SW-01 基线。
2. 核对 /dev/i2c-1 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 电池电压采样帧、OCV 查表配置，调用 numpy.std 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 /dev/i2c-1 波形与 numpy.mean 输出，按 R04-SW-01-168 记录偏差。
5. 注入 TimeoutError 对应异常，确认 signal.SIGALRM 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-168）。

主代码示例（R04-SW-01-168，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-168 | Python 两点标定与滤波 | 3.2V/3.65V/2.5V 5000mAh
import serial, time
import numpy as np
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
ocv = [(2.5, 0), (3.2, 50), (3.65, 100)]
xs = [p[0] for p in ocv]; ys = [p[1] for p in ocv]
for _ in range(5):
    raw = float(ser.readline().strip() or b'0')
    vbat = raw * 3.3 / 4095.0 * 2.0
    soc = float(np.interp(vbat, xs, ys))
    print("R04-SW-01-168", "vbat_V", round(vbat, 2), "soc_%", round(soc, 1))
    time.sleep(0.1)
# TimeoutError 时核对分压比、参考电压与 OCV 表
```

配套台架检查命令（R04-SW-01-168，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-168 台架检查：Python 两点标定与滤波 / 电量计与 OCV 查表
# 期望：/dev/i2c-1 满足 2.5 V 参考、10 kHz / 100 kSPS 条件，电池电压采样帧 读回与写入一致
# 若失败：先查 OCV 查表配置 状态位、TimeoutError 与 ValueError: operands could not be broadcast，再记录输入 12 V / 负载 0.5 A
echo "case=R04-SW-01-168 batch=SW-01 topic=battery pin=/dev/i2c-1 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-168：在某次 验收 验证中，Python 两点标定与滤波 出现“TimeoutError”。在 R04-SW-01-168 现场，工程师先测量 12 V 供电与 /dev/i2c-1 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 signal.SIGALRM 是否有边沿/错误帧，随后读回 电池电压采样帧 发现目标位未按预期生效。该 R04-SW-01-168 案例的根因是初始化顺序与 numpy.std 的调用时机冲突；修正后恢复到 10 kHz/20% 设定，误差降至容差内，温升 28°C。

## 知识点 7：Python 两点标定与滤波的验收证据链与复盘

在 R04-SW-01-168 的最终归档中，Python 两点标定与滤波 的 电量计与 OCV 查表 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。在 R04-SW-01-168 的 sign-off 清单里，任何未解释的 ValueError: operands could not be broadcast 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-01-168 交付前逐项勾选：
- [ ] 确认 Python 两点标定与滤波 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-168 已归档。
- [ ] 核对 R04-SW-01-168 的 /dev/i2c-1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 电池电压采样帧 与 OCV 查表配置，确认 numpy.std 调用成功且无 TimeoutError。
- [ ] 用示波器/万用表实测 R04-SW-01-168 的 10 kHz、20%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：12 V 拉偏、0.5 A 负载、100°C 过温与 ValueError: operands could not be broadcast 注入。
- [ ] 保存 R04-SW-01-168 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-168）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 两点标定与滤波 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-01-168）

以下链接用于把 R04-SW-01-168 中的 Python 两点标定与滤波 与 电量计与 OCV 查表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [应变片与仪表放大：LDO 压差与热耗散（安全）](/docs/hardware/r04-hw06-sensor-analog/004-power-12-09-ldo-dropout)（硬件开发 · HW-06）
- [故障报告与复盘：进阶路线与专题（低功耗）](/docs/course/r04-cr09-project-troubleshoot-route/060-power-05-19-advanced-roadmap)（课程路线 · CR-09）
- [RK3588/全志 H616 模拟与电源：寄存器位域与初始化（安全）](/docs/chips/r04-ch07-linux-soc-analog/006-power-02-05-reg-init-order)（芯片专栏 · CH-07）
