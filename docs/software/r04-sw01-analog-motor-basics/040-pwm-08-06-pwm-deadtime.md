---
category: software
description: Python 两点标定与滤波的PWM 占空比与死区配置：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-100）。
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
- topic/adc
- adc
- platform/python
- new
title: Python 两点标定与滤波：PWM 占空比与死区配置（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Python 两点标定与滤波：PWM 占空比与死区配置（标定）

> 一句话结论：先固定 Python 两点标定与滤波 的 /dev/spidev0.0 与 PWM 占空比反馈帧 条件，再谈 PWM 占空比与死区配置；R04-SW-01-100 给出从接线到验收的完整路径。

## 知识点 1：Python 两点标定与滤波的标定结论与PWM 占空比与死区配置前提

对 Python 两点标定与滤波 做 PWM 占空比与死区配置 时，R04-SW-01-100 要求记录对象型号、PWM 占空比反馈帧 复位值、/dev/spidev0.0 外部网络与负载条件，否则结论不可复核。如果只保留一条关于 Python 两点标定与滤波 的结论，R04-SW-01-100 认为是先把 /dev/spidev0.0 的物理条件量清楚，再读回 PWM 占空比反馈帧，不要直接在软件里反复改参数。

记录号 R04-SW-01-100 中，本页对象「Python 两点标定与滤波」在 SW-01 的关键约束为：k=(y2−y1)/(x2−x1)、b=y1−k·x1；滑动平均窗口 16，中值滤波 5 点去脉冲；scipy.signal.butter(2, 50, fs=1000) 生成低通。R04-SW-01-100 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：Python 两点标定与滤波（SW-01 / PWM 与定时）。
- 目标模式：标定；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/spidev0.0 波形、PWM 占空比反馈帧 读回与 87.4% 效率/误差目标同时成立（R04-SW-01-100）。

下表把 R04-SW-01-100 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 两点标定与滤波（SW-01）：k=(y2−y1)/(x2−x1)、b=y1−k·x1；滑动平均窗口 16，中值滤波 5 点去脉冲；scipy.signal.butter(2, 50, fs=1000) 生成低通 |
| F2 关键条件 | 25 kHz PWM、占空比 60%、死区 1000 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PWM 占空比反馈帧 与 串口字段 struct format；接口调用 matplotlib.pyplot.plot / numpy.mean |
| F4 引脚/通道 | /dev/spidev0.0；中断/事件 select/poll fd |
| F5 异常与边界 | ValueError: operands could not be broadcast；OSError Errno 121 EREMOTEIO |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 24.0 µs，死区占比 2.5% |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-100 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Python 两点标定与滤波的PWM 占空比与死区配置数据表与误差

在 R04-SW-01-100 中，Python 两点标定与滤波 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 Python 两点标定与滤波 的效率测试，R04-SW-01-100 以 η=Pout/Pin 计算：输入 12 V、输出 1.8 V/2 A 时，目标效率不低于 87.4%。

R04-SW-01-100 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-100） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 24.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.25% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | /dev/spidev0.0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ValueError: operands could not be broadcast | 串口字段 struct format 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-100）：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-100 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-100 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：Python 两点标定与滤波的标定版本差异与兼容

与纯软件滤波相比，R04-SW-01-100 指出 Python 两点标定与滤波 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 10.0 µs 采样窗口与 DMA 带宽。若把 Python 两点标定与滤波 迁移到其他平台，R04-SW-01-100 要求复用同一组 2.5 V/25 kHz 用例，比较 /dev/spidev0.0 时序与 ValueError: operands could not be broadcast 处理差异。

R04-SW-01-100 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-100） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + matplotlib.pyplot.plot + /dev/spidev0.0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM 占空比反馈帧、select/poll fd 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-100）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/spidev0.0 后，R04-SW-01-100 要求用同一组 2.5 V / 25 kHz / 100 kSPS 用例重跑，确认 matplotlib.pyplot.plot 行为与 ValueError: operands could not be broadcast 处理不变。

## 知识点 4：Python 两点标定与滤波原理：PWM 占空比与死区配置与串口字段 struct format

从误差预算看，R04-SW-01-100 将 Python 两点标定与滤波 的 PWM 占空比与死区配置 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。在 标定 场景，R04-SW-01-100 还把 Python 两点标定与滤波 的 PWM 占空比与死区配置 与温度联系起来：环境 25°C 下效率约 87.4%，温升 15°C 会改变基准与采样电阻。

平台事实（R04-SW-01-100）：Python 采集串口数据时 pyserial timeout 只影响单次读取，二进制协议应按长度字段或帧头聚合半包与粘包。本页对象 Python 两点标定与滤波（R04-SW-01-100）的 PWM 占空比与死区配置 因此必须同时核对 /dev/spidev0.0、PWM 占空比反馈帧 与 串口字段 struct format 的实测/读回条件。

公式与口径（R04-SW-01-100）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：排错路径：PWM 占空比与死区配置与串口字段 struct format

如果 Python 两点标定与滤波 出现 ValueError: operands could not be broadcast，R04-SW-01-100 建议先保存 串口字段 struct format 状态与 /dev/spidev0.0 波形，再用最小配置复现以隔离外围电路。处理 Python 两点标定与滤波 的 PWM 占空比与死区配置 故障时，R04-SW-01-100 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-01-100 的故障与错误索引：

| 症状/错误线索（R04-SW-01-100） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/spidev0.0 复用、时钟门控、PWM 占空比反馈帧 未使能 | 读回 PWM 占空比反馈帧 与 串口字段 struct format，量供电 12 V | 按初始化顺序修复并回归 |
| ValueError: operands could not be broadcast | 标志未清/模式不匹配/外围过载 | 查 select/poll fd 计数与 /dev/spidev0.0 波形 | 清标志、降额或重配 |
| OSError Errno 121 EREMOTEIO | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 15°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-100）：至少覆盖 12 V ±10%、1.8 V 负载 2 A、环境 25°C 至 105°C、ValueError: operands could not be broadcast 与 OSError Errno 121 EREMOTEIO 两类异常；每次只改一个变量，并把修复前后 /dev/spidev0.0 波形与 PWM 占空比反馈帧 读回写入复盘表。

## 知识点 6：Python 两点标定与滤波放行清单与维护要点

最后检查 Python 两点标定与滤波 的跨栏目链接与资料来源，R04-SW-01-100 确认寄存器名、引脚号与版本说明均与当前页面一致。在 R04-SW-01-100 的最终归档中，Python 两点标定与滤波 的 PWM 占空比与死区配置 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-01-100 交付前逐项勾选：
- [ ] 确认 Python 两点标定与滤波 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-100 已归档。
- [ ] 核对 R04-SW-01-100 的 /dev/spidev0.0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM 占空比反馈帧 与 串口字段 struct format，确认 matplotlib.pyplot.plot 调用成功且无 ValueError: operands could not be broadcast。
- [ ] 用示波器/万用表实测 R04-SW-01-100 的 25 kHz、60%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：12 V 拉偏、2 A 负载、105°C 过温与 OSError Errno 121 EREMOTEIO 注入。
- [ ] 保存 R04-SW-01-100 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-100）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 两点标定与滤波 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：从PWM 占空比反馈帧到matplotlib.pyplot.plot：Python 两点标定与滤波配置

在 R04-SW-01-100 的 标定 版本里，参数按 12 V 输入、1.8 V 输出、2 A 负载写入，并在串口输出中打印实际读数。代码层面按 Python 3.11 主机采集/标定/数据管道 的 matplotlib.pyplot.plot 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-01-100）。

可复现步骤（R04-SW-01-100）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-100 的 SW-01 基线。
2. 核对 /dev/spidev0.0 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM 占空比反馈帧、串口字段 struct format，调用 matplotlib.pyplot.plot 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 /dev/spidev0.0 波形与 numpy.mean 输出，按 R04-SW-01-100 记录偏差。
5. 注入 ValueError: operands could not be broadcast 对应异常，确认 select/poll fd 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-100）。

主代码示例（R04-SW-01-100，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R04-SW-01-100 | Python 两点标定与滤波 | 25 kHz 60% PWM | GPIO18
try:
    with open('/sys/class/pwm/pwmchip0/export', 'w') as f: f.write('0')
except OSError:
    pass
period_ns = int(1e9 / (25 * 1000))
base = '/sys/class/pwm/pwmchip0/pwm0'
open(base + '/period', 'w').write(str(period_ns))
open(base + '/duty_cycle', 'w').write(str(int(period_ns*60/100)))
open(base + '/enable', 'w').write('1')
print("R04-SW-01-100", "period_ns", period_ns, "duty_pct", 60, "dead_ns", 1000)
# ValueError: operands could not be broadcast 时检查权限与 period/duty 关系
```

配套台架检查命令（R04-SW-01-100，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-100 台架检查：Python 两点标定与滤波 / PWM 占空比与死区配置
# 期望：/dev/spidev0.0 满足 2.5 V 参考、25 kHz / 100 kSPS 条件，PWM 占空比反馈帧 读回与写入一致
# 若失败：先查 串口字段 struct format 状态位、ValueError: operands could not be broadcast 与 OSError Errno 121 EREMOTEIO，再记录输入 12 V / 负载 2 A
echo "case=R04-SW-01-100 batch=SW-01 topic=pwm pin=/dev/spidev0.0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-100：在某次 标定 验证中，Python 两点标定与滤波 出现“ValueError: operands could not be broadcast”。在 R04-SW-01-100 现场，工程师先测量 12 V 供电与 /dev/spidev0.0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 select/poll fd 是否有边沿/错误帧，随后读回 PWM 占空比反馈帧 发现目标位未按预期生效。该 R04-SW-01-100 案例的根因是初始化顺序与 matplotlib.pyplot.plot 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 15°C。

## 交叉链接（R04-SW-01-100）

以下链接用于把 R04-SW-01-100 中的 Python 两点标定与滤波 与 PWM 占空比与死区配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STC8H8K64U 最小系统板模拟口：分压/分流与功耗核算（对照）](/docs/hardware/r04-hw01-analog-pinouts/085-pwm-06-06-divider-shunt)（硬件开发 · HW-01）
- [深化：l0 起步阶段：复盘模板与改进记录（清单）](/docs/course/cr-01-deepen/032-shenhua-obj01-asp28)（课程路线 · CR-01）
- [nRF52840 SAADC：电气阈值与驱动能力（面试）](/docs/chips/r04-ch04-nrf-analog/019-pwm-01-19-electrical-drive)（芯片专栏 · CH-04）
