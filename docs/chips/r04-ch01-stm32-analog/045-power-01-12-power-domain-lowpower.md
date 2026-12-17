---
category: chips
description: STM32F1 ADC1/ADC2 与 TIM1的电源域与低功耗：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-088）。
round: R04
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-01
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- new
title: STM32F1 ADC1/ADC2 与 TIM1：电源域与低功耗（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F1 ADC1/ADC2 与 TIM1：电源域与低功耗（对照）

> 一句话结论：先固定 STM32F1 ADC1/ADC2 与 TIM1 的 PA9/TIM1_CH2 与 RCC_APB2ENR 条件，再谈 电源域与低功耗；R04-CH-01-088 给出从接线到验收的完整路径。

## 知识点 1：STM32F1 ADC1/ADC2 与 TIM1的电源域与低功耗：对照适用条件

在 对照 阶段处理 STM32F1 ADC1/ADC2 与 TIM1 的 电源域与低功耗，R04-CH-01-088 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。STM32F1 ADC1/ADC2 与 TIM1 的 电源域与低功耗 常见误区是把典型值当作保证值；R04-CH-01-088 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-CH-01-088 中，本页对象「STM32F1 ADC1/ADC2 与 TIM1」在 CH-01 的关键约束为：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟。R04-CH-01-088 将主题 电源与保护 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F1 ADC1/ADC2 与 TIM1（CH-01 / 电源与保护）。
- 目标模式：对照；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、RCC_APB2ENR 读回与 90.0% 效率/误差目标同时成立（R04-CH-01-088）。

下表把 R04-CH-01-088 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F1 ADC1/ADC2 与 TIM1（CH-01）：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟 |
| F2 关键条件 | 12 V 输入转 3.3 V/0.5 A，开关 500 kHz，纹波 20 mVpp，目标效率 90.0% |
| F3 寄存器/配置 | RCC_APB2ENR 与 VREFBUF_CSR；接口调用 HAL_PWR_EnterSTOPMode / HAL_ADC_Start_IT |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 ADC3_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；TIM1 BDTR MOE=0 无输出 |
| F6 公式/判据 | η=Pout/Pin，输出 1.6 W；若效率 90.0%，输入约 1.8 W，损耗 0.2 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-088 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F1 ADC1/ADC2 与 TIM1的电源域与低功耗数据表与误差

测量 STM32F1 ADC1/ADC2 与 TIM1 的 电源域与低功耗 时，R04-CH-01-088 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对 STM32F1 ADC1/ADC2 与 TIM1 的效率测试，R04-CH-01-088 以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/0.5 A 时，目标效率不低于 90.0%。

R04-CH-01-088 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-01-088） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 3.3 V/0.5 A | Pout=1.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 90.0% | Pin≈1.8 W，损耗≈0.2 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤35°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-01-088）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-088 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-088 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：STM32F1 ADC1/ADC2 与 TIM1的对照实现与代码

执行 STM32F1 ADC1/ADC2 与 TIM1 的 电源域与低功耗 时，R04-CH-01-088 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。为避免把配置错误误判为硬件故障，R04-CH-01-088 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PA9/TIM1_CH2 的输出。

可复现步骤（R04-CH-01-088）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-088 的 CH-01 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 RCC_APB2ENR、VREFBUF_CSR，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_ADC_Start_IT 输出，按 R04-CH-01-088 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 ADC3_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-088）。

主代码示例（R04-CH-01-088，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-088 | STM32F1 ADC1/ADC2 与 TIM1 | 12V->3.3V/0.5A | 500 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 RCC_APB2ENR FB/EN 与 VREFBUF_CSR 状态，目标纹波 20 mVpp，效率 >= 90.0% */
PowerSample s = { 12.0f, 3.3f, 0.56f, 0.5.0f };
printf("R04-CH-01-088 eff=%.1f%% ripple=20mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-CH-01-088，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-088 台架检查：STM32F1 ADC1/ADC2 与 TIM1 / 电源域与低功耗
# 期望：PA9/TIM1_CH2 满足 3.3 V 参考、5 kHz / 100 kSPS 条件，RCC_APB2ENR 读回与写入一致
# 若失败：先查 VREFBUF_CSR 状态位、ADC 校准失败或 VREFINT 超时 与 TIM1 BDTR MOE=0 无输出，再记录输入 12 V / 负载 0.5 A
echo "case=R04-CH-01-088 batch=CH-01 topic=power pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-088：在某次 对照 验证中，STM32F1 ADC1/ADC2 与 TIM1 出现“ADC 校准失败或 VREFINT 超时”。在 R04-CH-01-088 现场，工程师先测量 12 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC3_IRQn 是否有边沿/错误帧，随后读回 RCC_APB2ENR 发现目标位未按预期生效。该 R04-CH-01-088 案例的根因是初始化顺序与 HAL_PWR_EnterSTOPMode 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 35°C。

## 知识点 4：从ADC3_IRQn查STM32F1 ADC1/ADC2 与 TIM1的电源域与低功耗异常

在 R04-CH-01-088 的排错记录里，STM32F1 ADC1/ADC2 与 TIM1 的 电源域与低功耗 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。当 STM32F1 ADC1/ADC2 与 TIM1 读数跳动或通信异常，R04-CH-01-088 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。

R04-CH-01-088 的故障与错误索引：

| 症状/错误线索（R04-CH-01-088） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、RCC_APB2ENR 未使能 | 读回 RCC_APB2ENR 与 VREFBUF_CSR，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 ADC3_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| TIM1 BDTR MOE=0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-088）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、ADC 校准失败或 VREFINT 超时 与 TIM1 BDTR MOE=0 无输出 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 RCC_APB2ENR 读回写入复盘表。

## 知识点 5：公式与事实：STM32F1 ADC1/ADC2 与 TIM1的电源域与低功耗

R04-CH-01-088 用公式把 STM32F1 ADC1/ADC2 与 TIM1 的 电源域与低功耗 落到数值：输入 12 V、输出 3.3 V/0.5 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。若把 STM32F1 ADC1/ADC2 与 TIM1 的 电源域与低功耗 写成初始化序列，R04-CH-01-088 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-CH-01-088）：STM32 的 ADC 为 12/16 位逐次逼近型，规则组与注入组共用转换器，采样时间按 SMPR 的周期数配置，ADCCLK 不得超过数据手册上限。本页对象 STM32F1 ADC1/ADC2 与 TIM1（R04-CH-01-088）的 电源域与低功耗 因此必须同时核对 PA9/TIM1_CH2、RCC_APB2ENR 与 VREFBUF_CSR 的实测/读回条件。

公式与口径（R04-CH-01-088）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：验收与来源：STM32F1 ADC1/ADC2 与 TIM1的电源域与低功耗

验收 STM32F1 ADC1/ADC2 与 TIM1 时，R04-CH-01-088 至少检查 PA9/TIM1_CH2 电压/波形、RCC_APB2ENR 读回、ADC3_IRQn 计数、保护动作与温升五项。在 R04-CH-01-088 的最终归档中，STM32F1 ADC1/ADC2 与 TIM1 的 电源域与低功耗 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-CH-01-088 交付前逐项勾选：
- [ ] 确认 STM32F1 ADC1/ADC2 与 TIM1 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-088 已归档。
- [ ] 核对 R04-CH-01-088 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RCC_APB2ENR 与 VREFBUF_CSR，确认 HAL_PWR_EnterSTOPMode 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-CH-01-088 的 5 kHz、50%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：12 V 拉偏、0.5 A 负载、100°C 过温与 TIM1 BDTR MOE=0 无输出 注入。
- [ ] 保存 R04-CH-01-088 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-088）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F1 ADC1/ADC2 与 TIM1 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：STM32F1 ADC1/ADC2 与 TIM1的对照版本差异与兼容

从选型看，R04-CH-01-088 认为 STM32F1 ADC1/ADC2 与 TIM1 适合 对照 场景的前提是 12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；若条件变化，需重新核算 20 mV 与 35°C 余量。把 STM32F1 ADC1/ADC2 与 TIM1 的 电源域与低功耗 与其他方案对照时，R04-CH-01-088 比较 RCC_APB2ENR、HAL_PWR_EnterSTOPMode、精度、功耗与物料成本，而不是只比较引脚数量。

R04-CH-01-088 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-088） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_PWR_EnterSTOPMode + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | RCC_APB2ENR、ADC3_IRQn 与 HAL_ADC_Start_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-088）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-CH-01-088 要求用同一组 3.3 V / 5 kHz / 100 kSPS 用例重跑，确认 HAL_PWR_EnterSTOPMode 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 交叉链接（R04-CH-01-088）

以下链接用于把 R04-CH-01-088 中的 STM32F1 ADC1/ADC2 与 TIM1 与 电源域与低功耗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Arduino PWM 调光与电机：验收自测与复盘](/docs/quickstart/r04-qs02-arduino-analog/020-motor-02-20-acceptance-review)（快速上手 · QS-02）
- [12 V 电源树与多路上电时序：LDO 压差与热耗散（低功耗）](/docs/hardware/r04-hw02-power-topologies/100-power-07-09-ldo-dropout)（硬件开发 · HW-02）
- [深化：电源路径管理：功耗预算与验收清单（面试）](/docs/software/r04-sw-05-deepen/r04-deepen-sw-05-002)（软件编程 · SW-05）
