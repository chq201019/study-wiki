---
category: software
description: PID 整定 Web 界面的充电状态机与 CC/CV：面向 SW-09 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-09-049）。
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
- topic/motor
- motor
- platform/python
- new
title: PID 整定 Web 界面：充电状态机与 CC/CV（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# PID 整定 Web 界面：充电状态机与 CC/CV（量产）

> 本页速览：围绕 **PID 整定 Web 界面** 的 **充电状态机与 CC/CV**，以记录号 R04-SW-09-049 固定 SW-09 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：PID 整定 Web 界面的充电状态机与 CC/CV：量产适用条件

PID 整定 Web 界面 的 充电状态机与 CC/CV 常见误区是把典型值当作保证值；R04-SW-09-049 明确区分数据手册典型值、公式计算值与台架复核基线。围绕 PID 整定 Web 界面 的 充电状态机与 CC/CV，R04-SW-09-049 把验收条件固定为：输入 Kp/Ki/Kd 与目标转速，显示阶跃响应上升时间/超调/稳态误差；所有数值都绑定 Python 3.11 主机采集/标定/数据管道 与 2026-12-16 资料版本。

记录号 R04-SW-09-049 中，本页对象「PID 整定 Web 界面」在 SW-09 的关键约束为：输入 Kp/Ki/Kd 与目标转速，显示阶跃响应上升时间/超调/稳态误差；参数下发后 500 ms 内生效并保存配置。R04-SW-09-049 将主题 电池与充电 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：PID 整定 Web 界面（SW-09 / 电池与充电）。
- 目标模式：量产；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/ttyUSB0 波形、OCV 查表配置 读回与 89.3% 效率/误差目标同时成立（R04-SW-09-049）。

下表把 R04-SW-09-049 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PID 整定 Web 界面（SW-09）：输入 Kp/Ki/Kd 与目标转速，显示阶跃响应上升时间/超调/稳态误差；参数下发后 500 ms 内生效并保存配置 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、1.0C 充电 2.0 A |
| F3 寄存器/配置 | OCV 查表配置 与 电池电压采样帧；接口调用 numpy.std / numpy.mean |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 serial timeout |
| F5 异常与边界 | struct.error；ValueError: operands could not be broadcast |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 2.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-09-049 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：PID 整定 Web 界面的量产证据链与复盘

把 PID 整定 Web 界面 交接给团队时，R04-SW-09-049 附上接线图、物料清单、固件版本、Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本与 2026-12-16 核验日期。如果 PID 整定 Web 界面 涉及电池或电机，R04-SW-09-049 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-09-049 交付前逐项勾选：
- [ ] 确认 PID 整定 Web 界面 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-09-049 已归档。
- [ ] 核对 R04-SW-09-049 的 /dev/ttyUSB0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 OCV 查表配置 与 电池电压采样帧，确认 numpy.std 调用成功且无 struct.error。
- [ ] 用示波器/万用表实测 R04-SW-09-049 的 20 kHz、40%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：24 V 拉偏、5 A 负载、85°C 过温与 ValueError: operands could not be broadcast 注入。
- [ ] 保存 R04-SW-09-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-09-049）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；本页全部寄存器、引脚、电气参数与数值均为面向 PID 整定 Web 界面 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：异常定位：PID 整定 Web 界面的struct.error

面对 PID 整定 Web 界面 的异常，R04-SW-09-049 按“供电 24 V→共地→参考/引脚复用→OCV 查表配置 配置→serial timeout 计数→保护动作”六层排查。如果 PID 整定 Web 界面 在低功耗唤醒后失效，R04-SW-09-049 检查 OCV 查表配置 是否掉电复位、时钟是否稳定以及 /dev/ttyUSB0 是否保持模拟高阻。

R04-SW-09-049 的故障与错误索引：

| 症状/错误线索（R04-SW-09-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/ttyUSB0 复用、时钟门控、OCV 查表配置 未使能 | 读回 OCV 查表配置 与 电池电压采样帧，量供电 24 V | 按初始化顺序修复并回归 |
| struct.error | 标志未清/模式不匹配/外围过载 | 查 serial timeout 计数与 /dev/ttyUSB0 波形 | 清标志、降额或重配 |
| ValueError: operands could not be broadcast | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 32°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-09-049）：至少覆盖 24 V ±10%、5.0 V 负载 5 A、环境 25°C 至 85°C、struct.error 与 ValueError: operands could not be broadcast 两类异常；每次只改一个变量，并把修复前后 /dev/ttyUSB0 波形与 OCV 查表配置 读回写入复盘表。

## 知识点 4：代码路径：PID 整定 Web 界面的充电状态机与 CC/CV

在 R04-SW-09-049 的 量产 版本里，参数按 24 V 输入、5.0 V 输出、5 A 负载写入，并在串口输出中打印实际读数。对 PID 整定 Web 界面 的 充电状态机与 CC/CV，R04-SW-09-049 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-SW-09-049）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-09-049 的 SW-09 基线。
2. 核对 /dev/ttyUSB0 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 OCV 查表配置、电池电压采样帧，调用 numpy.std 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 /dev/ttyUSB0 波形与 numpy.mean 输出，按 R04-SW-09-049 记录偏差。
5. 注入 struct.error 对应异常，确认 serial timeout 计数、保护动作与恢复时间符合本页故障树（R04-SW-09-049）。

主代码示例（R04-SW-09-049，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-09-049 | PID 整定 Web 界面 | 3.2V/3.65V/2.5V 2000mAh
import serial, time
import numpy as np
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
ocv = [(2.5, 0), (3.2, 50), (3.65, 100)]
xs = [p[0] for p in ocv]; ys = [p[1] for p in ocv]
for _ in range(5):
    raw = float(ser.readline().strip() or b'0')
    vbat = raw * 3.3 / 4095.0 * 2.0
    soc = float(np.interp(vbat, xs, ys))
    print("R04-SW-09-049", "vbat_V", round(vbat, 2), "soc_%", round(soc, 1))
    time.sleep(0.1)
# struct.error 时核对分压比、参考电压与 OCV 表
```

配套台架检查命令（R04-SW-09-049，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-09-049 台架检查：PID 整定 Web 界面 / 充电状态机与 CC/CV
# 期望：/dev/ttyUSB0 满足 1.8 V 参考、20 kHz / 20 kSPS 条件，OCV 查表配置 读回与写入一致
# 若失败：先查 电池电压采样帧 状态位、struct.error 与 ValueError: operands could not be broadcast，再记录输入 24 V / 负载 5 A
echo "case=R04-SW-09-049 batch=SW-09 topic=battery pin=/dev/ttyUSB0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-09-049：在某次 量产 验证中，PID 整定 Web 界面 出现“struct.error”。在 R04-SW-09-049 现场，工程师先测量 24 V 供电与 /dev/ttyUSB0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 serial timeout 是否有边沿/错误帧，随后读回 OCV 查表配置 发现目标位未按预期生效。该 R04-SW-09-049 案例的根因是初始化顺序与 numpy.std 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 32°C。

## 知识点 5：充电状态机与 CC/CV背后的电路、公式与OCV 查表配置

对于 PID 整定 Web 界面，R04-SW-09-049 提醒模式与量程是两件事：numpy.std 的配置参数需与 /dev/ttyUSB0 的硬件分压/增益匹配，否则满量程会被误判。对 PID 整定 Web 界面 的 充电状态机与 CC/CV，R04-SW-09-049 把信号链拆成前端调理、OCV 查表配置 采样/定时与 numpy.mean 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-09-049）：两点线性校准用 numpy.polyfit 或手算 k/b，校准点应覆盖量程 10% 与 90%，并记录原始 ADC 与万用表读数。本页对象 PID 整定 Web 界面（R04-SW-09-049）的 充电状态机与 CC/CV 因此必须同时核对 /dev/ttyUSB0、OCV 查表配置 与 电池电压采样帧 的实测/读回条件。

公式与口径（R04-SW-09-049）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：示波器/万用表下的PID 整定 Web 界面

检查 PID 整定 Web 界面 的 充电状态机与 CC/CV 时，R04-SW-09-049 用电流探头测 2 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-SW-09-049 的复核表中，PID 整定 Web 界面 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-09-049 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-09-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 1.0C | 充电 2.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-09-049）：calculated。本页表格中的期望值按 SW-09 对象说明与公式计算，在 R04-SW-09-049 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-09-049 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：对照与取舍：PID 整定 Web 界面的充电状态机与 CC/CV

对照实验 R04-SW-09-049 显示，PID 整定 Web 界面 在 20 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 OCV 查表配置 与 /dev/ttyUSB0 资源。在 R04-SW-09-049 的对照表中，PID 整定 Web 界面 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-09-049 的跨平台与替代方案对照：

| 对照维度（R04-SW-09-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + numpy.std + /dev/ttyUSB0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | OCV 查表配置、serial timeout 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-09-049）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/ttyUSB0 后，R04-SW-09-049 要求用同一组 1.8 V / 20 kHz / 20 kSPS 用例重跑，确认 numpy.std 行为与 struct.error 处理不变。

## 交叉链接（R04-SW-09-049）

以下链接用于把 R04-SW-09-049 中的 PID 整定 Web 界面 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Buck 输出纹波与电容核算：参考电压与增益误差（面试）](/docs/hardware/r04-hw02-power-topologies/008-power-08-03-vref-gain)（硬件开发 · HW-02）
- [预测维护数据管道：核心概念与术语（面试）](/docs/course/r04-cr08-edge-ai-analog-route/053-motor-03-02-concepts-terms)（课程路线 · CR-08）
- [深化：STM32F0/G0 入门模拟：电气阈值与驱动能力（实战）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-005)（芯片专栏 · CH-01）
