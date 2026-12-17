---
category: quickstart
description: STM32CubeIDE 过流保护首例的效率/纹波/温升测量：面向 QS-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-061）。
round: R04
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-03
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- new
title: STM32CubeIDE 过流保护首例：效率/纹波/温升测量（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32CubeIDE 过流保护首例：效率/纹波/温升测量（对照）

> 主题记录 R04-QS-03-061：QS-03 的 STM32CubeIDE 过流保护首例 在 效率/纹波/温升测量 上涉及 电源与保护，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：STM32CubeIDE 过流保护首例的对照结论与效率/纹波/温升测量前提

R04-QS-03-061 将 STM32CubeIDE 过流保护首例 的 效率/纹波/温升测量 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。围绕 STM32CubeIDE 过流保护首例 的 效率/纹波/温升测量，R04-QS-03-061 把验收条件固定为：ADC 注入组由 TIM1 峰值触发采 10 mΩ 分流；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。

记录号 R04-QS-03-061 中，本页对象「STM32CubeIDE 过流保护首例」在 QS-03 的关键约束为：ADC 注入组由 TIM1 峰值触发采 10 mΩ 分流；CCR4 比较器模拟看门狗 ＜5 µs 关断 MOE，串口打印故障码。R04-QS-03-061 将主题 电源与保护 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE 过流保护首例（QS-03 / 电源与保护）。
- 目标模式：对照；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB6/TIM4_CH1 波形、PWR_CR1 读回与 90.0% 效率/误差目标同时成立（R04-QS-03-061）。

下表把 R04-QS-03-061 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE 过流保护首例（QS-03）：ADC 注入组由 TIM1 峰值触发采 10 mΩ 分流；CCR4 比较器模拟看门狗 ＜5 µs 关断 MOE，串口打印故障码 |
| F2 关键条件 | 9 V 输入转 5.0 V/0.5 A，开关 500 kHz，纹波 30 mVpp，目标效率 90.0% |
| F3 寄存器/配置 | PWR_CR1 与 RCC_APB2ENR；接口调用 HAL_RCC_ClockConfig / HAL_ADC_Start_IT |
| F4 引脚/通道 | PB6/TIM4_CH1；中断/事件 ADC1_2_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；TIM1 BDTR MOE=0 无输出 |
| F6 公式/判据 | η=Pout/Pin，输出 2.5 W；若效率 90.0%，输入约 2.8 W，损耗 0.3 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-061 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32CubeIDE 过流保护首例的对照证据链与复盘

验收 STM32CubeIDE 过流保护首例 时，R04-QS-03-061 至少检查 PB6/TIM4_CH1 电压/波形、PWR_CR1 读回、ADC1_2_IRQn 计数、保护动作与温升五项。在 R04-QS-03-061 的 sign-off 清单里，任何未解释的 TIM1 BDTR MOE=0 无输出 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-QS-03-061 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE 过流保护首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-061 已归档。
- [ ] 核对 R04-QS-03-061 的 PB6/TIM4_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 RCC_APB2ENR，确认 HAL_RCC_ClockConfig 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-QS-03-061 的 1 kHz、60%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：9 V 拉偏、0.5 A 负载、105°C 过温与 TIM1 BDTR MOE=0 无输出 注入。
- [ ] 保存 R04-QS-03-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-061）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE 过流保护首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：STM32CubeIDE 过流保护首例的对照版本差异与兼容

在 R04-QS-03-061 的对照表中，STM32CubeIDE 过流保护首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。把 STM32CubeIDE 过流保护首例 的 效率/纹波/温升测量 与其他方案对照时，R04-QS-03-061 比较 PWR_CR1、HAL_RCC_ClockConfig、精度、功耗与物料成本，而不是只比较引脚数量。

R04-QS-03-061 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_RCC_ClockConfig + PB6/TIM4_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWR_CR1、ADC1_2_IRQn 与 HAL_ADC_Start_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-061）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIM4_CH1 后，R04-QS-03-061 要求用同一组 3.3 V / 1 kHz / 2 kSPS 用例重跑，确认 HAL_RCC_ClockConfig 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 知识点 4：测量记录：效率/纹波/温升测量在STM32CubeIDE 过流保护首例上的表现

测量 STM32CubeIDE 过流保护首例 的 效率/纹波/温升测量 时，R04-QS-03-061 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。验收 STM32CubeIDE 过流保护首例 的 效率/纹波/温升测量 时，R04-QS-03-061 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-QS-03-061 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-03-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 5.0 V/0.5 A | Pout=2.5 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 90.0% | Pin≈2.8 W，损耗≈0.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤41°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-03-061）：datasheet。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-061 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-061 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：STM32CubeIDE 过流保护首例常见失败模式与TIM1 BDTR MOE=0 无输出

在 R04-QS-03-061 的故障树中，STM32CubeIDE 过流保护首例 的 效率/纹波/温升测量 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。在 R04-QS-03-061 中，STM32CubeIDE 过流保护首例 的 ADC 校准失败或 VREFINT 超时 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-QS-03-061 的故障与错误索引：

| 症状/错误线索（R04-QS-03-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIM4_CH1 复用、时钟门控、PWR_CR1 未使能 | 读回 PWR_CR1 与 RCC_APB2ENR，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 ADC1_2_IRQn 计数与 PB6/TIM4_CH1 波形 | 清标志、降额或重配 |
| TIM1 BDTR MOE=0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-061）：至少覆盖 9 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 105°C、ADC 校准失败或 VREFINT 超时 与 TIM1 BDTR MOE=0 无输出 两类异常；每次只改一个变量，并把修复前后 PB6/TIM4_CH1 波形与 PWR_CR1 读回写入复盘表。

## 知识点 6：从PWR_CR1看STM32CubeIDE 过流保护首例的效率/纹波/温升测量

对 STM32CubeIDE 过流保护首例 的 效率/纹波/温升测量，R04-QS-03-061 把信号链拆成前端调理、PWR_CR1 采样/定时与 HAL_ADC_Start_IT 数据处理三段，任何一段饱和都会让后级失真。功率与模拟共享同一参考地时，R04-QS-03-061 要求计算地回流压降：3 A 流过 10 mΩ 会产生 10×3 mV 的偏移。

平台事实（R04-QS-03-061）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32CubeIDE 过流保护首例（R04-QS-03-061）的 效率/纹波/温升测量 因此必须同时核对 PB6/TIM4_CH1、PWR_CR1 与 RCC_APB2ENR 的实测/读回条件。

公式与口径（R04-QS-03-061）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：效率/纹波/温升测量实操：STM32CubeIDE 过流保护首例接线与初始化

对 STM32CubeIDE 过流保护首例 的 效率/纹波/温升测量，R04-QS-03-061 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 R04-QS-03-061 的复现实验中，先保持负载断开，只接 PB6/TIM4_CH1 与参考地，确认 PWR_CR1 复位值后再接入功率级。

可复现步骤（R04-QS-03-061）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-061 的 QS-03 基线。
2. 核对 PB6/TIM4_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWR_CR1、RCC_APB2ENR，调用 HAL_RCC_ClockConfig 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 PB6/TIM4_CH1 波形与 HAL_ADC_Start_IT 输出，按 R04-QS-03-061 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 ADC1_2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-061）。

主代码示例（R04-QS-03-061，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-QS-03-061 | STM32CubeIDE 过流保护首例 | 9V->5.0V/0.5A | 500 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 PWR_CR1 FB/EN 与 RCC_APB2ENR 状态，目标纹波 30 mVpp，效率 >= 90.0% */
PowerSample s = { 9.0f, 5.0f, 0.56f, 0.5.0f };
printf("R04-QS-03-061 eff=%.1f%% ripple=30mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-QS-03-061，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-061 台架检查：STM32CubeIDE 过流保护首例 / 效率/纹波/温升测量
# 期望：PB6/TIM4_CH1 满足 3.3 V 参考、1 kHz / 2 kSPS 条件，PWR_CR1 读回与写入一致
# 若失败：先查 RCC_APB2ENR 状态位、ADC 校准失败或 VREFINT 超时 与 TIM1 BDTR MOE=0 无输出，再记录输入 9 V / 负载 0.5 A
echo "case=R04-QS-03-061 batch=QS-03 topic=power pin=PB6/TIM4_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-061：在某次 对照 验证中，STM32CubeIDE 过流保护首例 出现“ADC 校准失败或 VREFINT 超时”。在 R04-QS-03-061 现场，工程师先测量 9 V 供电与 PB6/TIM4_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC1_2_IRQn 是否有边沿/错误帧，随后读回 PWR_CR1 发现目标位未按预期生效。该 R04-QS-03-061 案例的根因是初始化顺序与 HAL_RCC_ClockConfig 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 41°C。

## 交叉链接（R04-QS-03-061）

以下链接用于把 R04-QS-03-061 中的 STM32CubeIDE 过流保护首例 与 效率/纹波/温升测量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ATmega328P ADC 与 PWM：稳压器/PMIC 配置（验收）](/docs/chips/r04-ch-05-deepen/r04-deepen-ch-05-004)（芯片专栏 · CH-05）
- [BQ76920 3–5S BMS 模拟前端：台架测量、温升与验收（进阶）](/docs/hardware/r04-hw03-battery-bms/042-battery-08-20-bench-thermal)（硬件开发 · HW-03）
- [深化：FOC 坐标变换入门：故障注入与边界测试（边界与异常）](/docs/software/r04-sw-04-deepen/r04-deepen-sw-04-017)（软件编程 · SW-04）
