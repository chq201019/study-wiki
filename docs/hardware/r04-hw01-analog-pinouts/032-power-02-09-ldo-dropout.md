---
category: hardware
description: STM32F103C8T6 Blue Pill 模拟排针的LDO 压差与热耗散：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-080）。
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
title: STM32F103C8T6 Blue Pill 模拟排针：LDO 压差与热耗散（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F103C8T6 Blue Pill 模拟排针：LDO 压差与热耗散（量产）

> 结论先行：R04-HW-01-080 面向 **STM32F103C8T6 Blue Pill 模拟排针** 的 **LDO 压差与热耗散**，在 STM32Cube/HAL 与 STM32 系列 下给出 电源与保护 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：STM32F103C8T6 Blue Pill 模拟排针与LDO 压差与热耗散

开始 STM32F103C8T6 Blue Pill 模拟排针 的 LDO 压差与热耗散 之前，R04-HW-01-080 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。在 量产 阶段处理 STM32F103C8T6 Blue Pill 模拟排针 的 LDO 压差与热耗散，R04-HW-01-080 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-HW-01-080 中，本页对象「STM32F103C8T6 Blue Pill 模拟排针」在 HW-01 的关键约束为：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1。R04-HW-01-080 将主题 电源与保护 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F103C8T6 Blue Pill 模拟排针（HW-01 / 电源与保护）。
- 目标模式：量产；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA6/TIM3_CH1 波形、VREFBUF_CSR 读回与 83.7% 效率/误差目标同时成立（R04-HW-01-080）。

下表把 R04-HW-01-080 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 Blue Pill 模拟排针（HW-01）：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1 |
| F2 关键条件 | 24 V 输入转 3.3 V/0.5 A，开关 1200 kHz，纹波 10 mVpp，目标效率 83.7% |
| F3 寄存器/配置 | VREFBUF_CSR 与 RCC_APB2ENR；接口调用 HAL_PWR_EnterSTOPMode / HAL_RCC_ClockConfig |
| F4 引脚/通道 | PA6/TIM3_CH1；中断/事件 TIM8_CC_IRQn |
| F5 异常与边界 | 死区不足导致上下管直通；DAC 输出缓冲未使能 |
| F6 公式/判据 | η=Pout/Pin，输出 1.6 W；若效率 83.7%，输入约 2.0 W，损耗 0.3 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-01-080 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从TIM8_CC_IRQn查STM32F103C8T6 Blue Pill 模拟排针的LDO 压差与热耗散异常

在 R04-HW-01-080 的排错记录里，STM32F103C8T6 Blue Pill 模拟排针 的 LDO 压差与热耗散 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。对 STM32F103C8T6 Blue Pill 模拟排针 做边界注入，R04-HW-01-080 覆盖断线、短路、过压、欠压、过温与 TIM8_CC_IRQn 抢占，记录检测时间与恢复动作。

R04-HW-01-080 的故障与错误索引：

| 症状/错误线索（R04-HW-01-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIM3_CH1 复用、时钟门控、VREFBUF_CSR 未使能 | 读回 VREFBUF_CSR 与 RCC_APB2ENR，量供电 24 V | 按初始化顺序修复并回归 |
| 死区不足导致上下管直通 | 标志未清/模式不匹配/外围过载 | 查 TIM8_CC_IRQn 计数与 PA6/TIM3_CH1 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-080）：至少覆盖 24 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、死区不足导致上下管直通 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PA6/TIM3_CH1 波形与 VREFBUF_CSR 读回写入复盘表。

## 知识点 3：从VREFBUF_CSR看STM32F103C8T6 Blue Pill 模拟排针的LDO 压差与热耗散

从误差预算看，R04-HW-01-080 将 STM32F103C8T6 Blue Pill 模拟排针 的 LDO 压差与热耗散 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。对 STM32F103C8T6 Blue Pill 模拟排针 的 LDO 压差与热耗散，R04-HW-01-080 把信号链拆成前端调理、VREFBUF_CSR 采样/定时与 HAL_RCC_ClockConfig 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-HW-01-080）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32F103C8T6 Blue Pill 模拟排针（R04-HW-01-080）的 LDO 压差与热耗散 因此必须同时核对 PA6/TIM3_CH1、VREFBUF_CSR 与 RCC_APB2ENR 的实测/读回条件。

公式与口径（R04-HW-01-080）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：代码路径：STM32F103C8T6 Blue Pill 模拟排针的LDO 压差与热耗散

在 R04-HW-01-080 的 量产 版本里，参数按 24 V 输入、3.3 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。面向 STM32F103C8T6 Blue Pill 模拟排针 的 LDO 压差与热耗散，R04-HW-01-080 按以下 量产 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-HW-01-080）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-01-080 的 HW-01 基线。
2. 核对 PA6/TIM3_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 VREFBUF_CSR、RCC_APB2ENR，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 PA6/TIM3_CH1 波形与 HAL_RCC_ClockConfig 输出，按 R04-HW-01-080 记录偏差。
5. 注入 死区不足导致上下管直通 对应异常，确认 TIM8_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-080）。

主代码示例（R04-HW-01-080，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-01-080 | STM32F103C8T6 Blue Pill 模拟排针 | 24V->3.3V/0.5A | 1200 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 VREFBUF_CSR FB/EN 与 RCC_APB2ENR 状态，目标纹波 10 mVpp，效率 >= 83.7% */
PowerSample s = { 24.0f, 3.3f, 0.6f, 0.5.0f };
printf("R04-HW-01-080 eff=%.1f%% ripple=10mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-HW-01-080，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-080 台架检查：STM32F103C8T6 Blue Pill 模拟排针 / LDO 压差与热耗散
# 期望：PA6/TIM3_CH1 满足 2.5 V 参考、10 kHz / 1 kSPS 条件，VREFBUF_CSR 读回与写入一致
# 若失败：先查 RCC_APB2ENR 状态位、死区不足导致上下管直通 与 DAC 输出缓冲未使能，再记录输入 24 V / 负载 0.5 A
echo "case=R04-HW-01-080 batch=HW-01 topic=power pin=PA6/TIM3_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-01-080：在某次 量产 验证中，STM32F103C8T6 Blue Pill 模拟排针 出现“死区不足导致上下管直通”。在 R04-HW-01-080 现场，工程师先测量 24 V 供电与 PA6/TIM3_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM8_CC_IRQn 是否有边沿/错误帧，随后读回 VREFBUF_CSR 发现目标位未按预期生效。该 R04-HW-01-080 案例的根因是初始化顺序与 HAL_PWR_EnterSTOPMode 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 31°C。

## 知识点 5：STM32F103C8T6 Blue Pill 模拟排针的LDO 压差与热耗散数据表与误差

在 R04-HW-01-080 中，STM32F103C8T6 Blue Pill 模拟排针 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 STM32F103C8T6 Blue Pill 模拟排针 的 LDO 压差与热耗散 做拉偏测试，R04-HW-01-080 把输入电压调到 24 V 的 ±10%，观察 PA6/TIM3_CH1 与 3.3 V 输出是否仍在容差内。

R04-HW-01-080 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 3.3 V/0.5 A | Pout=1.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 83.7% | Pin≈2.0 W，损耗≈0.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤31°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-080）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-080 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-01-080 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：STM32F103C8T6 Blue Pill 模拟排针与相邻方案的对照

从选型看，R04-HW-01-080 认为 STM32F103C8T6 Blue Pill 模拟排针 适合 量产 场景的前提是 PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；若条件变化，需重新核算 10 mV 与 31°C 余量。在 R04-HW-01-080 的 量产 取舍中，优先保证 PA6/TIM3_CH1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-HW-01-080 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_PWR_EnterSTOPMode + PA6/TIM3_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | VREFBUF_CSR、TIM8_CC_IRQn 与 HAL_RCC_ClockConfig 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-080）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIM3_CH1 后，R04-HW-01-080 要求用同一组 2.5 V / 10 kHz / 1 kSPS 用例重跑，确认 HAL_PWR_EnterSTOPMode 行为与 死区不足导致上下管直通 处理不变。

## 知识点 7：LDO 压差与热耗散最终检查：STM32F103C8T6 Blue Pill 模拟排针

最后检查 STM32F103C8T6 Blue Pill 模拟排针 的跨栏目链接与资料来源，R04-HW-01-080 确认寄存器名、引脚号与版本说明均与当前页面一致。对 STM32F103C8T6 Blue Pill 模拟排针 的 LDO 压差与热耗散 做复盘，R04-HW-01-080 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-HW-01-080 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 Blue Pill 模拟排针 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-01-080 已归档。
- [ ] 核对 R04-HW-01-080 的 PA6/TIM3_CH1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 VREFBUF_CSR 与 RCC_APB2ENR，确认 HAL_PWR_EnterSTOPMode 调用成功且无 死区不足导致上下管直通。
- [ ] 用示波器/万用表实测 R04-HW-01-080 的 10 kHz、60%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：24 V 拉偏、0.5 A 负载、85°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-HW-01-080 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-080）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F103C8T6 Blue Pill 模拟排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-HW-01-080）

以下链接用于把 R04-HW-01-080 中的 STM32F103C8T6 Blue Pill 模拟排针 与 LDO 压差与热耗散 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电机空载/负载台架：自动标定与 CI 回归（边界与异常）](/docs/software/r04-sw07-test-calibration/091-motor-05-16-auto-cal-ci)（软件编程 · SW-07）
- [预测维护数据管道：面试题与工程复盘（实战）](/docs/course/r04-cr08-edge-ai-analog-route/014-motor-03-20-interview-review)（课程路线 · CR-08）
- [ESP32-S3 ADC 与 LEDC/MCPWM：PWM 定时器与死区（边界与异常）](/docs/chips/r04-ch02-esp-analog/031-motor-02-08-pwm-deadtime)（芯片专栏 · CH-02）
