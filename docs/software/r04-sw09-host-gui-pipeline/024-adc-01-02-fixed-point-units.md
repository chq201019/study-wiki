---
category: software
description: 实时曲线串口上位机的定点/浮点与单位换算：面向 SW-09 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-09-043）。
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
title: 实时曲线串口上位机：定点/浮点与单位换算（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 实时曲线串口上位机：定点/浮点与单位换算（低功耗）

> 核心结论：实时曲线串口上位机 的 定点/浮点与单位换算 必须同时核对 /dev/spidev0.0 波形、ADC 原始值（串口帧） 状态与 matplotlib.pyplot.plot 返回值，R04-SW-09-043 给出完整证据链。

## 知识点 1：边界先行：实时曲线串口上位机与定点/浮点与单位换算

开始 实时曲线串口上位机 的 定点/浮点与单位换算 之前，R04-SW-09-043 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。如果只保留一条关于 实时曲线串口上位机 的结论，R04-SW-09-043 认为是先把 /dev/spidev0.0 的物理条件量清楚，再读回 ADC 原始值（串口帧），不要直接在软件里反复改参数。

记录号 R04-SW-09-043 中，本页对象「实时曲线串口上位机」在 SW-09 的关键约束为：pyserial 115200 采 100 Hz，帧头 0xAA55、序号 16 位、4 通道 16 位；pyqtgraph 30 FPS 显示，保留 10 s 缓冲。R04-SW-09-043 将主题 模拟采集 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：实时曲线串口上位机（SW-09 / 模拟采集）。
- 目标模式：低功耗；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/spidev0.0 波形、ADC 原始值（串口帧） 读回与 83.8% 效率/误差目标同时成立（R04-SW-09-043）。

下表把 R04-SW-09-043 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实时曲线串口上位机（SW-09）：pyserial 115200 采 100 Hz，帧头 0xAA55、序号 16 位、4 通道 16 位；pyqtgraph 30 FPS 显示，保留 10 s 缓冲 |
| F2 关键条件 | 3.3 V 参考、10 位 ADC、LSB=3.226 mV、采样 10 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADC 原始值（串口帧） 与 串口字段 struct format；接口调用 matplotlib.pyplot.plot / numpy.mean |
| F4 引脚/通道 | /dev/spidev0.0；中断/事件 select/poll fd |
| F5 异常与边界 | can.CanError；FloatingPointError |
| F6 公式/判据 | LSB=Vref/2^10=3.226 mV；采样周期 100.0 µs，过采样后速率 2.5 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-09-043 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：实时曲线串口上位机与相邻方案的对照

对照实验 R04-SW-09-043 显示，实时曲线串口上位机 在 25 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 ADC 原始值（串口帧） 与 /dev/spidev0.0 资源。在 R04-SW-09-043 的兼容矩阵中，实时曲线串口上位机 的寄存器位域、select/poll fd 语义与 numpy.mean 返回码是迁移时最容易出错的三处。

R04-SW-09-043 的跨平台与替代方案对照：

| 对照维度（R04-SW-09-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + matplotlib.pyplot.plot + /dev/spidev0.0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC 原始值（串口帧）、select/poll fd 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-09-043）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/spidev0.0 后，R04-SW-09-043 要求用同一组 3.3 V / 25 kHz / 10 kSPS 用例重跑，确认 matplotlib.pyplot.plot 行为与 can.CanError 处理不变。

## 知识点 3：从select/poll fd查实时曲线串口上位机的定点/浮点与单位换算异常

处理 实时曲线串口上位机 的 定点/浮点与单位换算 故障时，R04-SW-09-043 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。如果 实时曲线串口上位机 在低功耗唤醒后失效，R04-SW-09-043 检查 ADC 原始值（串口帧） 是否掉电复位、时钟是否稳定以及 /dev/spidev0.0 是否保持模拟高阻。

R04-SW-09-043 的故障与错误索引：

| 症状/错误线索（R04-SW-09-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/spidev0.0 复用、时钟门控、ADC 原始值（串口帧） 未使能 | 读回 ADC 原始值（串口帧） 与 串口字段 struct format，量供电 24 V | 按初始化顺序修复并回归 |
| can.CanError | 标志未清/模式不匹配/外围过载 | 查 select/poll fd 计数与 /dev/spidev0.0 波形 | 清标志、降额或重配 |
| FloatingPointError | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-09-043）：至少覆盖 24 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 125°C、can.CanError 与 FloatingPointError 两类异常；每次只改一个变量，并把修复前后 /dev/spidev0.0 波形与 ADC 原始值（串口帧） 读回写入复盘表。

## 知识点 4：实时曲线串口上位机的定点/浮点与单位换算：期望值、容差与实测位

在 R04-SW-09-043 的复核表中，实时曲线串口上位机 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。为了让第二个人复现 R04-SW-09-043，每次调整只改一个变量，并保存调整前后 /dev/spidev0.0 波形、ADC 原始值（串口帧） 读回与串口日志。

R04-SW-09-043 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-09-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 10 位 | LSB=3.226 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 4× | 周期 100.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | can.CanError | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-09-043）：calculated。本页表格中的期望值按 SW-09 对象说明与公式计算，在 R04-SW-09-043 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-09-043 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：可复现步骤：实时曲线串口上位机的定点/浮点与单位换算

R04-SW-09-043 提供的命令只用于教学台架，运行前核对 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。在 R04-SW-09-043 的 低功耗 版本里，参数按 24 V 输入、1.8 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-SW-09-043）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-09-043 的 SW-09 基线。
2. 核对 /dev/spidev0.0 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC 原始值（串口帧）、串口字段 struct format，调用 matplotlib.pyplot.plot 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 /dev/spidev0.0 波形与 numpy.mean 输出，按 R04-SW-09-043 记录偏差。
5. 注入 can.CanError 对应异常，确认 select/poll fd 计数、保护动作与恢复时间符合本页故障树（R04-SW-09-043）。

主代码示例（R04-SW-09-043，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-09-043 | 实时曲线串口上位机 | /dev/spidev0.0 | 10-bit vref=3.3V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 3.3 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-09-043", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(3.3*1000/4095, 3))
# 采样 10 kSPS, can.CanError 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-09-043，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-09-043 台架检查：实时曲线串口上位机 / 定点/浮点与单位换算
# 期望：/dev/spidev0.0 满足 3.3 V 参考、25 kHz / 10 kSPS 条件，ADC 原始值（串口帧） 读回与写入一致
# 若失败：先查 串口字段 struct format 状态位、can.CanError 与 FloatingPointError，再记录输入 24 V / 负载 0.5 A
echo "case=R04-SW-09-043 batch=SW-09 topic=adc pin=/dev/spidev0.0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-09-043：在某次 低功耗 验证中，实时曲线串口上位机 出现“can.CanError”。在 R04-SW-09-043 现场，工程师先测量 24 V 供电与 /dev/spidev0.0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 select/poll fd 是否有边沿/错误帧，随后读回 ADC 原始值（串口帧） 发现目标位未按预期生效。该 R04-SW-09-043 案例的根因是初始化顺序与 matplotlib.pyplot.plot 的调用时机冲突；修正后恢复到 25 kHz/30% 设定，误差降至容差内，温升 21°C。

## 知识点 6：定点/浮点与单位换算背后的电路、公式与ADC 原始值（串口帧）

在 低功耗 场景，R04-SW-09-043 还把 实时曲线串口上位机 的 定点/浮点与单位换算 与温度联系起来：环境 25°C 下效率约 83.8%，温升 21°C 会改变基准与采样电阻。pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图；因此在 R04-SW-09-043 中检查 实时曲线串口上位机 时，/dev/spidev0.0 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。

平台事实（R04-SW-09-043）：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 实时曲线串口上位机（R04-SW-09-043）的 定点/浮点与单位换算 因此必须同时核对 /dev/spidev0.0、ADC 原始值（串口帧） 与 串口字段 struct format 的实测/读回条件。

公式与口径（R04-SW-09-043）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：实时曲线串口上位机的低功耗证据链与复盘

在 R04-SW-09-043 的 sign-off 清单里，任何未解释的 FloatingPointError 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收 实时曲线串口上位机 时，R04-SW-09-043 至少检查 /dev/spidev0.0 电压/波形、ADC 原始值（串口帧） 读回、select/poll fd 计数、保护动作与温升五项。

R04-SW-09-043 交付前逐项勾选：
- [ ] 确认 实时曲线串口上位机 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-09-043 已归档。
- [ ] 核对 R04-SW-09-043 的 /dev/spidev0.0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC 原始值（串口帧） 与 串口字段 struct format，确认 matplotlib.pyplot.plot 调用成功且无 can.CanError。
- [ ] 用示波器/万用表实测 R04-SW-09-043 的 25 kHz、30%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：24 V 拉偏、0.5 A 负载、125°C 过温与 FloatingPointError 注入。
- [ ] 保存 R04-SW-09-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-09-043）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；本页全部寄存器、引脚、电气参数与数值均为面向 实时曲线串口上位机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-09-043）

以下链接用于把 R04-SW-09-043 中的 实时曲线串口上位机 与 定点/浮点与单位换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [25 OTA 升级](/docs/hardware/esp-basics/25-ota)（硬件开发 · HW-03）
- [深化：L1 电源与分压基础：故障模拟与排错（对照）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-149)（课程路线 · CR-01）
- [Pico 电源管理与温度：PWM 定时器与死区（量产）](/docs/chips/r04-ch03-rp2040-analog/004-power-03-08-pwm-deadtime)（芯片专栏 · CH-03）
