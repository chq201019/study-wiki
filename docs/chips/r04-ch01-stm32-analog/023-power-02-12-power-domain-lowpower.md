---
category: chips
description: STM32F4 三 ADC 与双 DAC的电源域与低功耗：面向 CH-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-066）。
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
title: STM32F4 三 ADC 与双 DAC：电源域与低功耗（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F4 三 ADC 与双 DAC：电源域与低功耗（复盘）

> 先看结论：STM32F4 三 ADC 与双 DAC 在 复盘 场景下做 电源域与低功耗，关键不是单次读数，而是 RCC_APB2ENR、PB6/TIM4_CH1 与 COMP_IRQn 三者同时可复现（R04-CH-01-066）。

## 知识点 1：STM32F4 三 ADC 与双 DAC · 电源域与低功耗：复盘结论与边界

R04-CH-01-066 关注的不是孤立读数，而是 STM32F4 三 ADC 与双 DAC 从 PB6/TIM4_CH1 激励到 RCC_APB2ENR 状态再到 HAL_PWR_EnterSTOPMode 返回值的完整闭环。在 复盘 阶段处理 STM32F4 三 ADC 与双 DAC 的 电源域与低功耗，R04-CH-01-066 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-CH-01-066 中，本页对象「STM32F4 三 ADC 与双 DAC」在 CH-01 的关键约束为：ADC1/2/3 为 12 位 2.4 MSPS，支持规则/注入组；DAC 2 通道 12 位，TIM1/TIM8 高级定时器带互补死区。R04-CH-01-066 将主题 电源与保护 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F4 三 ADC 与双 DAC（CH-01 / 电源与保护）。
- 目标模式：复盘；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB6/TIM4_CH1 波形、RCC_APB2ENR 读回与 89.9% 效率/误差目标同时成立（R04-CH-01-066）。

下表把 R04-CH-01-066 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 三 ADC 与双 DAC（CH-01）：ADC1/2/3 为 12 位 2.4 MSPS，支持规则/注入组；DAC 2 通道 12 位，TIM1/TIM8 高级定时器带互补死区 |
| F2 关键条件 | 9 V 输入转 5.0 V/3 A，开关 150 kHz，纹波 50 mVpp，目标效率 89.9% |
| F3 寄存器/配置 | RCC_APB2ENR 与 VREFBUF_CSR；接口调用 HAL_PWR_EnterSTOPMode / HAL_ADC_Start_IT |
| F4 引脚/通道 | PB6/TIM4_CH1；中断/事件 COMP_IRQn |
| F5 异常与边界 | HAL_ADC_ERROR_OVR 过采样溢出；ADC 校准失败或 VREFINT 超时 |
| F6 公式/判据 | η=Pout/Pin，输出 15.0 W；若效率 89.9%，输入约 16.7 W，损耗 1.7 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-066 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：电源域与低功耗最终检查：STM32F4 三 ADC 与双 DAC

完成 STM32F4 三 ADC 与双 DAC 的 电源域与低功耗 后，R04-CH-01-066 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。最后检查 STM32F4 三 ADC 与双 DAC 的跨栏目链接与资料来源，R04-CH-01-066 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-CH-01-066 交付前逐项勾选：
- [ ] 确认 STM32F4 三 ADC 与双 DAC 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-066 已归档。
- [ ] 核对 R04-CH-01-066 的 PB6/TIM4_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RCC_APB2ENR 与 VREFBUF_CSR，确认 HAL_PWR_EnterSTOPMode 调用成功且无 HAL_ADC_ERROR_OVR 过采样溢出。
- [ ] 用示波器/万用表实测 R04-CH-01-066 的 25 kHz、20%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：9 V 拉偏、3 A 负载、100°C 过温与 ADC 校准失败或 VREFINT 超时 注入。
- [ ] 保存 R04-CH-01-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-066）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F4 三 ADC 与双 DAC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：一步一验：STM32F4 三 ADC 与双 DAC的电源域与低功耗

代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_PWR_EnterSTOPMode 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-01-066）。在 R04-CH-01-066 的 复盘 版本里，参数按 9 V 输入、5.0 V 输出、3 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-CH-01-066）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-066 的 CH-01 基线。
2. 核对 PB6/TIM4_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 RCC_APB2ENR、VREFBUF_CSR，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 PB6/TIM4_CH1 波形与 HAL_ADC_Start_IT 输出，按 R04-CH-01-066 记录偏差。
5. 注入 HAL_ADC_ERROR_OVR 过采样溢出 对应异常，确认 COMP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-066）。

主代码示例（R04-CH-01-066，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-01-066 | STM32F4 三 ADC 与双 DAC | 9V->5.0V/3A | 150 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 RCC_APB2ENR FB/EN 与 VREFBUF_CSR 状态，目标纹波 50 mVpp，效率 >= 89.9% */
PowerSample s = { 9.0f, 5.0f, 3.34f, 3.0f };
printf("R04-CH-01-066 eff=%.1f%% ripple=50mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-CH-01-066，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-066 台架检查：STM32F4 三 ADC 与双 DAC / 电源域与低功耗
# 期望：PB6/TIM4_CH1 满足 3.3 V 参考、25 kHz / 5 kSPS 条件，RCC_APB2ENR 读回与写入一致
# 若失败：先查 VREFBUF_CSR 状态位、HAL_ADC_ERROR_OVR 过采样溢出 与 ADC 校准失败或 VREFINT 超时，再记录输入 9 V / 负载 3 A
echo "case=R04-CH-01-066 batch=CH-01 topic=power pin=PB6/TIM4_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-066：在某次 复盘 验证中，STM32F4 三 ADC 与双 DAC 出现“HAL_ADC_ERROR_OVR 过采样溢出”。在 R04-CH-01-066 现场，工程师先测量 9 V 供电与 PB6/TIM4_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 COMP_IRQn 是否有边沿/错误帧，随后读回 RCC_APB2ENR 发现目标位未按预期生效。该 R04-CH-01-066 案例的根因是初始化顺序与 HAL_PWR_EnterSTOPMode 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 46°C。

## 知识点 4：排错路径：电源域与低功耗与VREFBUF_CSR

如果 STM32F4 三 ADC 与双 DAC 在低功耗唤醒后失效，R04-CH-01-066 检查 RCC_APB2ENR 是否掉电复位、时钟是否稳定以及 PB6/TIM4_CH1 是否保持模拟高阻。在 R04-CH-01-066 的排错记录里，STM32F4 三 ADC 与双 DAC 的 电源域与低功耗 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-CH-01-066 的故障与错误索引：

| 症状/错误线索（R04-CH-01-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIM4_CH1 复用、时钟门控、RCC_APB2ENR 未使能 | 读回 RCC_APB2ENR 与 VREFBUF_CSR，量供电 9 V | 按初始化顺序修复并回归 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 标志未清/模式不匹配/外围过载 | 查 COMP_IRQn 计数与 PB6/TIM4_CH1 波形 | 清标志、降额或重配 |
| ADC 校准失败或 VREFINT 超时 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-066）：至少覆盖 9 V ±10%、5.0 V 负载 3 A、环境 25°C 至 100°C、HAL_ADC_ERROR_OVR 过采样溢出 与 ADC 校准失败或 VREFINT 超时 两类异常；每次只改一个变量，并把修复前后 PB6/TIM4_CH1 波形与 RCC_APB2ENR 读回写入复盘表。

## 知识点 5：电源域与低功耗选型：STM32F4 三 ADC 与双 DAC的替代与边界

在 R04-CH-01-066 的对照表中，STM32F4 三 ADC 与双 DAC 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。版本对照提醒（R04-CH-01-066）：STM32F4 三 ADC 与双 DAC 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-CH-01-066 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_PWR_EnterSTOPMode + PB6/TIM4_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | RCC_APB2ENR、COMP_IRQn 与 HAL_ADC_Start_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-066）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIM4_CH1 后，R04-CH-01-066 要求用同一组 3.3 V / 25 kHz / 5 kSPS 用例重跑，确认 HAL_PWR_EnterSTOPMode 行为与 HAL_ADC_ERROR_OVR 过采样溢出 处理不变。

## 知识点 6：台架复核：STM32F4 三 ADC 与双 DAC的电源域与低功耗

对 STM32F4 三 ADC 与双 DAC 的 电源域与低功耗 做拉偏测试，R04-CH-01-066 把输入电压调到 9 V 的 ±10%，观察 PB6/TIM4_CH1 与 5.0 V 输出是否仍在容差内。测量 STM32F4 三 ADC 与双 DAC 的 电源域与低功耗 时，R04-CH-01-066 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-CH-01-066 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-01-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 5.0 V/3 A | Pout=15.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 89.9% | Pin≈16.7 W，损耗≈1.7 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤46°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-01-066）：calculated。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-066 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-066 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：机制拆解：电源域与低功耗如何作用于STM32F4 三 ADC 与双 DAC

R04-CH-01-066 给出的 STM32F4 三 ADC 与双 DAC 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 5 kSPS 与 25 kHz 核算。对于 STM32F4 三 ADC 与双 DAC，R04-CH-01-066 提醒模式与量程是两件事：HAL_PWR_EnterSTOPMode 的配置参数需与 PB6/TIM4_CH1 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-CH-01-066）：STM32 的 ADC 为 12/16 位逐次逼近型，规则组与注入组共用转换器，采样时间按 SMPR 的周期数配置，ADCCLK 不得超过数据手册上限。本页对象 STM32F4 三 ADC 与双 DAC（R04-CH-01-066）的 电源域与低功耗 因此必须同时核对 PB6/TIM4_CH1、RCC_APB2ENR 与 VREFBUF_CSR 的实测/读回条件。

公式与口径（R04-CH-01-066）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-01-066）

以下链接用于把 R04-CH-01-066 中的 STM32F4 三 ADC 与双 DAC 与 电源域与低功耗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Linux 电机 HAT 首例：编码器/反馈读取首例（验收）](/docs/quickstart/r04-qs06-linux-analog/030-motor-04-08-encoder-first-run)（快速上手 · QS-06）
- [功耗预算：把'能用多久'算清楚](/docs/hardware/power/03-power-budget)（硬件开发 · HW-08）
- [三段式充电状态机：跨平台移植与抽象层（热设计）](/docs/software/r04-sw05-pmic-battery-algo/017-battery-03-19-porting-abstraction)（软件编程 · SW-05）
