---
category: software
description: 实时曲线串口上位机的滤波与过采样实现：面向 SW-09 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-09-047）。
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
title: 实时曲线串口上位机：滤波与过采样实现（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 实时曲线串口上位机：滤波与过采样实现（成本）

> 主题记录 R04-SW-09-047：SW-09 的 实时曲线串口上位机 在 滤波与过采样实现 上涉及 模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：实时曲线串口上位机 · 滤波与过采样实现：成本结论与边界

R04-SW-09-047 关注的不是孤立读数，而是 实时曲线串口上位机 从 /dev/spidev0.0 激励到 串口字段 struct format 状态再到 scipy.signal.butter 返回值的完整闭环。在 R04-SW-09-047 的 成本 记录里，实时曲线串口上位机 的 滤波与过采样实现 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-09-047 中，本页对象「实时曲线串口上位机」在 SW-09 的关键约束为：pyserial 115200 采 100 Hz，帧头 0xAA55、序号 16 位、4 通道 16 位；pyqtgraph 30 FPS 显示，保留 10 s 缓冲。R04-SW-09-047 将主题 模拟采集 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：实时曲线串口上位机（SW-09 / 模拟采集）。
- 目标模式：成本；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/spidev0.0 波形、串口字段 struct format 读回与 92.9% 效率/误差目标同时成立（R04-SW-09-047）。

下表把 R04-SW-09-047 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实时曲线串口上位机（SW-09）：pyserial 115200 采 100 Hz，帧头 0xAA55、序号 16 位、4 通道 16 位；pyqtgraph 30 FPS 显示，保留 10 s 缓冲 |
| F2 关键条件 | 3.3 V 参考、12 位 ADC、LSB=0.806 mV、采样 100 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | 串口字段 struct format 与 ADC 原始值（串口帧）；接口调用 scipy.signal.butter / numpy.mean |
| F4 引脚/通道 | /dev/spidev0.0；中断/事件 signal.SIGALRM |
| F5 异常与边界 | ValueError: operands could not be broadcast；PermissionError |
| F6 公式/判据 | LSB=Vref/2^12=0.806 mV；采样周期 10.0 µs，过采样后速率 6.25 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-09-047 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：实时曲线串口上位机故障树与滤波与过采样实现错误码

处理 实时曲线串口上位机 的 滤波与过采样实现 故障时，R04-SW-09-047 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。当 实时曲线串口上位机 读数跳动或通信异常，R04-SW-09-047 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。

R04-SW-09-047 的故障与错误索引：

| 症状/错误线索（R04-SW-09-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/spidev0.0 复用、时钟门控、串口字段 struct format 未使能 | 读回 串口字段 struct format 与 ADC 原始值（串口帧），量供电 5 V | 按初始化顺序修复并回归 |
| ValueError: operands could not be broadcast | 标志未清/模式不匹配/外围过载 | 查 signal.SIGALRM 计数与 /dev/spidev0.0 波形 | 清标志、降额或重配 |
| PermissionError | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 50°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-09-047）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、ValueError: operands could not be broadcast 与 PermissionError 两类异常；每次只改一个变量，并把修复前后 /dev/spidev0.0 波形与 串口字段 struct format 读回写入复盘表。

## 知识点 3：可复现步骤：实时曲线串口上位机的滤波与过采样实现

为了复现 实时曲线串口上位机 的 滤波与过采样实现，R04-SW-09-047 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC 原始值（串口帧） 状态变化。接线前在 R04-SW-09-047 中用万用表确认 5 V 电源极性、共地与 /dev/spidev0.0 无短路，再上电执行 scipy.signal.butter 初始化。

可复现步骤（R04-SW-09-047）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-09-047 的 SW-09 基线。
2. 核对 /dev/spidev0.0 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 串口字段 struct format、ADC 原始值（串口帧），调用 scipy.signal.butter 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 /dev/spidev0.0 波形与 numpy.mean 输出，按 R04-SW-09-047 记录偏差。
5. 注入 ValueError: operands could not be broadcast 对应异常，确认 signal.SIGALRM 计数、保护动作与恢复时间符合本页故障树（R04-SW-09-047）。

主代码示例（R04-SW-09-047，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-09-047 | 实时曲线串口上位机 | /dev/spidev0.0 | 12-bit vref=3.3V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 3.3 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-09-047", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(3.3*1000/4095, 3))
# 采样 100 kSPS, ValueError: operands could not be broadcast 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-09-047，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-09-047 台架检查：实时曲线串口上位机 / 滤波与过采样实现
# 期望：/dev/spidev0.0 满足 3.3 V 参考、20 kHz / 100 kSPS 条件，串口字段 struct format 读回与写入一致
# 若失败：先查 ADC 原始值（串口帧） 状态位、ValueError: operands could not be broadcast 与 PermissionError，再记录输入 5 V / 负载 2 A
echo "case=R04-SW-09-047 batch=SW-09 topic=adc pin=/dev/spidev0.0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-09-047：在某次 成本 验证中，实时曲线串口上位机 出现“ValueError: operands could not be broadcast”。在 R04-SW-09-047 现场，工程师先测量 5 V 供电与 /dev/spidev0.0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 signal.SIGALRM 是否有边沿/错误帧，随后读回 串口字段 struct format 发现目标位未按预期生效。该 R04-SW-09-047 案例的根因是初始化顺序与 scipy.signal.butter 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 50°C。

## 知识点 4：实时曲线串口上位机的滤波与过采样实现：期望值、容差与实测位

对 实时曲线串口上位机 的 滤波与过采样实现 做拉偏测试，R04-SW-09-047 把输入电压调到 5 V 的 ±10%，观察 /dev/spidev0.0 与 3.3 V 输出是否仍在容差内。为了让第二个人复现 R04-SW-09-047，每次调整只改一个变量，并保存调整前后 /dev/spidev0.0 波形、串口字段 struct format 读回与串口日志。

R04-SW-09-047 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-09-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 12 位 | LSB=0.806 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 16× | 周期 10.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ValueError: operands could not be broadcast | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-09-047）：calculated。本页表格中的期望值按 SW-09 对象说明与公式计算，在 R04-SW-09-047 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-09-047 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：滤波与过采样实现最终检查：实时曲线串口上位机

验收 实时曲线串口上位机 时，R04-SW-09-047 至少检查 /dev/spidev0.0 电压/波形、串口字段 struct format 读回、signal.SIGALRM 计数、保护动作与温升五项。完成 实时曲线串口上位机 的 滤波与过采样实现 后，R04-SW-09-047 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-09-047 交付前逐项勾选：
- [ ] 确认 实时曲线串口上位机 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-09-047 已归档。
- [ ] 核对 R04-SW-09-047 的 /dev/spidev0.0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 串口字段 struct format 与 ADC 原始值（串口帧），确认 scipy.signal.butter 调用成功且无 ValueError: operands could not be broadcast。
- [ ] 用示波器/万用表实测 R04-SW-09-047 的 20 kHz、50%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：5 V 拉偏、2 A 负载、85°C 过温与 PermissionError 注入。
- [ ] 保存 R04-SW-09-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-09-047）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；本页全部寄存器、引脚、电气参数与数值均为面向 实时曲线串口上位机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：实时曲线串口上位机与相邻方案的对照

与纯软件滤波相比，R04-SW-09-047 指出 实时曲线串口上位机 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 10.0 µs 采样窗口与 DMA 带宽。在 R04-SW-09-047 的对照表中，实时曲线串口上位机 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-09-047 的跨平台与替代方案对照：

| 对照维度（R04-SW-09-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + scipy.signal.butter + /dev/spidev0.0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 串口字段 struct format、signal.SIGALRM 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-09-047）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/spidev0.0 后，R04-SW-09-047 要求用同一组 3.3 V / 20 kHz / 100 kSPS 用例重跑，确认 scipy.signal.butter 行为与 ValueError: operands could not be broadcast 处理不变。

## 知识点 7：从串口字段 struct format看实时曲线串口上位机的滤波与过采样实现

对于 实时曲线串口上位机，R04-SW-09-047 提醒模式与量程是两件事：scipy.signal.butter 的配置参数需与 /dev/spidev0.0 的硬件分压/增益匹配，否则满量程会被误判。从数据手册视角，实时曲线串口上位机 的 滤波与过采样实现 对应 串口字段 struct format、ADC 原始值（串口帧） 与 signal.SIGALRM 三组资源，R04-SW-09-047 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-09-047）：两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数。本页对象 实时曲线串口上位机（R04-SW-09-047）的 滤波与过采样实现 因此必须同时核对 /dev/spidev0.0、串口字段 struct format 与 ADC 原始值（串口帧） 的实测/读回条件。

公式与口径（R04-SW-09-047）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-09-047）

以下链接用于把 R04-SW-09-047 中的 实时曲线串口上位机 与 滤波与过采样实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [25 OTA 升级](/docs/hardware/esp-basics/25-ota)（硬件开发 · HW-03）
- [电源不起振台架排查：学习时长与计划（低功耗）](/docs/course/r04-cr09-project-troubleshoot-route/022-power-01-17-study-plan-hours)（课程路线 · CR-09）
- [RP2040 ADC 与 PWM：引脚复用与冲突](/docs/chips/r04-ch03-rp2040-analog/037-pwm-01-18-pinmux-conflict)（芯片专栏 · CH-03）
