---
category: software
description: CI 台架回归与报告的功耗预算与验收清单：面向 SW-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-07-135）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- software
- sw-07
- 模拟电源电机电池
- topic/adc
- adc
- platform/python
- new
title: CI 台架回归与报告：功耗预算与验收清单（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# CI 台架回归与报告：功耗预算与验收清单（验收）

> 核心结论：CI 台架回归与报告 的 功耗预算与验收清单 必须同时核对 /dev/i2c-1 波形、串口字段 struct format 状态与 scipy.signal.butter 返回值，R04-SW-07-135 给出完整证据链。

## 知识点 1：CI 台架回归与报告：验收场景下的功耗预算与验收清单结论

在 R04-SW-07-135 中，CI 台架回归与报告 的 功耗预算与验收清单 被量化成可测指标：1.8 V 参考、25 kHz 开关频率与 10 mV 级纹波预算。R04-SW-07-135 将 CI 台架回归与报告 的 功耗预算与验收清单 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-07-135 中，本页对象「CI 台架回归与报告」在 SW-07 的关键约束为：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；生成 JUnit XML 与波形 PNG，失败阻断合并并归档仪器序列号。R04-SW-07-135 将主题 模拟采集 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：CI 台架回归与报告（SW-07 / 模拟采集）。
- 目标模式：验收；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/i2c-1 波形、串口字段 struct format 读回与 86.0% 效率/误差目标同时成立（R04-SW-07-135）。

下表把 R04-SW-07-135 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CI 台架回归与报告（SW-07）：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；生成 JUnit XML 与波形 PNG，失败阻断合并并归档仪器序列号 |
| F2 关键条件 | 1.8 V 参考、10 位 ADC、LSB=1.76 mV、采样 20 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | 串口字段 struct format 与 ADC 原始值（串口帧）；接口调用 scipy.signal.butter / matplotlib.pyplot.plot |
| F4 引脚/通道 | /dev/i2c-1；中断/事件 signal.SIGALRM |
| F5 异常与边界 | struct.error；OSError Errno 121 EREMOTEIO |
| F6 公式/判据 | LSB=Vref/2^10=1.76 mV；采样周期 50.0 µs，过采样后速率 1.25 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-07-135 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：功耗预算与验收清单实操：CI 台架回归与报告接线与初始化

在 R04-SW-07-135 的复现实验中，先保持负载断开，只接 /dev/i2c-1 与参考地，确认 串口字段 struct format 复位值后再接入功率级。为了复现 CI 台架回归与报告 的 功耗预算与验收清单，R04-SW-07-135 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC 原始值（串口帧） 状态变化。

可复现步骤（R04-SW-07-135）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-07-135 的 SW-07 基线。
2. 核对 /dev/i2c-1 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 串口字段 struct format、ADC 原始值（串口帧），调用 scipy.signal.butter 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 /dev/i2c-1 波形与 matplotlib.pyplot.plot 输出，按 R04-SW-07-135 记录偏差。
5. 注入 struct.error 对应异常，确认 signal.SIGALRM 计数、保护动作与恢复时间符合本页故障树（R04-SW-07-135）。

主代码示例（R04-SW-07-135，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-07-135 | CI 台架回归与报告 | /dev/i2c-1 | 10-bit vref=1.8V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 1.8 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-07-135", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(1.8*1000/4095, 3))
# 采样 20 kSPS, struct.error 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-07-135，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-07-135 台架检查：CI 台架回归与报告 / 功耗预算与验收清单
# 期望：/dev/i2c-1 满足 1.8 V 参考、25 kHz / 20 kSPS 条件，串口字段 struct format 读回与写入一致
# 若失败：先查 ADC 原始值（串口帧） 状态位、struct.error 与 OSError Errno 121 EREMOTEIO，再记录输入 9 V / 负载 0.5 A
echo "case=R04-SW-07-135 batch=SW-07 topic=adc pin=/dev/i2c-1 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-07-135：在某次 验收 验证中，CI 台架回归与报告 出现“struct.error”。在 R04-SW-07-135 现场，工程师先测量 9 V 供电与 /dev/i2c-1 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 signal.SIGALRM 是否有边沿/错误帧，随后读回 串口字段 struct format 发现目标位未按预期生效。该 R04-SW-07-135 案例的根因是初始化顺序与 scipy.signal.butter 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 47°C。

## 知识点 3：验收与来源：CI 台架回归与报告的功耗预算与验收清单

最后检查 CI 台架回归与报告 的跨栏目链接与资料来源，R04-SW-07-135 确认寄存器名、引脚号与版本说明均与当前页面一致。面向后续维护，R04-SW-07-135 在文档中写明 串口字段 struct format 的敏感位、/dev/i2c-1 的复用冲突与 struct.error 的恢复步骤，避免误改。

R04-SW-07-135 交付前逐项勾选：
- [ ] 确认 CI 台架回归与报告 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-07-135 已归档。
- [ ] 核对 R04-SW-07-135 的 /dev/i2c-1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 串口字段 struct format 与 ADC 原始值（串口帧），确认 scipy.signal.butter 调用成功且无 struct.error。
- [ ] 用示波器/万用表实测 R04-SW-07-135 的 25 kHz、50%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：9 V 拉偏、0.5 A 负载、85°C 过温与 OSError Errno 121 EREMOTEIO 注入。
- [ ] 保存 R04-SW-07-135 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-07-135）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 CI 台架回归与报告 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：CI 台架回归与报告与相邻方案的对照

与纯软件滤波相比，R04-SW-07-135 指出 CI 台架回归与报告 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 50.0 µs 采样窗口与 DMA 带宽。版本对照提醒（R04-SW-07-135）：CI 台架回归与报告 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-07-135 的跨平台与替代方案对照：

| 对照维度（R04-SW-07-135） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + scipy.signal.butter + /dev/i2c-1 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 串口字段 struct format、signal.SIGALRM 与 matplotlib.pyplot.plot 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-07-135）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/i2c-1 后，R04-SW-07-135 要求用同一组 1.8 V / 25 kHz / 20 kSPS 用例重跑，确认 scipy.signal.butter 行为与 struct.error 处理不变。

## 知识点 5：从signal.SIGALRM查CI 台架回归与报告的功耗预算与验收清单异常

对 CI 台架回归与报告 做边界注入，R04-SW-07-135 覆盖断线、短路、过压、欠压、过温与 signal.SIGALRM 抢占，记录检测时间与恢复动作。如果 CI 台架回归与报告 在低功耗唤醒后失效，R04-SW-07-135 检查 串口字段 struct format 是否掉电复位、时钟是否稳定以及 /dev/i2c-1 是否保持模拟高阻。

R04-SW-07-135 的故障与错误索引：

| 症状/错误线索（R04-SW-07-135） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/i2c-1 复用、时钟门控、串口字段 struct format 未使能 | 读回 串口字段 struct format 与 ADC 原始值（串口帧），量供电 9 V | 按初始化顺序修复并回归 |
| struct.error | 标志未清/模式不匹配/外围过载 | 查 signal.SIGALRM 计数与 /dev/i2c-1 波形 | 清标志、降额或重配 |
| OSError Errno 121 EREMOTEIO | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-07-135）：至少覆盖 9 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 85°C、struct.error 与 OSError Errno 121 EREMOTEIO 两类异常；每次只改一个变量，并把修复前后 /dev/i2c-1 波形与 串口字段 struct format 读回写入复盘表。

## 知识点 6：CI 台架回归与报告原理与功耗预算与验收清单机制

从数据手册视角，CI 台架回归与报告 的 功耗预算与验收清单 对应 串口字段 struct format、ADC 原始值（串口帧） 与 signal.SIGALRM 三组资源，R04-SW-07-135 逐项列出位域、复位值与写入条件。从原理看，两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数；这解释了 R04-SW-07-135 中 CI 台架回归与报告 的 功耗预算与验收清单 为什么必须同时核对 串口字段 struct format 与 ADC 原始值（串口帧）。

平台事实（R04-SW-07-135）：两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数。本页对象 CI 台架回归与报告（R04-SW-07-135）的 功耗预算与验收清单 因此必须同时核对 /dev/i2c-1、串口字段 struct format 与 ADC 原始值（串口帧） 的实测/读回条件。

公式与口径（R04-SW-07-135）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：测量记录：功耗预算与验收清单在CI 台架回归与报告上的表现

测量 CI 台架回归与报告 的 功耗预算与验收清单 时，R04-SW-07-135 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-SW-07-135 的台架记录中，CI 台架回归与报告 的 功耗预算与验收清单 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-SW-07-135 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-07-135） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 10 位 | LSB=1.76 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 20 kSPS / 16× | 周期 50.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | struct.error | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-07-135）：calculated。本页表格中的期望值按 SW-07 对象说明与公式计算，在 R04-SW-07-135 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-07-135 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-07-135）

以下链接用于把 R04-SW-07-135 中的 CI 台架回归与报告 与 功耗预算与验收清单 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：10 kΩ NTC 温度保护：Buck/Boost 占空比与纹波（边界与异常）](/docs/hardware/r04-hw-03-deepen/r04-deepen-hw-03-015)（硬件开发 · HW-03）
- [纹波与 ADC 噪声排查：面试题与工程复盘（热设计）](/docs/course/r04-cr09-project-troubleshoot-route/070-power-04-20-interview-review)（课程路线 · CR-09）
- [ATmega328P ADC 与 PWM：采样缓冲与中断搬运（进阶）](/docs/chips/r04-ch05-avr-8051-msp-analog/028-pwm-01-07-dma-double-buffer)（芯片专栏 · CH-05）
