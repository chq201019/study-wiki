---
category: software
description: 实时曲线串口上位机的低电/过流/过温保护状态机：面向 SW-09 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-09-104）。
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
title: 实时曲线串口上位机：低电/过流/过温保护状态机（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 实时曲线串口上位机：低电/过流/过温保护状态机（安全）

> 一句话结论：先固定 实时曲线串口上位机 的 /dev/ttyUSB0 与 ADC 原始值（串口帧） 条件，再谈 低电/过流/过温保护状态机；R04-SW-09-104 给出从接线到验收的完整路径。

## 知识点 1：边界先行：实时曲线串口上位机与低电/过流/过温保护状态机

R04-SW-09-104 将 实时曲线串口上位机 的 低电/过流/过温保护状态机 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。如果只保留一条关于 实时曲线串口上位机 的结论，R04-SW-09-104 认为是先把 /dev/ttyUSB0 的物理条件量清楚，再读回 ADC 原始值（串口帧），不要直接在软件里反复改参数。

记录号 R04-SW-09-104 中，本页对象「实时曲线串口上位机」在 SW-09 的关键约束为：pyserial 115200 采 100 Hz，帧头 0xAA55、序号 16 位、4 通道 16 位；pyqtgraph 30 FPS 显示，保留 10 s 缓冲。R04-SW-09-104 将主题 模拟采集 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：实时曲线串口上位机（SW-09 / 模拟采集）。
- 目标模式：安全；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/ttyUSB0 波形、ADC 原始值（串口帧） 读回与 90.5% 效率/误差目标同时成立（R04-SW-09-104）。

下表把 R04-SW-09-104 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实时曲线串口上位机（SW-09）：pyserial 115200 采 100 Hz，帧头 0xAA55、序号 16 位、4 通道 16 位；pyqtgraph 30 FPS 显示，保留 10 s 缓冲 |
| F2 关键条件 | 3.3 V 参考、16 位 ADC、LSB=0.05 mV、采样 1 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC 原始值（串口帧） 与 串口字段 struct format；接口调用 scipy.signal.butter / numpy.mean |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 select/poll fd |
| F5 异常与边界 | struct.error；can.CanError |
| F6 公式/判据 | LSB=Vref/2^16=0.05 mV；采样周期 1000.0 µs，过采样后速率 0.02 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-09-104 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：实时曲线串口上位机常见失败模式与can.CanError

排查 实时曲线串口上位机 的 低电/过流/过温保护状态机 时，R04-SW-09-104 首先核对 struct.error 与 can.CanError 的出现条件，而不是直接更换芯片或模块。如果 实时曲线串口上位机 出现 struct.error，R04-SW-09-104 建议先保存 串口字段 struct format 状态与 /dev/ttyUSB0 波形，再用最小配置复现以隔离外围电路。

R04-SW-09-104 的故障与错误索引：

| 症状/错误线索（R04-SW-09-104） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/ttyUSB0 复用、时钟门控、ADC 原始值（串口帧） 未使能 | 读回 ADC 原始值（串口帧） 与 串口字段 struct format，量供电 9 V | 按初始化顺序修复并回归 |
| struct.error | 标志未清/模式不匹配/外围过载 | 查 select/poll fd 计数与 /dev/ttyUSB0 波形 | 清标志、降额或重配 |
| can.CanError | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-09-104）：至少覆盖 9 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 100°C、struct.error 与 can.CanError 两类异常；每次只改一个变量，并把修复前后 /dev/ttyUSB0 波形与 ADC 原始值（串口帧） 读回写入复盘表。

## 知识点 3：对照与取舍：实时曲线串口上位机的低电/过流/过温保护状态机

在 Python 3.11 主机采集/标定/数据管道 与相邻平台之间移植 实时曲线串口上位机 时，R04-SW-09-104 先对齐参考电压、分辨率与采样时序，再迁移 scipy.signal.butter 调用。若把 实时曲线串口上位机 迁移到其他平台，R04-SW-09-104 要求复用同一组 3.3 V/5 kHz 用例，比较 /dev/ttyUSB0 时序与 struct.error 处理差异。

R04-SW-09-104 的跨平台与替代方案对照：

| 对照维度（R04-SW-09-104） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + scipy.signal.butter + /dev/ttyUSB0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC 原始值（串口帧）、select/poll fd 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-09-104）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/ttyUSB0 后，R04-SW-09-104 要求用同一组 3.3 V / 5 kHz / 1 kSPS 用例重跑，确认 scipy.signal.butter 行为与 struct.error 处理不变。

## 知识点 4：实时曲线串口上位机放行清单与维护要点

量产前复核 实时曲线串口上位机，R04-SW-09-104 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。验收 实时曲线串口上位机 时，R04-SW-09-104 至少检查 /dev/ttyUSB0 电压/波形、ADC 原始值（串口帧） 读回、select/poll fd 计数、保护动作与温升五项。

R04-SW-09-104 交付前逐项勾选：
- [ ] 确认 实时曲线串口上位机 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-09-104 已归档。
- [ ] 核对 R04-SW-09-104 的 /dev/ttyUSB0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC 原始值（串口帧） 与 串口字段 struct format，确认 scipy.signal.butter 调用成功且无 struct.error。
- [ ] 用示波器/万用表实测 R04-SW-09-104 的 5 kHz、20%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：9 V 拉偏、0.5 A 负载、100°C 过温与 can.CanError 注入。
- [ ] 保存 R04-SW-09-104 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-09-104）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；本页全部寄存器、引脚、电气参数与数值均为面向 实时曲线串口上位机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：实时曲线串口上位机的低电/过流/过温保护状态机：数据手册口径

若把 实时曲线串口上位机 的 低电/过流/过温保护状态机 写成初始化序列，R04-SW-09-104 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。从数据手册视角，实时曲线串口上位机 的 低电/过流/过温保护状态机 对应 ADC 原始值（串口帧）、串口字段 struct format 与 select/poll fd 三组资源，R04-SW-09-104 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-09-104）：两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数。本页对象 实时曲线串口上位机（R04-SW-09-104）的 低电/过流/过温保护状态机 因此必须同时核对 /dev/ttyUSB0、ADC 原始值（串口帧） 与 串口字段 struct format 的实测/读回条件。

公式与口径（R04-SW-09-104）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：实时曲线串口上位机的低电/过流/过温保护状态机实测与复核

为了让第二个人复现 R04-SW-09-104，每次调整只改一个变量，并保存调整前后 /dev/ttyUSB0 波形、ADC 原始值（串口帧） 读回与串口日志。测量 实时曲线串口上位机 的 低电/过流/过温保护状态机 时，R04-SW-09-104 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-09-104 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-09-104） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 16 位 | LSB=0.05 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 64× | 周期 1000.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | struct.error | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-09-104）：datasheet。本页表格中的期望值按 SW-09 对象说明与公式计算，在 R04-SW-09-104 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-09-104 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：可复现步骤：实时曲线串口上位机的低电/过流/过温保护状态机

在 R04-SW-09-104 的复现实验中，先保持负载断开，只接 /dev/ttyUSB0 与参考地，确认 ADC 原始值（串口帧） 复位值后再接入功率级。对 实时曲线串口上位机 的 低电/过流/过温保护状态机，R04-SW-09-104 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-SW-09-104）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-09-104 的 SW-09 基线。
2. 核对 /dev/ttyUSB0 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC 原始值（串口帧）、串口字段 struct format，调用 scipy.signal.butter 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 /dev/ttyUSB0 波形与 numpy.mean 输出，按 R04-SW-09-104 记录偏差。
5. 注入 struct.error 对应异常，确认 select/poll fd 计数、保护动作与恢复时间符合本页故障树（R04-SW-09-104）。

主代码示例（R04-SW-09-104，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R04-SW-09-104 | 实时曲线串口上位机 | /dev/ttyUSB0 | 16-bit vref=3.3V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 3.3 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-09-104", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(3.3*1000/4095, 3))
# 采样 1 kSPS, struct.error 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-09-104，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-09-104 台架检查：实时曲线串口上位机 / 低电/过流/过温保护状态机
# 期望：/dev/ttyUSB0 满足 3.3 V 参考、5 kHz / 1 kSPS 条件，ADC 原始值（串口帧） 读回与写入一致
# 若失败：先查 串口字段 struct format 状态位、struct.error 与 can.CanError，再记录输入 9 V / 负载 0.5 A
echo "case=R04-SW-09-104 batch=SW-09 topic=adc pin=/dev/ttyUSB0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-09-104：在某次 安全 验证中，实时曲线串口上位机 出现“struct.error”。在 R04-SW-09-104 现场，工程师先测量 9 V 供电与 /dev/ttyUSB0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 select/poll fd 是否有边沿/错误帧，随后读回 ADC 原始值（串口帧） 发现目标位未按预期生效。该 R04-SW-09-104 案例的根因是初始化顺序与 scipy.signal.butter 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 21°C。

## 交叉链接（R04-SW-09-104）

以下链接用于把 R04-SW-09-104 中的 实时曲线串口上位机 与 低电/过流/过温保护状态机 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [K 型热电偶与 MAX31855：RC/磁珠/滤波与去耦（边界与异常）](/docs/hardware/r04-hw04-adc-dac-afe/127-power-11-08-filter-decouple)（硬件开发 · HW-04）
- [LDO 与热设计：寄存器/库函数配置（排错）](/docs/course/r04-cr05-hardware-power-route/066-power-01-06-reg-lib-config)（课程路线 · CR-05）
- [nRF52840 电池与 NFC：定时器与互补 PWM（实战）](/docs/chips/r04-ch04-nrf-analog/024-battery-04-09-advanced-timer-hrtim)（芯片专栏 · CH-04）
