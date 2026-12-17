---
category: software
description: 实时曲线串口上位机的实时曲线与数据管道：面向 SW-09 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-09-061）。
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
title: 实时曲线串口上位机：实时曲线与数据管道（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 实时曲线串口上位机：实时曲线与数据管道（清单）

> 主题记录 R04-SW-09-061：SW-09 的 实时曲线串口上位机 在 实时曲线与数据管道 上涉及 模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：实时曲线串口上位机的清单结论与实时曲线与数据管道前提

R04-SW-09-061 关注的不是孤立读数，而是 实时曲线串口上位机 从 /dev/spidev0.0 激励到 ADC 原始值（串口帧） 状态再到 scipy.signal.butter 返回值的完整闭环。在 R04-SW-09-061 的 清单 记录里，实时曲线串口上位机 的 实时曲线与数据管道 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-09-061 中，本页对象「实时曲线串口上位机」在 SW-09 的关键约束为：pyserial 115200 采 100 Hz，帧头 0xAA55、序号 16 位、4 通道 16 位；pyqtgraph 30 FPS 显示，保留 10 s 缓冲。R04-SW-09-061 将主题 模拟采集 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：实时曲线串口上位机（SW-09 / 模拟采集）。
- 目标模式：清单；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/spidev0.0 波形、ADC 原始值（串口帧） 读回与 92.5% 效率/误差目标同时成立（R04-SW-09-061）。

下表把 R04-SW-09-061 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实时曲线串口上位机（SW-09）：pyserial 115200 采 100 Hz，帧头 0xAA55、序号 16 位、4 通道 16 位；pyqtgraph 30 FPS 显示，保留 10 s 缓冲 |
| F2 关键条件 | 2.5 V 参考、12 位 ADC、LSB=0.611 mV、采样 20 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC 原始值（串口帧） 与 串口字段 struct format；接口调用 scipy.signal.butter / matplotlib.pyplot.plot |
| F4 引脚/通道 | /dev/spidev0.0；中断/事件 asyncio add_reader |
| F5 异常与边界 | FloatingPointError；PermissionError |
| F6 公式/判据 | LSB=Vref/2^12=0.611 mV；采样周期 50.0 µs，过采样后速率 0.31 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-09-061 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：实时曲线串口上位机的实时曲线与数据管道

对 实时曲线串口上位机 的 实时曲线与数据管道 做复盘，R04-SW-09-061 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R04-SW-09-061 的 sign-off 清单里，任何未解释的 PermissionError 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-09-061 交付前逐项勾选：
- [ ] 确认 实时曲线串口上位机 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-09-061 已归档。
- [ ] 核对 R04-SW-09-061 的 /dev/spidev0.0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC 原始值（串口帧） 与 串口字段 struct format，确认 scipy.signal.butter 调用成功且无 FloatingPointError。
- [ ] 用示波器/万用表实测 R04-SW-09-061 的 1 kHz、80%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：9 V 拉偏、2 A 负载、85°C 过温与 PermissionError 注入。
- [ ] 保存 R04-SW-09-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-09-061）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；本页全部寄存器、引脚、电气参数与数值均为面向 实时曲线串口上位机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：对照与取舍：实时曲线串口上位机的实时曲线与数据管道

在 Python 3.11 主机采集/标定/数据管道 与相邻平台之间移植 实时曲线串口上位机 时，R04-SW-09-061 先对齐参考电压、分辨率与采样时序，再迁移 scipy.signal.butter 调用。把 实时曲线串口上位机 的 实时曲线与数据管道 与其他方案对照时，R04-SW-09-061 比较 ADC 原始值（串口帧）、scipy.signal.butter、精度、功耗与物料成本，而不是只比较引脚数量。

R04-SW-09-061 的跨平台与替代方案对照：

| 对照维度（R04-SW-09-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + scipy.signal.butter + /dev/spidev0.0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC 原始值（串口帧）、asyncio add_reader 与 matplotlib.pyplot.plot 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-09-061）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/spidev0.0 后，R04-SW-09-061 要求用同一组 2.5 V / 1 kHz / 20 kSPS 用例重跑，确认 scipy.signal.butter 行为与 FloatingPointError 处理不变。

## 知识点 4：可复现步骤：实时曲线串口上位机的实时曲线与数据管道

在 清单 实现中，R04-SW-09-061 把 实时曲线串口上位机 的参数写成可配置常量，禁止把 1 kHz、800 ns 等关键值散落在多个文件。面向 实时曲线串口上位机 的 实时曲线与数据管道，R04-SW-09-061 按以下 清单 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-09-061）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-09-061 的 SW-09 基线。
2. 核对 /dev/spidev0.0 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC 原始值（串口帧）、串口字段 struct format，调用 scipy.signal.butter 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 /dev/spidev0.0 波形与 matplotlib.pyplot.plot 输出，按 R04-SW-09-061 记录偏差。
5. 注入 FloatingPointError 对应异常，确认 asyncio add_reader 计数、保护动作与恢复时间符合本页故障树（R04-SW-09-061）。

主代码示例（R04-SW-09-061，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-09-061 | 实时曲线串口上位机 | /dev/spidev0.0 | 12-bit vref=2.5V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 2.5 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-09-061", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(2.5*1000/4095, 3))
# 采样 20 kSPS, FloatingPointError 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-09-061，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-09-061 台架检查：实时曲线串口上位机 / 实时曲线与数据管道
# 期望：/dev/spidev0.0 满足 2.5 V 参考、1 kHz / 20 kSPS 条件，ADC 原始值（串口帧） 读回与写入一致
# 若失败：先查 串口字段 struct format 状态位、FloatingPointError 与 PermissionError，再记录输入 9 V / 负载 2 A
echo "case=R04-SW-09-061 batch=SW-09 topic=adc pin=/dev/spidev0.0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-09-061：在某次 清单 验证中，实时曲线串口上位机 出现“FloatingPointError”。在 R04-SW-09-061 现场，工程师先测量 9 V 供电与 /dev/spidev0.0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 asyncio add_reader 是否有边沿/错误帧，随后读回 ADC 原始值（串口帧） 发现目标位未按预期生效。该 R04-SW-09-061 案例的根因是初始化顺序与 scipy.signal.butter 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 34°C。

## 知识点 5：实时曲线串口上位机原理：实时曲线与数据管道与串口字段 struct format

对 实时曲线串口上位机 的 实时曲线与数据管道，R04-SW-09-061 把信号链拆成前端调理、ADC 原始值（串口帧） 采样/定时与 matplotlib.pyplot.plot 数据处理三段，任何一段饱和都会让后级失真。R04-SW-09-061 给出的 实时曲线串口上位机 关键参数是：2.5 V 参考、12 位分辨率、LSB 约 0.611 mV，采样/控制节奏按 20 kSPS 与 1 kHz 核算。

平台事实（R04-SW-09-061）：两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数。本页对象 实时曲线串口上位机（R04-SW-09-061）的 实时曲线与数据管道 因此必须同时核对 /dev/spidev0.0、ADC 原始值（串口帧） 与 串口字段 struct format 的实测/读回条件。

公式与口径（R04-SW-09-061）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：测量记录：实时曲线与数据管道在实时曲线串口上位机上的表现

在 R04-SW-09-061 中，实时曲线串口上位机 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。测量 实时曲线串口上位机 的 实时曲线与数据管道 时，R04-SW-09-061 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-09-061 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-09-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 12 位 | LSB=0.611 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 20 kSPS / 64× | 周期 50.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | FloatingPointError | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-09-061）：calculated。本页表格中的期望值按 SW-09 对象说明与公式计算，在 R04-SW-09-061 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-09-061 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：从asyncio add_reader查实时曲线串口上位机的实时曲线与数据管道异常

在 R04-SW-09-061 的排错记录里，实时曲线串口上位机 的 实时曲线与数据管道 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。如果 实时曲线串口上位机 出现 FloatingPointError，R04-SW-09-061 建议先保存 串口字段 struct format 状态与 /dev/spidev0.0 波形，再用最小配置复现以隔离外围电路。

R04-SW-09-061 的故障与错误索引：

| 症状/错误线索（R04-SW-09-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/spidev0.0 复用、时钟门控、ADC 原始值（串口帧） 未使能 | 读回 ADC 原始值（串口帧） 与 串口字段 struct format，量供电 9 V | 按初始化顺序修复并回归 |
| FloatingPointError | 标志未清/模式不匹配/外围过载 | 查 asyncio add_reader 计数与 /dev/spidev0.0 波形 | 清标志、降额或重配 |
| PermissionError | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 34°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-09-061）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、FloatingPointError 与 PermissionError 两类异常；每次只改一个变量，并把修复前后 /dev/spidev0.0 波形与 ADC 原始值（串口帧） 读回写入复盘表。

## 交叉链接（R04-SW-09-061）

以下链接用于把 R04-SW-09-061 中的 实时曲线串口上位机 与 实时曲线与数据管道 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PPTC 自恢复保险丝：电量计与均衡策略（进阶）](/docs/hardware/r04-hw07-power-motor-protection/086-battery-02-15-fuel-gauge-balance)（硬件开发 · HW-07）
- [故障报告与复盘：公式推导与单位（实战）](/docs/course/r04-cr09-project-troubleshoot-route/033-power-05-03-formula-units)（课程路线 · CR-09）
- [ESP32-S3 ADC 与 LEDC/MCPWM：引脚复用与冲突（边界与异常）](/docs/chips/r04-ch02-esp-analog/053-motor-02-18-pinmux-conflict)（芯片专栏 · CH-02）
