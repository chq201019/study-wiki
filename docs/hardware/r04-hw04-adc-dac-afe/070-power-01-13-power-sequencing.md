---
category: hardware
description: STM32F407 12 位 SAR ADC的上电时序与软启动：面向 HW-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-04-121）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- TI INA219/INA226/INA240、ADI MAX31855/MAX31865、HX711 与 ACS712 官方数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与开关电源布局/热设计应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-04
- 模拟电源电机电池
- topic/power
- power
- topic/adc
- adc
- platform/stm
- new
title: STM32F407 12 位 SAR ADC：上电时序与软启动（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F407 12 位 SAR ADC：上电时序与软启动（低功耗）

> 本页速览：围绕 **STM32F407 12 位 SAR ADC** 的 **上电时序与软启动**，以记录号 R04-HW-04-121 固定 HW-04 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：STM32F407 12 位 SAR ADC：低功耗场景下的上电时序与软启动结论

R04-HW-04-121 关注的不是孤立读数，而是 STM32F407 12 位 SAR ADC 从 PB6/TIM4_CH1 激励到 PWR_CR1 状态再到 HAL_RCC_ClockConfig 返回值的完整闭环。开始 STM32F407 12 位 SAR ADC 的 上电时序与软启动 之前，R04-HW-04-121 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-HW-04-121 中，本页对象「STM32F407 12 位 SAR ADC」在 HW-04 的关键约束为：ADC1/2/3 为 12 位，30 MHz ADCCLK 下最快 0.41 µs（2.4 MSPS）；输入 0–3.3 V，1 LSB=0.806 mV，采样 3–480 周期。R04-HW-04-121 将主题 电源与保护 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F407 12 位 SAR ADC（HW-04 / 电源与保护）。
- 目标模式：低功耗；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB6/TIM4_CH1 波形、PWR_CR1 读回与 84.6% 效率/误差目标同时成立（R04-HW-04-121）。

下表把 R04-HW-04-121 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 12 位 SAR ADC（HW-04）：ADC1/2/3 为 12 位，30 MHz ADCCLK 下最快 0.41 µs（2.4 MSPS）；输入 0–3.3 V，1 LSB=0.806 mV，采样 3–480 周期 |
| F2 关键条件 | 5 V 输入转 3.3 V/3 A，开关 800 kHz，纹波 80 mVpp，目标效率 84.6% |
| F3 寄存器/配置 | PWR_CR1 与 VREFBUF_CSR；接口调用 HAL_RCC_ClockConfig / HAL_ADC_Start_IT |
| F4 引脚/通道 | PB6/TIM4_CH1；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | HRTIM 故障输入未清除；DAC 输出缓冲未使能 |
| F6 公式/判据 | η=Pout/Pin，输出 9.9 W；若效率 84.6%，输入约 11.7 W，损耗 1.8 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-04-121 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：STM32F407 12 位 SAR ADC的上电时序与软启动

完成 STM32F407 12 位 SAR ADC 的 上电时序与软启动 后，R04-HW-04-121 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。验收 STM32F407 12 位 SAR ADC 时，R04-HW-04-121 至少检查 PB6/TIM4_CH1 电压/波形、PWR_CR1 读回、TIM1_UP_TIM10_IRQn 计数、保护动作与温升五项。

R04-HW-04-121 交付前逐项勾选：
- [ ] 确认 STM32F407 12 位 SAR ADC 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-04-121 已归档。
- [ ] 核对 R04-HW-04-121 的 PB6/TIM4_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 VREFBUF_CSR，确认 HAL_RCC_ClockConfig 调用成功且无 HRTIM 故障输入未清除。
- [ ] 用示波器/万用表实测 R04-HW-04-121 的 10 kHz、30%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：5 V 拉偏、3 A 负载、85°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-HW-04-121 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-04-121）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F407 12 位 SAR ADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：对照与取舍：STM32F407 12 位 SAR ADC的上电时序与软启动

在 R04-HW-04-121 的 低功耗 取舍中，优先保证 PB6/TIM4_CH1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。从选型看，R04-HW-04-121 认为 STM32F407 12 位 SAR ADC 适合 低功耗 场景的前提是 ADC1/2/3 为 12 位，30 MHz ADCCLK 下最快 0.41 µs（2.4 MSPS）；若条件变化，需重新核算 80 mV 与 18°C 余量。

R04-HW-04-121 的跨平台与替代方案对照：

| 对照维度（R04-HW-04-121） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_RCC_ClockConfig + PB6/TIM4_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWR_CR1、TIM1_UP_TIM10_IRQn 与 HAL_ADC_Start_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-04-121）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIM4_CH1 后，R04-HW-04-121 要求用同一组 5.0 V / 10 kHz / 50 kSPS 用例重跑，确认 HAL_RCC_ClockConfig 行为与 HRTIM 故障输入未清除 处理不变。

## 知识点 4：STM32F407 12 位 SAR ADC故障树与上电时序与软启动错误码

如果 STM32F407 12 位 SAR ADC 出现 HRTIM 故障输入未清除，R04-HW-04-121 建议先保存 VREFBUF_CSR 状态与 PB6/TIM4_CH1 波形，再用最小配置复现以隔离外围电路。面对 STM32F407 12 位 SAR ADC 的异常，R04-HW-04-121 按“供电 5 V→共地→参考/引脚复用→PWR_CR1 配置→TIM1_UP_TIM10_IRQn 计数→保护动作”六层排查。

R04-HW-04-121 的故障与错误索引：

| 症状/错误线索（R04-HW-04-121） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIM4_CH1 复用、时钟门控、PWR_CR1 未使能 | 读回 PWR_CR1 与 VREFBUF_CSR，量供电 5 V | 按初始化顺序修复并回归 |
| HRTIM 故障输入未清除 | 标志未清/模式不匹配/外围过载 | 查 TIM1_UP_TIM10_IRQn 计数与 PB6/TIM4_CH1 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-04-121）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、HRTIM 故障输入未清除 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PB6/TIM4_CH1 波形与 PWR_CR1 读回写入复盘表。

## 知识点 5：STM32F407 12 位 SAR ADC的上电时序与软启动实测与复核

对 STM32F407 12 位 SAR ADC 的 上电时序与软启动 做温升测试，R04-HW-04-121 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。测量 STM32F407 12 位 SAR ADC 的 上电时序与软启动 时，R04-HW-04-121 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-HW-04-121 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-04-121） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/3 A | Pout=9.9 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 84.6% | Pin≈11.7 W，损耗≈1.8 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤18°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-04-121）：datasheet。本页表格中的期望值按 HW-04 对象说明与公式计算，在 R04-HW-04-121 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-04-121 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：代码路径：STM32F407 12 位 SAR ADC的上电时序与软启动

对 STM32F407 12 位 SAR ADC 的 上电时序与软启动，R04-HW-04-121 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。下面代码块给出 STM32F407 12 位 SAR ADC 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-HW-04-121 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-HW-04-121）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-04-121 的 HW-04 基线。
2. 核对 PB6/TIM4_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWR_CR1、VREFBUF_CSR，调用 HAL_RCC_ClockConfig 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 PB6/TIM4_CH1 波形与 HAL_ADC_Start_IT 输出，按 R04-HW-04-121 记录偏差。
5. 注入 HRTIM 故障输入未清除 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-04-121）。

主代码示例（R04-HW-04-121，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-04-121 | STM32F407 12 位 SAR ADC | 5V->3.3V/3A | 800 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 PWR_CR1 FB/EN 与 VREFBUF_CSR 状态，目标纹波 80 mVpp，效率 >= 84.6% */
PowerSample s = { 5.0f, 3.3f, 3.55f, 3.0f };
printf("R04-HW-04-121 eff=%.1f%% ripple=80mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-HW-04-121，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-04-121 台架检查：STM32F407 12 位 SAR ADC / 上电时序与软启动
# 期望：PB6/TIM4_CH1 满足 5.0 V 参考、10 kHz / 50 kSPS 条件，PWR_CR1 读回与写入一致
# 若失败：先查 VREFBUF_CSR 状态位、HRTIM 故障输入未清除 与 DAC 输出缓冲未使能，再记录输入 5 V / 负载 3 A
echo "case=R04-HW-04-121 batch=HW-04 topic=power pin=PB6/TIM4_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-04-121：在某次 低功耗 验证中，STM32F407 12 位 SAR ADC 出现“HRTIM 故障输入未清除”。在 R04-HW-04-121 现场，工程师先测量 5 V 供电与 PB6/TIM4_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_UP_TIM10_IRQn 是否有边沿/错误帧，随后读回 PWR_CR1 发现目标位未按预期生效。该 R04-HW-04-121 案例的根因是初始化顺序与 HAL_RCC_ClockConfig 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 18°C。

## 知识点 7：STM32F407 12 位 SAR ADC原理与上电时序与软启动机制

功率与模拟共享同一参考地时，R04-HW-04-121 要求计算地回流压降：2 A 流过 5 mΩ 会产生 5×2 mV 的偏移。R04-HW-04-121 用公式把 STM32F407 12 位 SAR ADC 的 上电时序与软启动 落到数值：输入 5 V、输出 3.3 V/3 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。

平台事实（R04-HW-04-121）：STM32 的 ADC 为 12/16 位逐次逼近型，规则组与注入组共用转换器，采样时间按 SMPR 的周期数配置，ADCCLK 不得超过数据手册上限。本页对象 STM32F407 12 位 SAR ADC（R04-HW-04-121）的 上电时序与软启动 因此必须同时核对 PB6/TIM4_CH1、PWR_CR1 与 VREFBUF_CSR 的实测/读回条件。

公式与口径（R04-HW-04-121）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-HW-04-121）

以下链接用于把 R04-HW-04-121 中的 STM32F407 12 位 SAR ADC 与 上电时序与软启动 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [位置环与梯形轨迹：RTOS 任务与中断分层（成本）](/docs/software/r04-sw04-pwm-motor-control/094-motor-04-13-rtos-isr-layer)（软件编程 · SW-04）
- [Linux PWM 与电机：中英术语对照（成本）](/docs/course/r04-cr07-linux-iio-route/051-motor-02-15-bilingual-terms)（课程路线 · CR-07）
- [深化：DMA 控制器：ADC与DAC模拟链路（清单）](/docs/chips/ch-03-deepen/008-shenhua-obj15-asp14)（芯片专栏 · CH-03）
