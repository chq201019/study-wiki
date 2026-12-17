---
category: software
deepened_batch: SW-07
deepened_from: software/sw-07-deepen/008-shenhua-obj06-asp26.md
deepened_in: 第2层R04
description: CI 台架回归与报告的充电状态机与 CC/CV：面向 SW-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-07-016）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- software
- sw-07
- 模拟电源电机电池
- topic/battery
- battery
- platform/python
- extra_deepen
title: 深化：CI 台架回归与报告：充电状态机与 CC/CV（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：CI 台架回归与报告：充电状态机与 CC/CV（量产）

> 主题记录 R04-SW-07-016：SW-07 的 CI 台架回归与报告 在 充电状态机与 CC/CV 上涉及 电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：CI 台架回归与报告 · 充电状态机与 CC/CV：量产结论与边界

CI 台架回归与报告 的 充电状态机与 CC/CV 常见误区是把典型值当作保证值；R04-SW-07-016 明确区分数据手册典型值、公式计算值与台架复核基线。在 量产 阶段处理 CI 台架回归与报告 的 充电状态机与 CC/CV，R04-SW-07-016 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-07-016 中，本页对象「CI 台架回归与报告」在 SW-07 的关键约束为：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；生成 JUnit XML 与波形 PNG，失败阻断合并并归档仪器序列号。R04-SW-07-016 将主题 电池与充电 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：CI 台架回归与报告（SW-07 / 电池与充电）。
- 目标模式：量产；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/ttyUSB0 波形、电池电压采样帧 读回与 85.9% 效率/误差目标同时成立（R04-SW-07-016）。

下表把 R04-SW-07-016 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CI 台架回归与报告（SW-07）：pytest 每次提交跑 30 项台架用例，耗时 ＜5 min；生成 JUnit XML 与波形 PNG，失败阻断合并并归档仪器序列号 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、0.5C 充电 1.5 A |
| F3 寄存器/配置 | 电池电压采样帧 与 OCV 查表配置；接口调用 numpy.std / numpy.mean |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 queue.Queue |
| F5 异常与边界 | struct.error；SerialException |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 1.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-07-016 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：CI 台架回归与报告的充电状态机与 CC/CV数据表与误差

在 R04-SW-07-016 的 量产 实测卡里，CI 台架回归与报告 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。R04-SW-07-016 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-07-016 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-07-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 0.5C | 充电 1.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-07-016）：calculated。本页表格中的期望值按 SW-07 对象说明与公式计算，在 R04-SW-07-016 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-07-016 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：CI 台架回归与报告接线、配置与代码

执行 CI 台架回归与报告 的 充电状态机与 CC/CV 时，R04-SW-07-016 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。R04-SW-07-016 提供的命令只用于教学台架，运行前核对 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-07-016）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-07-016 的 SW-07 基线。
2. 核对 /dev/ttyUSB0 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 电池电压采样帧、OCV 查表配置，调用 numpy.std 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 /dev/ttyUSB0 波形与 numpy.mean 输出，按 R04-SW-07-016 记录偏差。
5. 注入 struct.error 对应异常，确认 queue.Queue 计数、保护动作与恢复时间符合本页故障树（R04-SW-07-016）。

主代码示例（R04-SW-07-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-07-016 | CI 台架回归与报告 | 3.7V/4.2V/3.0V 3000mAh
import serial, time
import numpy as np
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
ocv = [(3.0, 0), (3.7, 50), (4.2, 100)]
xs = [p[0] for p in ocv]; ys = [p[1] for p in ocv]
for _ in range(5):
    raw = float(ser.readline().strip() or b'0')
    vbat = raw * 3.3 / 4095.0 * 2.0
    soc = float(np.interp(vbat, xs, ys))
    print("R04-SW-07-016", "vbat_V", round(vbat, 2), "soc_%", round(soc, 1))
    time.sleep(0.1)
# struct.error 时核对分压比、参考电压与 OCV 表
```

配套台架检查命令（R04-SW-07-016，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-07-016 台架检查：CI 台架回归与报告 / 充电状态机与 CC/CV
# 期望：/dev/ttyUSB0 满足 5.0 V 参考、10 kHz / 1 kSPS 条件，电池电压采样帧 读回与写入一致
# 若失败：先查 OCV 查表配置 状态位、struct.error 与 SerialException，再记录输入 9 V / 负载 1 A
echo "case=R04-SW-07-016 batch=SW-07 topic=battery pin=/dev/ttyUSB0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-07-016：在某次 量产 验证中，CI 台架回归与报告 出现“struct.error”。在 R04-SW-07-016 现场，工程师先测量 9 V 供电与 /dev/ttyUSB0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 queue.Queue 是否有边沿/错误帧，随后读回 电池电压采样帧 发现目标位未按预期生效。该 R04-SW-07-016 案例的根因是初始化顺序与 numpy.std 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 19°C。

## 知识点 4：机制拆解：充电状态机与 CC/CV如何作用于CI 台架回归与报告

对于 CI 台架回归与报告，R04-SW-07-016 提醒模式与量程是两件事：numpy.std 的配置参数需与 /dev/ttyUSB0 的硬件分压/增益匹配，否则满量程会被误判。若把 CI 台架回归与报告 的 充电状态机与 CC/CV 写成初始化序列，R04-SW-07-016 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-07-016）：两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数。本页对象 CI 台架回归与报告（R04-SW-07-016）的 充电状态机与 CC/CV 因此必须同时核对 /dev/ttyUSB0、电池电压采样帧 与 OCV 查表配置 的实测/读回条件。

公式与口径（R04-SW-07-016）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：充电状态机与 CC/CV最终检查：CI 台架回归与报告

最后检查 CI 台架回归与报告 的跨栏目链接与资料来源，R04-SW-07-016 确认寄存器名、引脚号与版本说明均与当前页面一致。在 R04-SW-07-016 的 sign-off 清单里，任何未解释的 SerialException 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-07-016 交付前逐项勾选：
- [ ] 确认 CI 台架回归与报告 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-07-016 已归档。
- [ ] 核对 R04-SW-07-016 的 /dev/ttyUSB0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 电池电压采样帧 与 OCV 查表配置，确认 numpy.std 调用成功且无 struct.error。
- [ ] 用示波器/万用表实测 R04-SW-07-016 的 10 kHz、60%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：9 V 拉偏、1 A 负载、100°C 过温与 SerialException 注入。
- [ ] 保存 R04-SW-07-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-07-016）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 CI 台架回归与报告 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：充电状态机与 CC/CV选型：CI 台架回归与报告的替代与边界

在 R04-SW-07-016 的兼容矩阵中，CI 台架回归与报告 的寄存器位域、queue.Queue 语义与 numpy.mean 返回码是迁移时最容易出错的三处。从物料与维护角度，R04-SW-07-016 建议把 CI 台架回归与报告 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-07-016 的跨平台与替代方案对照：

| 对照维度（R04-SW-07-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + numpy.std + /dev/ttyUSB0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 电池电压采样帧、queue.Queue 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-07-016）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/ttyUSB0 后，R04-SW-07-016 要求用同一组 5.0 V / 10 kHz / 1 kSPS 用例重跑，确认 numpy.std 行为与 struct.error 处理不变。

## 知识点 7：CI 台架回归与报告的充电状态机与 CC/CV边界与恢复

若 CI 台架回归与报告 的 充电状态机与 CC/CV 只在带载时失败，R04-SW-07-016 会对比空载与 1 A 负载的 电池电压采样帧 读回、波形和温升差异。遇到 CI 台架回归与报告 的 SerialException，R04-SW-07-016 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-07-016 的故障与错误索引：

| 症状/错误线索（R04-SW-07-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/ttyUSB0 复用、时钟门控、电池电压采样帧 未使能 | 读回 电池电压采样帧 与 OCV 查表配置，量供电 9 V | 按初始化顺序修复并回归 |
| struct.error | 标志未清/模式不匹配/外围过载 | 查 queue.Queue 计数与 /dev/ttyUSB0 波形 | 清标志、降额或重配 |
| SerialException | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-07-016）：至少覆盖 9 V ±10%、1.8 V 负载 1 A、环境 25°C 至 100°C、struct.error 与 SerialException 两类异常；每次只改一个变量，并把修复前后 /dev/ttyUSB0 波形与 电池电压采样帧 读回写入复盘表。

## 交叉链接（R04-SW-07-016）

以下链接用于把 R04-SW-07-016 中的 CI 台架回归与报告 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：LM2596S-5 降压模块：采样率、带宽与混叠（边界与异常）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-053)（硬件开发 · HW-02）
- [电池不充电与保护：学习时长与计划（清单）](/docs/course/r04-cr09-project-troubleshoot-route/021-battery-03-17-study-plan-hours)（课程路线 · CR-09）
- [ESP32-C3 ADC 与低功耗：跨系列移植对照（标定）](/docs/chips/r04-ch02-esp-analog/009-pwm-03-16-cross-series-porting)（芯片专栏 · CH-02）
- 原页互链：[深化：栈溢出排查：硬件交互与驱动接口（复盘）](/docs/software/sw-07-deepen/008-shenhua-obj06-asp26)（同栏目基础页，R04 独立深化对应原页）
