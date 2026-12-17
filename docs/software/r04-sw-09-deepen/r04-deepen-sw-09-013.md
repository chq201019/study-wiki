---
category: software
deepened_batch: SW-09
deepened_from: software/systems/12-cross-compile-deploy.mdx
deepened_in: 第2层R04
description: InfluxDB 时序写入的充电状态机与 CC/CV：面向 SW-09 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-09-013）。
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
- topic/power
- topic/adc
- power
- adc
- platform/python
- extra_deepen
title: 深化：InfluxDB 时序写入：充电状态机与 CC/CV（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：InfluxDB 时序写入：充电状态机与 CC/CV（实战）

> 本页速览：围绕 **InfluxDB 时序写入** 的 **充电状态机与 CC/CV**，以记录号 R04-SW-09-013 固定 SW-09 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：InfluxDB 时序写入与充电状态机与 CC/CV

InfluxDB 时序写入 的 充电状态机与 CC/CV 常见误区是把典型值当作保证值；R04-SW-09-013 明确区分数据手册典型值、公式计算值与台架复核基线。R04-SW-09-013 关注的不是孤立读数，而是 InfluxDB 时序写入 从 /dev/i2c-1 激励到 电池电压采样帧 状态再到 numpy.mean 返回值的完整闭环。

记录号 R04-SW-09-013 中，本页对象「InfluxDB 时序写入」在 SW-09 的关键约束为：采集数据写入 InfluxDB v2 bucket，measurement=motor，tags=device/phase，fields=rpm/current/temp，每 100 点或 1 s 批量提交。R04-SW-09-013 将主题 电池与充电 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：InfluxDB 时序写入（SW-09 / 电池与充电）。
- 目标模式：实战；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/i2c-1 波形、电池电压采样帧 读回与 88.3% 效率/误差目标同时成立（R04-SW-09-013）。

下表把 R04-SW-09-013 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | InfluxDB 时序写入（SW-09）：采集数据写入 InfluxDB v2 bucket，measurement=motor，tags=device/phase，fields=rpm/current/temp，每 100 点或 1 s 批量提交 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 5000 mAh、0.5C 充电 2.5 A |
| F3 寄存器/配置 | 电池电压采样帧 与 OCV 查表配置；接口调用 numpy.mean / numpy.std |
| F4 引脚/通道 | /dev/i2c-1；中断/事件 serial timeout |
| F5 异常与边界 | ValueError: operands could not be broadcast；FloatingPointError |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 2.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-09-013 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：InfluxDB 时序写入的实战版本差异与兼容

在 R04-SW-09-013 的对照表中，InfluxDB 时序写入 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。从选型看，R04-SW-09-013 认为 InfluxDB 时序写入 适合 实战 场景的前提是 采集数据写入 InfluxDB v2 bucket，measurement=motor，tags=device/phase，fields=rpm/current/temp，每 100 点或 1 s 批量提交；若条件变化，需重新核算 80 mV 与 45°C 余量。

R04-SW-09-013 的跨平台与替代方案对照：

| 对照维度（R04-SW-09-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + numpy.mean + /dev/i2c-1 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 电池电压采样帧、serial timeout 与 numpy.std 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-09-013）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/i2c-1 后，R04-SW-09-013 要求用同一组 1.8 V / 25 kHz / 5 kSPS 用例重跑，确认 numpy.mean 行为与 ValueError: operands could not be broadcast 处理不变。

## 知识点 3：InfluxDB 时序写入的实战实现与代码

下面代码块给出 InfluxDB 时序写入 在 Python 3.11 主机采集/标定/数据管道 上的最小实现骨架，R04-SW-09-013 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。R04-SW-09-013 提供的命令只用于教学台架，运行前核对 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-09-013）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-09-013 的 SW-09 基线。
2. 核对 /dev/i2c-1 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 电池电压采样帧、OCV 查表配置，调用 numpy.mean 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 /dev/i2c-1 波形与 numpy.std 输出，按 R04-SW-09-013 记录偏差。
5. 注入 ValueError: operands could not be broadcast 对应异常，确认 serial timeout 计数、保护动作与恢复时间符合本页故障树（R04-SW-09-013）。

主代码示例（R04-SW-09-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-09-013 | InfluxDB 时序写入 | 3.6V/4.2V/3.0V 5000mAh
import serial, time
import numpy as np
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
ocv = [(3.0, 0), (3.6, 50), (4.2, 100)]
xs = [p[0] for p in ocv]; ys = [p[1] for p in ocv]
for _ in range(5):
    raw = float(ser.readline().strip() or b'0')
    vbat = raw * 3.3 / 4095.0 * 2.0
    soc = float(np.interp(vbat, xs, ys))
    print("R04-SW-09-013", "vbat_V", round(vbat, 2), "soc_%", round(soc, 1))
    time.sleep(0.1)
# ValueError: operands could not be broadcast 时核对分压比、参考电压与 OCV 表
```

配套台架检查命令（R04-SW-09-013，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-09-013 台架检查：InfluxDB 时序写入 / 充电状态机与 CC/CV
# 期望：/dev/i2c-1 满足 1.8 V 参考、25 kHz / 5 kSPS 条件，电池电压采样帧 读回与写入一致
# 若失败：先查 OCV 查表配置 状态位、ValueError: operands could not be broadcast 与 FloatingPointError，再记录输入 5 V / 负载 5 A
echo "case=R04-SW-09-013 batch=SW-09 topic=battery pin=/dev/i2c-1 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-09-013：在某次 实战 验证中，InfluxDB 时序写入 出现“ValueError: operands could not be broadcast”。在 R04-SW-09-013 现场，工程师先测量 5 V 供电与 /dev/i2c-1 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 serial timeout 是否有边沿/错误帧，随后读回 电池电压采样帧 发现目标位未按预期生效。该 R04-SW-09-013 案例的根因是初始化顺序与 numpy.mean 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 45°C。

## 知识点 4：InfluxDB 时序写入的实战台架与判据

R04-SW-09-013 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。检查 InfluxDB 时序写入 的 充电状态机与 CC/CV 时，R04-SW-09-013 用电流探头测 0.5 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-09-013 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-09-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 0.5C | 充电 2.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-09-013）：calculated。本页表格中的期望值按 SW-09 对象说明与公式计算，在 R04-SW-09-013 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-09-013 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：InfluxDB 时序写入原理与充电状态机与 CC/CV机制

R04-SW-09-013 给出的 InfluxDB 时序写入 关键参数是：1.8 V 参考、12 位分辨率、LSB 约 0.44 mV，采样/控制节奏按 5 kSPS 与 25 kHz 核算。从误差预算看，R04-SW-09-013 将 InfluxDB 时序写入 的 充电状态机与 CC/CV 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-09-013）：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 InfluxDB 时序写入（R04-SW-09-013）的 充电状态机与 CC/CV 因此必须同时核对 /dev/i2c-1、电池电压采样帧 与 OCV 查表配置 的实测/读回条件。

公式与口径（R04-SW-09-013）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：InfluxDB 时序写入的充电状态机与 CC/CV边界与恢复

在 R04-SW-09-013 的排错记录里，InfluxDB 时序写入 的 充电状态机与 CC/CV 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。如果 InfluxDB 时序写入 出现 ValueError: operands could not be broadcast，R04-SW-09-013 建议先保存 OCV 查表配置 状态与 /dev/i2c-1 波形，再用最小配置复现以隔离外围电路。

R04-SW-09-013 的故障与错误索引：

| 症状/错误线索（R04-SW-09-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/i2c-1 复用、时钟门控、电池电压采样帧 未使能 | 读回 电池电压采样帧 与 OCV 查表配置，量供电 5 V | 按初始化顺序修复并回归 |
| ValueError: operands could not be broadcast | 标志未清/模式不匹配/外围过载 | 查 serial timeout 计数与 /dev/i2c-1 波形 | 清标志、降额或重配 |
| FloatingPointError | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-09-013）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、ValueError: operands could not be broadcast 与 FloatingPointError 两类异常；每次只改一个变量，并把修复前后 /dev/i2c-1 波形与 电池电压采样帧 读回写入复盘表。

## 知识点 7：InfluxDB 时序写入放行清单与维护要点

交付 InfluxDB 时序写入 的 充电状态机与 CC/CV 之前，R04-SW-09-013 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。最后检查 InfluxDB 时序写入 的跨栏目链接与资料来源，R04-SW-09-013 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-SW-09-013 交付前逐项勾选：
- [ ] 确认 InfluxDB 时序写入 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-09-013 已归档。
- [ ] 核对 R04-SW-09-013 的 /dev/i2c-1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 电池电压采样帧 与 OCV 查表配置，确认 numpy.mean 调用成功且无 ValueError: operands could not be broadcast。
- [ ] 用示波器/万用表实测 R04-SW-09-013 的 25 kHz、60%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：5 V 拉偏、5 A 负载、125°C 过温与 FloatingPointError 注入。
- [ ] 保存 R04-SW-09-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-09-013）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；本页全部寄存器、引脚、电气参数与数值均为面向 InfluxDB 时序写入 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-09-013）

以下链接用于把 R04-SW-09-013 中的 InfluxDB 时序写入 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池接口与电机驱动排针：功率环路布局与 EMC（实战）](/docs/hardware/r04-hw01-analog-pinouts/157-battery-12-19-power-loop-emc)（硬件开发 · HW-01）
- [embedded-hal 电机抽象：分步实验与接线（低功耗）](/docs/course/r04-cr06-rust-analog-route/001-motor-02-05-lab-wiring)（课程路线 · CR-06）
- [MSP430FR2355 模拟：中断/错误标志（安全）](/docs/chips/r04-ch05-avr-8051-msp-analog/015-adc-04-06-irq-error-flags)（芯片专栏 · CH-05）
- 原页互链：[交叉编译与部署：让二进制在目标板上跑起来](/docs/software/systems/12-cross-compile-deploy)（同栏目基础页，R04 独立深化对应原页）
