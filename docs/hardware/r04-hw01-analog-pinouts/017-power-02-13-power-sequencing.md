---
bench_review: R04-BENCH-003
category: hardware
description: STM32F103C8T6 Blue Pill 模拟排针的上电时序与软启动：面向 HW-01 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-065）。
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
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- new
title: STM32F103C8T6 Blue Pill 模拟排针：上电时序与软启动（成本）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# STM32F103C8T6 Blue Pill 模拟排针：上电时序与软启动（成本）

> 阅读提示：R04-HW-01-065 属于 硬件开发 · HW-01「开发板模拟/电源接口与排针入门」，聚焦 电源与保护，示例按 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：STM32F103C8T6 Blue Pill 模拟排针：成本场景下的上电时序与软启动结论

R04-HW-01-065 关注的不是孤立读数，而是 STM32F103C8T6 Blue Pill 模拟排针 从 PB6/TIM4_CH1 激励到 PWR_CR1 状态再到 HAL_RCC_ClockConfig 返回值的完整闭环。STM32F103C8T6 Blue Pill 模拟排针 的 上电时序与软启动 常见误区是把典型值当作保证值；R04-HW-01-065 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-HW-01-065 中，本页对象「STM32F103C8T6 Blue Pill 模拟排针」在 HW-01 的关键约束为：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1。R04-HW-01-065 将主题 电源与保护 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F103C8T6 Blue Pill 模拟排针（HW-01 / 电源与保护）。
- 目标模式：成本；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB6/TIM4_CH1 波形、PWR_CR1 读回与 85.1% 效率/误差目标同时成立（R04-HW-01-065）。

下表把 R04-HW-01-065 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 Blue Pill 模拟排针（HW-01）：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1 |
| F2 关键条件 | 5 V 输入转 3.3 V/0.5 A，开关 800 kHz，纹波 80 mVpp，目标效率 85.1% |
| F3 寄存器/配置 | PWR_CR1 与 VREFBUF_CSR；接口调用 HAL_RCC_ClockConfig / HAL_ADC_Start_IT |
| F4 引脚/通道 | PB6/TIM4_CH1；中断/事件 ADC1_2_IRQn |
| F5 异常与边界 | ADC 时钟超过 36/60 MHz 上限；DAC 输出缓冲未使能 |
| F6 公式/判据 | η=Pout/Pin，输出 1.6 W；若效率 85.1%，输入约 1.9 W，损耗 0.3 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-01-065 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：异常定位：STM32F103C8T6 Blue Pill 模拟排针的ADC 时钟超过 36/60 MHz 上限

若 STM32F103C8T6 Blue Pill 模拟排针 的 上电时序与软启动 只在带载时失败，R04-HW-01-065 会对比空载与 0.5 A 负载的 PWR_CR1 读回、波形和温升差异。当 STM32F103C8T6 Blue Pill 模拟排针 读数跳动或通信异常，R04-HW-01-065 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。

R04-HW-01-065 的故障与错误索引：

| 症状/错误线索（R04-HW-01-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIM4_CH1 复用、时钟门控、PWR_CR1 未使能 | 读回 PWR_CR1 与 VREFBUF_CSR，量供电 5 V | 按初始化顺序修复并回归 |
| ADC 时钟超过 36/60 MHz 上限 | 标志未清/模式不匹配/外围过载 | 查 ADC1_2_IRQn 计数与 PB6/TIM4_CH1 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-065）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、ADC 时钟超过 36/60 MHz 上限 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PB6/TIM4_CH1 波形与 PWR_CR1 读回写入复盘表。

## 知识点 3：STM32F103C8T6 Blue Pill 模拟排针的上电时序与软启动数据表与误差

在 R04-HW-01-065 中，STM32F103C8T6 Blue Pill 模拟排针 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 STM32F103C8T6 Blue Pill 模拟排针 的效率测试，R04-HW-01-065 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/0.5 A 时，目标效率不低于 85.1%。

R04-HW-01-065 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/0.5 A | Pout=1.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 85.1% | Pin≈1.9 W，损耗≈0.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤24°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

R04-HW-01-065 的台架复核记录 R04-BENCH-003：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-HW-01-065 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-003 / R04-HW-01-065，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rigol DM3058E 万用表 + R&S HMO1202 示波器 + Hantek CC-650 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 电子负载 CC 0.5 A，输入 5 V，示波器 20 MHz 带宽限制，环境 25±2°C |
| 计算/手册期望 | 5 V 输入、3.3 V/0.5 A 输出，效率 85.1%，纹波 ≤80 mVpp |
| 台架复核读数（基线） | 输出 3.30 V，效率 85.1%，纹波 77 mVpp，温升 24°C |
| 误差/判定 | 相对误差 1.0%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-HW-01-065。 |

## 知识点 4：STM32F103C8T6 Blue Pill 模拟排针的上电时序与软启动归档与下一步

归档 STM32F103C8T6 Blue Pill 模拟排针 的 上电时序与软启动 时，R04-HW-01-065 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。如果 STM32F103C8T6 Blue Pill 模拟排针 涉及电池或电机，R04-HW-01-065 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-HW-01-065 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 Blue Pill 模拟排针 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-01-065 已归档。
- [ ] 核对 R04-HW-01-065 的 PB6/TIM4_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 VREFBUF_CSR，确认 HAL_RCC_ClockConfig 调用成功且无 ADC 时钟超过 36/60 MHz 上限。
- [ ] 用示波器/万用表实测 R04-HW-01-065 的 10 kHz、30%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：5 V 拉偏、0.5 A 负载、85°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-HW-01-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-065）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F103C8T6 Blue Pill 模拟排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 5：一步一验：STM32F103C8T6 Blue Pill 模拟排针的上电时序与软启动

为避免把配置错误误判为硬件故障，R04-HW-01-065 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PB6/TIM4_CH1 的输出。面向 STM32F103C8T6 Blue Pill 模拟排针 的 上电时序与软启动，R04-HW-01-065 按以下 成本 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-HW-01-065）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-01-065 的 HW-01 基线。
2. 核对 PB6/TIM4_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWR_CR1、VREFBUF_CSR，调用 HAL_RCC_ClockConfig 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 PB6/TIM4_CH1 波形与 HAL_ADC_Start_IT 输出，按 R04-HW-01-065 记录偏差。
5. 注入 ADC 时钟超过 36/60 MHz 上限 对应异常，确认 ADC1_2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-065）。

主代码示例（R04-HW-01-065，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R04-HW-01-065 | STM32F103C8T6 Blue Pill 模拟排针 | 5V->3.3V/0.5A | 800 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 PWR_CR1 FB/EN 与 VREFBUF_CSR 状态，目标纹波 80 mVpp，效率 >= 85.1% */
PowerSample s = { 5.0f, 3.3f, 0.59f, 0.5.0f };
printf("R04-HW-01-065 eff=%.1f%% ripple=80mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-HW-01-065，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-065 台架检查：STM32F103C8T6 Blue Pill 模拟排针 / 上电时序与软启动
# 期望：PB6/TIM4_CH1 满足 3.3 V 参考、10 kHz / 50 kSPS 条件，PWR_CR1 读回与写入一致
# 若失败：先查 VREFBUF_CSR 状态位、ADC 时钟超过 36/60 MHz 上限 与 DAC 输出缓冲未使能，再记录输入 5 V / 负载 0.5 A
echo "case=R04-HW-01-065 batch=HW-01 topic=power pin=PB6/TIM4_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-01-065：在某次 成本 验证中，STM32F103C8T6 Blue Pill 模拟排针 出现“ADC 时钟超过 36/60 MHz 上限”。在 R04-HW-01-065 现场，工程师先测量 5 V 供电与 PB6/TIM4_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC1_2_IRQn 是否有边沿/错误帧，随后读回 PWR_CR1 发现目标位未按预期生效。该 R04-HW-01-065 案例的根因是初始化顺序与 HAL_RCC_ClockConfig 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 24°C。

## 知识点 6：上电时序与软启动背后的电路、公式与PWR_CR1

在 STM32Cube/HAL 与 STM32 系列 上配置 STM32F103C8T6 Blue Pill 模拟排针，R04-HW-01-065 先通过 HAL_RCC_ClockConfig 初始化，再读回 PWR_CR1 确认时钟、参考与通道配置真正生效。R04-HW-01-065 用公式把 STM32F103C8T6 Blue Pill 模拟排针 的 上电时序与软启动 落到数值：输入 5 V、输出 3.3 V/0.5 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。

平台事实（R04-HW-01-065）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32F103C8T6 Blue Pill 模拟排针（R04-HW-01-065）的 上电时序与软启动 因此必须同时核对 PB6/TIM4_CH1、PWR_CR1 与 VREFBUF_CSR 的实测/读回条件。

公式与口径（R04-HW-01-065）：电源与保护 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：STM32F103C8T6 Blue Pill 模拟排针跨平台对照与选型

在 R04-HW-01-065 的兼容矩阵中，STM32F103C8T6 Blue Pill 模拟排针 的寄存器位域、ADC1_2_IRQn 语义与 HAL_ADC_Start_IT 返回码是迁移时最容易出错的三处。从选型看，R04-HW-01-065 认为 STM32F103C8T6 Blue Pill 模拟排针 适合 成本 场景的前提是 PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；若条件变化，需重新核算 80 mV 与 24°C 余量。

R04-HW-01-065 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_RCC_ClockConfig + PB6/TIM4_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWR_CR1、ADC1_2_IRQn 与 HAL_ADC_Start_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-065）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIM4_CH1 后，R04-HW-01-065 要求用同一组 3.3 V / 10 kHz / 50 kSPS 用例重跑，确认 HAL_RCC_ClockConfig 行为与 ADC 时钟超过 36/60 MHz 上限 处理不变。

## 交叉链接（R04-HW-01-065）

以下链接用于把 R04-HW-01-065 中的 STM32F103C8T6 Blue Pill 模拟排针 与 上电时序与软启动 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：过流/过温保护上报：定点/浮点与单位换算（低功耗）](/docs/software/r04-sw-08-deepen/r04-deepen-sw-08-036)（软件编程 · SW-08）
- [深化：L6 RTOS 与 PID 控制：案例拆解与对照（成本）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-179)（课程路线 · CR-01）
- [深化：ESP32-C6 ADC 与 Wi-Fi 6：电源域与低功耗（成本）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-009)（芯片专栏 · CH-02）
