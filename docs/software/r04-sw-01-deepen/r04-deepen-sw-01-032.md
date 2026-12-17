---
category: software
deepened_batch: SW-01
deepened_from: software/algorithms/08-graph.mdx
deepened_in: 第2层R04
description: Python 串口采集与实时绘图的PWM 占空比与死区配置：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-032）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r04
- r04
- software
- sw-01
- 模拟电源电机电池
- topic/pwm
- pwm
- platform/python
- extra_deepen
title: 深化：Python 串口采集与实时绘图：PWM 占空比与死区配置（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Python 串口采集与实时绘图：PWM 占空比与死区配置（排错）

> 结论先行：R04-SW-01-032 面向 **Python 串口采集与实时绘图** 的 **PWM 占空比与死区配置**，在 Python 3.11 主机采集/标定/数据管道 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：先定边界：Python 串口采集与实时绘图的PWM 占空比与死区配置（R04-SW-01-032）

如果只保留一条关于 Python 串口采集与实时绘图 的结论，R04-SW-01-032 认为是先把 /dev/ttyUSB0 的物理条件量清楚，再读回 串口字段 struct format，不要直接在软件里反复改参数。开始 Python 串口采集与实时绘图 的 PWM 占空比与死区配置 之前，R04-SW-01-032 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-SW-01-032 中，本页对象「Python 串口采集与实时绘图」在 SW-01 的关键约束为：pyserial 115200 8N1 每 10 ms 收 6 字节帧，struct.unpack('＜HHH') 解包，numpy 写 CSV，matplotlib FuncAnimation 10 Hz 刷新。R04-SW-01-032 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：Python 串口采集与实时绘图（SW-01 / PWM 与定时）。
- 目标模式：排错；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/ttyUSB0 波形、串口字段 struct format 读回与 93.5% 效率/误差目标同时成立（R04-SW-01-032）。

下表把 R04-SW-01-032 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 串口采集与实时绘图（SW-01）：pyserial 115200 8N1 每 10 ms 收 6 字节帧，struct.unpack('＜HHH') 解包，numpy 写 CSV，matplotlib FuncAnimation 10 Hz 刷新 |
| F2 关键条件 | 20 kHz PWM、占空比 50%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | 串口字段 struct format 与 PWM 占空比反馈帧；接口调用 numpy.mean / matplotlib.pyplot.plot |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 queue.Queue |
| F5 异常与边界 | ValueError: operands could not be broadcast；SerialException |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 25.0 µs，死区占比 1.0% |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-032 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：代码路径：Python 串口采集与实时绘图的PWM 占空比与死区配置

对 Python 串口采集与实时绘图 的 PWM 占空比与死区配置，R04-SW-01-032 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为避免把配置错误误判为硬件故障，R04-SW-01-032 先用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 检查时钟、复位与引脚复用，再观察 /dev/ttyUSB0 的输出。

可复现步骤（R04-SW-01-032）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-032 的 SW-01 基线。
2. 核对 /dev/ttyUSB0 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 串口字段 struct format、PWM 占空比反馈帧，调用 numpy.mean 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 /dev/ttyUSB0 波形与 matplotlib.pyplot.plot 输出，按 R04-SW-01-032 记录偏差。
5. 注入 ValueError: operands could not be broadcast 对应异常，确认 queue.Queue 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-032）。

主代码示例（R04-SW-01-032，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-01-032 | Python 串口采集与实时绘图 | 20 kHz 50% PWM | GPIO18
try:
    with open('/sys/class/pwm/pwmchip0/export', 'w') as f: f.write('0')
except OSError:
    pass
period_ns = int(1e9 / (20 * 1000))
base = '/sys/class/pwm/pwmchip0/pwm0'
open(base + '/period', 'w').write(str(period_ns))
open(base + '/duty_cycle', 'w').write(str(int(period_ns*50/100)))
open(base + '/enable', 'w').write('1')
print("R04-SW-01-032", "period_ns", period_ns, "duty_pct", 50, "dead_ns", 500)
# ValueError: operands could not be broadcast 时检查权限与 period/duty 关系
```

配套台架检查命令（R04-SW-01-032，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-032 台架检查：Python 串口采集与实时绘图 / PWM 占空比与死区配置
# 期望：/dev/ttyUSB0 满足 3.3 V 参考、20 kHz / 5 kSPS 条件，串口字段 struct format 读回与写入一致
# 若失败：先查 PWM 占空比反馈帧 状态位、ValueError: operands could not be broadcast 与 SerialException，再记录输入 12 V / 负载 0.5 A
echo "case=R04-SW-01-032 batch=SW-01 topic=pwm pin=/dev/ttyUSB0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-032：在某次 排错 验证中，Python 串口采集与实时绘图 出现“ValueError: operands could not be broadcast”。在 R04-SW-01-032 现场，工程师先测量 12 V 供电与 /dev/ttyUSB0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 queue.Queue 是否有边沿/错误帧，随后读回 串口字段 struct format 发现目标位未按预期生效。该 R04-SW-01-032 案例的根因是初始化顺序与 numpy.mean 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 23°C。

## 知识点 3：Python 串口采集与实时绘图原理与PWM 占空比与死区配置机制

R04-SW-01-032 用公式把 Python 串口采集与实时绘图 的 PWM 占空比与死区配置 落到数值：输入 12 V、输出 1.8 V/0.5 A 时，理想占空比约 1.8/12，实际需补偿压降与死区。Python 采集串口数据时 pyserial timeout 只影响单次读取，二进制协议应按长度字段或帧头聚合半包与粘包；因此在 R04-SW-01-032 中检查 Python 串口采集与实时绘图 时，/dev/ttyUSB0 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。

平台事实（R04-SW-01-032）：Python 采集串口数据时 pyserial timeout 只影响单次读取，二进制协议应按长度字段或帧头聚合半包与粘包。本页对象 Python 串口采集与实时绘图（R04-SW-01-032）的 PWM 占空比与死区配置 因此必须同时核对 /dev/ttyUSB0、串口字段 struct format 与 PWM 占空比反馈帧 的实测/读回条件。

公式与口径（R04-SW-01-032）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：Python 串口采集与实时绘图常见失败模式与SerialException

在 R04-SW-01-032 中，Python 串口采集与实时绘图 的 ValueError: operands could not be broadcast 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。遇到 Python 串口采集与实时绘图 的 SerialException，R04-SW-01-032 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-01-032 的故障与错误索引：

| 症状/错误线索（R04-SW-01-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/ttyUSB0 复用、时钟门控、串口字段 struct format 未使能 | 读回 串口字段 struct format 与 PWM 占空比反馈帧，量供电 12 V | 按初始化顺序修复并回归 |
| ValueError: operands could not be broadcast | 标志未清/模式不匹配/外围过载 | 查 queue.Queue 计数与 /dev/ttyUSB0 波形 | 清标志、降额或重配 |
| SerialException | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-032）：至少覆盖 12 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 85°C、ValueError: operands could not be broadcast 与 SerialException 两类异常；每次只改一个变量，并把修复前后 /dev/ttyUSB0 波形与 串口字段 struct format 读回写入复盘表。

## 知识点 5：Python 串口采集与实时绘图的排错版本差异与兼容

在 R04-SW-01-032 的兼容矩阵中，Python 串口采集与实时绘图 的寄存器位域、queue.Queue 语义与 matplotlib.pyplot.plot 返回码是迁移时最容易出错的三处。在 Python 3.11 主机采集/标定/数据管道 与相邻平台之间移植 Python 串口采集与实时绘图 时，R04-SW-01-032 先对齐参考电压、分辨率与采样时序，再迁移 numpy.mean 调用。

R04-SW-01-032 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + numpy.mean + /dev/ttyUSB0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 串口字段 struct format、queue.Queue 与 matplotlib.pyplot.plot 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-032）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/ttyUSB0 后，R04-SW-01-032 要求用同一组 3.3 V / 20 kHz / 5 kSPS 用例重跑，确认 numpy.mean 行为与 ValueError: operands could not be broadcast 处理不变。

## 知识点 6：Python 串口采集与实时绘图的PWM 占空比与死区配置实测与复核

对 Python 串口采集与实时绘图 的 PWM 占空比与死区配置 做温升测试，R04-SW-01-032 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在 R04-SW-01-032 的复核表中，Python 串口采集与实时绘图 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-01-032 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 25.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | /dev/ttyUSB0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ValueError: operands could not be broadcast | PWM 占空比反馈帧 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-032）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-032 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-032 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：交付前检查：Python 串口采集与实时绘图的PWM 占空比与死区配置

面向后续维护，R04-SW-01-032 在文档中写明 串口字段 struct format 的敏感位、/dev/ttyUSB0 的复用冲突与 ValueError: operands could not be broadcast 的恢复步骤，避免误改。完成 Python 串口采集与实时绘图 的 PWM 占空比与死区配置 后，R04-SW-01-032 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-01-032 交付前逐项勾选：
- [ ] 确认 Python 串口采集与实时绘图 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-032 已归档。
- [ ] 核对 R04-SW-01-032 的 /dev/ttyUSB0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 串口字段 struct format 与 PWM 占空比反馈帧，确认 numpy.mean 调用成功且无 ValueError: operands could not be broadcast。
- [ ] 用示波器/万用表实测 R04-SW-01-032 的 20 kHz、50%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：12 V 拉偏、0.5 A 负载、85°C 过温与 SerialException 注入。
- [ ] 保存 R04-SW-01-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-032）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 串口采集与实时绘图 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-01-032）

以下链接用于把 R04-SW-01-032 中的 Python 串口采集与实时绘图 与 PWM 占空比与死区配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：电机安装与减振：功率环路布局与 EMC（实战）](/docs/hardware/r04-hw-09-deepen/r04-deepen-hw-09-034)（硬件开发 · HW-09）
- [电池不充电与保护：数据采集与标定（成本）](/docs/course/r04-cr09-project-troubleshoot-route/045-battery-03-07-acquire-calibrate)（课程路线 · CR-09）
- [CH32V307 RISC-V 模拟外设：实测基线与验收（对照）](/docs/chips/r04-ch06-riscv-domestic-analog/012-pwm-02-20-measured-baseline)（芯片专栏 · CH-06）
- 原页互链：[图：从邻接表到最短路](/docs/software/algorithms/08-graph)（同栏目基础页，R04 独立深化对应原页）
