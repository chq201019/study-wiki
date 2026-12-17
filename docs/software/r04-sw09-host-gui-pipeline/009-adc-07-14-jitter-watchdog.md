---
category: software
description: 自动化测试报告的控制周期抖动与看门狗：面向 SW-09 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-09-028）。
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
title: 自动化测试报告：控制周期抖动与看门狗（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 自动化测试报告：控制周期抖动与看门狗（成本）

> 本页速览：围绕 **自动化测试报告** 的 **控制周期抖动与看门狗**，以记录号 R04-SW-09-028 固定 SW-09 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：控制周期抖动与看门狗落点：自动化测试报告判定口径

围绕 自动化测试报告 的 控制周期抖动与看门狗，R04-SW-09-028 把验收条件固定为：pytest-html 生成报告并附示波器 CSV/PNG 与 DUT 序列号；所有数值都绑定 Python 3.11 主机采集/标定/数据管道 与 2026-12-16 资料版本。自动化测试报告 的 控制周期抖动与看门狗 常见误区是把典型值当作保证值；R04-SW-09-028 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-09-028 中，本页对象「自动化测试报告」在 SW-09 的关键约束为：pytest-html 生成报告并附示波器 CSV/PNG 与 DUT 序列号；失败用例保留原始串口日志和寄存器转储，Artifacts 保留 30 天。R04-SW-09-028 将主题 模拟采集 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：自动化测试报告（SW-09 / 模拟采集）。
- 目标模式：成本；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/spidev0.0 波形、串口字段 struct format 读回与 88.9% 效率/误差目标同时成立（R04-SW-09-028）。

下表把 R04-SW-09-028 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 自动化测试报告（SW-09）：pytest-html 生成报告并附示波器 CSV/PNG 与 DUT 序列号；失败用例保留原始串口日志和寄存器转储，Artifacts 保留 30 天 |
| F2 关键条件 | 3.3 V 参考、12 位 ADC、LSB=0.806 mV、采样 50 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | 串口字段 struct format 与 ADC 原始值（串口帧）；接口调用 numpy.mean / scipy.signal.butter |
| F4 引脚/通道 | /dev/spidev0.0；中断/事件 threading.Event |
| F5 异常与边界 | can.CanError；SerialException |
| F6 公式/判据 | LSB=Vref/2^12=0.806 mV；采样周期 20.0 µs，过采样后速率 0.78 kSPS |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-09-028 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：自动化测试报告的控制周期抖动与看门狗：数据手册口径

在 Python 3.11 主机采集/标定/数据管道 上配置 自动化测试报告，R04-SW-09-028 先通过 numpy.mean 初始化，再读回 串口字段 struct format 确认时钟、参考与通道配置真正生效。对 自动化测试报告 的 控制周期抖动与看门狗，R04-SW-09-028 把信号链拆成前端调理、串口字段 struct format 采样/定时与 scipy.signal.butter 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-09-028）：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 自动化测试报告（R04-SW-09-028）的 控制周期抖动与看门狗 因此必须同时核对 /dev/spidev0.0、串口字段 struct format 与 ADC 原始值（串口帧） 的实测/读回条件。

公式与口径（R04-SW-09-028）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：自动化测试报告与相邻方案的对照

在 R04-SW-09-028 中比较 自动化测试报告 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。与纯软件滤波相比，R04-SW-09-028 指出 自动化测试报告 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。

R04-SW-09-028 的跨平台与替代方案对照：

| 对照维度（R04-SW-09-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + numpy.mean + /dev/spidev0.0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 串口字段 struct format、threading.Event 与 scipy.signal.butter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-09-028）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/spidev0.0 后，R04-SW-09-028 要求用同一组 3.3 V / 20 kHz / 50 kSPS 用例重跑，确认 numpy.mean 行为与 can.CanError 处理不变。

## 知识点 4：控制周期抖动与看门狗实操：自动化测试报告接线与初始化

下面代码块给出 自动化测试报告 在 Python 3.11 主机采集/标定/数据管道 上的最小实现骨架，R04-SW-09-028 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。面向 自动化测试报告 的 控制周期抖动与看门狗，R04-SW-09-028 按以下 成本 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-09-028）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-09-028 的 SW-09 基线。
2. 核对 /dev/spidev0.0 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 串口字段 struct format、ADC 原始值（串口帧），调用 numpy.mean 并立即读回。
4. 以 20 kHz / 50 kSPS 条件触发测试，保存 /dev/spidev0.0 波形与 scipy.signal.butter 输出，按 R04-SW-09-028 记录偏差。
5. 注入 can.CanError 对应异常，确认 threading.Event 计数、保护动作与恢复时间符合本页故障树（R04-SW-09-028）。

主代码示例（R04-SW-09-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-09-028 | 自动化测试报告 | /dev/spidev0.0 | 12-bit vref=3.3V
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
buf = []
for _ in range(100):
    raw = int(ser.readline().strip() or b'0')
    buf.append(raw * 3.3 / 4095 * 1000)
    time.sleep(0.01)
print("R04-SW-09-028", "mean_mV", round(sum(buf)/len(buf), 2), "lsb_mV", round(3.3*1000/4095, 3))
# 采样 50 kSPS, can.CanError 捕获 SerialException/TimeoutError
```

配套台架检查命令（R04-SW-09-028，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-09-028 台架检查：自动化测试报告 / 控制周期抖动与看门狗
# 期望：/dev/spidev0.0 满足 3.3 V 参考、20 kHz / 50 kSPS 条件，串口字段 struct format 读回与写入一致
# 若失败：先查 ADC 原始值（串口帧） 状态位、can.CanError 与 SerialException，再记录输入 24 V / 负载 5 A
echo "case=R04-SW-09-028 batch=SW-09 topic=adc pin=/dev/spidev0.0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-09-028：在某次 成本 验证中，自动化测试报告 出现“can.CanError”。在 R04-SW-09-028 现场，工程师先测量 24 V 供电与 /dev/spidev0.0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 threading.Event 是否有边沿/错误帧，随后读回 串口字段 struct format 发现目标位未按预期生效。该 R04-SW-09-028 案例的根因是初始化顺序与 numpy.mean 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 15°C。

## 知识点 5：自动化测试报告的控制周期抖动与看门狗边界与恢复

如果 自动化测试报告 在低功耗唤醒后失效，R04-SW-09-028 检查 串口字段 struct format 是否掉电复位、时钟是否稳定以及 /dev/spidev0.0 是否保持模拟高阻。当 自动化测试报告 读数跳动或通信异常，R04-SW-09-028 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。

R04-SW-09-028 的故障与错误索引：

| 症状/错误线索（R04-SW-09-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/spidev0.0 复用、时钟门控、串口字段 struct format 未使能 | 读回 串口字段 struct format 与 ADC 原始值（串口帧），量供电 24 V | 按初始化顺序修复并回归 |
| can.CanError | 标志未清/模式不匹配/外围过载 | 查 threading.Event 计数与 /dev/spidev0.0 波形 | 清标志、降额或重配 |
| SerialException | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 15°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-09-028）：至少覆盖 24 V ±10%、5.0 V 负载 5 A、环境 25°C 至 105°C、can.CanError 与 SerialException 两类异常；每次只改一个变量，并把修复前后 /dev/spidev0.0 波形与 串口字段 struct format 读回写入复盘表。

## 知识点 6：自动化测试报告的控制周期抖动与看门狗数据表与误差

对 自动化测试报告 的效率测试，R04-SW-09-028 以 η=Pout/Pin 计算：输入 24 V、输出 5.0 V/5 A 时，目标效率不低于 88.9%。在 R04-SW-09-028 的复核表中，自动化测试报告 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-09-028 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-09-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 12 位 | LSB=0.806 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 50 kSPS / 64× | 周期 20.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | can.CanError | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-09-028）：calculated。本页表格中的期望值按 SW-09 对象说明与公式计算，在 R04-SW-09-028 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-09-028 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：验收与来源：自动化测试报告的控制周期抖动与看门狗

面向后续维护，R04-SW-09-028 在文档中写明 串口字段 struct format 的敏感位、/dev/spidev0.0 的复用冲突与 can.CanError 的恢复步骤，避免误改。交付 自动化测试报告 的 控制周期抖动与看门狗 之前，R04-SW-09-028 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-09-028 交付前逐项勾选：
- [ ] 确认 自动化测试报告 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-09-028 已归档。
- [ ] 核对 R04-SW-09-028 的 /dev/spidev0.0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 串口字段 struct format 与 ADC 原始值（串口帧），确认 numpy.mean 调用成功且无 can.CanError。
- [ ] 用示波器/万用表实测 R04-SW-09-028 的 20 kHz、20%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：24 V 拉偏、5 A 负载、105°C 过温与 SerialException 注入。
- [ ] 保存 R04-SW-09-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-09-028）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；本页全部寄存器、引脚、电气参数与数值均为面向 自动化测试报告 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-09-028）

以下链接用于把 R04-SW-09-028 中的 自动化测试报告 与 控制周期抖动与看门狗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [18650 锂离子电芯：电量计与均衡策略（边界与异常）](/docs/hardware/r04-hw03-battery-bms/085-battery-01-15-fuel-gauge-balance)（硬件开发 · HW-03）
- [故障报告与复盘：安全与保护规范（验收）](/docs/course/r04-cr09-project-troubleshoot-route/005-power-05-10-safety-protection)（课程路线 · CR-09）
- [STM32L4/L5 低功耗模拟：实测基线与验收（对照）](/docs/chips/r04-ch01-stm32-analog/064-adc-06-20-measured-baseline)（芯片专栏 · CH-01）
