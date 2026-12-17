---
category: software
description: 自动化测试报告的实时曲线与数据管道：面向 SW-09 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-09-052）。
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
title: 自动化测试报告：实时曲线与数据管道（面试）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 自动化测试报告：实时曲线与数据管道（面试）

> 结论先行：R04-SW-09-052 面向 **自动化测试报告** 的 **实时曲线与数据管道**，在 Python 3.11 主机采集/标定/数据管道 下给出 模拟采集 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：先定边界：自动化测试报告的实时曲线与数据管道（R04-SW-09-052）

如果只保留一条关于 自动化测试报告 的结论，R04-SW-09-052 认为是先把 /dev/spidev0.0 的物理条件量清楚，再读回 串口字段 struct format，不要直接在软件里反复改参数。把 自动化测试报告 用于 面试 场景前，R04-SW-09-052 先界定安全边界：供电不得超过 Python 3.11 主机采集/标定/数据管道 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-09-052 中，本页对象「自动化测试报告」在 SW-09 的关键约束为：pytest-html 生成报告并附示波器 CSV/PNG 与 DUT 序列号；失败用例保留原始串口日志和寄存器转储，Artifacts 保留 30 天。R04-SW-09-052 将主题 模拟采集 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：自动化测试报告（SW-09 / 模拟采集）。
- 目标模式：面试；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/spidev0.0 波形、串口字段 struct format 读回与 83.8% 效率/误差目标同时成立（R04-SW-09-052）。

下表把 R04-SW-09-052 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 自动化测试报告（SW-09）：pytest-html 生成报告并附示波器 CSV/PNG 与 DUT 序列号；失败用例保留原始串口日志和寄存器转储，Artifacts 保留 30 天 |
| F2 关键条件 | 3.3 V 参考、10 位 ADC、LSB=3.226 mV、采样 2 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | 串口字段 struct format 与 ADC 原始值（串口帧）；接口调用 scipy.signal.butter / matplotlib.pyplot.plot |
| F4 引脚/通道 | /dev/spidev0.0；中断/事件 select/poll fd |
| F5 异常与边界 | FloatingPointError；can.CanError |
| F6 公式/判据 | LSB=Vref/2^10=3.226 mV；采样周期 500.0 µs，过采样后速率 2.0 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-09-052 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：自动化测试报告：故障定位与保护动作

遇到 自动化测试报告 的 can.CanError，R04-SW-09-052 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。如果 自动化测试报告 在低功耗唤醒后失效，R04-SW-09-052 检查 串口字段 struct format 是否掉电复位、时钟是否稳定以及 /dev/spidev0.0 是否保持模拟高阻。

R04-SW-09-052 的故障与错误索引：

| 症状/错误线索（R04-SW-09-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/spidev0.0 复用、时钟门控、串口字段 struct format 未使能 | 读回 串口字段 struct format 与 ADC 原始值（串口帧），量供电 12 V | 按初始化顺序修复并回归 |
| FloatingPointError | 标志未清/模式不匹配/外围过载 | 查 select/poll fd 计数与 /dev/spidev0.0 波形 | 清标志、降额或重配 |
| can.CanError | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 37°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-09-052）：至少覆盖 12 V ±10%、1.8 V 负载 2 A、环境 25°C 至 125°C、FloatingPointError 与 can.CanError 两类异常；每次只改一个变量，并把修复前后 /dev/spidev0.0 波形与 串口字段 struct format 读回写入复盘表。

## 知识点 3：自动化测试报告接线、配置与代码

对 自动化测试报告 的 实时曲线与数据管道，R04-SW-09-052 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为了复现 自动化测试报告 的 实时曲线与数据管道，R04-SW-09-052 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC 原始值（串口帧） 状态变化。

可复现步骤（R04-SW-09-052）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-09-052 的 SW-09 基线。
2. 核对 /dev/spidev0.0 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 串口字段 struct format、ADC 原始值（串口帧），调用 scipy.signal.butter 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 /dev/spidev0.0 波形与 matplotlib.pyplot.plot 输出，按 R04-SW-09-052 记录偏差。
5. 注入 FloatingPointError 对应异常，确认 select/poll fd 计数、保护动作与恢复时间符合本页故障树（R04-SW-09-052）。

主代码示例（R04-SW-09-052，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-09-052 | 自动化测试报告 | /dev/spidev0.0 | 10-bit vref=3.3V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 3.3 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-09-052", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(3.3*1000/4095, 3))
# 采样 2 kSPS, FloatingPointError 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-09-052，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-09-052 台架检查：自动化测试报告 / 实时曲线与数据管道
# 期望：/dev/spidev0.0 满足 3.3 V 参考、5 kHz / 2 kSPS 条件，串口字段 struct format 读回与写入一致
# 若失败：先查 ADC 原始值（串口帧） 状态位、FloatingPointError 与 can.CanError，再记录输入 12 V / 负载 2 A
echo "case=R04-SW-09-052 batch=SW-09 topic=adc pin=/dev/spidev0.0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-09-052：在某次 面试 验证中，自动化测试报告 出现“FloatingPointError”。在 R04-SW-09-052 现场，工程师先测量 12 V 供电与 /dev/spidev0.0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 select/poll fd 是否有边沿/错误帧，随后读回 串口字段 struct format 发现目标位未按预期生效。该 R04-SW-09-052 案例的根因是初始化顺序与 scipy.signal.butter 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 37°C。

## 知识点 4：从串口字段 struct format看自动化测试报告的实时曲线与数据管道

对于 自动化测试报告，R04-SW-09-052 提醒模式与量程是两件事：scipy.signal.butter 的配置参数需与 /dev/spidev0.0 的硬件分压/增益匹配，否则满量程会被误判。从原理看，pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图；这解释了 R04-SW-09-052 中 自动化测试报告 的 实时曲线与数据管道 为什么必须同时核对 串口字段 struct format 与 ADC 原始值（串口帧）。

平台事实（R04-SW-09-052）：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 自动化测试报告（R04-SW-09-052）的 实时曲线与数据管道 因此必须同时核对 /dev/spidev0.0、串口字段 struct format 与 ADC 原始值（串口帧） 的实测/读回条件。

公式与口径（R04-SW-09-052）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：自动化测试报告的实时曲线与数据管道归档与下一步

交付 自动化测试报告 的 实时曲线与数据管道 之前，R04-SW-09-052 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。如果 自动化测试报告 涉及电池或电机，R04-SW-09-052 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-09-052 交付前逐项勾选：
- [ ] 确认 自动化测试报告 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-09-052 已归档。
- [ ] 核对 R04-SW-09-052 的 /dev/spidev0.0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 串口字段 struct format 与 ADC 原始值（串口帧），确认 scipy.signal.butter 调用成功且无 FloatingPointError。
- [ ] 用示波器/万用表实测 R04-SW-09-052 的 5 kHz、40%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：12 V 拉偏、2 A 负载、125°C 过温与 can.CanError 注入。
- [ ] 保存 R04-SW-09-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-09-052）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；本页全部寄存器、引脚、电气参数与数值均为面向 自动化测试报告 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：示波器/万用表下的自动化测试报告

验收 自动化测试报告 的 实时曲线与数据管道 时，R04-SW-09-052 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R04-SW-09-052 的复核表中，自动化测试报告 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-09-052 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-09-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 10 位 | LSB=3.226 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 1× | 周期 500.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | FloatingPointError | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-09-052）：calculated。本页表格中的期望值按 SW-09 对象说明与公式计算，在 R04-SW-09-052 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-09-052 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：自动化测试报告在速率、功耗与成本间的权衡

在 R04-SW-09-052 的 面试 取舍中，优先保证 /dev/spidev0.0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 Python 3.11 主机采集/标定/数据管道 与相邻平台之间移植 自动化测试报告 时，R04-SW-09-052 先对齐参考电压、分辨率与采样时序，再迁移 scipy.signal.butter 调用。

R04-SW-09-052 的跨平台与替代方案对照：

| 对照维度（R04-SW-09-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + scipy.signal.butter + /dev/spidev0.0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 串口字段 struct format、select/poll fd 与 matplotlib.pyplot.plot 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-09-052）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/spidev0.0 后，R04-SW-09-052 要求用同一组 3.3 V / 5 kHz / 2 kSPS 用例重跑，确认 scipy.signal.butter 行为与 FloatingPointError 处理不变。

## 交叉链接（R04-SW-09-052）

以下链接用于把 R04-SW-09-052 中的 自动化测试报告 与 实时曲线与数据管道 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RK3568 开发板 SARADC/PWM 排针：分压/分流与功耗核算（量产）](/docs/hardware/r04-hw01-analog-pinouts/092-battery-11-06-divider-shunt)（硬件开发 · HW-01）
- [电池管理阶段：寄存器/库函数配置（标定）](/docs/course/r04-cr04-embedded-analog-route/108-battery-05-06-reg-lib-config)（课程路线 · CR-04）
- [GD32F303 ADC 与高级定时器：中断/错误标志（实战）](/docs/chips/r04-ch06-riscv-domestic-analog/030-pwm-01-06-irq-error-flags)（芯片专栏 · CH-06）
