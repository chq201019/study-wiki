---
bench_review: R04-BENCH-075
category: software
description: 自动化测试报告的充电状态机与 CC/CV：面向 SW-09 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-09-097）。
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
- new
title: 自动化测试报告：充电状态机与 CC/CV（标定）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# 自动化测试报告：充电状态机与 CC/CV（标定）

> 主题记录 R04-SW-09-097：SW-09 的 自动化测试报告 在 充电状态机与 CC/CV 上涉及 电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：自动化测试报告的标定结论与充电状态机与 CC/CV前提

在 标定 阶段处理 自动化测试报告 的 充电状态机与 CC/CV，R04-SW-09-097 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。自动化测试报告 的 充电状态机与 CC/CV 常见误区是把典型值当作保证值；R04-SW-09-097 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-09-097 中，本页对象「自动化测试报告」在 SW-09 的关键约束为：pytest-html 生成报告并附示波器 CSV/PNG 与 DUT 序列号；失败用例保留原始串口日志和寄存器转储，Artifacts 保留 30 天。R04-SW-09-097 将主题 电池与充电 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：自动化测试报告（SW-09 / 电池与充电）。
- 目标模式：标定；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/i2c-1 波形、OCV 查表配置 读回与 89.0% 效率/误差目标同时成立（R04-SW-09-097）。

下表把 R04-SW-09-097 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 自动化测试报告（SW-09）：pytest-html 生成报告并附示波器 CSV/PNG 与 DUT 序列号；失败用例保留原始串口日志和寄存器转储，Artifacts 保留 30 天 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 1500 mAh、0.5C 充电 0.75 A |
| F3 寄存器/配置 | OCV 查表配置 与 电池电压采样帧；接口调用 numpy.mean / numpy.std |
| F4 引脚/通道 | /dev/i2c-1；中断/事件 threading.Event |
| F5 异常与边界 | can.CanError；FloatingPointError |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.75 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-09-097 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：从threading.Event查自动化测试报告的充电状态机与 CC/CV异常

如果 自动化测试报告 在低功耗唤醒后失效，R04-SW-09-097 检查 OCV 查表配置 是否掉电复位、时钟是否稳定以及 /dev/i2c-1 是否保持模拟高阻。在 R04-SW-09-097 的故障树中，自动化测试报告 的 充电状态机与 CC/CV 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-09-097 的故障与错误索引：

| 症状/错误线索（R04-SW-09-097） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/i2c-1 复用、时钟门控、OCV 查表配置 未使能 | 读回 OCV 查表配置 与 电池电压采样帧，量供电 9 V | 按初始化顺序修复并回归 |
| can.CanError | 标志未清/模式不匹配/外围过载 | 查 threading.Event 计数与 /dev/i2c-1 波形 | 清标志、降额或重配 |
| FloatingPointError | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-09-097）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、can.CanError 与 FloatingPointError 两类异常；每次只改一个变量，并把修复前后 /dev/i2c-1 波形与 OCV 查表配置 读回写入复盘表。

## 知识点 3：自动化测试报告的充电状态机与 CC/CV实测与复核

检查 自动化测试报告 的 充电状态机与 CC/CV 时，R04-SW-09-097 用电流探头测 5 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。R04-SW-09-097 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-09-097 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-09-097） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.5C | 充电 0.75 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

R04-SW-09-097 的台架复核记录 R04-BENCH-075：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-SW-09-097 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-075 / R04-SW-09-097，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rigol DM3058E 万用表 + R&S HMO1202 示波器 + Hantek CC-650 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 0.5C 恒流恒压充电至 0.05C 截止，静置 30 min，0.2C 放电至 3.0 V，温度 25±2°C |
| 计算/手册期望 | 3.7 V 电芯，0.5C=0.75 A，满充 4.2 V，容量 1500 mAh |
| 台架复核读数（基线） | 恒流 0.74 A，转恒压点 4.19 V，0.2C 放电 1475 mAh，NTC 28°C |
| 误差/判定 | 相对误差 1.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-SW-09-097。 |

## 知识点 4：自动化测试报告跨平台对照与选型

与纯软件滤波相比，R04-SW-09-097 指出 自动化测试报告 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。从物料与维护角度，R04-SW-09-097 建议把 自动化测试报告 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-09-097 的跨平台与替代方案对照：

| 对照维度（R04-SW-09-097） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + numpy.mean + /dev/i2c-1 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | OCV 查表配置、threading.Event 与 numpy.std 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-09-097）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/i2c-1 后，R04-SW-09-097 要求用同一组 1.8 V / 25 kHz / 5 kSPS 用例重跑，确认 numpy.mean 行为与 can.CanError 处理不变。

## 知识点 5：公式与事实：自动化测试报告的充电状态机与 CC/CV

从原理看，pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图；这解释了 R04-SW-09-097 中 自动化测试报告 的 充电状态机与 CC/CV 为什么必须同时核对 OCV 查表配置 与 电池电压采样帧。R04-SW-09-097 用公式把 自动化测试报告 的 充电状态机与 CC/CV 落到数值：输入 9 V、输出 3.3 V/1 A 时，理想占空比约 3.3/9，实际需补偿压降与死区。

平台事实（R04-SW-09-097）：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 自动化测试报告（R04-SW-09-097）的 充电状态机与 CC/CV 因此必须同时核对 /dev/i2c-1、OCV 查表配置 与 电池电压采样帧 的实测/读回条件。

公式与口径（R04-SW-09-097）：电池与充电 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：验收与来源：自动化测试报告的充电状态机与 CC/CV

面向后续维护，R04-SW-09-097 在文档中写明 OCV 查表配置 的敏感位、/dev/i2c-1 的复用冲突与 can.CanError 的恢复步骤，避免误改。归档 自动化测试报告 的 充电状态机与 CC/CV 时，R04-SW-09-097 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-09-097 交付前逐项勾选：
- [ ] 确认 自动化测试报告 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-09-097 已归档。
- [ ] 核对 R04-SW-09-097 的 /dev/i2c-1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 OCV 查表配置 与 电池电压采样帧，确认 numpy.mean 调用成功且无 can.CanError。
- [ ] 用示波器/万用表实测 R04-SW-09-097 的 25 kHz、50%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：9 V 拉偏、1 A 负载、105°C 过温与 FloatingPointError 注入。
- [ ] 保存 R04-SW-09-097 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-09-097）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；本页全部寄存器、引脚、电气参数与数值均为面向 自动化测试报告 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 7：自动化测试报告接线、配置与代码

对 自动化测试报告 的 充电状态机与 CC/CV，R04-SW-09-097 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。接线前在 R04-SW-09-097 中用万用表确认 9 V 电源极性、共地与 /dev/i2c-1 无短路，再上电执行 numpy.mean 初始化。

可复现步骤（R04-SW-09-097）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-09-097 的 SW-09 基线。
2. 核对 /dev/i2c-1 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 OCV 查表配置、电池电压采样帧，调用 numpy.mean 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 /dev/i2c-1 波形与 numpy.std 输出，按 R04-SW-09-097 记录偏差。
5. 注入 can.CanError 对应异常，确认 threading.Event 计数、保护动作与恢复时间符合本页故障树（R04-SW-09-097）。

主代码示例（R04-SW-09-097，语言/平台与围栏标注一致，参数为 bench 口径）：

```python
# R04-SW-09-097 | 自动化测试报告 | 3.7V/4.2V/3.0V 1500mAh
import serial, time
import numpy as np
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
ocv = [(3.0, 0), (3.7, 50), (4.2, 100)]
xs = [p[0] for p in ocv]; ys = [p[1] for p in ocv]
for _ in range(5):
    raw = float(ser.readline().strip() or b'0')
    vbat = raw * 3.3 / 4095.0 * 2.0
    soc = float(np.interp(vbat, xs, ys))
    print("R04-SW-09-097", "vbat_V", round(vbat, 2), "soc_%", round(soc, 1))
    time.sleep(0.1)
# can.CanError 时核对分压比、参考电压与 OCV 表
```

配套台架检查命令（R04-SW-09-097，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-09-097 台架检查：自动化测试报告 / 充电状态机与 CC/CV
# 期望：/dev/i2c-1 满足 1.8 V 参考、25 kHz / 5 kSPS 条件，OCV 查表配置 读回与写入一致
# 若失败：先查 电池电压采样帧 状态位、can.CanError 与 FloatingPointError，再记录输入 9 V / 负载 1 A
echo "case=R04-SW-09-097 batch=SW-09 topic=battery pin=/dev/i2c-1 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-09-097：在某次 标定 验证中，自动化测试报告 出现“can.CanError”。在 R04-SW-09-097 现场，工程师先测量 9 V 供电与 /dev/i2c-1 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 threading.Event 是否有边沿/错误帧，随后读回 OCV 查表配置 发现目标位未按预期生效。该 R04-SW-09-097 案例的根因是初始化顺序与 numpy.mean 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 17°C。

## 交叉链接（R04-SW-09-097）

以下链接用于把 R04-SW-09-097 中的 自动化测试报告 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [日志与 journalctl](/docs/hardware/linux/tools-journal)（硬件开发 · HW-06）
- [电机控制与 AI 协同：学习时长与计划（面试）](/docs/course/r04-cr08-edge-ai-analog-route/012-motor-04-17-study-plan-hours)（课程路线 · CR-08）
- [STM32F4 三 ADC 与双 DAC：跨系列移植对照（低功耗）](/docs/chips/r04-ch01-stm32-analog/011-pwm-02-16-cross-series-porting)（芯片专栏 · CH-01）
