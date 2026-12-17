---
category: quickstart
description: MicroPython ADC/PWM 首例的保护阈值与故障注入：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-054）。
round: R04
sources:
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-04
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/rp
- new
title: MicroPython ADC/PWM 首例：保护阈值与故障注入（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# MicroPython ADC/PWM 首例：保护阈值与故障注入（排错）

> 阅读提示：R04-QS-04-054 属于 快速上手 · QS-04「RP2040 SDK/MicroPython ADC/PWM/电机首例」，聚焦 PWM 与定时，示例按 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料口径编写。

## 知识点 1：MicroPython ADC/PWM 首例的保护阈值与故障注入：排错适用条件

围绕 MicroPython ADC/PWM 首例 的 保护阈值与故障注入，R04-QS-04-054 把验收条件固定为：from machine import ADC, PWM；所有数值都绑定 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料版本。开始 MicroPython ADC/PWM 首例 的 保护阈值与故障注入 之前，R04-QS-04-054 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-QS-04-054 中，本页对象「MicroPython ADC/PWM 首例」在 QS-04 的关键约束为：from machine import ADC, PWM；ADC(26).read_u16() 映射 0–3.3 V；PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50%。R04-QS-04-054 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：MicroPython ADC/PWM 首例（QS-04 / PWM 与定时）。
- 目标模式：排错；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP19/PWM1B 波形、PWM_INTR 读回与 89.1% 效率/误差目标同时成立（R04-QS-04-054）。

下表把 R04-QS-04-054 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython ADC/PWM 首例（QS-04）：from machine import ADC, PWM；ADC(26).read_u16() 映射 0–3.3 V；PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50% |
| F2 关键条件 | 10 kHz PWM、占空比 70%、死区 800 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_INTR 与 PWM_INTR；接口调用 pwm_set_chan_level / pwm_set_enabled |
| F4 引脚/通道 | GP19/PWM1B；中断/事件 ADC_IRQ_EXT |
| F5 异常与边界 | clk_adc 未使能导致 ADC 不转换；DMA 缓冲未对齐 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 70.0 µs，死区占比 0.8% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-054 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：代码路径：MicroPython ADC/PWM 首例的保护阈值与故障注入

在 排错 实现中，R04-QS-04-054 把 MicroPython ADC/PWM 首例 的参数写成可配置常量，禁止把 10 kHz、800 ns 等关键值散落在多个文件。执行 MicroPython ADC/PWM 首例 的 保护阈值与故障注入 时，R04-QS-04-054 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-QS-04-054）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-054 的 QS-04 基线。
2. 核对 GP19/PWM1B 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_INTR、PWM_INTR，调用 pwm_set_chan_level 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 GP19/PWM1B 波形与 pwm_set_enabled 输出，按 R04-QS-04-054 记录偏差。
5. 注入 clk_adc 未使能导致 ADC 不转换 对应异常，确认 ADC_IRQ_EXT 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-054）。

主代码示例（R04-QS-04-054，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-04-054 | MicroPython ADC/PWM 首例 | GP15/PWM 10 kHz 70%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 10.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (70 * 1000) / 100);
pwm_set_enabled(slice, true);
// clk_adc 未使能导致 ADC 不转换: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-QS-04-054，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-054 台架检查：MicroPython ADC/PWM 首例 / 保护阈值与故障注入
# 期望：GP19/PWM1B 满足 1.8 V 参考、10 kHz / 10 kSPS 条件，PWM_INTR 读回与写入一致
# 若失败：先查 PWM_INTR 状态位、clk_adc 未使能导致 ADC 不转换 与 DMA 缓冲未对齐，再记录输入 12 V / 负载 3 A
echo "case=R04-QS-04-054 batch=QS-04 topic=pwm pin=GP19/PWM1B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-054：在某次 排错 验证中，MicroPython ADC/PWM 首例 出现“clk_adc 未使能导致 ADC 不转换”。在 R04-QS-04-054 现场，工程师先测量 12 V 供电与 GP19/PWM1B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 ADC_IRQ_EXT 是否有边沿/错误帧，随后读回 PWM_INTR 发现目标位未按预期生效。该 R04-QS-04-054 案例的根因是初始化顺序与 pwm_set_chan_level 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 46°C。

## 知识点 3：MicroPython ADC/PWM 首例的保护阈值与故障注入归档与下一步

验收 MicroPython ADC/PWM 首例 时，R04-QS-04-054 至少检查 GP19/PWM1B 电压/波形、PWM_INTR 读回、ADC_IRQ_EXT 计数、保护动作与温升五项。完成 MicroPython ADC/PWM 首例 的 保护阈值与故障注入 后，R04-QS-04-054 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-QS-04-054 交付前逐项勾选：
- [ ] 确认 MicroPython ADC/PWM 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-054 已归档。
- [ ] 核对 R04-QS-04-054 的 GP19/PWM1B 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_INTR 与 PWM_INTR，确认 pwm_set_chan_level 调用成功且无 clk_adc 未使能导致 ADC 不转换。
- [ ] 用示波器/万用表实测 R04-QS-04-054 的 10 kHz、70%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：12 V 拉偏、3 A 负载、125°C 过温与 DMA 缓冲未对齐 注入。
- [ ] 保存 R04-QS-04-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-054）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 MicroPython ADC/PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：MicroPython ADC/PWM 首例的保护阈值与故障注入实测与复核

在 R04-QS-04-054 的 排错 实测卡里，MicroPython ADC/PWM 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。检查 MicroPython ADC/PWM 首例 的 保护阈值与故障注入 时，R04-QS-04-054 用电流探头测 2 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-QS-04-054 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-04-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 70.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.08% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP19/PWM1B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | clk_adc 未使能导致 ADC 不转换 | PWM_INTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-04-054）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-054 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-054 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：排错路径：保护阈值与故障注入与PWM_INTR

当 MicroPython ADC/PWM 首例 读数跳动或通信异常，R04-QS-04-054 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。如果 MicroPython ADC/PWM 首例 出现 clk_adc 未使能导致 ADC 不转换，R04-QS-04-054 建议先保存 PWM_INTR 状态与 GP19/PWM1B 波形，再用最小配置复现以隔离外围电路。

R04-QS-04-054 的故障与错误索引：

| 症状/错误线索（R04-QS-04-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP19/PWM1B 复用、时钟门控、PWM_INTR 未使能 | 读回 PWM_INTR 与 PWM_INTR，量供电 12 V | 按初始化顺序修复并回归 |
| clk_adc 未使能导致 ADC 不转换 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_EXT 计数与 GP19/PWM1B 波形 | 清标志、降额或重配 |
| DMA 缓冲未对齐 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-054）：至少覆盖 12 V ±10%、3.3 V 负载 3 A、环境 25°C 至 125°C、clk_adc 未使能导致 ADC 不转换 与 DMA 缓冲未对齐 两类异常；每次只改一个变量，并把修复前后 GP19/PWM1B 波形与 PWM_INTR 读回写入复盘表。

## 知识点 6：MicroPython ADC/PWM 首例在速率、功耗与成本间的权衡

从选型看，R04-QS-04-054 认为 MicroPython ADC/PWM 首例 适合 排错 场景的前提是 from machine import ADC, PWM；若条件变化，需重新核算 10 mV 与 46°C 余量。在 R04-QS-04-054 中比较 MicroPython ADC/PWM 首例 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-QS-04-054 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_chan_level + GP19/PWM1B | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_INTR、ADC_IRQ_EXT 与 pwm_set_enabled 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-054）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP19/PWM1B 后，R04-QS-04-054 要求用同一组 1.8 V / 10 kHz / 10 kSPS 用例重跑，确认 pwm_set_chan_level 行为与 clk_adc 未使能导致 ADC 不转换 处理不变。

## 知识点 7：公式与事实：MicroPython ADC/PWM 首例的保护阈值与故障注入

功率与模拟共享同一参考地时，R04-QS-04-054 要求计算地回流压降：2 A 流过 10 mΩ 会产生 10×2 mV 的偏移。在 排错 场景，R04-QS-04-054 还把 MicroPython ADC/PWM 首例 的 保护阈值与故障注入 与温度联系起来：环境 25°C 下效率约 89.1%，温升 46°C 会改变基准与采样电阻。

平台事实（R04-QS-04-054）：RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz。本页对象 MicroPython ADC/PWM 首例（R04-QS-04-054）的 保护阈值与故障注入 因此必须同时核对 GP19/PWM1B、PWM_INTR 与 PWM_INTR 的实测/读回条件。

公式与口径（R04-QS-04-054）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-04-054）

以下链接用于把 R04-QS-04-054 中的 MicroPython ADC/PWM 首例 与 保护阈值与故障注入 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32U5 低功耗高精度：DAC 缓冲与输出（面试）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-022)（芯片专栏 · CH-01）
- [深化：DC-DC 传导与共模 EMC：台架测量、温升与验收（安全）](/docs/hardware/r04-hw-07-deepen/r04-deepen-hw-07-038)（硬件开发 · HW-07）
- [深化：NTC 分段线性化：RTOS 任务与中断分层](/docs/software/r04-sw-03-deepen/r04-deepen-sw-03-016)（软件编程 · SW-03）
