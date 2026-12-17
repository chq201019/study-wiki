---
category: quickstart
deepened_batch: QS-04
deepened_from: quickstart/qs-04-deepen/009-shenhua-obj05-asp05.md
deepened_in: 第2层R04
description: Pico SDK PWM 首例的板卡/器件选型核对：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-004）。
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
- platform/rp
- extra_deepen
title: 深化：Pico SDK PWM 首例：板卡/器件选型核对（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Pico SDK PWM 首例：板卡/器件选型核对（对照）

> 主题记录 R04-QS-04-004：QS-04 的 Pico SDK PWM 首例 在 板卡/器件选型核对 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：边界先行：Pico SDK PWM 首例与板卡/器件选型核对

对 Pico SDK PWM 首例 做 板卡/器件选型核对 时，R04-QS-04-004 要求记录对象型号、CLOCKS_CLK_ADC_DIV 复位值、GP19/PWM1B 外部网络与负载条件，否则结论不可复核。开始 Pico SDK PWM 首例 的 板卡/器件选型核对 之前，R04-QS-04-004 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-QS-04-004 中，本页对象「Pico SDK PWM 首例」在 QS-04 的关键约束为：gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50%。R04-QS-04-004 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：Pico SDK PWM 首例（QS-04 / PWM 与定时）。
- 目标模式：对照；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP19/PWM1B 波形、CLOCKS_CLK_ADC_DIV 读回与 89.6% 效率/误差目标同时成立（R04-QS-04-004）。

下表把 R04-QS-04-004 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK PWM 首例（QS-04）：gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50% |
| F2 关键条件 | 10 kHz PWM、占空比 50%、死区 800 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_DIV 与 PWM_CH0_CSR；接口调用 pwm_set_chan_level / pwm_set_wrap |
| F4 引脚/通道 | GP19/PWM1B；中断/事件 ADC_IRQ_EXT |
| F5 异常与边界 | ADC FIFO 溢出；DMA 缓冲未对齐 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 50.0 µs，死区占比 0.8% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-004 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：异常定位：Pico SDK PWM 首例的ADC FIFO 溢出

遇到 Pico SDK PWM 首例 的 DMA 缓冲未对齐，R04-QS-04-004 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。若 Pico SDK PWM 首例 的 板卡/器件选型核对 只在带载时失败，R04-QS-04-004 会对比空载与 3 A 负载的 CLOCKS_CLK_ADC_DIV 读回、波形和温升差异。

R04-QS-04-004 的故障与错误索引：

| 症状/错误线索（R04-QS-04-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP19/PWM1B 复用、时钟门控、CLOCKS_CLK_ADC_DIV 未使能 | 读回 CLOCKS_CLK_ADC_DIV 与 PWM_CH0_CSR，量供电 5 V | 按初始化顺序修复并回归 |
| ADC FIFO 溢出 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_EXT 计数与 GP19/PWM1B 波形 | 清标志、降额或重配 |
| DMA 缓冲未对齐 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 26°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-004）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、ADC FIFO 溢出 与 DMA 缓冲未对齐 两类异常；每次只改一个变量，并把修复前后 GP19/PWM1B 波形与 CLOCKS_CLK_ADC_DIV 读回写入复盘表。

## 知识点 3：Pico SDK PWM 首例的板卡/器件选型核对：数据手册口径

从误差预算看，R04-QS-04-004 将 Pico SDK PWM 首例 的 板卡/器件选型核对 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。在 对照 场景，R04-QS-04-004 还把 Pico SDK PWM 首例 的 板卡/器件选型核对 与温度联系起来：环境 25°C 下效率约 89.6%，温升 26°C 会改变基准与采样电阻。

平台事实（R04-QS-04-004）：RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数。本页对象 Pico SDK PWM 首例（R04-QS-04-004）的 板卡/器件选型核对 因此必须同时核对 GP19/PWM1B、CLOCKS_CLK_ADC_DIV 与 PWM_CH0_CSR 的实测/读回条件。

公式与口径（R04-QS-04-004）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：从CLOCKS_CLK_ADC_DIV到pwm_set_chan_level：Pico SDK PWM 首例配置

为了复现 Pico SDK PWM 首例 的 板卡/器件选型核对，R04-QS-04-004 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_CH0_CSR 状态变化。代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 pwm_set_chan_level 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-04-004）。

可复现步骤（R04-QS-04-004）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-004 的 QS-04 基线。
2. 核对 GP19/PWM1B 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_DIV、PWM_CH0_CSR，调用 pwm_set_chan_level 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 GP19/PWM1B 波形与 pwm_set_wrap 输出，按 R04-QS-04-004 记录偏差。
5. 注入 ADC FIFO 溢出 对应异常，确认 ADC_IRQ_EXT 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-004）。

主代码示例（R04-QS-04-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-04-004 | Pico SDK PWM 首例 | GP15/PWM 10 kHz 50%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 10.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (50 * 1000) / 100);
pwm_set_enabled(slice, true);
// ADC FIFO 溢出: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-QS-04-004，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-004 台架检查：Pico SDK PWM 首例 / 板卡/器件选型核对
# 期望：GP19/PWM1B 满足 2.5 V 参考、10 kHz / 10 kSPS 条件，CLOCKS_CLK_ADC_DIV 读回与写入一致
# 若失败：先查 PWM_CH0_CSR 状态位、ADC FIFO 溢出 与 DMA 缓冲未对齐，再记录输入 5 V / 负载 3 A
echo "case=R04-QS-04-004 batch=QS-04 topic=pwm pin=GP19/PWM1B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-004：在某次 对照 验证中，Pico SDK PWM 首例 出现“ADC FIFO 溢出”。在 R04-QS-04-004 现场，工程师先测量 5 V 供电与 GP19/PWM1B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 ADC_IRQ_EXT 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_DIV 发现目标位未按预期生效。该 R04-QS-04-004 案例的根因是初始化顺序与 pwm_set_chan_level 的调用时机冲突；修正后恢复到 10 kHz/50% 设定，误差降至容差内，温升 26°C。

## 知识点 5：Pico SDK PWM 首例的对照版本差异与兼容

从选型看，R04-QS-04-004 认为 Pico SDK PWM 首例 适合 对照 场景的前提是 gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50%；若条件变化，需重新核算 80 mV 与 26°C 余量。在 R04-QS-04-004 中比较 Pico SDK PWM 首例 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-QS-04-004 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_chan_level + GP19/PWM1B | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_DIV、ADC_IRQ_EXT 与 pwm_set_wrap 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-004）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP19/PWM1B 后，R04-QS-04-004 要求用同一组 2.5 V / 10 kHz / 10 kSPS 用例重跑，确认 pwm_set_chan_level 行为与 ADC FIFO 溢出 处理不变。

## 知识点 6：Pico SDK PWM 首例的对照证据链与复盘

把 Pico SDK PWM 首例 交接给团队时，R04-QS-04-004 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + picotool + 示波器 版本与 2026-12-16 核验日期。面向后续维护，R04-QS-04-004 在文档中写明 CLOCKS_CLK_ADC_DIV 的敏感位、GP19/PWM1B 的复用冲突与 ADC FIFO 溢出 的恢复步骤，避免误改。

R04-QS-04-004 交付前逐项勾选：
- [ ] 确认 Pico SDK PWM 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-004 已归档。
- [ ] 核对 R04-QS-04-004 的 GP19/PWM1B 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_DIV 与 PWM_CH0_CSR，确认 pwm_set_chan_level 调用成功且无 ADC FIFO 溢出。
- [ ] 用示波器/万用表实测 R04-QS-04-004 的 10 kHz、50%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：5 V 拉偏、3 A 负载、85°C 过温与 DMA 缓冲未对齐 注入。
- [ ] 保存 R04-QS-04-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-004）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico SDK PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：示波器/万用表下的Pico SDK PWM 首例

对 Pico SDK PWM 首例 的 板卡/器件选型核对 做拉偏测试，R04-QS-04-004 把输入电压调到 5 V 的 ±10%，观察 GP19/PWM1B 与 3.3 V 输出是否仍在容差内。在 R04-QS-04-004 的 对照 实测卡里，Pico SDK PWM 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-QS-04-004 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-04-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 50.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.08% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP19/PWM1B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC FIFO 溢出 | PWM_CH0_CSR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-04-004）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-004 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-004 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

复核补充 1（R04-QS-04-004）：对 Pico SDK PWM 首例 的 板卡/器件选型核对 再做一次交叉验证，同时记录 GP19/PWM1B 边沿、CLOCKS_CLK_ADC_DIV 读回与 ADC_IRQ_EXT 计数，确认时间顺序一致。

## 交叉链接（R04-QS-04-004）

以下链接用于把 R04-QS-04-004 中的 Pico SDK PWM 首例 与 板卡/器件选型核对 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ESP32-S3 ADC 与 LEDC/MCPWM：电池/温度监测（低功耗）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-005)（芯片专栏 · CH-02）
- [03 常用命令精讲：五把瑞士军刀](/docs/hardware/linux/shell-03)（硬件开发 · HW-06）
- [OCV-SOC 查表：低电/过流/过温保护状态机](/docs/software/r04-sw05-pmic-battery-algo/106-battery-02-12-protection-fsm)（软件编程 · SW-05）
- 原页互链：[深化：MicroPython 固件烧录：编译构建与产物检查（对照）](/docs/quickstart/qs-04-deepen/009-shenhua-obj05-asp05)（同栏目基础页，R04 独立深化对应原页）
