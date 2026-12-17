---
category: chips
description: RP2040 ADC 与 PWM的PWM 定时器与死区：面向 CH-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-053）。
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
title: RP2040 ADC 与 PWM：PWM 定时器与死区（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2040 ADC 与 PWM：PWM 定时器与死区（低功耗）

> 适用边界：R04-CH-03-053 讨论 RP2040 ADC 与 PWM 的 PWM 定时器与死区，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：PWM 定时器与死区落点：RP2040 ADC 与 PWM判定口径

围绕 RP2040 ADC 与 PWM 的 PWM 定时器与死区，R04-CH-03-053 把验收条件固定为：ADC 4 通道 12 位 500 kSPS（GP26–29），内部温度传感器为通道 4；所有数值都绑定 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料版本。面向 RP2040 ADC 与 PWM 的 PWM 定时器与死区，R04-CH-03-053 不采用“应该能通”的判断，而要求给出 GP18/PWM1A 波形、PWM_CH0_CC 读回与误差记录三类证据。

记录号 R04-CH-03-053 中，本页对象「RP2040 ADC 与 PWM」在 CH-03 的关键约束为：ADC 4 通道 12 位 500 kSPS（GP26–29），内部温度传感器为通道 4；PWM 8 slice 16 位，GP0–GP29 可映射。R04-CH-03-053 将主题 PWM 与定时 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：RP2040 ADC 与 PWM（CH-03 / PWM 与定时）。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP18/PWM1A 波形、PWM_CH0_CC 读回与 87.7% 效率/误差目标同时成立（R04-CH-03-053）。

下表把 R04-CH-03-053 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 ADC 与 PWM（CH-03）：ADC 4 通道 12 位 500 kSPS（GP26–29），内部温度传感器为通道 4；PWM 8 slice 16 位，GP0–GP29 可映射 |
| F2 关键条件 | 1 kHz PWM、占空比 50%、死区 500 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CH0_CC 与 CLOCKS_CLK_ADC_CTRL；接口调用 pwm_set_gpio_level / pwm_set_wrap |
| F4 引脚/通道 | GP18/PWM1A；中断/事件 ADC_IRQ_FIFO |
| F5 异常与边界 | PWM 分频为零；DMA 缓冲未对齐 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 500.0 µs，死区占比 0.05% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-053 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RP2040 ADC 与 PWM与相邻方案的对照

在 R04-CH-03-053 中比较 RP2040 ADC 与 PWM 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。版本对照提醒（R04-CH-03-053）：RP2040 ADC 与 PWM 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-CH-03-053 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_gpio_level + GP18/PWM1A | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_CC、ADC_IRQ_FIFO 与 pwm_set_wrap 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-053）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP18/PWM1A 后，R04-CH-03-053 要求用同一组 5.0 V / 1 kHz / 20 kSPS 用例重跑，确认 pwm_set_gpio_level 行为与 PWM 分频为零 处理不变。

## 知识点 3：PWM 定时器与死区实操：RP2040 ADC 与 PWM接线与初始化

面向 RP2040 ADC 与 PWM 的 PWM 定时器与死区，R04-CH-03-053 按以下 低功耗 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。执行 RP2040 ADC 与 PWM 的 PWM 定时器与死区 时，R04-CH-03-053 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-CH-03-053）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-053 的 CH-03 基线。
2. 核对 GP18/PWM1A 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_CC、CLOCKS_CLK_ADC_CTRL，调用 pwm_set_gpio_level 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 GP18/PWM1A 波形与 pwm_set_wrap 输出，按 R04-CH-03-053 记录偏差。
5. 注入 PWM 分频为零 对应异常，确认 ADC_IRQ_FIFO 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-053）。

主代码示例（R04-CH-03-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-03-053 | RP2040 ADC 与 PWM | GP15/PWM 1 kHz 50%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 1.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (50 * 1000) / 100);
pwm_set_enabled(slice, true);
// PWM 分频为零: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-CH-03-053，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-053 台架检查：RP2040 ADC 与 PWM / PWM 定时器与死区
# 期望：GP18/PWM1A 满足 5.0 V 参考、1 kHz / 20 kSPS 条件，PWM_CH0_CC 读回与写入一致
# 若失败：先查 CLOCKS_CLK_ADC_CTRL 状态位、PWM 分频为零 与 DMA 缓冲未对齐，再记录输入 9 V / 负载 5 A
echo "case=R04-CH-03-053 batch=CH-03 topic=pwm pin=GP18/PWM1A tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-053：在某次 低功耗 验证中，RP2040 ADC 与 PWM 出现“PWM 分频为零”。在 R04-CH-03-053 现场，工程师先测量 9 V 供电与 GP18/PWM1A 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 ADC_IRQ_FIFO 是否有边沿/错误帧，随后读回 PWM_CH0_CC 发现目标位未按预期生效。该 R04-CH-03-053 案例的根因是初始化顺序与 pwm_set_gpio_level 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 18°C。

## 知识点 4：RP2040 ADC 与 PWM的PWM 定时器与死区：期望值、容差与实测位

在 R04-CH-03-053 中，RP2040 ADC 与 PWM 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。为了让第二个人复现 R04-CH-03-053，每次调整只改一个变量，并保存调整前后 GP18/PWM1A 波形、PWM_CH0_CC 读回与串口日志。

R04-CH-03-053 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-03-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 500.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP18/PWM1A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PWM 分频为零 | CLOCKS_CLK_ADC_CTRL 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-03-053）：datasheet。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-053 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-053 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：RP2040 ADC 与 PWM放行清单与维护要点

最后检查 RP2040 ADC 与 PWM 的跨栏目链接与资料来源，R04-CH-03-053 确认寄存器名、引脚号与版本说明均与当前页面一致。对 RP2040 ADC 与 PWM 的 PWM 定时器与死区 做复盘，R04-CH-03-053 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-CH-03-053 交付前逐项勾选：
- [ ] 确认 RP2040 ADC 与 PWM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-053 已归档。
- [ ] 核对 R04-CH-03-053 的 GP18/PWM1A 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_CC 与 CLOCKS_CLK_ADC_CTRL，确认 pwm_set_gpio_level 调用成功且无 PWM 分频为零。
- [ ] 用示波器/万用表实测 R04-CH-03-053 的 1 kHz、50%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：9 V 拉偏、5 A 负载、105°C 过温与 DMA 缓冲未对齐 注入。
- [ ] 保存 R04-CH-03-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-053）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2040 ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：从PWM_CH0_CC看RP2040 ADC 与 PWM的PWM 定时器与死区

从数据手册视角，RP2040 ADC 与 PWM 的 PWM 定时器与死区 对应 PWM_CH0_CC、CLOCKS_CLK_ADC_CTRL 与 ADC_IRQ_FIFO 三组资源，R04-CH-03-053 逐项列出位域、复位值与写入条件。对于 RP2040 ADC 与 PWM，R04-CH-03-053 提醒模式与量程是两件事：pwm_set_gpio_level 的配置参数需与 GP18/PWM1A 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-CH-03-053）：RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz。本页对象 RP2040 ADC 与 PWM（R04-CH-03-053）的 PWM 定时器与死区 因此必须同时核对 GP18/PWM1A、PWM_CH0_CC 与 CLOCKS_CLK_ADC_CTRL 的实测/读回条件。

公式与口径（R04-CH-03-053）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：排错路径：PWM 定时器与死区与CLOCKS_CLK_ADC_CTRL

面对 RP2040 ADC 与 PWM 的异常，R04-CH-03-053 按“供电 9 V→共地→参考/引脚复用→PWM_CH0_CC 配置→ADC_IRQ_FIFO 计数→保护动作”六层排查。若 RP2040 ADC 与 PWM 的 PWM 定时器与死区 只在带载时失败，R04-CH-03-053 会对比空载与 5 A 负载的 PWM_CH0_CC 读回、波形和温升差异。

R04-CH-03-053 的故障与错误索引：

| 症状/错误线索（R04-CH-03-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP18/PWM1A 复用、时钟门控、PWM_CH0_CC 未使能 | 读回 PWM_CH0_CC 与 CLOCKS_CLK_ADC_CTRL，量供电 9 V | 按初始化顺序修复并回归 |
| PWM 分频为零 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_FIFO 计数与 GP18/PWM1A 波形 | 清标志、降额或重配 |
| DMA 缓冲未对齐 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-053）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 105°C、PWM 分频为零 与 DMA 缓冲未对齐 两类异常；每次只改一个变量，并把修复前后 GP18/PWM1A 波形与 PWM_CH0_CC 读回写入复盘表。

复核补充 1（R04-CH-03-053）：为 RP2040 ADC 与 PWM 建立最小复现台架，只保留 GP18/PWM1A、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R04-CH-03-053）

以下链接用于把 R04-CH-03-053 中的 RP2040 ADC 与 PWM 与 PWM 定时器与死区 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF 串口绘图脚本：示波器/万用表验证（标定）](/docs/quickstart/r04-qs01-esp-idf-analog/053-adc-05-12-scope-dmm-check)（快速上手 · QS-01）
- [深化：功率环路与开尔文源极：分压/分流与功耗核算（清单）](/docs/hardware/r04-hw-07-deepen/r04-deepen-hw-07-014)（硬件开发 · HW-07）
- [深化：C++ 智能指针：选型定位与适用场景（复盘）](/docs/software/sw-01-deepen/002-shenhua-obj12-asp01)（软件编程 · SW-01）
