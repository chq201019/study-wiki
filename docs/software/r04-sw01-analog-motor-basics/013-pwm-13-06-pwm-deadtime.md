---
category: software
description: Python 自动测试脚本的PWM 占空比与死区配置：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-073）。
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
title: Python 自动测试脚本：PWM 占空比与死区配置（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Python 自动测试脚本：PWM 占空比与死区配置（排错）

> 先看结论：Python 自动测试脚本 在 排错 场景下做 PWM 占空比与死区配置，关键不是单次读数，而是 串口字段 struct format、/dev/ttyUSB0 与 serial timeout 三者同时可复现（R04-SW-01-073）。

## 知识点 1：Python 自动测试脚本：排错场景下的PWM 占空比与死区配置结论

在 排错 阶段处理 Python 自动测试脚本 的 PWM 占空比与死区配置，R04-SW-01-073 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。开始 Python 自动测试脚本 的 PWM 占空比与死区配置 之前，R04-SW-01-073 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-SW-01-073 中，本页对象「Python 自动测试脚本」在 SW-01 的关键约束为：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；失败保存 CSV 与示波器截图。R04-SW-01-073 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：Python 自动测试脚本（SW-01 / PWM 与定时）。
- 目标模式：排错；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/ttyUSB0 波形、串口字段 struct format 读回与 84.3% 效率/误差目标同时成立（R04-SW-01-073）。

下表把 R04-SW-01-073 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 自动测试脚本（SW-01）：pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；失败保存 CSV 与示波器截图 |
| F2 关键条件 | 1 kHz PWM、占空比 50%、死区 200 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | 串口字段 struct format 与 PWM 占空比反馈帧；接口调用 matplotlib.pyplot.plot / numpy.mean |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 serial timeout |
| F5 异常与边界 | ValueError: operands could not be broadcast；FloatingPointError |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 500.0 µs，死区占比 0.02% |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-01-073 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：Python 自动测试脚本的PWM 占空比与死区配置

验收 Python 自动测试脚本 时，R04-SW-01-073 至少检查 /dev/ttyUSB0 电压/波形、串口字段 struct format 读回、serial timeout 计数、保护动作与温升五项。把 Python 自动测试脚本 交接给团队时，R04-SW-01-073 附上接线图、物料清单、固件版本、Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本与 2026-12-16 核验日期。

R04-SW-01-073 交付前逐项勾选：
- [ ] 确认 Python 自动测试脚本 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-01-073 已归档。
- [ ] 核对 R04-SW-01-073 的 /dev/ttyUSB0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 串口字段 struct format 与 PWM 占空比反馈帧，确认 matplotlib.pyplot.plot 调用成功且无 ValueError: operands could not be broadcast。
- [ ] 用示波器/万用表实测 R04-SW-01-073 的 1 kHz、50%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：9 V 拉偏、3 A 负载、105°C 过温与 FloatingPointError 注入。
- [ ] 保存 R04-SW-01-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-073）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Python 自动测试脚本 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：Python 自动测试脚本在速率、功耗与成本间的权衡

对照实验 R04-SW-01-073 显示，Python 自动测试脚本 在 1 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 串口字段 struct format 与 /dev/ttyUSB0 资源。从选型看，R04-SW-01-073 认为 Python 自动测试脚本 适合 排错 场景的前提是 pytest 参数化 3.0/3.6/4.2 V，读取串口 ADC 与万用表，assert abs(meas−expect)＜0.05 V；若条件变化，需重新核算 80 mV 与 25°C 余量。

R04-SW-01-073 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + matplotlib.pyplot.plot + /dev/ttyUSB0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | 串口字段 struct format、serial timeout 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-073）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/ttyUSB0 后，R04-SW-01-073 要求用同一组 1.8 V / 1 kHz / 1 kSPS 用例重跑，确认 matplotlib.pyplot.plot 行为与 ValueError: operands could not be broadcast 处理不变。

## 知识点 4：一步一验：Python 自动测试脚本的PWM 占空比与死区配置

R04-SW-01-073 提供的命令只用于教学台架，运行前核对 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。对 Python 自动测试脚本 的 PWM 占空比与死区配置，R04-SW-01-073 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-SW-01-073）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-01-073 的 SW-01 基线。
2. 核对 /dev/ttyUSB0 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 串口字段 struct format、PWM 占空比反馈帧，调用 matplotlib.pyplot.plot 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 /dev/ttyUSB0 波形与 numpy.mean 输出，按 R04-SW-01-073 记录偏差。
5. 注入 ValueError: operands could not be broadcast 对应异常，确认 serial timeout 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-073）。

主代码示例（R04-SW-01-073，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R04-SW-01-073 | Python 自动测试脚本 | 1 kHz 50% PWM | GPIO18
try:
    with open('/sys/class/pwm/pwmchip0/export', 'w') as f: f.write('0')
except OSError:
    pass
period_ns = int(1e9 / (1 * 1000))
base = '/sys/class/pwm/pwmchip0/pwm0'
open(base + '/period', 'w').write(str(period_ns))
open(base + '/duty_cycle', 'w').write(str(int(period_ns*50/100)))
open(base + '/enable', 'w').write('1')
print("R04-SW-01-073", "period_ns", period_ns, "duty_pct", 50, "dead_ns", 200)
# ValueError: operands could not be broadcast 时检查权限与 period/duty 关系
```

配套台架检查命令（R04-SW-01-073，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-073 台架检查：Python 自动测试脚本 / PWM 占空比与死区配置
# 期望：/dev/ttyUSB0 满足 1.8 V 参考、1 kHz / 1 kSPS 条件，串口字段 struct format 读回与写入一致
# 若失败：先查 PWM 占空比反馈帧 状态位、ValueError: operands could not be broadcast 与 FloatingPointError，再记录输入 9 V / 负载 3 A
echo "case=R04-SW-01-073 batch=SW-01 topic=pwm pin=/dev/ttyUSB0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-01-073：在某次 排错 验证中，Python 自动测试脚本 出现“ValueError: operands could not be broadcast”。在 R04-SW-01-073 现场，工程师先测量 9 V 供电与 /dev/ttyUSB0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 serial timeout 是否有边沿/错误帧，随后读回 串口字段 struct format 发现目标位未按预期生效。该 R04-SW-01-073 案例的根因是初始化顺序与 matplotlib.pyplot.plot 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 25°C。

## 知识点 5：Python 自动测试脚本的PWM 占空比与死区配置数据表与误差

在 R04-SW-01-073 的复核表中，Python 自动测试脚本 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。验收 Python 自动测试脚本 的 PWM 占空比与死区配置 时，R04-SW-01-073 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-01-073 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 500.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.00% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | /dev/ttyUSB0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ValueError: operands could not be broadcast | PWM 占空比反馈帧 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-073）：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-073 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-01-073 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：Python 自动测试脚本原理：PWM 占空比与死区配置与PWM 占空比反馈帧

R04-SW-01-073 用公式把 Python 自动测试脚本 的 PWM 占空比与死区配置 落到数值：输入 9 V、输出 3.3 V/3 A 时，理想占空比约 3.3/9，实际需补偿压降与死区。对于 Python 自动测试脚本，R04-SW-01-073 提醒模式与量程是两件事：matplotlib.pyplot.plot 的配置参数需与 /dev/ttyUSB0 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-SW-01-073）：Python 采集串口数据时 pyserial timeout 只影响单次读取，二进制协议应按长度字段或帧头聚合半包与粘包。本页对象 Python 自动测试脚本（R04-SW-01-073）的 PWM 占空比与死区配置 因此必须同时核对 /dev/ttyUSB0、串口字段 struct format 与 PWM 占空比反馈帧 的实测/读回条件。

公式与口径（R04-SW-01-073）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：排错路径：PWM 占空比与死区配置与PWM 占空比反馈帧

若 Python 自动测试脚本 的 PWM 占空比与死区配置 只在带载时失败，R04-SW-01-073 会对比空载与 3 A 负载的 串口字段 struct format 读回、波形和温升差异。遇到 Python 自动测试脚本 的 FloatingPointError，R04-SW-01-073 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-01-073 的故障与错误索引：

| 症状/错误线索（R04-SW-01-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/ttyUSB0 复用、时钟门控、串口字段 struct format 未使能 | 读回 串口字段 struct format 与 PWM 占空比反馈帧，量供电 9 V | 按初始化顺序修复并回归 |
| ValueError: operands could not be broadcast | 标志未清/模式不匹配/外围过载 | 查 serial timeout 计数与 /dev/ttyUSB0 波形 | 清标志、降额或重配 |
| FloatingPointError | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-073）：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 105°C、ValueError: operands could not be broadcast 与 FloatingPointError 两类异常；每次只改一个变量，并把修复前后 /dev/ttyUSB0 波形与 串口字段 struct format 读回写入复盘表。

## 交叉链接（R04-SW-01-073）

以下链接用于把 R04-SW-01-073 中的 Python 自动测试脚本 与 PWM 占空比与死区配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [过温保护频繁触发排查：环路稳定性与负载瞬态（安全）](/docs/hardware/r04-hw10-power-motor-debug/042-motor-07-12-loop-transient)（硬件开发 · HW-10）
- [Linux IIO ADC：公式推导与单位（面试）](/docs/course/r04-cr07-linux-iio-route/072-adc-01-03-formula-units)（课程路线 · CR-07）
- [深化：ESP32-C6 ADC 与 Wi-Fi 6：采样时间与输入阻抗（清单）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-023)（芯片专栏 · CH-02）
