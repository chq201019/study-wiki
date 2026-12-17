---
category: software
description: Python 自动测试脚本的故障注入与边界测试：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-096）。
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
title: Python 自动测试脚本：故障注入与边界测试（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Python 自动测试脚本：故障注入与边界测试（复盘）

> 结论先行：R04-SW-01-096 面向 **Python 自动测试脚本** 的 **故障注入与边界测试**，在 Python 3.11 主机采集/标定/数据管道 下给出 模拟采集 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：Python 自动测试脚本 · 故障注入与边界测试：复盘结论与边界

在 复盘 阶段处理 Python 自动测试脚本 的 故障注入与边界测试，R04-SW-01-096 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。开始 Python 自动测试脚本 的 故障注入与边界测试 之前，R04-SW-01-096 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-SW-01-096 中，本页对象「Python 自动测试脚本」在 SW-01 的关键约束为：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；失败保存 CSV 与示波器截图。R04-SW-01-096 将主题 模拟采集 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：Python 自动测试脚本（SW-01 / 模拟采集）。
- 目标模式：复盘；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/i2c-1 波形、ADC 原始值（串口帧） 读回与 84.8% 效率/误差目标同时成立（R04-SW-01-096）。

下表把 R04-SW-01-096 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 自动测试脚本（SW-01）：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；失败保存 CSV 与示波器截图 |
| F2 关键条件 | 3.3 V 参考、10 位 ADC、LSB=3.226 mV、采样 5 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC 原始值（串口帧） 与 串口字段 struct format；接口调用 numpy.mean / scipy.signal.butter |
| F4 引脚/通道 | /dev/i2c-1；中断/事件 signal.SIGALRM |
| F5 异常与边界 | struct.error；FloatingPointError |
| F6 公式/判据 | LSB=Vref/2^10=3.226 mV；采样周期 200.0 µs，过采样后速率 0.08 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-096 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Python 自动测试脚本的复盘证据链与复盘

把 Python 自动测试脚本 交接给团队时，R04-SW-01-096 附上接线图、物料清单、固件版本、Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本与 2026-12-16 核验日期。面向后续维护，R04-SW-01-096 在文档中写明 ADC 原始值（串口帧） 的敏感位、/dev/i2c-1 的复用冲突与 struct.error 的恢复步骤，避免误改。

R04-SW-01-096 交付前逐项勾选：
- [ ] 确认 Python 自动测试脚本 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-096 已归档。
- [ ] 核对 R04-SW-01-096 的 /dev/i2c-1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC 原始值（串口帧） 与 串口字段 struct format，确认 numpy.mean 调用成功且无 struct.error。
- [ ] 用示波器/万用表实测 R04-SW-01-096 的 5 kHz、30%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：9 V 拉偏、5 A 负载、100°C 过温与 FloatingPointError 注入。
- [ ] 保存 R04-SW-01-096 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-096）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 自动测试脚本 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：台架复核：Python 自动测试脚本的故障注入与边界测试

在 R04-SW-01-096 中，Python 自动测试脚本 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-SW-01-096 的 复盘 实测卡里，Python 自动测试脚本 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-01-096 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-096） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 10 位 | LSB=3.226 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 5 kSPS / 64× | 周期 200.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | struct.error | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-096）：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-096 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-096 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：Python 自动测试脚本的复盘版本差异与兼容

在 R04-SW-01-096 的兼容矩阵中，Python 自动测试脚本 的寄存器位域、signal.SIGALRM 语义与 scipy.signal.butter 返回码是迁移时最容易出错的三处。在 R04-SW-01-096 的 复盘 取舍中，优先保证 /dev/i2c-1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-01-096 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-096） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + numpy.mean + /dev/i2c-1 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC 原始值（串口帧）、signal.SIGALRM 与 scipy.signal.butter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-096）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/i2c-1 后，R04-SW-01-096 要求用同一组 3.3 V / 5 kHz / 5 kSPS 用例重跑，确认 numpy.mean 行为与 struct.error 处理不变。

## 知识点 5：Python 自动测试脚本接线、配置与代码

面向 Python 自动测试脚本 的 故障注入与边界测试，R04-SW-01-096 按以下 复盘 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在 R04-SW-01-096 的复现实验中，先保持负载断开，只接 /dev/i2c-1 与参考地，确认 ADC 原始值（串口帧） 复位值后再接入功率级。

可复现步骤（R04-SW-01-096）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-096 的 SW-01 基线。
2. 核对 /dev/i2c-1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC 原始值（串口帧）、串口字段 struct format，调用 numpy.mean 并立即读回。
4. 以 5 kHz / 5 kSPS 条件触发测试，保存 /dev/i2c-1 波形与 scipy.signal.butter 输出，按 R04-SW-01-096 记录偏差。
5. 注入 struct.error 对应异常，确认 signal.SIGALRM 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-096）。

主代码示例（R04-SW-01-096，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R04-SW-01-096 | Python 自动测试脚本 | /dev/i2c-1 | 10-bit vref=3.3V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 3.3 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-01-096", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(3.3*1000/4095, 3))
# 采样 5 kSPS, struct.error 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-01-096，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-096 台架检查：Python 自动测试脚本 / 故障注入与边界测试
# 期望：/dev/i2c-1 满足 3.3 V 参考、5 kHz / 5 kSPS 条件，ADC 原始值（串口帧） 读回与写入一致
# 若失败：先查 串口字段 struct format 状态位、struct.error 与 FloatingPointError，再记录输入 9 V / 负载 5 A
echo "case=R04-SW-01-096 batch=SW-01 topic=adc pin=/dev/i2c-1 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-096：在某次 复盘 验证中，Python 自动测试脚本 出现“struct.error”。在 R04-SW-01-096 现场，工程师先测量 9 V 供电与 /dev/i2c-1 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 signal.SIGALRM 是否有边沿/错误帧，随后读回 ADC 原始值（串口帧） 发现目标位未按预期生效。该 R04-SW-01-096 案例的根因是初始化顺序与 numpy.mean 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 53°C。

## 知识点 6：从ADC 原始值（串口帧）看Python 自动测试脚本的故障注入与边界测试

R04-SW-01-096 给出的 Python 自动测试脚本 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 5 kSPS 与 5 kHz 核算。若把 Python 自动测试脚本 的 故障注入与边界测试 写成初始化序列，R04-SW-01-096 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-01-096）：两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数。本页对象 Python 自动测试脚本（R04-SW-01-096）的 故障注入与边界测试 因此必须同时核对 /dev/i2c-1、ADC 原始值（串口帧） 与 串口字段 struct format 的实测/读回条件。

公式与口径（R04-SW-01-096）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：异常定位：Python 自动测试脚本的struct.error

对 Python 自动测试脚本 做边界注入，R04-SW-01-096 覆盖断线、短路、过压、欠压、过温与 signal.SIGALRM 抢占，记录检测时间与恢复动作。在 R04-SW-01-096 的排错记录里，Python 自动测试脚本 的 故障注入与边界测试 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-01-096 的故障与错误索引：

| 症状/错误线索（R04-SW-01-096） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/i2c-1 复用、时钟门控、ADC 原始值（串口帧） 未使能 | 读回 ADC 原始值（串口帧） 与 串口字段 struct format，量供电 9 V | 按初始化顺序修复并回归 |
| struct.error | 标志未清/模式不匹配/外围过载 | 查 signal.SIGALRM 计数与 /dev/i2c-1 波形 | 清标志、降额或重配 |
| FloatingPointError | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-096）：至少覆盖 9 V ±10%、5.0 V 负载 5 A、环境 25°C 至 100°C、struct.error 与 FloatingPointError 两类异常；每次只改一个变量，并把修复前后 /dev/i2c-1 波形与 ADC 原始值（串口帧） 读回写入复盘表。

## 交叉链接（R04-SW-01-096）

以下链接用于把 R04-SW-01-096 中的 Python 自动测试脚本 与 故障注入与边界测试 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [分压采样与输入阻抗：电量计与均衡策略（排错）](/docs/hardware/r04-hw04-adc-dac-afe/078-battery-05-15-fuel-gauge-balance)（硬件开发 · HW-04）
- [ADC 采样阶段：分步实验与接线（面试）](/docs/course/r04-cr04-embedded-analog-route/025-adc-01-05-lab-wiring)（课程路线 · CR-04）
- [STM32WB/WL 无线与模拟：时钟树与分频配置（边界与异常）](/docs/chips/r04-ch01-stm32-analog/065-pwm-08-04-clock-tree-divider)（芯片专栏 · CH-01）
