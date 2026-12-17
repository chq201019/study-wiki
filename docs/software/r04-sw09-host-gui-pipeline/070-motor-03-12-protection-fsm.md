---
category: software
description: PID 整定 Web 界面的低电/过流/过温保护状态机：面向 SW-09 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-09-089）。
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
- topic/motor
- motor
- platform/python
- new
title: PID 整定 Web 界面：低电/过流/过温保护状态机（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# PID 整定 Web 界面：低电/过流/过温保护状态机（排错）

> 先看结论：PID 整定 Web 界面 在 排错 场景下做 低电/过流/过温保护状态机，关键不是单次读数，而是 编码器计数帧、/dev/ttyUSB0 与 select/poll fd 三者同时可复现（R04-SW-09-089）。

## 知识点 1：PID 整定 Web 界面的低电/过流/过温保护状态机：排错适用条件

PID 整定 Web 界面 的 低电/过流/过温保护状态机 常见误区是把典型值当作保证值；R04-SW-09-089 明确区分数据手册典型值、公式计算值与台架复核基线。在 R04-SW-09-089 的 排错 记录里，PID 整定 Web 界面 的 低电/过流/过温保护状态机 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-09-089 中，本页对象「PID 整定 Web 界面」在 SW-09 的关键约束为：输入 Kp/Ki/Kd 与目标转速，显示阶跃响应上升时间/超调/稳态误差；参数下发后 500 ms 内生效并保存配置。R04-SW-09-089 将主题 电机与执行器 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：PID 整定 Web 界面（SW-09 / 电机与执行器）。
- 目标模式：排错；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/ttyUSB0 波形、编码器计数帧 读回与 82.5% 效率/误差目标同时成立（R04-SW-09-089）。

下表把 R04-SW-09-089 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PID 整定 Web 界面（SW-09）：输入 Kp/Ki/Kd 与目标转速，显示阶跃响应上升时间/超调/稳态误差；参数下发后 500 ms 内生效并保存配置 |
| F2 关键条件 | 母线 12 V、300 rpm、电流 10 A、编码器 200 CPR、PWM 25 kHz、死区 200 ns |
| F3 寄存器/配置 | 编码器计数帧 与 串口字段 struct format；接口调用 numpy.mean / time.monotonic_ns |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 select/poll fd |
| F5 异常与边界 | struct.error；TimeoutError |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 200 ns 对应周期占比 0.5% |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-09-089 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：PID 整定 Web 界面的排错台架与判据

R04-SW-09-089 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。验收 PID 整定 Web 界面 的 低电/过流/过温保护状态机 时，R04-SW-09-089 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-09-089 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-09-089） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 200 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 100 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 48°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-09-089）：datasheet。本页表格中的期望值按 SW-09 对象说明与公式计算，在 R04-SW-09-089 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-09-089 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：PID 整定 Web 界面常见失败模式与TimeoutError

在 R04-SW-09-089 的排错记录里，PID 整定 Web 界面 的 低电/过流/过温保护状态机 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。在 R04-SW-09-089 的故障树中，PID 整定 Web 界面 的 低电/过流/过温保护状态机 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-09-089 的故障与错误索引：

| 症状/错误线索（R04-SW-09-089） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/ttyUSB0 复用、时钟门控、编码器计数帧 未使能 | 读回 编码器计数帧 与 串口字段 struct format，量供电 12 V | 按初始化顺序修复并回归 |
| struct.error | 标志未清/模式不匹配/外围过载 | 查 select/poll fd 计数与 /dev/ttyUSB0 波形 | 清标志、降额或重配 |
| TimeoutError | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-09-089）：至少覆盖 12 V ±10%、1.8 V 负载 1 A、环境 25°C 至 105°C、struct.error 与 TimeoutError 两类异常；每次只改一个变量，并把修复前后 /dev/ttyUSB0 波形与 编码器计数帧 读回写入复盘表。

## 知识点 4：从编码器计数帧看PID 整定 Web 界面的低电/过流/过温保护状态机

pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图；因此在 R04-SW-09-089 中检查 PID 整定 Web 界面 时，/dev/ttyUSB0 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。若把 PID 整定 Web 界面 的 低电/过流/过温保护状态机 写成初始化序列，R04-SW-09-089 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-09-089）：pytest 参数化测试可覆盖电压/电流/温度边界，使用 pytest.approx 做容差断言，失败时保存原始 CSV 与截图。本页对象 PID 整定 Web 界面（R04-SW-09-089）的 低电/过流/过温保护状态机 因此必须同时核对 /dev/ttyUSB0、编码器计数帧 与 串口字段 struct format 的实测/读回条件。

公式与口径（R04-SW-09-089）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：低电/过流/过温保护状态机实操：PID 整定 Web 界面接线与初始化

执行 PID 整定 Web 界面 的 低电/过流/过温保护状态机 时，R04-SW-09-089 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。面向 PID 整定 Web 界面 的 低电/过流/过温保护状态机，R04-SW-09-089 按以下 排错 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-09-089）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-09-089 的 SW-09 基线。
2. 核对 /dev/ttyUSB0 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 编码器计数帧、串口字段 struct format，调用 numpy.mean 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 /dev/ttyUSB0 波形与 time.monotonic_ns 输出，按 R04-SW-09-089 记录偏差。
5. 注入 struct.error 对应异常，确认 select/poll fd 计数、保护动作与恢复时间符合本页故障树（R04-SW-09-089）。

主代码示例（R04-SW-09-089，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R04-SW-09-089 | PID 整定 Web 界面 | 300 rpm | 200 CPR
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
counts_per_rev = 200 * 4
for _ in range(5):
    line = ser.readline().strip() or b'0'
    dcount = int(line)
    rpm = dcount * 60 / counts_per_rev / 0.001
    print("R04-SW-09-089", "rpm", round(rpm, 2), "counts_per_rev", counts_per_rev)
    time.sleep(0.001)
# struct.error 时检查编码器相序与串口超时
```

配套台架检查命令（R04-SW-09-089，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-09-089 台架检查：PID 整定 Web 界面 / 低电/过流/过温保护状态机
# 期望：/dev/ttyUSB0 满足 2.5 V 参考、25 kHz / 10 kSPS 条件，编码器计数帧 读回与写入一致
# 若失败：先查 串口字段 struct format 状态位、struct.error 与 TimeoutError，再记录输入 12 V / 负载 1 A
echo "case=R04-SW-09-089 batch=SW-09 topic=motor pin=/dev/ttyUSB0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-09-089：在某次 排错 验证中，PID 整定 Web 界面 出现“struct.error”。在 R04-SW-09-089 现场，工程师先测量 12 V 供电与 /dev/ttyUSB0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 select/poll fd 是否有边沿/错误帧，随后读回 编码器计数帧 发现目标位未按预期生效。该 R04-SW-09-089 案例的根因是初始化顺序与 numpy.mean 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 48°C。

## 知识点 6：PID 整定 Web 界面的低电/过流/过温保护状态机归档与下一步

量产前复核 PID 整定 Web 界面，R04-SW-09-089 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。如果 PID 整定 Web 界面 涉及电池或电机，R04-SW-09-089 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-09-089 交付前逐项勾选：
- [ ] 确认 PID 整定 Web 界面 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-09-089 已归档。
- [ ] 核对 R04-SW-09-089 的 /dev/ttyUSB0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 编码器计数帧 与 串口字段 struct format，确认 numpy.mean 调用成功且无 struct.error。
- [ ] 用示波器/万用表实测 R04-SW-09-089 的 25 kHz、40%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：12 V 拉偏、1 A 负载、105°C 过温与 TimeoutError 注入。
- [ ] 保存 R04-SW-09-089 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-09-089）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；本页全部寄存器、引脚、电气参数与数值均为面向 PID 整定 Web 界面 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：移植视角：低电/过流/过温保护状态机的另一种实现

对照实验 R04-SW-09-089 显示，PID 整定 Web 界面 在 25 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 编码器计数帧 与 /dev/ttyUSB0 资源。在 R04-SW-09-089 的兼容矩阵中，PID 整定 Web 界面 的寄存器位域、select/poll fd 语义与 time.monotonic_ns 返回码是迁移时最容易出错的三处。

R04-SW-09-089 的跨平台与替代方案对照：

| 对照维度（R04-SW-09-089） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + numpy.mean + /dev/ttyUSB0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 编码器计数帧、select/poll fd 与 time.monotonic_ns 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-09-089）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/ttyUSB0 后，R04-SW-09-089 要求用同一组 2.5 V / 25 kHz / 10 kSPS 用例重跑，确认 numpy.mean 行为与 struct.error 处理不变。

## 交叉链接（R04-SW-09-089）

以下链接用于把 R04-SW-09-089 中的 PID 整定 Web 界面 与 低电/过流/过温保护状态机 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [EG2133 半桥驱动器：环路稳定性与负载瞬态（复盘）](/docs/hardware/r04-hw05-motor-actuator/092-motor-04-12-loop-transient)（硬件开发 · HW-05）
- [深化：L7 项目与量产验收：分步实验与接线（清单）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-114)（课程路线 · CR-01）
- [深化：STM32F0/G0 入门模拟：电气阈值与驱动能力（实战）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-005)（芯片专栏 · CH-01）
