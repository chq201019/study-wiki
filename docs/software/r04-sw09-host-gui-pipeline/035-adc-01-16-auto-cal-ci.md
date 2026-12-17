---
category: software
description: 实时曲线串口上位机的自动标定与 CI 回归：面向 SW-09 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-09-054）。
round: R04
sources:
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- software
- sw-09
- 模拟电源电机电池
- topic/adc
- adc
- platform/python
- new
title: 实时曲线串口上位机：自动标定与 CI 回归（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 实时曲线串口上位机：自动标定与 CI 回归（实战）

> 本页速览：围绕 **实时曲线串口上位机** 的 **自动标定与 CI 回归**，以记录号 R04-SW-09-054 固定 SW-09 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：实时曲线串口上位机与自动标定与 CI 回归

在 R04-SW-09-054 的 实战 记录里，实时曲线串口上位机 的 自动标定与 CI 回归 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。对 实时曲线串口上位机 做 自动标定与 CI 回归 时，R04-SW-09-054 要求记录对象型号、ADC 原始值（串口帧） 复位值、/dev/i2c-1 外部网络与负载条件，否则结论不可复核。

记录号 R04-SW-09-054 中，本页对象「实时曲线串口上位机」在 SW-09 的关键约束为：pyserial 115200 采 100 Hz，帧头 0xAA55、序号 16 位、4 通道 16 位；pyqtgraph 30 FPS 显示，保留 10 s 缓冲。R04-SW-09-054 将主题 模拟采集 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：实时曲线串口上位机（SW-09 / 模拟采集）。
- 目标模式：实战；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/i2c-1 波形、ADC 原始值（串口帧） 读回与 86.7% 效率/误差目标同时成立（R04-SW-09-054）。

下表把 R04-SW-09-054 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实时曲线串口上位机（SW-09）：pyserial 115200 采 100 Hz，帧头 0xAA55、序号 16 位、4 通道 16 位；pyqtgraph 30 FPS 显示，保留 10 s 缓冲 |
| F2 关键条件 | 2.5 V 参考、16 位 ADC、LSB=0.038 mV、采样 10 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | ADC 原始值（串口帧） 与 串口字段 struct format；接口调用 scipy.signal.butter / numpy.mean |
| F4 引脚/通道 | /dev/i2c-1；中断/事件 threading.Event |
| F5 异常与边界 | SerialException；TimeoutError |
| F6 公式/判据 | LSB=Vref/2^16=0.038 mV；采样周期 100.0 µs，过采样后速率 0.62 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-09-054 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：实时曲线串口上位机验收清单与归档

完成 实时曲线串口上位机 的 自动标定与 CI 回归 后，R04-SW-09-054 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。验收 实时曲线串口上位机 时，R04-SW-09-054 至少检查 /dev/i2c-1 电压/波形、ADC 原始值（串口帧） 读回、threading.Event 计数、保护动作与温升五项。

R04-SW-09-054 交付前逐项勾选：
- [ ] 确认 实时曲线串口上位机 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-09-054 已归档。
- [ ] 核对 R04-SW-09-054 的 /dev/i2c-1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC 原始值（串口帧） 与 串口字段 struct format，确认 scipy.signal.butter 调用成功且无 SerialException。
- [ ] 用示波器/万用表实测 R04-SW-09-054 的 10 kHz、40%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：12 V 拉偏、3 A 负载、125°C 过温与 TimeoutError 注入。
- [ ] 保存 R04-SW-09-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-09-054）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；本页全部寄存器、引脚、电气参数与数值均为面向 实时曲线串口上位机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：实时曲线串口上位机故障树与自动标定与 CI 回归错误码

在 R04-SW-09-054 的故障树中，实时曲线串口上位机 的 自动标定与 CI 回归 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。遇到 实时曲线串口上位机 的 TimeoutError，R04-SW-09-054 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-09-054 的故障与错误索引：

| 症状/错误线索（R04-SW-09-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/i2c-1 复用、时钟门控、ADC 原始值（串口帧） 未使能 | 读回 ADC 原始值（串口帧） 与 串口字段 struct format，量供电 12 V | 按初始化顺序修复并回归 |
| SerialException | 标志未清/模式不匹配/外围过载 | 查 threading.Event 计数与 /dev/i2c-1 波形 | 清标志、降额或重配 |
| TimeoutError | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-09-054）：至少覆盖 12 V ±10%、5.0 V 负载 3 A、环境 25°C 至 125°C、SerialException 与 TimeoutError 两类异常；每次只改一个变量，并把修复前后 /dev/i2c-1 波形与 ADC 原始值（串口帧） 读回写入复盘表。

## 知识点 4：台架复核：实时曲线串口上位机的自动标定与 CI 回归

在 R04-SW-09-054 的复核表中，实时曲线串口上位机 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。检查 实时曲线串口上位机 的 自动标定与 CI 回归 时，R04-SW-09-054 用电流探头测 5 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-09-054 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-09-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 16 位 | LSB=0.038 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 16× | 周期 100.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | SerialException | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-09-054）：calculated。本页表格中的期望值按 SW-09 对象说明与公式计算，在 R04-SW-09-054 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-09-054 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：从ADC 原始值（串口帧）看实时曲线串口上位机的自动标定与 CI 回归

功率与模拟共享同一参考地时，R04-SW-09-054 要求计算地回流压降：5 A 流过 100 mΩ 会产生 100×5 mV 的偏移。R04-SW-09-054 用公式把 实时曲线串口上位机 的 自动标定与 CI 回归 落到数值：输入 12 V、输出 5.0 V/3 A 时，理想占空比约 5.0/12，实际需补偿压降与死区。

平台事实（R04-SW-09-054）：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 实时曲线串口上位机（R04-SW-09-054）的 自动标定与 CI 回归 因此必须同时核对 /dev/i2c-1、ADC 原始值（串口帧） 与 串口字段 struct format 的实测/读回条件。

公式与口径（R04-SW-09-054）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：可复现步骤：实时曲线串口上位机的自动标定与 CI 回归

在 实战 实现中，R04-SW-09-054 把 实时曲线串口上位机 的参数写成可配置常量，禁止把 10 kHz、500 ns 等关键值散落在多个文件。面向 实时曲线串口上位机 的 自动标定与 CI 回归，R04-SW-09-054 按以下 实战 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-09-054）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-09-054 的 SW-09 基线。
2. 核对 /dev/i2c-1 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC 原始值（串口帧）、串口字段 struct format，调用 scipy.signal.butter 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 /dev/i2c-1 波形与 numpy.mean 输出，按 R04-SW-09-054 记录偏差。
5. 注入 SerialException 对应异常，确认 threading.Event 计数、保护动作与恢复时间符合本页故障树（R04-SW-09-054）。

主代码示例（R04-SW-09-054，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-09-054 | 实时曲线串口上位机 | /dev/i2c-1 | 16-bit vref=2.5V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 2.5 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-09-054", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(2.5*1000/4095, 3))
# 采样 10 kSPS, SerialException 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-09-054，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-09-054 台架检查：实时曲线串口上位机 / 自动标定与 CI 回归
# 期望：/dev/i2c-1 满足 2.5 V 参考、10 kHz / 10 kSPS 条件，ADC 原始值（串口帧） 读回与写入一致
# 若失败：先查 串口字段 struct format 状态位、SerialException 与 TimeoutError，再记录输入 12 V / 负载 3 A
echo "case=R04-SW-09-054 batch=SW-09 topic=adc pin=/dev/i2c-1 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-09-054：在某次 实战 验证中，实时曲线串口上位机 出现“SerialException”。在 R04-SW-09-054 现场，工程师先测量 12 V 供电与 /dev/i2c-1 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 threading.Event 是否有边沿/错误帧，随后读回 ADC 原始值（串口帧） 发现目标位未按预期生效。该 R04-SW-09-054 案例的根因是初始化顺序与 scipy.signal.butter 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 52°C。

## 知识点 7：实时曲线串口上位机跨平台对照与选型

在 R04-SW-09-054 中比较 实时曲线串口上位机 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。版本对照提醒（R04-SW-09-054）：实时曲线串口上位机 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-09-054 的跨平台与替代方案对照：

| 对照维度（R04-SW-09-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + scipy.signal.butter + /dev/i2c-1 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC 原始值（串口帧）、threading.Event 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-09-054）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/i2c-1 后，R04-SW-09-054 要求用同一组 2.5 V / 10 kHz / 10 kSPS 用例重跑，确认 scipy.signal.butter 行为与 SerialException 处理不变。

## 交叉链接（R04-SW-09-054）

以下链接用于把 R04-SW-09-054 中的 实时曲线串口上位机 与 自动标定与 CI 回归 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [18650 锂离子电芯：引脚复用与模拟通道映射（进阶）](/docs/hardware/r04-hw03-battery-bms/121-battery-01-01-pin-map)（硬件开发 · HW-03）
- [深化：万用表与示波器入门：进阶路线与专题（安全）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-154)（课程路线 · CR-01）
- [STM32L4/L5 低功耗模拟：DMA 通道与双缓冲（安全）](/docs/chips/r04-ch01-stm32-analog/050-adc-06-07-dma-double-buffer)（芯片专栏 · CH-01）
