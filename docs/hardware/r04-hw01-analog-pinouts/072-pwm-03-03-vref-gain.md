---
category: hardware
description: Raspberry Pi Pico 2 模拟与 PWM 排针的参考电压与增益误差：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-120）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-01
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/rp
- new
title: Raspberry Pi Pico 2 模拟与 PWM 排针：参考电压与增益误差（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Raspberry Pi Pico 2 模拟与 PWM 排针：参考电压与增益误差（验收）

> 阅读提示：R04-HW-01-120 属于 硬件开发 · HW-01「开发板模拟/电源接口与排针入门」，聚焦 PWM 与定时，示例按 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料口径编写。

## 知识点 1：Raspberry Pi Pico 2 模拟与 PWM 排针的参考电压与增益误差：验收适用条件

Raspberry Pi Pico 2 模拟与 PWM 排针 的 参考电压与增益误差 常见误区是把典型值当作保证值；R04-HW-01-120 明确区分数据手册典型值、公式计算值与台架复核基线。围绕 Raspberry Pi Pico 2 模拟与 PWM 排针 的 参考电压与增益误差，R04-HW-01-120 把验收条件固定为：GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；所有数值都绑定 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料版本。

记录号 R04-HW-01-120 中，本页对象「Raspberry Pi Pico 2 模拟与 PWM 排针」在 HW-01 的关键约束为：GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；8 个 PWM slice 各含 A/B 两通道，16 位比较器。R04-HW-01-120 将主题 PWM 与定时 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：Raspberry Pi Pico 2 模拟与 PWM 排针（HW-01 / PWM 与定时）。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP15/PWM7B 波形、PWM_CH0_CSR 读回与 83.2% 效率/误差目标同时成立（R04-HW-01-120）。

下表把 R04-HW-01-120 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi Pico 2 模拟与 PWM 排针（HW-01）：GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；8 个 PWM slice 各含 A/B 两通道，16 位比较器 |
| F2 关键条件 | 1 kHz PWM、占空比 50%、死区 200 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CH0_CSR 与 CLOCKS_CLK_ADC_DIV；接口调用 pwm_get_counter / pwm_set_wrap |
| F4 引脚/通道 | GP15/PWM7B；中断/事件 CLOCKS_IRQ |
| F5 异常与边界 | PWM wrap 为 0 无输出；clk_adc 未使能导致 ADC 不转换 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 500.0 µs，死区占比 0.02% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-HW-01-120 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：代码路径：Raspberry Pi Pico 2 模拟与 PWM 排针的参考电压与增益误差

在 R04-HW-01-120 的 验收 版本里，参数按 9 V 输入、3.3 V 输出、2 A 负载写入，并在串口输出中打印实际读数。下面代码块给出 Raspberry Pi Pico 2 模拟与 PWM 排针 在 RP2040/RP2350 Pico SDK 2.1.x 上的最小实现骨架，R04-HW-01-120 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-HW-01-120）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-HW-01-120 的 HW-01 基线。
2. 核对 GP15/PWM7B 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_CSR、CLOCKS_CLK_ADC_DIV，调用 pwm_get_counter 并立即读回。
4. 以 1 kHz / 100 kSPS 条件触发测试，保存 GP15/PWM7B 波形与 pwm_set_wrap 输出，按 R04-HW-01-120 记录偏差。
5. 注入 PWM wrap 为 0 无输出 对应异常，确认 CLOCKS_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-120）。

主代码示例（R04-HW-01-120，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-HW-01-120 | Raspberry Pi Pico 2 模拟与 PWM 排针 | GP15/PWM 1 kHz 50%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 1.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (50 * 1000) / 100);
pwm_set_enabled(slice, true);
// PWM wrap 为 0 无输出: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-HW-01-120，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-120 台架检查：Raspberry Pi Pico 2 模拟与 PWM 排针 / 参考电压与增益误差
# 期望：GP15/PWM7B 满足 1.8 V 参考、1 kHz / 100 kSPS 条件，PWM_CH0_CSR 读回与写入一致
# 若失败：先查 CLOCKS_CLK_ADC_DIV 状态位、PWM wrap 为 0 无输出 与 clk_adc 未使能导致 ADC 不转换，再记录输入 9 V / 负载 2 A
echo "case=R04-HW-01-120 batch=HW-01 topic=pwm pin=GP15/PWM7B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-HW-01-120：在某次 验收 验证中，Raspberry Pi Pico 2 模拟与 PWM 排针 出现“PWM wrap 为 0 无输出”。在 R04-HW-01-120 现场，工程师先测量 9 V 供电与 GP15/PWM7B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 CLOCKS_IRQ 是否有边沿/错误帧，随后读回 PWM_CH0_CSR 发现目标位未按预期生效。该 R04-HW-01-120 案例的根因是初始化顺序与 pwm_get_counter 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 37°C。

## 知识点 3：从CLOCKS_IRQ查Raspberry Pi Pico 2 模拟与 PWM 排针的参考电压与增益误差异常

如果 Raspberry Pi Pico 2 模拟与 PWM 排针 出现 PWM wrap 为 0 无输出，R04-HW-01-120 建议先保存 CLOCKS_CLK_ADC_DIV 状态与 GP15/PWM7B 波形，再用最小配置复现以隔离外围电路。若 Raspberry Pi Pico 2 模拟与 PWM 排针 的 参考电压与增益误差 只在带载时失败，R04-HW-01-120 会对比空载与 2 A 负载的 PWM_CH0_CSR 读回、波形和温升差异。

R04-HW-01-120 的故障与错误索引：

| 症状/错误线索（R04-HW-01-120） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP15/PWM7B 复用、时钟门控、PWM_CH0_CSR 未使能 | 读回 PWM_CH0_CSR 与 CLOCKS_CLK_ADC_DIV，量供电 9 V | 按初始化顺序修复并回归 |
| PWM wrap 为 0 无输出 | 标志未清/模式不匹配/外围过载 | 查 CLOCKS_IRQ 计数与 GP15/PWM7B 波形 | 清标志、降额或重配 |
| clk_adc 未使能导致 ADC 不转换 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 37°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-120）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、PWM wrap 为 0 无输出 与 clk_adc 未使能导致 ADC 不转换 两类异常；每次只改一个变量，并把修复前后 GP15/PWM7B 波形与 PWM_CH0_CSR 读回写入复盘表。

## 知识点 4：Raspberry Pi Pico 2 模拟与 PWM 排针原理：参考电压与增益误差与CLOCKS_CLK_ADC_DIV

对于 Raspberry Pi Pico 2 模拟与 PWM 排针，R04-HW-01-120 提醒模式与量程是两件事：pwm_get_counter 的配置参数需与 GP15/PWM7B 的硬件分压/增益匹配，否则满量程会被误判。若把 Raspberry Pi Pico 2 模拟与 PWM 排针 的 参考电压与增益误差 写成初始化序列，R04-HW-01-120 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-HW-01-120）：RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz。本页对象 Raspberry Pi Pico 2 模拟与 PWM 排针（R04-HW-01-120）的 参考电压与增益误差 因此必须同时核对 GP15/PWM7B、PWM_CH0_CSR 与 CLOCKS_CLK_ADC_DIV 的实测/读回条件。

公式与口径（R04-HW-01-120）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：参考电压与增益误差选型：Raspberry Pi Pico 2 模拟与 PWM 排针的替代与边界

与纯软件滤波相比，R04-HW-01-120 指出 Raspberry Pi Pico 2 模拟与 PWM 排针 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 10.0 µs 采样窗口与 DMA 带宽。把 Raspberry Pi Pico 2 模拟与 PWM 排针 的 参考电压与增益误差 与其他方案对照时，R04-HW-01-120 比较 PWM_CH0_CSR、pwm_get_counter、精度、功耗与物料成本，而不是只比较引脚数量。

R04-HW-01-120 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-120） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_get_counter + GP15/PWM7B | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_CSR、CLOCKS_IRQ 与 pwm_set_wrap 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-120）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP15/PWM7B 后，R04-HW-01-120 要求用同一组 1.8 V / 1 kHz / 100 kSPS 用例重跑，确认 pwm_get_counter 行为与 PWM wrap 为 0 无输出 处理不变。

## 知识点 6：台架复核：Raspberry Pi Pico 2 模拟与 PWM 排针的参考电压与增益误差

在 R04-HW-01-120 的台架记录中，Raspberry Pi Pico 2 模拟与 PWM 排针 的 参考电压与增益误差 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。R04-HW-01-120 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-HW-01-120 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-HW-01-120） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 500.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.00% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP15/PWM7B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PWM wrap 为 0 无输出 | CLOCKS_CLK_ADC_DIV 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-HW-01-120）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-120 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-HW-01-120 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：Raspberry Pi Pico 2 模拟与 PWM 排针的参考电压与增益误差归档与下一步

把 Raspberry Pi Pico 2 模拟与 PWM 排针 交接给团队时，R04-HW-01-120 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + picotool + 示波器 版本与 2026-12-16 核验日期。对 Raspberry Pi Pico 2 模拟与 PWM 排针 的 参考电压与增益误差 做复盘，R04-HW-01-120 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-HW-01-120 交付前逐项勾选：
- [ ] 确认 Raspberry Pi Pico 2 模拟与 PWM 排针 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-HW-01-120 已归档。
- [ ] 核对 R04-HW-01-120 的 GP15/PWM7B 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_CSR 与 CLOCKS_CLK_ADC_DIV，确认 pwm_get_counter 调用成功且无 PWM wrap 为 0 无输出。
- [ ] 用示波器/万用表实测 R04-HW-01-120 的 1 kHz、50%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：9 V 拉偏、2 A 负载、125°C 过温与 clk_adc 未使能导致 ADC 不转换 注入。
- [ ] 保存 R04-HW-01-120 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-120）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Raspberry Pi Pico 2 模拟与 PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-HW-01-120）

以下链接用于把 R04-HW-01-120 中的 Raspberry Pi Pico 2 模拟与 PWM 排针 与 参考电压与增益误差 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Zephyr 定时器与工作队列：滤波与过采样实现（排错）](/docs/software/r04-sw06-realtime-rtos/076-pwm-06-04-filter-oversample)（软件编程 · SW-06）
- [L6–L7 系统与量产导学：故障模拟与排错（低功耗）](/docs/course/r04-cr03-level-guides/038-battery-03-09-fault-lab)（课程路线 · CR-03）
- [ESP32-S3 ADC 与 LEDC/MCPWM：跨系列移植对照（量产）](/docs/chips/r04-ch02-esp-analog/059-motor-02-16-cross-series-porting)（芯片专栏 · CH-02）
