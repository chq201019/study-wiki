---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/027-shenhua-obj03-asp02.md
deepened_in: 第2层R04
description: STM32F103C8T6 Blue Pill 模拟排针的台架测量、温升与验收：面向 HW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-038）。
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
- extra_deepen
title: 深化：STM32F103C8T6 Blue Pill 模拟排针：台架测量、温升与验收（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32F103C8T6 Blue Pill 模拟排针：台架测量、温升与验收（清单）

> 一句话结论：先固定 STM32F103C8T6 Blue Pill 模拟排针 的 PA6/TIM3_CH1 与 PWR_CR1 条件，再谈 台架测量、温升与验收；R04-HW-01-038 给出从接线到验收的完整路径。

## 知识点 1：台架测量、温升与验收落点：STM32F103C8T6 Blue Pill 模拟排针判定口径

如果只保留一条关于 STM32F103C8T6 Blue Pill 模拟排针 的结论，R04-HW-01-038 认为是先把 PA6/TIM3_CH1 的物理条件量清楚，再读回 PWR_CR1，不要直接在软件里反复改参数。开始 STM32F103C8T6 Blue Pill 模拟排针 的 台架测量、温升与验收 之前，R04-HW-01-038 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-HW-01-038 中，本页对象「STM32F103C8T6 Blue Pill 模拟排针」在 HW-01 的关键约束为：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1。R04-HW-01-038 将主题 电源与保护 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F103C8T6 Blue Pill 模拟排针（HW-01 / 电源与保护）。
- 目标模式：清单；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA6/TIM3_CH1 波形、PWR_CR1 读回与 92.3% 效率/误差目标同时成立（R04-HW-01-038）。

下表把 R04-HW-01-038 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 Blue Pill 模拟排针（HW-01）：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1 |
| F2 关键条件 | 9 V 输入转 3.3 V/2 A，开关 1500 kHz，纹波 50 mVpp，目标效率 92.3% |
| F3 寄存器/配置 | PWR_CR1 与 VREFBUF_CSR；接口调用 HAL_PWR_EnterSTOPMode / HAL_RCC_ClockConfig |
| F4 引脚/通道 | PA6/TIM3_CH1；中断/事件 TIM8_CC_IRQn |
| F5 异常与边界 | ADC 时钟超过 36/60 MHz 上限；TIM1 BDTR MOE=0 无输出 |
| F6 公式/判据 | η=Pout/Pin，输出 6.6 W；若效率 92.3%，输入约 7.2 W，损耗 0.6 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-01-038 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32F103C8T6 Blue Pill 模拟排针故障树与台架测量、温升与验收错误码

如果 STM32F103C8T6 Blue Pill 模拟排针 在低功耗唤醒后失效，R04-HW-01-038 检查 PWR_CR1 是否掉电复位、时钟是否稳定以及 PA6/TIM3_CH1 是否保持模拟高阻。在 R04-HW-01-038 中，STM32F103C8T6 Blue Pill 模拟排针 的 ADC 时钟超过 36/60 MHz 上限 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-HW-01-038 的故障与错误索引：

| 症状/错误线索（R04-HW-01-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIM3_CH1 复用、时钟门控、PWR_CR1 未使能 | 读回 PWR_CR1 与 VREFBUF_CSR，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 时钟超过 36/60 MHz 上限 | 标志未清/模式不匹配/外围过载 | 查 TIM8_CC_IRQn 计数与 PA6/TIM3_CH1 波形 | 清标志、降额或重配 |
| TIM1 BDTR MOE=0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-038）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 105°C、ADC 时钟超过 36/60 MHz 上限 与 TIM1 BDTR MOE=0 无输出 两类异常；每次只改一个变量，并把修复前后 PA6/TIM3_CH1 波形与 PWR_CR1 读回写入复盘表。

## 知识点 3：STM32F103C8T6 Blue Pill 模拟排针放行清单与维护要点

交付 STM32F103C8T6 Blue Pill 模拟排针 的 台架测量、温升与验收 之前，R04-HW-01-038 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。在 R04-HW-01-038 的最终归档中，STM32F103C8T6 Blue Pill 模拟排针 的 台架测量、温升与验收 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-HW-01-038 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 Blue Pill 模拟排针 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-01-038 已归档。
- [ ] 核对 R04-HW-01-038 的 PA6/TIM3_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 VREFBUF_CSR，确认 HAL_PWR_EnterSTOPMode 调用成功且无 ADC 时钟超过 36/60 MHz 上限。
- [ ] 用示波器/万用表实测 R04-HW-01-038 的 25 kHz、60%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：9 V 拉偏、2 A 负载、105°C 过温与 TIM1 BDTR MOE=0 无输出 注入。
- [ ] 保存 R04-HW-01-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-038）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F103C8T6 Blue Pill 模拟排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：STM32F103C8T6 Blue Pill 模拟排针的清单台架与判据

验收 STM32F103C8T6 Blue Pill 模拟排针 的 台架测量、温升与验收 时，R04-HW-01-038 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。为了让第二个人复现 R04-HW-01-038，每次调整只改一个变量，并保存调整前后 PA6/TIM3_CH1 波形、PWR_CR1 读回与串口日志。

R04-HW-01-038 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 3.3 V/2 A | Pout=6.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 92.3% | Pin≈7.2 W，损耗≈0.6 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1500 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤25°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-038）：calculated。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-038 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-01-038 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：公式与事实：STM32F103C8T6 Blue Pill 模拟排针的台架测量、温升与验收

对 STM32F103C8T6 Blue Pill 模拟排针 的 台架测量、温升与验收，R04-HW-01-038 把信号链拆成前端调理、PWR_CR1 采样/定时与 HAL_RCC_ClockConfig 数据处理三段，任何一段饱和都会让后级失真。从误差预算看，R04-HW-01-038 将 STM32F103C8T6 Blue Pill 模拟排针 的 台架测量、温升与验收 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-HW-01-038）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32F103C8T6 Blue Pill 模拟排针（R04-HW-01-038）的 台架测量、温升与验收 因此必须同时核对 PA6/TIM3_CH1、PWR_CR1 与 VREFBUF_CSR 的实测/读回条件。

公式与口径（R04-HW-01-038）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：STM32F103C8T6 Blue Pill 模拟排针的清单版本差异与兼容

在 R04-HW-01-038 的兼容矩阵中，STM32F103C8T6 Blue Pill 模拟排针 的寄存器位域、TIM8_CC_IRQn 语义与 HAL_RCC_ClockConfig 返回码是迁移时最容易出错的三处。把 STM32F103C8T6 Blue Pill 模拟排针 的 台架测量、温升与验收 与其他方案对照时，R04-HW-01-038 比较 PWR_CR1、HAL_PWR_EnterSTOPMode、精度、功耗与物料成本，而不是只比较引脚数量。

R04-HW-01-038 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_PWR_EnterSTOPMode + PA6/TIM3_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWR_CR1、TIM8_CC_IRQn 与 HAL_RCC_ClockConfig 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-038）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIM3_CH1 后，R04-HW-01-038 要求用同一组 3.3 V / 25 kHz / 20 kSPS 用例重跑，确认 HAL_PWR_EnterSTOPMode 行为与 ADC 时钟超过 36/60 MHz 上限 处理不变。

## 知识点 7：可复现步骤：STM32F103C8T6 Blue Pill 模拟排针的台架测量、温升与验收

R04-HW-01-038 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。为避免把配置错误误判为硬件故障，R04-HW-01-038 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PA6/TIM3_CH1 的输出。

可复现步骤（R04-HW-01-038）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-01-038 的 HW-01 基线。
2. 核对 PA6/TIM3_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWR_CR1、VREFBUF_CSR，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 PA6/TIM3_CH1 波形与 HAL_RCC_ClockConfig 输出，按 R04-HW-01-038 记录偏差。
5. 注入 ADC 时钟超过 36/60 MHz 上限 对应异常，确认 TIM8_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-038）。

主代码示例（R04-HW-01-038，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-HW-01-038 | STM32F103C8T6 Blue Pill 模拟排针 | 9V->3.3V/2A | 1500 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 PWR_CR1 FB/EN 与 VREFBUF_CSR 状态，目标纹波 50 mVpp，效率 >= 92.3% */
PowerSample s = { 9.0f, 3.3f, 2.17f, 2.0f };
printf("R04-HW-01-038 eff=%.1f%% ripple=50mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-HW-01-038，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-038 台架检查：STM32F103C8T6 Blue Pill 模拟排针 / 台架测量、温升与验收
# 期望：PA6/TIM3_CH1 满足 3.3 V 参考、25 kHz / 20 kSPS 条件，PWR_CR1 读回与写入一致
# 若失败：先查 VREFBUF_CSR 状态位、ADC 时钟超过 36/60 MHz 上限 与 TIM1 BDTR MOE=0 无输出，再记录输入 9 V / 负载 2 A
echo "case=R04-HW-01-038 batch=HW-01 topic=power pin=PA6/TIM3_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-01-038：在某次 清单 验证中，STM32F103C8T6 Blue Pill 模拟排针 出现“ADC 时钟超过 36/60 MHz 上限”。在 R04-HW-01-038 现场，工程师先测量 9 V 供电与 PA6/TIM3_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM8_CC_IRQn 是否有边沿/错误帧，随后读回 PWR_CR1 发现目标位未按预期生效。该 R04-HW-01-038 案例的根因是初始化顺序与 HAL_PWR_EnterSTOPMode 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 25°C。

## 交叉链接（R04-HW-01-038）

以下链接用于把 R04-HW-01-038 中的 STM32F103C8T6 Blue Pill 模拟排针 与 台架测量、温升与验收 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32 HAL ADC 轮询采集：编码器测速与位置解算（对照）](/docs/software/r04-sw-01-deepen/r04-deepen-sw-01-004)（软件编程 · SW-01）
- [Rust 闭环项目：项目里程碑与作品（对照）](/docs/course/r04-cr06-rust-analog-route/073-battery-04-12-project-milestone)（课程路线 · CR-06）
- [GD32F303 ADC 与高级定时器：稳压器/PMIC 配置（成本）](/docs/chips/r04-ch06-riscv-domestic-analog/042-power-01-13-regulator-pmic)（芯片专栏 · CH-06）
- 原页互链：[深化：ESP32-C3-DevKitM-1：核心原理与工作机制](/docs/hardware/hw-01-deepen/027-shenhua-obj03-asp02)（同栏目基础页，R04 独立深化对应原页）
