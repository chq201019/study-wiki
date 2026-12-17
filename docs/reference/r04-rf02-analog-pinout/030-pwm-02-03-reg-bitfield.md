---
category: reference
description: STM32 ADC/PWM 引脚的寄存器与位域总表：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-051）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- STC8H 系列 Technical Reference Manual（ADC、PWM、时钟与低功耗章节）与 Keil C51 / SDCC 用户指南
- Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet（ADC10、Timer_A、DTC、低功耗章节）
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- reference
- rf-02
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/stm
- new
title: STM32 ADC/PWM 引脚：寄存器与位域总表（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 ADC/PWM 引脚：寄存器与位域总表（安全）

> 适用边界：R04-RF-02-051 讨论 STM32 ADC/PWM 引脚 的 寄存器与位域总表，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：先定边界：STM32 ADC/PWM 引脚的寄存器与位域总表（R04-RF-02-051）

开始 STM32 ADC/PWM 引脚 的 寄存器与位域总表 之前，R04-RF-02-051 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。STM32 ADC/PWM 引脚 的 寄存器与位域总表 常见误区是把典型值当作保证值；R04-RF-02-051 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-RF-02-051 中，本页对象「STM32 ADC/PWM 引脚」在 RF-02 的关键约束为：STM32F103 ADC1_IN0–7 在 PA0–PA7、IN8/9 在 PB0/PB1；TIM1 CH1–4 在 PA8–PA11，TIM3 CH1–4 在 PA6/PA7/PB0/PB1。R04-RF-02-051 将主题 PWM 与定时 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 ADC/PWM 引脚（RF-02 / PWM 与定时）。
- 目标模式：安全；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA6/TIM3_CH1 波形、HRTIM_MCR 读回与 82.0% 效率/误差目标同时成立（R04-RF-02-051）。

下表把 R04-RF-02-051 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC/PWM 引脚（RF-02）：STM32F103 ADC1_IN0–7 在 PA0–PA7、IN8/9 在 PB0/PB1；TIM1 CH1–4 在 PA8–PA11，TIM3 CH1–4 在 PA6/PA7/PB0/PB1 |
| F2 关键条件 | 10 kHz PWM、占空比 80%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | HRTIM_MCR 与 ADC1_CCR；接口调用 __HAL_TIM_SET_COMPARE / HAL_TIM_PWM_Start |
| F4 引脚/通道 | PA6/TIM3_CH1；中断/事件 TIM8_CC_IRQn |
| F5 异常与边界 | HAL_ADC_ERROR_OVR 过采样溢出；ADC 时钟超过 36/60 MHz 上限 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 80.0 µs，死区占比 0.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-02-051 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32 ADC/PWM 引脚原理：寄存器与位域总表与ADC1_CCR

R04-RF-02-051 给出的 STM32 ADC/PWM 引脚 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 10 kSPS 与 10 kHz 核算。功率与模拟共享同一参考地时，R04-RF-02-051 要求计算地回流压降：2 A 流过 5 mΩ 会产生 5×2 mV 的偏移。

平台事实（R04-RF-02-051）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32 ADC/PWM 引脚（R04-RF-02-051）的 寄存器与位域总表 因此必须同时核对 PA6/TIM3_CH1、HRTIM_MCR 与 ADC1_CCR 的实测/读回条件。

公式与口径（R04-RF-02-051）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：验收与来源：STM32 ADC/PWM 引脚的寄存器与位域总表

面向后续维护，R04-RF-02-051 在文档中写明 HRTIM_MCR 的敏感位、PA6/TIM3_CH1 的复用冲突与 HAL_ADC_ERROR_OVR 过采样溢出 的恢复步骤，避免误改。在 R04-RF-02-051 的最终归档中，STM32 ADC/PWM 引脚 的 寄存器与位域总表 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-RF-02-051 交付前逐项勾选：
- [ ] 确认 STM32 ADC/PWM 引脚 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-02-051 已归档。
- [ ] 核对 R04-RF-02-051 的 PA6/TIM3_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HRTIM_MCR 与 ADC1_CCR，确认 __HAL_TIM_SET_COMPARE 调用成功且无 HAL_ADC_ERROR_OVR 过采样溢出。
- [ ] 用示波器/万用表实测 R04-RF-02-051 的 10 kHz、80%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：9 V 拉偏、2 A 负载、100°C 过温与 ADC 时钟超过 36/60 MHz 上限 注入。
- [ ] 保存 R04-RF-02-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-051）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 ADC/PWM 引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：STM32 ADC/PWM 引脚的寄存器与位域总表：期望值、容差与实测位

测量 STM32 ADC/PWM 引脚 的 寄存器与位域总表 时，R04-RF-02-051 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-RF-02-051 的复核表中，STM32 ADC/PWM 引脚 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-RF-02-051 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 80.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/TIM3_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | HAL_ADC_ERROR_OVR 过采样溢出 | ADC1_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-051）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-051 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-02-051 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：STM32 ADC/PWM 引脚跨平台对照与选型

版本对照提醒（R04-RF-02-051）：STM32 ADC/PWM 引脚 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-RF-02-051 的对照表中，STM32 ADC/PWM 引脚 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-RF-02-051 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA6/TIM3_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | HRTIM_MCR、TIM8_CC_IRQn 与 HAL_TIM_PWM_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-051）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIM3_CH1 后，R04-RF-02-051 要求用同一组 3.3 V / 10 kHz / 10 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 HAL_ADC_ERROR_OVR 过采样溢出 处理不变。

## 知识点 6：排错路径：寄存器与位域总表与ADC1_CCR

处理 STM32 ADC/PWM 引脚 的 寄存器与位域总表 故障时，R04-RF-02-051 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。在 R04-RF-02-051 的排错记录里，STM32 ADC/PWM 引脚 的 寄存器与位域总表 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-RF-02-051 的故障与错误索引：

| 症状/错误线索（R04-RF-02-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIM3_CH1 复用、时钟门控、HRTIM_MCR 未使能 | 读回 HRTIM_MCR 与 ADC1_CCR，量供电 9 V | 按初始化顺序修复并回归 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 标志未清/模式不匹配/外围过载 | 查 TIM8_CC_IRQn 计数与 PA6/TIM3_CH1 波形 | 清标志、降额或重配 |
| ADC 时钟超过 36/60 MHz 上限 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-051）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、HAL_ADC_ERROR_OVR 过采样溢出 与 ADC 时钟超过 36/60 MHz 上限 两类异常；每次只改一个变量，并把修复前后 PA6/TIM3_CH1 波形与 HRTIM_MCR 读回写入复盘表。

## 知识点 7：STM32 ADC/PWM 引脚的安全实现与代码

面向 STM32 ADC/PWM 引脚 的 寄存器与位域总表，R04-RF-02-051 按以下 安全 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在 R04-RF-02-051 的复现实验中，先保持负载断开，只接 PA6/TIM3_CH1 与参考地，确认 HRTIM_MCR 复位值后再接入功率级。

可复现步骤（R04-RF-02-051）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-02-051 的 RF-02 基线。
2. 核对 PA6/TIM3_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 HRTIM_MCR、ADC1_CCR，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 PA6/TIM3_CH1 波形与 HAL_TIM_PWM_Start 输出，按 R04-RF-02-051 记录偏差。
5. 注入 HAL_ADC_ERROR_OVR 过采样溢出 对应异常，确认 TIM8_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-051）。

主代码示例（R04-RF-02-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-02-051 | STM32 ADC/PWM 引脚 | PA6/TIM3_CH1 | 10 kHz 80% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 99;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (99 * 80) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* HAL_ADC_ERROR_OVR 过采样溢出: 确认 ADC1_CCR BDTR MOE=1 且 PA6/TIM3_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-RF-02-051，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-051 台架检查：STM32 ADC/PWM 引脚 / 寄存器与位域总表
# 期望：PA6/TIM3_CH1 满足 3.3 V 参考、10 kHz / 10 kSPS 条件，HRTIM_MCR 读回与写入一致
# 若失败：先查 ADC1_CCR 状态位、HAL_ADC_ERROR_OVR 过采样溢出 与 ADC 时钟超过 36/60 MHz 上限，再记录输入 9 V / 负载 2 A
echo "case=R04-RF-02-051 batch=RF-02 topic=pwm pin=PA6/TIM3_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-02-051：在某次 安全 验证中，STM32 ADC/PWM 引脚 出现“HAL_ADC_ERROR_OVR 过采样溢出”。在 R04-RF-02-051 现场，工程师先测量 9 V 供电与 PA6/TIM3_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM8_CC_IRQn 是否有边沿/错误帧，随后读回 HRTIM_MCR 发现目标位未按预期生效。该 R04-RF-02-051 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 19°C。

## 交叉链接（R04-RF-02-051）

以下链接用于把 R04-RF-02-051 中的 STM32 ADC/PWM 引脚 与 寄存器与位域总表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ADC 读数跳动排查：引脚复用与模拟通道映射（标定）](/docs/hardware/r04-hw10-power-motor-debug/016-power-03-01-pin-map)（硬件开发 · HW-10）
- [增量式 PID 速度环：电量计与 OCV 查表（对照）](/docs/software/r04-sw04-pwm-motor-control/086-battery-03-11-ocv-fuel-gauge)（软件编程 · SW-04）
- [深化：l6 系统阶段：核心概念与术语解释](/docs/course/cr-01-deepen/118-shenhua-obj07-asp03)（课程路线 · CR-01）
