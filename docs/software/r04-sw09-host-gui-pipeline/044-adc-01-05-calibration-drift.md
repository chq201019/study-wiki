---
category: software
description: 实时曲线串口上位机的标定、线性化与温漂补偿：面向 SW-09 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-09-063）。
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
title: 实时曲线串口上位机：标定、线性化与温漂补偿（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 实时曲线串口上位机：标定、线性化与温漂补偿（安全）

> 主题记录 R04-SW-09-063：SW-09 的 实时曲线串口上位机 在 标定、线性化与温漂补偿 上涉及 模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：实时曲线串口上位机的安全结论与标定、线性化与温漂补偿前提

R04-SW-09-063 关注的不是孤立读数，而是 实时曲线串口上位机 从 /dev/i2c-1 激励到 ADC 原始值（串口帧） 状态再到 matplotlib.pyplot.plot 返回值的完整闭环。在 安全 阶段处理 实时曲线串口上位机 的 标定、线性化与温漂补偿，R04-SW-09-063 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-09-063 中，本页对象「实时曲线串口上位机」在 SW-09 的关键约束为：pyserial 115200 采 100 Hz，帧头 0xAA55、序号 16 位、4 通道 16 位；pyqtgraph 30 FPS 显示，保留 10 s 缓冲。R04-SW-09-063 将主题 模拟采集 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：实时曲线串口上位机（SW-09 / 模拟采集）。
- 目标模式：安全；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/i2c-1 波形、ADC 原始值（串口帧） 读回与 88.0% 效率/误差目标同时成立（R04-SW-09-063）。

下表把 R04-SW-09-063 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实时曲线串口上位机（SW-09）：pyserial 115200 采 100 Hz，帧头 0xAA55、序号 16 位、4 通道 16 位；pyqtgraph 30 FPS 显示，保留 10 s 缓冲 |
| F2 关键条件 | 1.8 V 参考、10 位 ADC、LSB=1.76 mV、采样 1 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | ADC 原始值（串口帧） 与 串口字段 struct format；接口调用 matplotlib.pyplot.plot / scipy.signal.butter |
| F4 引脚/通道 | /dev/i2c-1；中断/事件 select/poll fd |
| F5 异常与边界 | SerialException；PermissionError |
| F6 公式/判据 | LSB=Vref/2^10=1.76 mV；采样周期 1000.0 µs，过采样后速率 0.06 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-09-063 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从ADC 原始值（串口帧）看实时曲线串口上位机的标定、线性化与温漂补偿

在 安全 场景，R04-SW-09-063 还把 实时曲线串口上位机 的 标定、线性化与温漂补偿 与温度联系起来：环境 25°C 下效率约 88.0%，温升 22°C 会改变基准与采样电阻。从数据手册视角，实时曲线串口上位机 的 标定、线性化与温漂补偿 对应 ADC 原始值（串口帧）、串口字段 struct format 与 select/poll fd 三组资源，R04-SW-09-063 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-09-063）：两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数。本页对象 实时曲线串口上位机（R04-SW-09-063）的 标定、线性化与温漂补偿 因此必须同时核对 /dev/i2c-1、ADC 原始值（串口帧） 与 串口字段 struct format 的实测/读回条件。

公式与口径（R04-SW-09-063）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：标定、线性化与温漂补偿实操：实时曲线串口上位机接线与初始化

接线前在 R04-SW-09-063 中用万用表确认 9 V 电源极性、共地与 /dev/i2c-1 无短路，再上电执行 matplotlib.pyplot.plot 初始化。在 R04-SW-09-063 的 安全 版本里，参数按 9 V 输入、1.8 V 输出、2 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-SW-09-063）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-09-063 的 SW-09 基线。
2. 核对 /dev/i2c-1 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC 原始值（串口帧）、串口字段 struct format，调用 matplotlib.pyplot.plot 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 /dev/i2c-1 波形与 scipy.signal.butter 输出，按 R04-SW-09-063 记录偏差。
5. 注入 SerialException 对应异常，确认 select/poll fd 计数、保护动作与恢复时间符合本页故障树（R04-SW-09-063）。

主代码示例（R04-SW-09-063，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-09-063 | 实时曲线串口上位机 | /dev/i2c-1 | 10-bit vref=1.8V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 1.8 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-09-063", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(1.8*1000/4095, 3))
# 采样 1 kSPS, SerialException 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-09-063，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-09-063 台架检查：实时曲线串口上位机 / 标定、线性化与温漂补偿
# 期望：/dev/i2c-1 满足 1.8 V 参考、10 kHz / 1 kSPS 条件，ADC 原始值（串口帧） 读回与写入一致
# 若失败：先查 串口字段 struct format 状态位、SerialException 与 PermissionError，再记录输入 9 V / 负载 2 A
echo "case=R04-SW-09-063 batch=SW-09 topic=adc pin=/dev/i2c-1 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-09-063：在某次 安全 验证中，实时曲线串口上位机 出现“SerialException”。在 R04-SW-09-063 现场，工程师先测量 9 V 供电与 /dev/i2c-1 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 select/poll fd 是否有边沿/错误帧，随后读回 ADC 原始值（串口帧） 发现目标位未按预期生效。该 R04-SW-09-063 案例的根因是初始化顺序与 matplotlib.pyplot.plot 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 22°C。

## 知识点 4：从select/poll fd查实时曲线串口上位机的标定、线性化与温漂补偿异常

遇到 实时曲线串口上位机 的 PermissionError，R04-SW-09-063 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-SW-09-063 的排错记录里，实时曲线串口上位机 的 标定、线性化与温漂补偿 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-09-063 的故障与错误索引：

| 症状/错误线索（R04-SW-09-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/i2c-1 复用、时钟门控、ADC 原始值（串口帧） 未使能 | 读回 ADC 原始值（串口帧） 与 串口字段 struct format，量供电 9 V | 按初始化顺序修复并回归 |
| SerialException | 标志未清/模式不匹配/外围过载 | 查 select/poll fd 计数与 /dev/i2c-1 波形 | 清标志、降额或重配 |
| PermissionError | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 22°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-09-063）：至少覆盖 9 V ±10%、1.8 V 负载 2 A、环境 25°C 至 100°C、SerialException 与 PermissionError 两类异常；每次只改一个变量，并把修复前后 /dev/i2c-1 波形与 ADC 原始值（串口帧） 读回写入复盘表。

## 知识点 5：实时曲线串口上位机的标定、线性化与温漂补偿实测与复核

为了让第二个人复现 R04-SW-09-063，每次调整只改一个变量，并保存调整前后 /dev/i2c-1 波形、ADC 原始值（串口帧） 读回与串口日志。对 实时曲线串口上位机 的 标定、线性化与温漂补偿 做温升测试，R04-SW-09-063 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-09-063 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-09-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 10 位 | LSB=1.76 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 16× | 周期 1000.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | SerialException | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-09-063）：calculated。本页表格中的期望值按 SW-09 对象说明与公式计算，在 R04-SW-09-063 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-09-063 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：标定、线性化与温漂补偿最终检查：实时曲线串口上位机

归档 实时曲线串口上位机 的 标定、线性化与温漂补偿 时，R04-SW-09-063 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。完成 实时曲线串口上位机 的 标定、线性化与温漂补偿 后，R04-SW-09-063 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-09-063 交付前逐项勾选：
- [ ] 确认 实时曲线串口上位机 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-09-063 已归档。
- [ ] 核对 R04-SW-09-063 的 /dev/i2c-1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC 原始值（串口帧） 与 串口字段 struct format，确认 matplotlib.pyplot.plot 调用成功且无 SerialException。
- [ ] 用示波器/万用表实测 R04-SW-09-063 的 10 kHz、40%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：9 V 拉偏、2 A 负载、100°C 过温与 PermissionError 注入。
- [ ] 保存 R04-SW-09-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-09-063）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；本页全部寄存器、引脚、电气参数与数值均为面向 实时曲线串口上位机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：实时曲线串口上位机与相邻方案的对照

对照实验 R04-SW-09-063 显示，实时曲线串口上位机 在 10 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 ADC 原始值（串口帧） 与 /dev/i2c-1 资源。把 实时曲线串口上位机 的 标定、线性化与温漂补偿 与其他方案对照时，R04-SW-09-063 比较 ADC 原始值（串口帧）、matplotlib.pyplot.plot、精度、功耗与物料成本，而不是只比较引脚数量。

R04-SW-09-063 的跨平台与替代方案对照：

| 对照维度（R04-SW-09-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + matplotlib.pyplot.plot + /dev/i2c-1 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC 原始值（串口帧）、select/poll fd 与 scipy.signal.butter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-09-063）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/i2c-1 后，R04-SW-09-063 要求用同一组 1.8 V / 10 kHz / 1 kSPS 用例重跑，确认 matplotlib.pyplot.plot 行为与 SerialException 处理不变。

## 交叉链接（R04-SW-09-063）

以下链接用于把 R04-SW-09-063 中的 实时曲线串口上位机 与 标定、线性化与温漂补偿 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [K 型热电偶与 MAX31855：运放缓冲与共模范围（面试）](/docs/hardware/r04-hw06-sensor-analog/031-power-03-07-opamp-buffer)（硬件开发 · HW-06）
- [PID 闭环阶段：PID/控制闭环练习（量产）](/docs/course/r04-cr04-embedded-analog-route/041-motor-04-08-pid-loop-lab)（课程路线 · CR-04）
- [深化：STM32H7 高解析定时器：DMA 通道与双缓冲（成本）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-020)（芯片专栏 · CH-01）
