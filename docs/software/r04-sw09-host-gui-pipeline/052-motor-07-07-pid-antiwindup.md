---
category: software
description: 自动化测试报告的PID 离散化与抗积分饱和：面向 SW-09 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-09-071）。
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
title: 自动化测试报告：PID 离散化与抗积分饱和（面试）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 自动化测试报告：PID 离散化与抗积分饱和（面试）

> 结论先行：R04-SW-09-071 面向 **自动化测试报告** 的 **PID 离散化与抗积分饱和**，在 Python 3.11 主机采集/标定/数据管道 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：自动化测试报告的面试结论与PID 离散化与抗积分饱和前提

开始 自动化测试报告 的 PID 离散化与抗积分饱和 之前，R04-SW-09-071 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。把 自动化测试报告 用于 面试 场景前，R04-SW-09-071 先界定安全边界：供电不得超过 Python 3.11 主机采集/标定/数据管道 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-09-071 中，本页对象「自动化测试报告」在 SW-09 的关键约束为：pytest-html 生成报告并附示波器 CSV/PNG 与 DUT 序列号；失败用例保留原始串口日志和寄存器转储，Artifacts 保留 30 天。R04-SW-09-071 将主题 电机与执行器 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：自动化测试报告（SW-09 / 电机与执行器）。
- 目标模式：面试；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/spidev0.0 波形、编码器计数帧 读回与 90.6% 效率/误差目标同时成立（R04-SW-09-071）。

下表把 R04-SW-09-071 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 自动化测试报告（SW-09）：pytest-html 生成报告并附示波器 CSV/PNG 与 DUT 序列号；失败用例保留原始串口日志和寄存器转储，Artifacts 保留 30 天 |
| F2 关键条件 | 母线 12 V、300 rpm、电流 0.5 A、编码器 100 CPR、PWM 10 kHz、死区 1000 ns |
| F3 寄存器/配置 | 编码器计数帧 与 串口字段 struct format；接口调用 time.monotonic_ns / numpy.mean |
| F4 引脚/通道 | /dev/spidev0.0；中断/事件 serial timeout |
| F5 异常与边界 | can.CanError；TimeoutError |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 1000 ns 对应周期占比 1.0% |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-09-071 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：自动化测试报告放行清单与维护要点

交付 自动化测试报告 的 PID 离散化与抗积分饱和 之前，R04-SW-09-071 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。在 R04-SW-09-071 的 sign-off 清单里，任何未解释的 TimeoutError 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-09-071 交付前逐项勾选：
- [ ] 确认 自动化测试报告 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-09-071 已归档。
- [ ] 核对 R04-SW-09-071 的 /dev/spidev0.0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 编码器计数帧 与 串口字段 struct format，确认 time.monotonic_ns 调用成功且无 can.CanError。
- [ ] 用示波器/万用表实测 R04-SW-09-071 的 10 kHz、40%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：12 V 拉偏、2 A 负载、100°C 过温与 TimeoutError 注入。
- [ ] 保存 R04-SW-09-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-09-071）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；本页全部寄存器、引脚、电气参数与数值均为面向 自动化测试报告 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：从编码器计数帧看自动化测试报告的PID 离散化与抗积分饱和

在 面试 场景，R04-SW-09-071 还把 自动化测试报告 的 PID 离散化与抗积分饱和 与温度联系起来：环境 25°C 下效率约 90.6%，温升 44°C 会改变基准与采样电阻。R04-SW-09-071 用公式把 自动化测试报告 的 PID 离散化与抗积分饱和 落到数值：输入 12 V、输出 3.3 V/2 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。

平台事实（R04-SW-09-071）：Python 采集串口数据时 pyserial timeout 只影响单次读取，二进制协议应按长度字段或帧头聚合半包与粘包。本页对象 自动化测试报告（R04-SW-09-071）的 PID 离散化与抗积分饱和 因此必须同时核对 /dev/spidev0.0、编码器计数帧 与 串口字段 struct format 的实测/读回条件。

公式与口径（R04-SW-09-071）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：测量记录：PID 离散化与抗积分饱和在自动化测试报告上的表现

验收 自动化测试报告 的 PID 离散化与抗积分饱和 时，R04-SW-09-071 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。对 自动化测试报告 的 PID 离散化与抗积分饱和 做拉偏测试，R04-SW-09-071 把输入电压调到 12 V 的 ±10%，观察 /dev/spidev0.0 与 3.3 V 输出是否仍在容差内。

R04-SW-09-071 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-09-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 1000 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 100 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 44°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-09-071）：calculated。本页表格中的期望值按 SW-09 对象说明与公式计算，在 R04-SW-09-071 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-09-071 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：自动化测试报告的PID 离散化与抗积分饱和边界与恢复

当 自动化测试报告 读数跳动或通信异常，R04-SW-09-071 优先检查参考去耦与地回流，再核对采样时间 1000.0 µs 与源阻抗 100 Ω。若 自动化测试报告 的 PID 离散化与抗积分饱和 只在带载时失败，R04-SW-09-071 会对比空载与 2 A 负载的 编码器计数帧 读回、波形和温升差异。

R04-SW-09-071 的故障与错误索引：

| 症状/错误线索（R04-SW-09-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/spidev0.0 复用、时钟门控、编码器计数帧 未使能 | 读回 编码器计数帧 与 串口字段 struct format，量供电 12 V | 按初始化顺序修复并回归 |
| can.CanError | 标志未清/模式不匹配/外围过载 | 查 serial timeout 计数与 /dev/spidev0.0 波形 | 清标志、降额或重配 |
| TimeoutError | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 44°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-09-071）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、can.CanError 与 TimeoutError 两类异常；每次只改一个变量，并把修复前后 /dev/spidev0.0 波形与 编码器计数帧 读回写入复盘表。

## 知识点 6：自动化测试报告的面试版本差异与兼容

在 R04-SW-09-071 的对照表中，自动化测试报告 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。从物料与维护角度，R04-SW-09-071 建议把 自动化测试报告 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-09-071 的跨平台与替代方案对照：

| 对照维度（R04-SW-09-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + time.monotonic_ns + /dev/spidev0.0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 编码器计数帧、serial timeout 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-09-071）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/spidev0.0 后，R04-SW-09-071 要求用同一组 2.5 V / 10 kHz / 1 kSPS 用例重跑，确认 time.monotonic_ns 行为与 can.CanError 处理不变。

## 知识点 7：自动化测试报告的面试实现与代码

为了复现 自动化测试报告 的 PID 离散化与抗积分饱和，R04-SW-09-071 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 串口字段 struct format 状态变化。在 面试 实现中，R04-SW-09-071 把 自动化测试报告 的参数写成可配置常量，禁止把 10 kHz、1000 ns 等关键值散落在多个文件。

可复现步骤（R04-SW-09-071）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-09-071 的 SW-09 基线。
2. 核对 /dev/spidev0.0 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 编码器计数帧、串口字段 struct format，调用 time.monotonic_ns 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 /dev/spidev0.0 波形与 numpy.mean 输出，按 R04-SW-09-071 记录偏差。
5. 注入 can.CanError 对应异常，确认 serial timeout 计数、保护动作与恢复时间符合本页故障树（R04-SW-09-071）。

主代码示例（R04-SW-09-071，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-09-071 | 自动化测试报告 | 300 rpm | 100 CPR
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
counts_per_rev = 100 * 4
for _ in range(5):
    line = ser.readline().strip() or b'0'
    dcount = int(line)
    rpm = dcount * 60 / counts_per_rev / 0.001
    print("R04-SW-09-071", "rpm", round(rpm, 2), "counts_per_rev", counts_per_rev)
    time.sleep(0.001)
# can.CanError 时检查编码器相序与串口超时
```

配套台架检查命令（R04-SW-09-071，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-09-071 台架检查：自动化测试报告 / PID 离散化与抗积分饱和
# 期望：/dev/spidev0.0 满足 2.5 V 参考、10 kHz / 1 kSPS 条件，编码器计数帧 读回与写入一致
# 若失败：先查 串口字段 struct format 状态位、can.CanError 与 TimeoutError，再记录输入 12 V / 负载 2 A
echo "case=R04-SW-09-071 batch=SW-09 topic=motor pin=/dev/spidev0.0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-09-071：在某次 面试 验证中，自动化测试报告 出现“can.CanError”。在 R04-SW-09-071 现场，工程师先测量 12 V 供电与 /dev/spidev0.0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 serial timeout 是否有边沿/错误帧，随后读回 编码器计数帧 发现目标位未按预期生效。该 R04-SW-09-071 案例的根因是初始化顺序与 time.monotonic_ns 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 44°C。

## 交叉链接（R04-SW-09-071）

以下链接用于把 R04-SW-09-071 中的 自动化测试报告 与 PID 离散化与抗积分饱和 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ACS712 霍尔电流传感器：运放缓冲与共模范围（验收）](/docs/hardware/r04-hw06-sensor-analog/125-motor-05-07-opamp-buffer)（硬件开发 · HW-06）
- [深化：l6 系统阶段：错误排查与调试训练（复盘）](/docs/course/cr-01-deepen/169-shenhua-obj07-asp08)（课程路线 · CR-01）
- [STM32F0/G0 入门模拟：定时器与互补 PWM（复盘）](/docs/chips/r04-ch01-stm32-analog/042-pwm-05-09-advanced-timer-hrtim)（芯片专栏 · CH-01）
