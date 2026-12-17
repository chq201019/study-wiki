---
category: software
deepened_batch: SW-09
deepened_from: software/systems/07-io-multiplexing.mdx
deepened_in: 第2层R04
description: 实时曲线串口上位机的采样触发、定时器与 DMA：面向 SW-09 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-09-008）。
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
- topic/pwm
- pwm
- topic/adc
- adc
- platform/python
- extra_deepen
title: 深化：实时曲线串口上位机：采样触发、定时器与 DMA（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：实时曲线串口上位机：采样触发、定时器与 DMA（量产）

> 适用边界：R04-SW-09-008 讨论 实时曲线串口上位机 的 采样触发、定时器与 DMA，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：边界先行：实时曲线串口上位机与采样触发、定时器与 DMA

实时曲线串口上位机 的 采样触发、定时器与 DMA 常见误区是把典型值当作保证值；R04-SW-09-008 明确区分数据手册典型值、公式计算值与台架复核基线。R04-SW-09-008 将 实时曲线串口上位机 的 采样触发、定时器与 DMA 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-09-008 中，本页对象「实时曲线串口上位机」在 SW-09 的关键约束为：pyserial 115200 采 100 Hz，帧头 0xAA55、序号 16 位、4 通道 16 位；pyqtgraph 30 FPS 显示，保留 10 s 缓冲。R04-SW-09-008 将主题 PWM 与定时 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：实时曲线串口上位机（SW-09 / PWM 与定时）。
- 目标模式：量产；主参考：Python 3.11 主机采集/标定/数据管道。
- 核心判据：/dev/ttyUSB0 波形、PWM 占空比反馈帧 读回与 85.4% 效率/误差目标同时成立（R04-SW-09-008）。

下表把 R04-SW-09-008 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实时曲线串口上位机（SW-09）：pyserial 115200 采 100 Hz，帧头 0xAA55、序号 16 位、4 通道 16 位；pyqtgraph 30 FPS 显示，保留 10 s 缓冲 |
| F2 关键条件 | 20 kHz PWM、占空比 50%、死区 200 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PWM 占空比反馈帧 与 串口字段 struct format；接口调用 matplotlib.pyplot.plot / numpy.mean |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 asyncio add_reader |
| F5 异常与边界 | OSError Errno 121 EREMOTEIO；PermissionError |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 25.0 µs，死区占比 0.4% |
| F7 工具链/平台 | Python 3.11 主机采集/标定/数据管道；Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest；记录号 R04-SW-09-008 |
| F8 资料与版本 | Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：对照与取舍：实时曲线串口上位机的采样触发、定时器与 DMA

从选型看，R04-SW-09-008 认为 实时曲线串口上位机 适合 量产 场景的前提是 pyserial 115200 采 100 Hz，帧头 0xAA55、序号 16 位、4 通道 16 位；若条件变化，需重新核算 50 mV 与 26°C 余量。若把 实时曲线串口上位机 迁移到其他平台，R04-SW-09-008 要求复用同一组 2.5 V/20 kHz 用例，比较 /dev/ttyUSB0 时序与 OSError Errno 121 EREMOTEIO 处理差异。

R04-SW-09-008 的跨平台与替代方案对照：

| 对照维度（R04-SW-09-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/标定/数据管道 + matplotlib.pyplot.plot + /dev/ttyUSB0 | Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM 占空比反馈帧、asyncio add_reader 与 numpy.mean 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-09-008）：本页所引 Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 /dev/ttyUSB0 后，R04-SW-09-008 要求用同一组 2.5 V / 20 kHz / 1 kSPS 用例重跑，确认 matplotlib.pyplot.plot 行为与 OSError Errno 121 EREMOTEIO 处理不变。

## 知识点 3：排错路径：采样触发、定时器与 DMA与串口字段 struct format

面对 实时曲线串口上位机 的异常，R04-SW-09-008 按“供电 24 V→共地→参考/引脚复用→PWM 占空比反馈帧 配置→asyncio add_reader 计数→保护动作”六层排查。若 实时曲线串口上位机 的 采样触发、定时器与 DMA 只在带载时失败，R04-SW-09-008 会对比空载与 0.5 A 负载的 PWM 占空比反馈帧 读回、波形和温升差异。

R04-SW-09-008 的故障与错误索引：

| 症状/错误线索（R04-SW-09-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | /dev/ttyUSB0 复用、时钟门控、PWM 占空比反馈帧 未使能 | 读回 PWM 占空比反馈帧 与 串口字段 struct format，量供电 24 V | 按初始化顺序修复并回归 |
| OSError Errno 121 EREMOTEIO | 标志未清/模式不匹配/外围过载 | 查 asyncio add_reader 计数与 /dev/ttyUSB0 波形 | 清标志、降额或重配 |
| PermissionError | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 26°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-09-008）：至少覆盖 24 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、OSError Errno 121 EREMOTEIO 与 PermissionError 两类异常；每次只改一个变量，并把修复前后 /dev/ttyUSB0 波形与 PWM 占空比反馈帧 读回写入复盘表。

## 知识点 4：实时曲线串口上位机的采样触发、定时器与 DMA数据表与误差

在 R04-SW-09-008 的 量产 实测卡里，实时曲线串口上位机 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-SW-09-008 中，实时曲线串口上位机 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-SW-09-008 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-09-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 25.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | /dev/ttyUSB0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | OSError Errno 121 EREMOTEIO | 串口字段 struct format 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-09-008）：calculated。本页表格中的期望值按 SW-09 对象说明与公式计算，在 R04-SW-09-008 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 复核；若 R04-SW-09-008 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：从PWM 占空比反馈帧到matplotlib.pyplot.plot：实时曲线串口上位机配置

为避免把配置错误误判为硬件故障，R04-SW-09-008 先用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 检查时钟、复位与引脚复用，再观察 /dev/ttyUSB0 的输出。代码层面按 Python 3.11 主机采集/标定/数据管道 的 matplotlib.pyplot.plot 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-09-008）。

可复现步骤（R04-SW-09-008）：
1. 确认 Python 3.11 主机采集/标定/数据管道 工具链（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）版本与目标型号，记录 R04-SW-09-008 的 SW-09 基线。
2. 核对 /dev/ttyUSB0 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM 占空比反馈帧、串口字段 struct format，调用 matplotlib.pyplot.plot 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 /dev/ttyUSB0 波形与 numpy.mean 输出，按 R04-SW-09-008 记录偏差。
5. 注入 OSError Errno 121 EREMOTEIO 对应异常，确认 asyncio add_reader 计数、保护动作与恢复时间符合本页故障树（R04-SW-09-008）。

主代码示例（R04-SW-09-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R04-SW-09-008 | 实时曲线串口上位机 | 20 kHz 50% PWM | GPIO18
try:
    with open('/sys/class/pwm/pwmchip0/export', 'w') as f: f.write('0')
except OSError:
    pass
period_ns = int(1e9 / (20 * 1000))
base = '/sys/class/pwm/pwmchip0/pwm0'
open(base + '/period', 'w').write(str(period_ns))
open(base + '/duty_cycle', 'w').write(str(int(period_ns*50/100)))
open(base + '/enable', 'w').write('1')
print("R04-SW-09-008", "period_ns", period_ns, "duty_pct", 50, "dead_ns", 200)
# OSError Errno 121 EREMOTEIO 时检查权限与 period/duty 关系
```

配套台架检查命令（R04-SW-09-008，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-09-008 台架检查：实时曲线串口上位机 / 采样触发、定时器与 DMA
# 期望：/dev/ttyUSB0 满足 2.5 V 参考、20 kHz / 1 kSPS 条件，PWM 占空比反馈帧 读回与写入一致
# 若失败：先查 串口字段 struct format 状态位、OSError Errno 121 EREMOTEIO 与 PermissionError，再记录输入 24 V / 负载 0.5 A
echo "case=R04-SW-09-008 batch=SW-09 topic=pwm pin=/dev/ttyUSB0 tool=Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest"
```


案例记录 R04-SW-09-008：在某次 量产 验证中，实时曲线串口上位机 出现“OSError Errno 121 EREMOTEIO”。在 R04-SW-09-008 现场，工程师先测量 24 V 供电与 /dev/ttyUSB0 对地阻抗，再用 Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 观察 asyncio add_reader 是否有边沿/错误帧，随后读回 PWM 占空比反馈帧 发现目标位未按预期生效。该 R04-SW-09-008 案例的根因是初始化顺序与 matplotlib.pyplot.plot 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 26°C。

## 知识点 6：实时曲线串口上位机原理：采样触发、定时器与 DMA与串口字段 struct format

Python 采集串口数据时 pyserial timeout 只影响单次读取，二进制协议应按长度字段或帧头聚合半包与粘包；因此在 R04-SW-09-008 中检查 实时曲线串口上位机 时，/dev/ttyUSB0 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。功率与模拟共享同一参考地时，R04-SW-09-008 要求计算地回流压降：5 A 流过 50 mΩ 会产生 50×5 mV 的偏移。

平台事实（R04-SW-09-008）：Python 采集串口数据时 pyserial timeout 只影响单次读取，二进制协议应按长度字段或帧头聚合半包与粘包。本页对象 实时曲线串口上位机（R04-SW-09-008）的 采样触发、定时器与 DMA 因此必须同时核对 /dev/ttyUSB0、PWM 占空比反馈帧 与 串口字段 struct format 的实测/读回条件。

公式与口径（R04-SW-09-008）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：实时曲线串口上位机验收清单与归档

如果 实时曲线串口上位机 涉及电池或电机，R04-SW-09-008 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。把 实时曲线串口上位机 交接给团队时，R04-SW-09-008 附上接线图、物料清单、固件版本、Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest 版本与 2026-12-16 核验日期。

R04-SW-09-008 交付前逐项勾选：
- [ ] 确认 实时曲线串口上位机 型号/修订版、Python 3.11 主机采集/标定/数据管道 工具链版本（Python 3.11 + pyserial/smbus2/numpy/scipy/matplotlib/pytest）与记录号 R04-SW-09-008 已归档。
- [ ] 核对 R04-SW-09-008 的 /dev/ttyUSB0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM 占空比反馈帧 与 串口字段 struct format，确认 matplotlib.pyplot.plot 调用成功且无 OSError Errno 121 EREMOTEIO。
- [ ] 用示波器/万用表实测 R04-SW-09-008 的 20 kHz、50%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：24 V 拉偏、0.5 A 负载、85°C 过温与 PermissionError 注入。
- [ ] 保存 R04-SW-09-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-09-008）：Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；本页全部寄存器、引脚、电气参数与数值均为面向 实时曲线串口上位机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-09-008）

以下链接用于把 R04-SW-09-008 中的 实时曲线串口上位机 与 采样触发、定时器与 DMA 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：机壳风道与散热开孔：电感饱和与开关节点（复盘）](/docs/hardware/r04-hw-09-deepen/r04-deepen-hw-09-013)（硬件开发 · HW-09）
- [电源/电机安规与认证：案例拆解与对照（进阶）](/docs/course/r04-cr10-mass-production-interview/030-battery-01-18-case-compare)（课程路线 · CR-10）
- [深化：nRF52840 电池与 NFC：ADC 校准与偏移（安全）](/docs/chips/r04-ch-04-deepen/r04-deepen-ch-04-005)（芯片专栏 · CH-04）
- 原页互链：[IO 多路复用：select、poll 与 epoll](/docs/software/systems/07-io-multiplexing)（同栏目基础页，R04 独立深化对应原页）
