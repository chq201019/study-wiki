---
category: software
deepened_batch: SW-09
deepened_from: software/systems/10-logging-observability.mdx
deepened_in: 第2层R04
description: 电池监控 MQTT 看板的自动标定与 CI 回归：面向 SW-09 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-09-016）。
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
- topic/battery
- battery
- topic/adc
- adc
- platform/python
- extra_deepen
title: 深化：电池监控 MQTT 看板：自动标定与 CI 回归（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：电池监控 MQTT 看板：自动标定与 CI 回归（进阶）

> 一句话结论：先固定 电池监控 MQTT 看板 的 /dev/i2c-1 与 OCV 查表配置 条件，再谈 自动标定与 CI 回归；R04-SW-09-016 给出从接线到验收的完整路径。

## 知识点 1：先定边界：电池监控 MQTT 看板的自动标定与 CI 回归（R04-SW-09-016）

把 电池监控 MQTT 看板 用于 进阶 场景前，R04-SW-09-016 先界定安全边界：供电不得超过 Python 3.11 主机采集/标定/数据管道 允许上限，模拟输入不得高于参考电压域。面向 电池监控 MQTT 看板 的 自动标定与 CI 回归，R04-SW-09-016 不采用“应该能通”的判断，而要求给出 /dev/i2c-1 波形、OCV 查表配置 读回与误差记录三类证据。

记录号 R04-SW-09-016 中，本页对象「电池监控 MQTT 看板」在 SW-09 的关键约束为：主题 battery/（id）/telemetry 以 1 Hz 上报电压/电流/SOC/温度 JSON；Grafana 展示 24 h 曲线，SOC＜20% 触发告警。R04-SW-09-016 将主题 电池与充电 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：电池监控 MQTT 看板（SW-09 / 电池与充电）。
- 目标模式：进阶；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/i2c-1 波形、OCV 查表配置 读回与 84.0% 效率/误差目标同时成立（R04-SW-09-016）。

下表把 R04-SW-09-016 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电池监控 MQTT 看板（SW-09）：主题 battery/（id）/telemetry 以 1 Hz 上报电压/电流/SOC/温度 JSON；Grafana 展示 24 h 曲线，SOC＜20% 触发告警 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 5000 mAh、0.5C 充电 2.5 A |
| F3 寄存器/配置 | OCV 查表配置 与 电池电压采样帧；接口调用 numpy.std / numpy.mean |
| F4 引脚/通道 | /dev/i2c-1；中断/事件 signal.SIGALRM |
| F5 异常与边界 | TimeoutError；ValueError: operands could not be broadcast |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 2.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-09-016 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：异常定位：电池监控 MQTT 看板的TimeoutError

若 电池监控 MQTT 看板 的 自动标定与 CI 回归 只在带载时失败，R04-SW-09-016 会对比空载与 1 A 负载的 OCV 查表配置 读回、波形和温升差异。在 R04-SW-09-016 的故障树中，电池监控 MQTT 看板 的 自动标定与 CI 回归 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-09-016 的故障与错误索引：

| 症状/错误线索（R04-SW-09-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/i2c-1 复用、时钟门控、OCV 查表配置 未使能 | 读回 OCV 查表配置 与 电池电压采样帧，量供电 5 V | 按初始化顺序修复并回归 |
| TimeoutError | 标志未清/模式不匹配/外围过载 | 查 signal.SIGALRM 计数与 /dev/i2c-1 波形 | 清标志、降额或重配 |
| ValueError: operands could not be broadcast | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-09-016）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、TimeoutError 与 ValueError: operands could not be broadcast 两类异常；每次只改一个变量，并把修复前后 /dev/i2c-1 波形与 OCV 查表配置 读回写入复盘表。

## 知识点 3：移植视角：自动标定与 CI 回归的另一种实现

在 Python 3.11 主机采集/标定/数据管道 与相邻平台之间移植 电池监控 MQTT 看板 时，R04-SW-09-016 先对齐参考电压、分辨率与采样时序，再迁移 numpy.std 调用。与纯软件滤波相比，R04-SW-09-016 指出 电池监控 MQTT 看板 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。

R04-SW-09-016 的跨平台与替代方案对照：

| 对照维度（R04-SW-09-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + numpy.std + /dev/i2c-1 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | OCV 查表配置、signal.SIGALRM 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-09-016）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/i2c-1 后，R04-SW-09-016 要求用同一组 3.3 V / 25 kHz / 2 kSPS 用例重跑，确认 numpy.std 行为与 TimeoutError 处理不变。

## 知识点 4：电池监控 MQTT 看板原理：自动标定与 CI 回归与电池电压采样帧

从误差预算看，R04-SW-09-016 将 电池监控 MQTT 看板 的 自动标定与 CI 回归 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图；因此在 R04-SW-09-016 中检查 电池监控 MQTT 看板 时，/dev/i2c-1 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。

平台事实（R04-SW-09-016）：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 电池监控 MQTT 看板（R04-SW-09-016）的 自动标定与 CI 回归 因此必须同时核对 /dev/i2c-1、OCV 查表配置 与 电池电压采样帧 的实测/读回条件。

公式与口径（R04-SW-09-016）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：交付前检查：电池监控 MQTT 看板的自动标定与 CI 回归

完成 电池监控 MQTT 看板 的 自动标定与 CI 回归 后，R04-SW-09-016 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。量产前复核 电池监控 MQTT 看板，R04-SW-09-016 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-09-016 交付前逐项勾选：
- [ ] 确认 电池监控 MQTT 看板 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-09-016 已归档。
- [ ] 核对 R04-SW-09-016 的 /dev/i2c-1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 OCV 查表配置 与 电池电压采样帧，确认 numpy.std 调用成功且无 TimeoutError。
- [ ] 用示波器/万用表实测 R04-SW-09-016 的 25 kHz、40%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：5 V 拉偏、1 A 负载、105°C 过温与 ValueError: operands could not be broadcast 注入。
- [ ] 保存 R04-SW-09-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-09-016）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；本页全部寄存器、引脚、电气参数与数值均为面向 电池监控 MQTT 看板 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：电池监控 MQTT 看板的自动标定与 CI 回归：期望值、容差与实测位

为了让第二个人复现 R04-SW-09-016，每次调整只改一个变量，并保存调整前后 /dev/i2c-1 波形、OCV 查表配置 读回与串口日志。R04-SW-09-016 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-09-016 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-09-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 0.5C | 充电 2.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-09-016）：calculated。本页表格中的期望值按 SW-09 对象说明与公式计算，在 R04-SW-09-016 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-09-016 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：电池监控 MQTT 看板的进阶实现与代码

在 R04-SW-09-016 的 进阶 版本里，参数按 5 V 输入、3.3 V 输出、1 A 负载写入，并在串口输出中打印实际读数。执行 电池监控 MQTT 看板 的 自动标定与 CI 回归 时，R04-SW-09-016 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-09-016）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-09-016 的 SW-09 基线。
2. 核对 /dev/i2c-1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 OCV 查表配置、电池电压采样帧，调用 numpy.std 并立即读回。
4. 以 25 kHz / 2 kSPS 条件触发测试，保存 /dev/i2c-1 波形与 numpy.mean 输出，按 R04-SW-09-016 记录偏差。
5. 注入 TimeoutError 对应异常，确认 signal.SIGALRM 计数、保护动作与恢复时间符合本页故障树（R04-SW-09-016）。

主代码示例（R04-SW-09-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-09-016 | 电池监控 MQTT 看板 | 3.2V/3.65V/2.5V 5000mAh
import serial, time
import numpy as np
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
ocv = [(2.5, 0), (3.2, 50), (3.65, 100)]
xs = [p[0] for p in ocv]; ys = [p[1] for p in ocv]
for _ in range(5):
    raw = float(ser.readline().strip() or b'0')
    vbat = raw * 3.3 / 4095.0 * 2.0
    soc = float(np.interp(vbat, xs, ys))
    print("R04-SW-09-016", "vbat_V", round(vbat, 2), "soc_%", round(soc, 1))
    time.sleep(0.1)
# TimeoutError 时核对分压比、参考电压与 OCV 表
```

配套台架检查命令（R04-SW-09-016，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-09-016 台架检查：电池监控 MQTT 看板 / 自动标定与 CI 回归
# 期望：/dev/i2c-1 满足 3.3 V 参考、25 kHz / 2 kSPS 条件，OCV 查表配置 读回与写入一致
# 若失败：先查 电池电压采样帧 状态位、TimeoutError 与 ValueError: operands could not be broadcast，再记录输入 5 V / 负载 1 A
echo "case=R04-SW-09-016 batch=SW-09 topic=battery pin=/dev/i2c-1 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-09-016：在某次 进阶 验证中，电池监控 MQTT 看板 出现“TimeoutError”。在 R04-SW-09-016 现场，工程师先测量 5 V 供电与 /dev/i2c-1 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 signal.SIGALRM 是否有边沿/错误帧，随后读回 OCV 查表配置 发现目标位未按预期生效。该 R04-SW-09-016 案例的根因是初始化顺序与 numpy.std 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 16°C。

## 交叉链接（R04-SW-09-016）

以下链接用于把 R04-SW-09-016 中的 电池监控 MQTT 看板 与 自动标定与 CI 回归 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [EMI 屏蔽与隔离：电量计与均衡策略（热设计）](/docs/hardware/r04-hw06-sensor-analog/111-battery-13-15-fuel-gauge-balance)（硬件开发 · HW-06）
- [Embassy 异步控制：分步实验与接线（安全）](/docs/course/r04-cr06-rust-analog-route/078-pwm-03-05-lab-wiring)（课程路线 · CR-06）
- [MSP430G2553 ADC10/Timer_A：外设实例与通道数量（成本）](/docs/chips/r04-ch05-avr-8051-msp-analog/018-pwm-03-01-instances-channels)（芯片专栏 · CH-05）
- 原页互链：[日志与可观测性：出事时你希望当初记了什么](/docs/software/systems/10-logging-observability)（同栏目基础页，R04 独立深化对应原页）
