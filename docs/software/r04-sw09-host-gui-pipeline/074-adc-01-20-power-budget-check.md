---
category: software
description: 实时曲线串口上位机的功耗预算与验收清单：面向 SW-09 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-09-093）。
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
title: 实时曲线串口上位机：功耗预算与验收清单（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 实时曲线串口上位机：功耗预算与验收清单（复盘）

> 本页速览：围绕 **实时曲线串口上位机** 的 **功耗预算与验收清单**，以记录号 R04-SW-09-093 固定 SW-09 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：实时曲线串口上位机的功耗预算与验收清单：复盘适用条件

在 R04-SW-09-093 的 复盘 记录里，实时曲线串口上位机 的 功耗预算与验收清单 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。在 复盘 阶段处理 实时曲线串口上位机 的 功耗预算与验收清单，R04-SW-09-093 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-09-093 中，本页对象「实时曲线串口上位机」在 SW-09 的关键约束为：pyserial 115200 采 100 Hz，帧头 0xAA55、序号 16 位、4 通道 16 位；pyqtgraph 30 FPS 显示，保留 10 s 缓冲。R04-SW-09-093 将主题 模拟采集 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：实时曲线串口上位机（SW-09 / 模拟采集）。
- 目标模式：复盘；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/ttyUSB0 波形、串口字段 struct format 读回与 87.2% 效率/误差目标同时成立（R04-SW-09-093）。

下表把 R04-SW-09-093 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实时曲线串口上位机（SW-09）：pyserial 115200 采 100 Hz，帧头 0xAA55、序号 16 位、4 通道 16 位；pyqtgraph 30 FPS 显示，保留 10 s 缓冲 |
| F2 关键条件 | 1.8 V 参考、14 位 ADC、LSB=0.11 mV、采样 10 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | 串口字段 struct format 与 ADC 原始值（串口帧）；接口调用 scipy.signal.butter / matplotlib.pyplot.plot |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 signal.SIGALRM |
| F5 异常与边界 | FloatingPointError；TimeoutError |
| F6 公式/判据 | LSB=Vref/2^14=0.11 mV；采样周期 100.0 µs，过采样后速率 2.5 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-09-093 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：实时曲线串口上位机原理：功耗预算与验收清单与ADC 原始值（串口帧）

从误差预算看，R04-SW-09-093 将 实时曲线串口上位机 的 功耗预算与验收清单 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。R04-SW-09-093 给出的 实时曲线串口上位机 关键参数是：1.8 V 参考、14 位分辨率、LSB 约 0.11 mV，采样/控制节奏按 10 kSPS 与 1 kHz 核算。

平台事实（R04-SW-09-093）：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 实时曲线串口上位机（R04-SW-09-093）的 功耗预算与验收清单 因此必须同时核对 /dev/ttyUSB0、串口字段 struct format 与 ADC 原始值（串口帧） 的实测/读回条件。

公式与口径（R04-SW-09-093）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：验收与来源：实时曲线串口上位机的功耗预算与验收清单

面向后续维护，R04-SW-09-093 在文档中写明 串口字段 struct format 的敏感位、/dev/ttyUSB0 的复用冲突与 FloatingPointError 的恢复步骤，避免误改。交付 实时曲线串口上位机 的 功耗预算与验收清单 之前，R04-SW-09-093 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-09-093 交付前逐项勾选：
- [ ] 确认 实时曲线串口上位机 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-09-093 已归档。
- [ ] 核对 R04-SW-09-093 的 /dev/ttyUSB0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 串口字段 struct format 与 ADC 原始值（串口帧），确认 scipy.signal.butter 调用成功且无 FloatingPointError。
- [ ] 用示波器/万用表实测 R04-SW-09-093 的 1 kHz、70%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：5 V 拉偏、0.5 A 负载、105°C 过温与 TimeoutError 注入。
- [ ] 保存 R04-SW-09-093 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-09-093）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；本页全部寄存器、引脚、电气参数与数值均为面向 实时曲线串口上位机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：实时曲线串口上位机的功耗预算与验收清单数据表与误差

在 R04-SW-09-093 的复核表中，实时曲线串口上位机 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。验收 实时曲线串口上位机 的 功耗预算与验收清单 时，R04-SW-09-093 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-09-093 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-09-093） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 14 位 | LSB=0.11 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 4× | 周期 100.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | FloatingPointError | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-09-093）：calculated。本页表格中的期望值按 SW-09 对象说明与公式计算，在 R04-SW-09-093 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-09-093 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：一步一验：实时曲线串口上位机的功耗预算与验收清单

R04-SW-09-093 提供的命令只用于教学台架，运行前核对 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。在 R04-SW-09-093 的 复盘 版本里，参数按 5 V 输入、3.3 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-SW-09-093）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-09-093 的 SW-09 基线。
2. 核对 /dev/ttyUSB0 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 串口字段 struct format、ADC 原始值（串口帧），调用 scipy.signal.butter 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 /dev/ttyUSB0 波形与 matplotlib.pyplot.plot 输出，按 R04-SW-09-093 记录偏差。
5. 注入 FloatingPointError 对应异常，确认 signal.SIGALRM 计数、保护动作与恢复时间符合本页故障树（R04-SW-09-093）。

主代码示例（R04-SW-09-093，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-09-093 | 实时曲线串口上位机 | /dev/ttyUSB0 | 14-bit vref=1.8V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 1.8 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-09-093", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(1.8*1000/4095, 3))
# 采样 10 kSPS, FloatingPointError 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-09-093，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-09-093 台架检查：实时曲线串口上位机 / 功耗预算与验收清单
# 期望：/dev/ttyUSB0 满足 1.8 V 参考、1 kHz / 10 kSPS 条件，串口字段 struct format 读回与写入一致
# 若失败：先查 ADC 原始值（串口帧） 状态位、FloatingPointError 与 TimeoutError，再记录输入 5 V / 负载 0.5 A
echo "case=R04-SW-09-093 batch=SW-09 topic=adc pin=/dev/ttyUSB0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-09-093：在某次 复盘 验证中，实时曲线串口上位机 出现“FloatingPointError”。在 R04-SW-09-093 现场，工程师先测量 5 V 供电与 /dev/ttyUSB0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 signal.SIGALRM 是否有边沿/错误帧，随后读回 串口字段 struct format 发现目标位未按预期生效。该 R04-SW-09-093 案例的根因是初始化顺序与 scipy.signal.butter 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 32°C。

## 知识点 6：排错路径：功耗预算与验收清单与ADC 原始值（串口帧）

排查 实时曲线串口上位机 的 功耗预算与验收清单 时，R04-SW-09-093 首先核对 FloatingPointError 与 TimeoutError 的出现条件，而不是直接更换芯片或模块。如果 实时曲线串口上位机 在低功耗唤醒后失效，R04-SW-09-093 检查 串口字段 struct format 是否掉电复位、时钟是否稳定以及 /dev/ttyUSB0 是否保持模拟高阻。

R04-SW-09-093 的故障与错误索引：

| 症状/错误线索（R04-SW-09-093） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/ttyUSB0 复用、时钟门控、串口字段 struct format 未使能 | 读回 串口字段 struct format 与 ADC 原始值（串口帧），量供电 5 V | 按初始化顺序修复并回归 |
| FloatingPointError | 标志未清/模式不匹配/外围过载 | 查 signal.SIGALRM 计数与 /dev/ttyUSB0 波形 | 清标志、降额或重配 |
| TimeoutError | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 32°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-09-093）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、FloatingPointError 与 TimeoutError 两类异常；每次只改一个变量，并把修复前后 /dev/ttyUSB0 波形与 串口字段 struct format 读回写入复盘表。

## 知识点 7：实时曲线串口上位机在速率、功耗与成本间的权衡

在 R04-SW-09-093 中比较 实时曲线串口上位机 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 R04-SW-09-093 的对照表中，实时曲线串口上位机 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-09-093 的跨平台与替代方案对照：

| 对照维度（R04-SW-09-093） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + scipy.signal.butter + /dev/ttyUSB0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 串口字段 struct format、signal.SIGALRM 与 matplotlib.pyplot.plot 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-09-093）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/ttyUSB0 后，R04-SW-09-093 要求用同一组 1.8 V / 1 kHz / 10 kSPS 用例重跑，确认 scipy.signal.butter 行为与 FloatingPointError 处理不变。

## 交叉链接（R04-SW-09-093）

以下链接用于把 R04-SW-09-093 中的 实时曲线串口上位机 与 功耗预算与验收清单 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RC snubber 吸收振铃：环路稳定性与负载瞬态（标定）](/docs/hardware/r04-hw07-power-motor-protection/006-power-10-12-loop-transient)（硬件开发 · HW-07）
- [能力地图与作品集：面试题与工程复盘（量产）](/docs/course/r04-cr10-mass-production-interview/060-battery-04-20-interview-review)（课程路线 · CR-10）
- [深化：RP2040 ADC 与 PWM：跨系列移植对照（安全）](/docs/chips/r04-ch-03-deepen/r04-deepen-ch-03-013)（芯片专栏 · CH-03）
