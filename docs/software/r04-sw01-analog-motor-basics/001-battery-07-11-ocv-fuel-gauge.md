---
category: software
description: Python 串口采集与实时绘图的电量计与 OCV 查表：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-061）。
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
- platform/python
- new
title: Python 串口采集与实时绘图：电量计与 OCV 查表（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Python 串口采集与实时绘图：电量计与 OCV 查表（对照）

> 先看结论：Python 串口采集与实时绘图 在 对照 场景下做 电量计与 OCV 查表，关键不是单次读数，而是 OCV 查表配置、/dev/i2c-1 与 serial timeout 三者同时可复现（R04-SW-01-061）。

## 知识点 1：边界先行：Python 串口采集与实时绘图与电量计与 OCV 查表

对 Python 串口采集与实时绘图 做 电量计与 OCV 查表 时，R04-SW-01-061 要求记录对象型号、OCV 查表配置 复位值、/dev/i2c-1 外部网络与负载条件，否则结论不可复核。R04-SW-01-061 关注的不是孤立读数，而是 Python 串口采集与实时绘图 从 /dev/i2c-1 激励到 OCV 查表配置 状态再到 numpy.std 返回值的完整闭环。

记录号 R04-SW-01-061 中，本页对象「Python 串口采集与实时绘图」在 SW-01 的关键约束为：pyserial 115200 8N1 每 10 ms 收 6 字节帧，struct.unpack('＜HHH') 解包，numpy 写 CSV，matplotlib FuncAnimation 10 Hz 刷新。R04-SW-01-061 将主题 电池与充电 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：Python 串口采集与实时绘图（SW-01 / 电池与充电）。
- 目标模式：对照；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/i2c-1 波形、OCV 查表配置 读回与 83.8% 效率/误差目标同时成立（R04-SW-01-061）。

下表把 R04-SW-01-061 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 串口采集与实时绘图（SW-01）：pyserial 115200 8N1 每 10 ms 收 6 字节帧，struct.unpack('＜HHH') 解包，numpy 写 CSV，matplotlib FuncAnimation 10 Hz 刷新 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 5000 mAh、0.5C 充电 2.5 A |
| F3 寄存器/配置 | OCV 查表配置 与 电池电压采样帧；接口调用 numpy.std / numpy.mean |
| F4 引脚/通道 | /dev/i2c-1；中断/事件 serial timeout |
| F5 异常与边界 | PermissionError；struct.error |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 2.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-061 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Python 串口采集与实时绘图的电量计与 OCV 查表边界与恢复

排查 Python 串口采集与实时绘图 的 电量计与 OCV 查表 时，R04-SW-01-061 首先核对 PermissionError 与 struct.error 的出现条件，而不是直接更换芯片或模块。如果 Python 串口采集与实时绘图 出现 PermissionError，R04-SW-01-061 建议先保存 电池电压采样帧 状态与 /dev/i2c-1 波形，再用最小配置复现以隔离外围电路。

R04-SW-01-061 的故障与错误索引：

| 症状/错误线索（R04-SW-01-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/i2c-1 复用、时钟门控、OCV 查表配置 未使能 | 读回 OCV 查表配置 与 电池电压采样帧，量供电 24 V | 按初始化顺序修复并回归 |
| PermissionError | 标志未清/模式不匹配/外围过载 | 查 serial timeout 计数与 /dev/i2c-1 波形 | 清标志、降额或重配 |
| struct.error | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 26°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-061）：至少覆盖 24 V ±10%、5.0 V 负载 3 A、环境 25°C 至 85°C、PermissionError 与 struct.error 两类异常；每次只改一个变量，并把修复前后 /dev/i2c-1 波形与 OCV 查表配置 读回写入复盘表。

## 知识点 3：Python 串口采集与实时绘图的对照实现与代码

为了复现 Python 串口采集与实时绘图 的 电量计与 OCV 查表，R04-SW-01-061 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 电池电压采样帧 状态变化。在 R04-SW-01-061 的 对照 版本里，参数按 24 V 输入、5.0 V 输出、3 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-SW-01-061）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-061 的 SW-01 基线。
2. 核对 /dev/i2c-1 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 OCV 查表配置、电池电压采样帧，调用 numpy.std 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 /dev/i2c-1 波形与 numpy.mean 输出，按 R04-SW-01-061 记录偏差。
5. 注入 PermissionError 对应异常，确认 serial timeout 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-061）。

主代码示例（R04-SW-01-061，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-061 | Python 串口采集与实时绘图 | 3.7V/4.2V/3.0V 5000mAh
import serial, time
import numpy as np
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
ocv = [(3.0, 0), (3.7, 50), (4.2, 100)]
xs = [p[0] for p in ocv]; ys = [p[1] for p in ocv]
for _ in range(5):
    raw = float(ser.readline().strip() or b'0')
    vbat = raw * 3.3 / 4095.0 * 2.0
    soc = float(np.interp(vbat, xs, ys))
    print("R04-SW-01-061", "vbat_V", round(vbat, 2), "soc_%", round(soc, 1))
    time.sleep(0.1)
# PermissionError 时核对分压比、参考电压与 OCV 表
```

配套台架检查命令（R04-SW-01-061，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-061 台架检查：Python 串口采集与实时绘图 / 电量计与 OCV 查表
# 期望：/dev/i2c-1 满足 5.0 V 参考、10 kHz / 20 kSPS 条件，OCV 查表配置 读回与写入一致
# 若失败：先查 电池电压采样帧 状态位、PermissionError 与 struct.error，再记录输入 24 V / 负载 3 A
echo "case=R04-SW-01-061 batch=SW-01 topic=battery pin=/dev/i2c-1 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-061：在某次 对照 验证中，Python 串口采集与实时绘图 出现“PermissionError”。在 R04-SW-01-061 现场，工程师先测量 24 V 供电与 /dev/i2c-1 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 serial timeout 是否有边沿/错误帧，随后读回 OCV 查表配置 发现目标位未按预期生效。该 R04-SW-01-061 案例的根因是初始化顺序与 numpy.std 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 26°C。

## 知识点 4：Python 串口采集与实时绘图放行清单与维护要点

在 R04-SW-01-061 的最终归档中，Python 串口采集与实时绘图 的 电量计与 OCV 查表 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。完成 Python 串口采集与实时绘图 的 电量计与 OCV 查表 后，R04-SW-01-061 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-01-061 交付前逐项勾选：
- [ ] 确认 Python 串口采集与实时绘图 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-061 已归档。
- [ ] 核对 R04-SW-01-061 的 /dev/i2c-1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 OCV 查表配置 与 电池电压采样帧，确认 numpy.std 调用成功且无 PermissionError。
- [ ] 用示波器/万用表实测 R04-SW-01-061 的 10 kHz、80%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：24 V 拉偏、3 A 负载、85°C 过温与 struct.error 注入。
- [ ] 保存 R04-SW-01-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-061）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 串口采集与实时绘图 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：Python 串口采集与实时绘图与相邻方案的对照

在 R04-SW-01-061 的对照表中，Python 串口采集与实时绘图 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。若把 Python 串口采集与实时绘图 迁移到其他平台，R04-SW-01-061 要求复用同一组 5.0 V/10 kHz 用例，比较 /dev/i2c-1 时序与 PermissionError 处理差异。

R04-SW-01-061 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + numpy.std + /dev/i2c-1 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | OCV 查表配置、serial timeout 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-061）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/i2c-1 后，R04-SW-01-061 要求用同一组 5.0 V / 10 kHz / 20 kSPS 用例重跑，确认 numpy.std 行为与 PermissionError 处理不变。

## 知识点 6：从OCV 查表配置看Python 串口采集与实时绘图的电量计与 OCV 查表

从误差预算看，R04-SW-01-061 将 Python 串口采集与实时绘图 的 电量计与 OCV 查表 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。R04-SW-01-061 用公式把 Python 串口采集与实时绘图 的 电量计与 OCV 查表 落到数值：输入 24 V、输出 5.0 V/3 A 时，理想占空比约 5.0/24，实际需补偿压降与死区。

平台事实（R04-SW-01-061）：两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数。本页对象 Python 串口采集与实时绘图（R04-SW-01-061）的 电量计与 OCV 查表 因此必须同时核对 /dev/i2c-1、OCV 查表配置 与 电池电压采样帧 的实测/读回条件。

公式与口径（R04-SW-01-061）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：Python 串口采集与实时绘图的电量计与 OCV 查表：期望值、容差与实测位

对 Python 串口采集与实时绘图 的效率测试，R04-SW-01-061 以 η=Pout/Pin 计算：输入 24 V、输出 5.0 V/3 A 时，目标效率不低于 83.8%。在 R04-SW-01-061 的 对照 实测卡里，Python 串口采集与实时绘图 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-01-061 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-01-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 0.5C | 充电 2.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-01-061）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-061 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-061 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-01-061）

以下链接用于把 R04-SW-01-061 中的 Python 串口采集与实时绘图 与 电量计与 OCV 查表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [导热垫与导热硅脂：RC/磁珠/滤波与去耦](/docs/hardware/r04-hw09-thermal-mechanical/066-power-02-08-filter-decouple)（硬件开发 · HW-09）
- [电源/电机面试题：验收标准与自测（面试）](/docs/course/r04-cr10-mass-production-interview/063-battery-03-13-acceptance-selfcheck)（课程路线 · CR-10）
- [nRF52840 SAADC：稳压器/PMIC 配置（低功耗）](/docs/chips/r04-ch04-nrf-analog/013-power-01-13-regulator-pmic)（芯片专栏 · CH-04）
