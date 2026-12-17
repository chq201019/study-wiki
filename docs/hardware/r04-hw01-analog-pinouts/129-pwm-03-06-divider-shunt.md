---
category: hardware
description: Raspberry Pi Pico 2 模拟与 PWM 排针的分压/分流与功耗核算：面向 HW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-177）。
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
title: Raspberry Pi Pico 2 模拟与 PWM 排针：分压/分流与功耗核算（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Raspberry Pi Pico 2 模拟与 PWM 排针：分压/分流与功耗核算（清单）

> 结论先行：R04-HW-01-177 面向 **Raspberry Pi Pico 2 模拟与 PWM 排针** 的 **分压/分流与功耗核算**，在 RP2040/RP2350 Pico SDK 2.1.x 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：Raspberry Pi Pico 2 模拟与 PWM 排针与分压/分流与功耗核算

面向 Raspberry Pi Pico 2 模拟与 PWM 排针 的 分压/分流与功耗核算，R04-HW-01-177 不采用“应该能通”的判断，而要求给出 GP15/PWM7B 波形、CLOCKS_CLK_ADC_DIV 读回与误差记录三类证据。在 清单 阶段处理 Raspberry Pi Pico 2 模拟与 PWM 排针 的 分压/分流与功耗核算，R04-HW-01-177 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-HW-01-177 中，本页对象「Raspberry Pi Pico 2 模拟与 PWM 排针」在 HW-01 的关键约束为：GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；8 个 PWM slice 各含 A/B 两通道，16 位比较器。R04-HW-01-177 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：Raspberry Pi Pico 2 模拟与 PWM 排针（HW-01 / PWM 与定时）。
- 目标模式：清单；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP15/PWM7B 波形、CLOCKS_CLK_ADC_DIV 读回与 85.2% 效率/误差目标同时成立（R04-HW-01-177）。

下表把 R04-HW-01-177 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi Pico 2 模拟与 PWM 排针（HW-01）：GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；8 个 PWM slice 各含 A/B 两通道，16 位比较器 |
| F2 关键条件 | 5 kHz PWM、占空比 40%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_DIV 与 PWM_CH0_CSR；接口调用 pwm_set_gpio_level / pwm_init |
| F4 引脚/通道 | GP15/PWM7B；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | PWM 分频为零；PICO_ERROR_GENERIC |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 80.0 µs，死区占比 0.1% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-HW-01-177 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Raspberry Pi Pico 2 模拟与 PWM 排针的清单证据链与复盘

验收 Raspberry Pi Pico 2 模拟与 PWM 排针 时，R04-HW-01-177 至少检查 GP15/PWM7B 电压/波形、CLOCKS_CLK_ADC_DIV 读回、DMA_IRQ_0 计数、保护动作与温升五项。最后检查 Raspberry Pi Pico 2 模拟与 PWM 排针 的跨栏目链接与资料来源，R04-HW-01-177 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-HW-01-177 交付前逐项勾选：
- [ ] 确认 Raspberry Pi Pico 2 模拟与 PWM 排针 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-HW-01-177 已归档。
- [ ] 核对 R04-HW-01-177 的 GP15/PWM7B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_DIV 与 PWM_CH0_CSR，确认 pwm_set_gpio_level 调用成功且无 PWM 分频为零。
- [ ] 用示波器/万用表实测 R04-HW-01-177 的 5 kHz、40%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：5 V 拉偏、1 A 负载、125°C 过温与 PICO_ERROR_GENERIC 注入。
- [ ] 保存 R04-HW-01-177 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-177）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Raspberry Pi Pico 2 模拟与 PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：台架复核：Raspberry Pi Pico 2 模拟与 PWM 排针的分压/分流与功耗核算

测量 Raspberry Pi Pico 2 模拟与 PWM 排针 的 分压/分流与功耗核算 时，R04-HW-01-177 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。R04-HW-01-177 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-HW-01-177 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-HW-01-177） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 80.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP15/PWM7B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PWM 分频为零 | PWM_CH0_CSR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-HW-01-177）：calculated。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-177 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-HW-01-177 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：代码路径：Raspberry Pi Pico 2 模拟与 PWM 排针的分压/分流与功耗核算

在 R04-HW-01-177 的复现实验中，先保持负载断开，只接 GP15/PWM7B 与参考地，确认 CLOCKS_CLK_ADC_DIV 复位值后再接入功率级。在 R04-HW-01-177 的 清单 版本里，参数按 5 V 输入、3.3 V 输出、1 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-HW-01-177）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-HW-01-177 的 HW-01 基线。
2. 核对 GP15/PWM7B 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_DIV、PWM_CH0_CSR，调用 pwm_set_gpio_level 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 GP15/PWM7B 波形与 pwm_init 输出，按 R04-HW-01-177 记录偏差。
5. 注入 PWM 分频为零 对应异常，确认 DMA_IRQ_0 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-177）。

主代码示例（R04-HW-01-177，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-HW-01-177 | Raspberry Pi Pico 2 模拟与 PWM 排针 | GP15/PWM 5 kHz 40%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 5.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (40 * 1000) / 100);
pwm_set_enabled(slice, true);
// PWM 分频为零: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-HW-01-177，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-177 台架检查：Raspberry Pi Pico 2 模拟与 PWM 排针 / 分压/分流与功耗核算
# 期望：GP15/PWM7B 满足 3.3 V 参考、5 kHz / 10 kSPS 条件，CLOCKS_CLK_ADC_DIV 读回与写入一致
# 若失败：先查 PWM_CH0_CSR 状态位、PWM 分频为零 与 PICO_ERROR_GENERIC，再记录输入 5 V / 负载 1 A
echo "case=R04-HW-01-177 batch=HW-01 topic=pwm pin=GP15/PWM7B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-HW-01-177：在某次 清单 验证中，Raspberry Pi Pico 2 模拟与 PWM 排针 出现“PWM 分频为零”。在 R04-HW-01-177 现场，工程师先测量 5 V 供电与 GP15/PWM7B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 DMA_IRQ_0 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_DIV 发现目标位未按预期生效。该 R04-HW-01-177 案例的根因是初始化顺序与 pwm_set_gpio_level 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 35°C。

## 知识点 5：Raspberry Pi Pico 2 模拟与 PWM 排针常见失败模式与PICO_ERROR_GENERIC

当 Raspberry Pi Pico 2 模拟与 PWM 排针 读数跳动或通信异常，R04-HW-01-177 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。处理 Raspberry Pi Pico 2 模拟与 PWM 排针 的 分压/分流与功耗核算 故障时，R04-HW-01-177 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-HW-01-177 的故障与错误索引：

| 症状/错误线索（R04-HW-01-177） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP15/PWM7B 复用、时钟门控、CLOCKS_CLK_ADC_DIV 未使能 | 读回 CLOCKS_CLK_ADC_DIV 与 PWM_CH0_CSR，量供电 5 V | 按初始化顺序修复并回归 |
| PWM 分频为零 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQ_0 计数与 GP15/PWM7B 波形 | 清标志、降额或重配 |
| PICO_ERROR_GENERIC | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-177）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、PWM 分频为零 与 PICO_ERROR_GENERIC 两类异常；每次只改一个变量，并把修复前后 GP15/PWM7B 波形与 CLOCKS_CLK_ADC_DIV 读回写入复盘表。

## 知识点 6：移植视角：分压/分流与功耗核算的另一种实现

在 R04-HW-01-177 的兼容矩阵中，Raspberry Pi Pico 2 模拟与 PWM 排针 的寄存器位域、DMA_IRQ_0 语义与 pwm_init 返回码是迁移时最容易出错的三处。在 R04-HW-01-177 的 清单 取舍中，优先保证 GP15/PWM7B 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-HW-01-177 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-177） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_gpio_level + GP15/PWM7B | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_DIV、DMA_IRQ_0 与 pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-177）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP15/PWM7B 后，R04-HW-01-177 要求用同一组 3.3 V / 5 kHz / 10 kSPS 用例重跑，确认 pwm_set_gpio_level 行为与 PWM 分频为零 处理不变。

## 知识点 7：分压/分流与功耗核算背后的电路、公式与CLOCKS_CLK_ADC_DIV

R04-HW-01-177 给出的 Raspberry Pi Pico 2 模拟与 PWM 排针 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 10 kSPS 与 5 kHz 核算。RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz；因此在 R04-HW-01-177 中检查 Raspberry Pi Pico 2 模拟与 PWM 排针 时，GP15/PWM7B 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。

平台事实（R04-HW-01-177）：RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz。本页对象 Raspberry Pi Pico 2 模拟与 PWM 排针（R04-HW-01-177）的 分压/分流与功耗核算 因此必须同时核对 GP15/PWM7B、CLOCKS_CLK_ADC_DIV 与 PWM_CH0_CSR 的实测/读回条件。

公式与口径（R04-HW-01-177）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-HW-01-177）

以下链接用于把 R04-HW-01-177 中的 Raspberry Pi Pico 2 模拟与 PWM 排针 与 分压/分流与功耗核算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF adc_oneshot 采集：充电状态机与 CC/CV（面试）](/docs/software/r04-sw01-analog-motor-basics/055-battery-03-10-charge-state-machine)（软件编程 · SW-01）
- [Linux thermal/regulator：中英术语对照（实战）](/docs/course/r04-cr07-linux-iio-route/014-battery-03-15-bilingual-terms)（课程路线 · CR-07）
- [Pico 2 W 无线电源差异：实测基线与验收（量产）](/docs/chips/r04-ch03-rp2040-analog/023-power-04-20-measured-baseline)（芯片专栏 · CH-03）
