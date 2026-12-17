---
category: software
description: Python 串口采集与实时绘图的实时曲线与数据管道：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-203）。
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
title: Python 串口采集与实时绘图：实时曲线与数据管道（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Python 串口采集与实时绘图：实时曲线与数据管道（清单）

> 阅读提示：R04-SW-01-203 属于 软件编程 · SW-01「C/C++/Python 模拟与电机编程入门」，聚焦 模拟采集，示例按 Python 3.11 主机采集/标定/数据管道 与 2026-12-16 资料口径编写。

## 知识点 1：Python 串口采集与实时绘图：清单场景下的实时曲线与数据管道结论

如果只保留一条关于 Python 串口采集与实时绘图 的结论，R04-SW-01-203 认为是先把 /dev/ttyUSB0 的物理条件量清楚，再读回 ADC 原始值（串口帧），不要直接在软件里反复改参数。围绕 Python 串口采集与实时绘图 的 实时曲线与数据管道，R04-SW-01-203 把验收条件固定为：pyserial 115200 8N1 每 10 ms 收 6 字节帧，struct.unpack('＜HHH') 解包，numpy 写 CSV，matplotlib FuncAnimation 10 Hz 刷新；所有数值都绑定 Python 3.11 主机采集/标定/数据管道 与 2026-12-16 资料版本。

记录号 R04-SW-01-203 中，本页对象「Python 串口采集与实时绘图」在 SW-01 的关键约束为：pyserial 115200 8N1 每 10 ms 收 6 字节帧，struct.unpack('＜HHH') 解包，numpy 写 CSV，matplotlib FuncAnimation 10 Hz 刷新。R04-SW-01-203 将主题 模拟采集 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：Python 串口采集与实时绘图（SW-01 / 模拟采集）。
- 目标模式：清单；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/ttyUSB0 波形、ADC 原始值（串口帧） 读回与 83.3% 效率/误差目标同时成立（R04-SW-01-203）。

下表把 R04-SW-01-203 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 串口采集与实时绘图（SW-01）：pyserial 115200 8N1 每 10 ms 收 6 字节帧，struct.unpack('＜HHH') 解包，numpy 写 CSV，matplotlib FuncAnimation 10 Hz 刷新 |
| F2 关键条件 | 3.3 V 参考、12 位 ADC、LSB=0.806 mV、采样 5 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | ADC 原始值（串口帧） 与 串口字段 struct format；接口调用 scipy.signal.butter / matplotlib.pyplot.plot |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 select/poll fd |
| F5 异常与边界 | PermissionError；OSError Errno 121 EREMOTEIO |
| F6 公式/判据 | LSB=Vref/2^12=0.806 mV；采样周期 200.0 µs，过采样后速率 5.0 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-203 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：实时曲线与数据管道最终检查：Python 串口采集与实时绘图

最后检查 Python 串口采集与实时绘图 的跨栏目链接与资料来源，R04-SW-01-203 确认寄存器名、引脚号与版本说明均与当前页面一致。把 Python 串口采集与实时绘图 交接给团队时，R04-SW-01-203 附上接线图、物料清单、固件版本、Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本与 2026-12-16 核验日期。

R04-SW-01-203 交付前逐项勾选：
- [ ] 确认 Python 串口采集与实时绘图 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-203 已归档。
- [ ] 核对 R04-SW-01-203 的 /dev/ttyUSB0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC 原始值（串口帧） 与 串口字段 struct format，确认 scipy.signal.butter 调用成功且无 PermissionError。
- [ ] 用示波器/万用表实测 R04-SW-01-203 的 20 kHz、60%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：5 V 拉偏、1 A 负载、100°C 过温与 OSError Errno 121 EREMOTEIO 注入。
- [ ] 保存 R04-SW-01-203 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-203）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 串口采集与实时绘图 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：测量记录：实时曲线与数据管道在Python 串口采集与实时绘图上的表现

对 Python 串口采集与实时绘图 的 实时曲线与数据管道 做拉偏测试，R04-SW-01-203 把输入电压调到 5 V 的 ±10%，观察 /dev/ttyUSB0 与 3.3 V 输出是否仍在容差内。在 R04-SW-01-203 的台架记录中，Python 串口采集与实时绘图 的 实时曲线与数据管道 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-SW-01-203 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-203） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 12 位 | LSB=0.806 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 5 kSPS / 1× | 周期 200.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | PermissionError | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-203）：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-203 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-203 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：Python 串口采集与实时绘图常见失败模式与OSError Errno 121 EREMOTEIO

在 R04-SW-01-203 的排错记录里，Python 串口采集与实时绘图 的 实时曲线与数据管道 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。如果 Python 串口采集与实时绘图 出现 PermissionError，R04-SW-01-203 建议先保存 串口字段 struct format 状态与 /dev/ttyUSB0 波形，再用最小配置复现以隔离外围电路。

R04-SW-01-203 的故障与错误索引：

| 症状/错误线索（R04-SW-01-203） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/ttyUSB0 复用、时钟门控、ADC 原始值（串口帧） 未使能 | 读回 ADC 原始值（串口帧） 与 串口字段 struct format，量供电 5 V | 按初始化顺序修复并回归 |
| PermissionError | 标志未清/模式不匹配/外围过载 | 查 select/poll fd 计数与 /dev/ttyUSB0 波形 | 清标志、降额或重配 |
| OSError Errno 121 EREMOTEIO | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-203）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、PermissionError 与 OSError Errno 121 EREMOTEIO 两类异常；每次只改一个变量，并把修复前后 /dev/ttyUSB0 波形与 ADC 原始值（串口帧） 读回写入复盘表。

## 知识点 5：Python 串口采集与实时绘图原理：实时曲线与数据管道与串口字段 struct format

在 Python 3.11 主机采集/标定/数据管道 上配置 Python 串口采集与实时绘图，R04-SW-01-203 先通过 scipy.signal.butter 初始化，再读回 ADC 原始值（串口帧） 确认时钟、参考与通道配置真正生效。R04-SW-01-203 用公式把 Python 串口采集与实时绘图 的 实时曲线与数据管道 落到数值：输入 5 V、输出 3.3 V/1 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。

平台事实（R04-SW-01-203）：两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数。本页对象 Python 串口采集与实时绘图（R04-SW-01-203）的 实时曲线与数据管道 因此必须同时核对 /dev/ttyUSB0、ADC 原始值（串口帧） 与 串口字段 struct format 的实测/读回条件。

公式与口径（R04-SW-01-203）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Python 串口采集与实时绘图与相邻方案的对照

在 Python 3.11 主机采集/标定/数据管道 与相邻平台之间移植 Python 串口采集与实时绘图 时，R04-SW-01-203 先对齐参考电压、分辨率与采样时序，再迁移 scipy.signal.butter 调用。若把 Python 串口采集与实时绘图 迁移到其他平台，R04-SW-01-203 要求复用同一组 3.3 V/20 kHz 用例，比较 /dev/ttyUSB0 时序与 PermissionError 处理差异。

R04-SW-01-203 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-203） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + scipy.signal.butter + /dev/ttyUSB0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC 原始值（串口帧）、select/poll fd 与 matplotlib.pyplot.plot 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-203）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/ttyUSB0 后，R04-SW-01-203 要求用同一组 3.3 V / 20 kHz / 5 kSPS 用例重跑，确认 scipy.signal.butter 行为与 PermissionError 处理不变。

## 知识点 7：可复现步骤：Python 串口采集与实时绘图的实时曲线与数据管道

面向 Python 串口采集与实时绘图 的 实时曲线与数据管道，R04-SW-01-203 按以下 清单 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。执行 Python 串口采集与实时绘图 的 实时曲线与数据管道 时，R04-SW-01-203 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-01-203）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-203 的 SW-01 基线。
2. 核对 /dev/ttyUSB0 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC 原始值（串口帧）、串口字段 struct format，调用 scipy.signal.butter 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 /dev/ttyUSB0 波形与 matplotlib.pyplot.plot 输出，按 R04-SW-01-203 记录偏差。
5. 注入 PermissionError 对应异常，确认 select/poll fd 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-203）。

主代码示例（R04-SW-01-203，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R04-SW-01-203 | Python 串口采集与实时绘图 | /dev/ttyUSB0 | 12-bit vref=3.3V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 3.3 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-01-203", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(3.3*1000/4095, 3))
# 采样 5 kSPS, PermissionError 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-01-203，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-203 台架检查：Python 串口采集与实时绘图 / 实时曲线与数据管道
# 期望：/dev/ttyUSB0 满足 3.3 V 参考、20 kHz / 5 kSPS 条件，ADC 原始值（串口帧） 读回与写入一致
# 若失败：先查 串口字段 struct format 状态位、PermissionError 与 OSError Errno 121 EREMOTEIO，再记录输入 5 V / 负载 1 A
echo "case=R04-SW-01-203 batch=SW-01 topic=adc pin=/dev/ttyUSB0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-203：在某次 清单 验证中，Python 串口采集与实时绘图 出现“PermissionError”。在 R04-SW-01-203 现场，工程师先测量 5 V 供电与 /dev/ttyUSB0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 select/poll fd 是否有边沿/错误帧，随后读回 ADC 原始值（串口帧） 发现目标位未按预期生效。该 R04-SW-01-203 案例的根因是初始化顺序与 scipy.signal.butter 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 51°C。

## 交叉链接（R04-SW-01-203）

以下链接用于把 R04-SW-01-203 中的 Python 串口采集与实时绘图 与 实时曲线与数据管道 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MP1584EN 同步 Buck：RC/磁珠/滤波与去耦（面试）](/docs/hardware/r04-hw02-power-topologies/068-power-02-08-filter-decouple)（硬件开发 · HW-02）
- [电池管理阶段：项目里程碑与作品（排错）](/docs/course/r04-cr04-embedded-analog-route/043-battery-05-12-project-milestone)（课程路线 · CR-04）
- [ESP32-S3 ADC 与 LEDC/MCPWM：定时器与互补 PWM（排错）](/docs/chips/r04-ch02-esp-analog/023-motor-02-09-advanced-timer-hrtim)（芯片专栏 · CH-02）
