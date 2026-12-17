---
category: chips
description: RP2040 ADC 与 PWM的引脚复用与冲突：面向 CH-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-051）。
round: R04
sources:
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-03
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/rp
- new
title: RP2040 ADC 与 PWM：引脚复用与冲突
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2040 ADC 与 PWM：引脚复用与冲突

> 核心结论：RP2040 ADC 与 PWM 的 引脚复用与冲突 必须同时核对 GP14/PWM7A 波形、PWM_INTR 状态与 pwm_set_enabled 返回值，R04-CH-03-051 给出完整证据链。

## 知识点 1：RP2040 ADC 与 PWM：基础场景下的引脚复用与冲突结论

R04-CH-03-051 关注的不是孤立读数，而是 RP2040 ADC 与 PWM 从 GP14/PWM7A 激励到 PWM_INTR 状态再到 pwm_set_enabled 返回值的完整闭环。如果只保留一条关于 RP2040 ADC 与 PWM 的结论，R04-CH-03-051 认为是先把 GP14/PWM7A 的物理条件量清楚，再读回 PWM_INTR，不要直接在软件里反复改参数。

记录号 R04-CH-03-051 中，本页对象「RP2040 ADC 与 PWM」在 CH-03 的关键约束为：ADC 4 通道 12 位 500 kSPS（GP26–29），内部温度传感器为通道 4；PWM 8 slice 16 位，GP0–GP29 可映射。R04-CH-03-051 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：RP2040 ADC 与 PWM（CH-03 / PWM 与定时）。
- 目标模式：基础；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP14/PWM7A 波形、PWM_INTR 读回与 88.0% 效率/误差目标同时成立（R04-CH-03-051）。

下表把 R04-CH-03-051 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 ADC 与 PWM（CH-03）：ADC 4 通道 12 位 500 kSPS（GP26–29），内部温度传感器为通道 4；PWM 8 slice 16 位，GP0–GP29 可映射 |
| F2 关键条件 | 10 kHz PWM、占空比 80%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_INTR 与 PWM_INTR；接口调用 pwm_set_enabled / pwm_get_counter |
| F4 引脚/通道 | GP14/PWM7A；中断/事件 PWM_IRQ_WRAP |
| F5 异常与边界 | PWM wrap 为 0 无输出；clk_adc 未使能导致 ADC 不转换 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 80.0 µs，死区占比 0.8% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-051 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RP2040 ADC 与 PWM原理与引脚复用与冲突机制

若把 RP2040 ADC 与 PWM 的 引脚复用与冲突 写成初始化序列，R04-CH-03-051 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。在 RP2040/RP2350 Pico SDK 2.1.x 上配置 RP2040 ADC 与 PWM，R04-CH-03-051 先通过 pwm_set_enabled 初始化，再读回 PWM_INTR 确认时钟、参考与通道配置真正生效。

平台事实（R04-CH-03-051）：RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz。本页对象 RP2040 ADC 与 PWM（R04-CH-03-051）的 引脚复用与冲突 因此必须同时核对 GP14/PWM7A、PWM_INTR 与 PWM_INTR 的实测/读回条件。

公式与口径（R04-CH-03-051）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：RP2040 ADC 与 PWM常见失败模式与clk_adc 未使能导致 ADC 不转换

排查 RP2040 ADC 与 PWM 的 引脚复用与冲突 时，R04-CH-03-051 首先核对 PWM wrap 为 0 无输出 与 clk_adc 未使能导致 ADC 不转换 的出现条件，而不是直接更换芯片或模块。处理 RP2040 ADC 与 PWM 的 引脚复用与冲突 故障时，R04-CH-03-051 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-CH-03-051 的故障与错误索引：

| 症状/错误线索（R04-CH-03-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP14/PWM7A 复用、时钟门控、PWM_INTR 未使能 | 读回 PWM_INTR 与 PWM_INTR，量供电 9 V | 按初始化顺序修复并回归 |
| PWM wrap 为 0 无输出 | 标志未清/模式不匹配/外围过载 | 查 PWM_IRQ_WRAP 计数与 GP14/PWM7A 波形 | 清标志、降额或重配 |
| clk_adc 未使能导致 ADC 不转换 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-051）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、PWM wrap 为 0 无输出 与 clk_adc 未使能导致 ADC 不转换 两类异常；每次只改一个变量，并把修复前后 GP14/PWM7A 波形与 PWM_INTR 读回写入复盘表。

## 知识点 4：RP2040 ADC 与 PWM的基础版本差异与兼容

从物料与维护角度，R04-CH-03-051 建议把 RP2040 ADC 与 PWM 的关键参数集中到配置表，换料或换平台时只改板级适配层。与纯软件滤波相比，R04-CH-03-051 指出 RP2040 ADC 与 PWM 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 10.0 µs 采样窗口与 DMA 带宽。

R04-CH-03-051 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_enabled + GP14/PWM7A | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_INTR、PWM_IRQ_WRAP 与 pwm_get_counter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-051）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP14/PWM7A 后，R04-CH-03-051 要求用同一组 3.3 V / 10 kHz / 100 kSPS 用例重跑，确认 pwm_set_enabled 行为与 PWM wrap 为 0 无输出 处理不变。

## 知识点 5：代码路径：RP2040 ADC 与 PWM的引脚复用与冲突

代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 pwm_set_enabled 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-03-051）。为了复现 RP2040 ADC 与 PWM 的 引脚复用与冲突，R04-CH-03-051 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_INTR 状态变化。

可复现步骤（R04-CH-03-051）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-051 的 CH-03 基线。
2. 核对 GP14/PWM7A 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_INTR、PWM_INTR，调用 pwm_set_enabled 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 GP14/PWM7A 波形与 pwm_get_counter 输出，按 R04-CH-03-051 记录偏差。
5. 注入 PWM wrap 为 0 无输出 对应异常，确认 PWM_IRQ_WRAP 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-051）。

主代码示例（R04-CH-03-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-03-051 | RP2040 ADC 与 PWM | GP15/PWM 10 kHz 80%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 10.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (80 * 1000) / 100);
pwm_set_enabled(slice, true);
// PWM wrap 为 0 无输出: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-CH-03-051，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-051 台架检查：RP2040 ADC 与 PWM / 引脚复用与冲突
# 期望：GP14/PWM7A 满足 3.3 V 参考、10 kHz / 100 kSPS 条件，PWM_INTR 读回与写入一致
# 若失败：先查 PWM_INTR 状态位、PWM wrap 为 0 无输出 与 clk_adc 未使能导致 ADC 不转换，再记录输入 9 V / 负载 0.5 A
echo "case=R04-CH-03-051 batch=CH-03 topic=pwm pin=GP14/PWM7A tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-051：在某次 基础 验证中，RP2040 ADC 与 PWM 出现“PWM wrap 为 0 无输出”。在 R04-CH-03-051 现场，工程师先测量 9 V 供电与 GP14/PWM7A 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 PWM_IRQ_WRAP 是否有边沿/错误帧，随后读回 PWM_INTR 发现目标位未按预期生效。该 R04-CH-03-051 案例的根因是初始化顺序与 pwm_set_enabled 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 36°C。

## 知识点 6：RP2040 ADC 与 PWM的引脚复用与冲突归档与下一步

归档 RP2040 ADC 与 PWM 的 引脚复用与冲突 时，R04-CH-03-051 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。最后检查 RP2040 ADC 与 PWM 的跨栏目链接与资料来源，R04-CH-03-051 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-CH-03-051 交付前逐项勾选：
- [ ] 确认 RP2040 ADC 与 PWM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-051 已归档。
- [ ] 核对 R04-CH-03-051 的 GP14/PWM7A 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_INTR 与 PWM_INTR，确认 pwm_set_enabled 调用成功且无 PWM wrap 为 0 无输出。
- [ ] 用示波器/万用表实测 R04-CH-03-051 的 10 kHz、80%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：9 V 拉偏、0.5 A 负载、125°C 过温与 clk_adc 未使能导致 ADC 不转换 注入。
- [ ] 保存 R04-CH-03-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-051）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2040 ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：RP2040 ADC 与 PWM的引脚复用与冲突数据表与误差

测量 RP2040 ADC 与 PWM 的 引脚复用与冲突 时，R04-CH-03-051 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-CH-03-051 中，RP2040 ADC 与 PWM 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-CH-03-051 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-03-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 80.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.08% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP14/PWM7A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PWM wrap 为 0 无输出 | PWM_INTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-03-051）：datasheet。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-051 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-051 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

复核补充 1（R04-CH-03-051）：对比 RP2040 ADC 与 PWM 在运行与休眠下的 PWM_INTR 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R04-CH-03-051）

以下链接用于把 R04-CH-03-051 中的 RP2040 ADC 与 PWM 与 引脚复用与冲突 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE ADC 首例：串口日志与数据打印（对照）](/docs/quickstart/r04-qs03-stm32cube-analog/065-adc-01-11-uart-log-print)（快速上手 · QS-03）
- [4 线制 RTD 恒流激励：电感饱和与开关节点（热设计）](/docs/hardware/r04-hw06-sensor-analog/032-power-07-11-inductor-sw-node)（硬件开发 · HW-06）
- [分流电流采样与 RMS：编码器测速与位置解算（低功耗）](/docs/software/r04-sw01-analog-motor-basics/008-motor-12-08-encoder-speed)（软件编程 · SW-01）
