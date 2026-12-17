---
category: software
description: PID 整定 Web 界面的标定、线性化与温漂补偿：面向 SW-09 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-09-068）。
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
- topic/adc
- adc
- platform/python
- new
title: PID 整定 Web 界面：标定、线性化与温漂补偿（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# PID 整定 Web 界面：标定、线性化与温漂补偿（量产）

> 阅读提示：R04-SW-09-068 属于 软件编程 · SW-09「上位机/GUI 与数据管道」，聚焦 电机与执行器，示例按 Python 3.11 主机采集/标定/数据管道 与 2026-12-16 资料口径编写。

## 知识点 1：PID 整定 Web 界面：量产场景下的标定、线性化与温漂补偿结论

PID 整定 Web 界面 的 标定、线性化与温漂补偿 常见误区是把典型值当作保证值；R04-SW-09-068 明确区分数据手册典型值、公式计算值与台架复核基线。面向 PID 整定 Web 界面 的 标定、线性化与温漂补偿，R04-SW-09-068 不采用“应该能通”的判断，而要求给出 /dev/ttyUSB0 波形、编码器计数帧 读回与误差记录三类证据。

记录号 R04-SW-09-068 中，本页对象「PID 整定 Web 界面」在 SW-09 的关键约束为：输入 Kp/Ki/Kd 与目标转速，显示阶跃响应上升时间/超调/稳态误差；参数下发后 500 ms 内生效并保存配置。R04-SW-09-068 将主题 电机与执行器 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：PID 整定 Web 界面（SW-09 / 电机与执行器）。
- 目标模式：量产；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/ttyUSB0 波形、编码器计数帧 读回与 84.4% 效率/误差目标同时成立（R04-SW-09-068）。

下表把 R04-SW-09-068 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PID 整定 Web 界面（SW-09）：输入 Kp/Ki/Kd 与目标转速，显示阶跃响应上升时间/超调/稳态误差；参数下发后 500 ms 内生效并保存配置 |
| F2 关键条件 | 母线 24 V、600 rpm、电流 0.5 A、编码器 200 CPR、PWM 20 kHz、死区 500 ns |
| F3 寄存器/配置 | 编码器计数帧 与 串口字段 struct format；接口调用 time.monotonic_ns / numpy.mean |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 signal.SIGALRM |
| F5 异常与边界 | can.CanError；PermissionError |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 500 ns 对应周期占比 1.0% |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-09-068 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：台架复核：PID 整定 Web 界面的标定、线性化与温漂补偿

在 R04-SW-09-068 的复核表中，PID 整定 Web 界面 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 PID 整定 Web 界面 的效率测试，R04-SW-09-068 以 η=Pout/Pin 计算：输入 24 V、输出 5.0 V/2 A 时，目标效率不低于 84.4%。

R04-SW-09-068 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-09-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 500 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 100 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 46°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-09-068）：calculated。本页表格中的期望值按 SW-09 对象说明与公式计算，在 R04-SW-09-068 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-09-068 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：从编码器计数帧到time.monotonic_ns：PID 整定 Web 界面配置

下面代码块给出 PID 整定 Web 界面 在 Python 3.11 主机采集/标定/数据管道 上的最小实现骨架，R04-SW-09-068 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。R04-SW-09-068 提供的命令只用于教学台架，运行前核对 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-09-068）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-09-068 的 SW-09 基线。
2. 核对 /dev/ttyUSB0 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 编码器计数帧、串口字段 struct format，调用 time.monotonic_ns 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 /dev/ttyUSB0 波形与 numpy.mean 输出，按 R04-SW-09-068 记录偏差。
5. 注入 can.CanError 对应异常，确认 signal.SIGALRM 计数、保护动作与恢复时间符合本页故障树（R04-SW-09-068）。

主代码示例（R04-SW-09-068，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-09-068 | PID 整定 Web 界面 | 600 rpm | 200 CPR
import serial, time
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=0.2)
counts_per_rev = 200 * 4
for _ in range(5):
    line = ser.readline().strip() or b'0'
    dcount = int(line)
    rpm = dcount * 60 / counts_per_rev / 0.001
    print("R04-SW-09-068", "rpm", round(rpm, 2), "counts_per_rev", counts_per_rev)
    time.sleep(0.001)
# can.CanError 时检查编码器相序与串口超时
```

配套台架检查命令（R04-SW-09-068，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-09-068 台架检查：PID 整定 Web 界面 / 标定、线性化与温漂补偿
# 期望：/dev/ttyUSB0 满足 3.3 V 参考、20 kHz / 100 kSPS 条件，编码器计数帧 读回与写入一致
# 若失败：先查 串口字段 struct format 状态位、can.CanError 与 PermissionError，再记录输入 24 V / 负载 2 A
echo "case=R04-SW-09-068 batch=SW-09 topic=motor pin=/dev/ttyUSB0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-09-068：在某次 量产 验证中，PID 整定 Web 界面 出现“can.CanError”。在 R04-SW-09-068 现场，工程师先测量 24 V 供电与 /dev/ttyUSB0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 signal.SIGALRM 是否有边沿/错误帧，随后读回 编码器计数帧 发现目标位未按预期生效。该 R04-SW-09-068 案例的根因是初始化顺序与 time.monotonic_ns 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 46°C。

## 知识点 4：PID 整定 Web 界面原理：标定、线性化与温漂补偿与串口字段 struct format

从误差预算看，R04-SW-09-068 将 PID 整定 Web 界面 的 标定、线性化与温漂补偿 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。对 PID 整定 Web 界面 的 标定、线性化与温漂补偿，R04-SW-09-068 把信号链拆成前端调理、编码器计数帧 采样/定时与 numpy.mean 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-09-068）：Python 采集串口数据时 pyserial timeout 只影响单次读取，二进制协议应按长度字段或帧头聚合半包与粘包。本页对象 PID 整定 Web 界面（R04-SW-09-068）的 标定、线性化与温漂补偿 因此必须同时核对 /dev/ttyUSB0、编码器计数帧 与 串口字段 struct format 的实测/读回条件。

公式与口径（R04-SW-09-068）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：PID 整定 Web 界面常见失败模式与PermissionError

若 PID 整定 Web 界面 的 标定、线性化与温漂补偿 只在带载时失败，R04-SW-09-068 会对比空载与 2 A 负载的 编码器计数帧 读回、波形和温升差异。遇到 PID 整定 Web 界面 的 PermissionError，R04-SW-09-068 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-09-068 的故障与错误索引：

| 症状/错误线索（R04-SW-09-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/ttyUSB0 复用、时钟门控、编码器计数帧 未使能 | 读回 编码器计数帧 与 串口字段 struct format，量供电 24 V | 按初始化顺序修复并回归 |
| can.CanError | 标志未清/模式不匹配/外围过载 | 查 signal.SIGALRM 计数与 /dev/ttyUSB0 波形 | 清标志、降额或重配 |
| PermissionError | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-09-068）：至少覆盖 24 V ±10%、5.0 V 负载 2 A、环境 25°C 至 100°C、can.CanError 与 PermissionError 两类异常；每次只改一个变量，并把修复前后 /dev/ttyUSB0 波形与 编码器计数帧 读回写入复盘表。

## 知识点 6：PID 整定 Web 界面的量产版本差异与兼容

在 R04-SW-09-068 中比较 PID 整定 Web 界面 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。若把 PID 整定 Web 界面 迁移到其他平台，R04-SW-09-068 要求复用同一组 3.3 V/20 kHz 用例，比较 /dev/ttyUSB0 时序与 can.CanError 处理差异。

R04-SW-09-068 的跨平台与替代方案对照：

| 对照维度（R04-SW-09-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + time.monotonic_ns + /dev/ttyUSB0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 编码器计数帧、signal.SIGALRM 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-09-068）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/ttyUSB0 后，R04-SW-09-068 要求用同一组 3.3 V / 20 kHz / 100 kSPS 用例重跑，确认 time.monotonic_ns 行为与 can.CanError 处理不变。

## 知识点 7：交付前检查：PID 整定 Web 界面的标定、线性化与温漂补偿

量产前复核 PID 整定 Web 界面，R04-SW-09-068 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。在 R04-SW-09-068 的 sign-off 清单里，任何未解释的 PermissionError 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-09-068 交付前逐项勾选：
- [ ] 确认 PID 整定 Web 界面 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-09-068 已归档。
- [ ] 核对 R04-SW-09-068 的 /dev/ttyUSB0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 编码器计数帧 与 串口字段 struct format，确认 time.monotonic_ns 调用成功且无 can.CanError。
- [ ] 用示波器/万用表实测 R04-SW-09-068 的 20 kHz、20%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：24 V 拉偏、2 A 负载、100°C 过温与 PermissionError 注入。
- [ ] 保存 R04-SW-09-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-09-068）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；本页全部寄存器、引脚、电气参数与数值均为面向 PID 整定 Web 界面 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-09-068）

以下链接用于把 R04-SW-09-068 中的 PID 整定 Web 界面 与 标定、线性化与温漂补偿 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电流探头与分流器：分辨率、LSB 与量化噪声（低功耗）](/docs/hardware/r04-hw08-power-motor-test/120-motor-04-04-lsb-noise)（硬件开发 · HW-08）
- [深化：l2 编程模型阶段：常见卡点与突破方法（清单）](/docs/course/cr-01-deepen/166-shenhua-obj03-asp07)（课程路线 · CR-01）
- [深化：STM32H7 高解析定时器：DMA 通道与双缓冲（成本）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-020)（芯片专栏 · CH-01）
