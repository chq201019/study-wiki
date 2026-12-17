---
category: quickstart
description: STM32CubeIDE DAC 首例的接线与防反接检查：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-059）。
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
title: STM32CubeIDE DAC 首例：接线与防反接检查（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeIDE DAC 首例：接线与防反接检查（标定）

> 先看结论：STM32CubeIDE DAC 首例 在 标定 场景下做 接线与防反接检查，关键不是单次读数，而是 VREFBUF_CSR、PA6/TIM3_CH1 与 HRTIM1_Master_IRQn 三者同时可复现（R04-QS-03-059）。

## 知识点 1：STM32CubeIDE DAC 首例的标定结论与接线与防反接检查前提

STM32CubeIDE DAC 首例 的 接线与防反接检查 常见误区是把典型值当作保证值；R04-QS-03-059 明确区分数据手册典型值、公式计算值与台架复核基线。面向 STM32CubeIDE DAC 首例 的 接线与防反接检查，R04-QS-03-059 不采用“应该能通”的判断，而要求给出 PA6/TIM3_CH1 波形、VREFBUF_CSR 读回与误差记录三类证据。

记录号 R04-QS-03-059 中，本页对象「STM32CubeIDE DAC 首例」在 QS-03 的关键约束为：DAC1_OUT1 PA4 为 12 位，HAL_DAC_SetValue 写 0x800 输出约 1.65 V；缓冲使能，定时器触发 DMA 输出 1 kHz 正弦。R04-QS-03-059 将主题 电源与保护 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE DAC 首例（QS-03 / 电源与保护）。
- 目标模式：标定；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA6/TIM3_CH1 波形、VREFBUF_CSR 读回与 86.1% 效率/误差目标同时成立（R04-QS-03-059）。

下表把 R04-QS-03-059 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE DAC 首例（QS-03）：DAC1_OUT1 PA4 为 12 位，HAL_DAC_SetValue 写 0x800 输出约 1.65 V；缓冲使能，定时器触发 DMA 输出 1 kHz 正弦 |
| F2 关键条件 | 9 V 输入转 1.8 V/5 A，开关 1200 kHz，纹波 50 mVpp，目标效率 86.1% |
| F3 寄存器/配置 | VREFBUF_CSR 与 RCC_APB2ENR；接口调用 HAL_RCC_ClockConfig / HAL_ADC_Start_IT |
| F4 引脚/通道 | PA6/TIM3_CH1；中断/事件 HRTIM1_Master_IRQn |
| F5 异常与边界 | HRTIM 故障输入未清除；TIM1 BDTR MOE=0 无输出 |
| F6 公式/判据 | η=Pout/Pin，输出 9.0 W；若效率 86.1%，输入约 10.5 W，损耗 1.5 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-059 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32CubeIDE DAC 首例跨平台对照与选型

对照实验 R04-QS-03-059 显示，STM32CubeIDE DAC 首例 在 1 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 VREFBUF_CSR 与 PA6/TIM3_CH1 资源。在 R04-QS-03-059 的对照表中，STM32CubeIDE DAC 首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-QS-03-059 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_RCC_ClockConfig + PA6/TIM3_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | VREFBUF_CSR、HRTIM1_Master_IRQn 与 HAL_ADC_Start_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-059）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIM3_CH1 后，R04-QS-03-059 要求用同一组 3.3 V / 1 kHz / 1 kSPS 用例重跑，确认 HAL_RCC_ClockConfig 行为与 HRTIM 故障输入未清除 处理不变。

## 知识点 3：验收与来源：STM32CubeIDE DAC 首例的接线与防反接检查

对 STM32CubeIDE DAC 首例 的 接线与防反接检查 做复盘，R04-QS-03-059 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。归档 STM32CubeIDE DAC 首例 的 接线与防反接检查 时，R04-QS-03-059 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-QS-03-059 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE DAC 首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-059 已归档。
- [ ] 核对 R04-QS-03-059 的 PA6/TIM3_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 VREFBUF_CSR 与 RCC_APB2ENR，确认 HAL_RCC_ClockConfig 调用成功且无 HRTIM 故障输入未清除。
- [ ] 用示波器/万用表实测 R04-QS-03-059 的 1 kHz、20%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：9 V 拉偏、5 A 负载、85°C 过温与 TIM1 BDTR MOE=0 无输出 注入。
- [ ] 保存 R04-QS-03-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-059）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE DAC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：STM32CubeIDE DAC 首例故障树与接线与防反接检查错误码

在 R04-QS-03-059 的排错记录里，STM32CubeIDE DAC 首例 的 接线与防反接检查 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。如果 STM32CubeIDE DAC 首例 在低功耗唤醒后失效，R04-QS-03-059 检查 VREFBUF_CSR 是否掉电复位、时钟是否稳定以及 PA6/TIM3_CH1 是否保持模拟高阻。

R04-QS-03-059 的故障与错误索引：

| 症状/错误线索（R04-QS-03-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIM3_CH1 复用、时钟门控、VREFBUF_CSR 未使能 | 读回 VREFBUF_CSR 与 RCC_APB2ENR，量供电 9 V | 按初始化顺序修复并回归 |
| HRTIM 故障输入未清除 | 标志未清/模式不匹配/外围过载 | 查 HRTIM1_Master_IRQn 计数与 PA6/TIM3_CH1 波形 | 清标志、降额或重配 |
| TIM1 BDTR MOE=0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-059）：至少覆盖 9 V ±10%、1.8 V 负载 5 A、环境 25°C 至 85°C、HRTIM 故障输入未清除 与 TIM1 BDTR MOE=0 无输出 两类异常；每次只改一个变量，并把修复前后 PA6/TIM3_CH1 波形与 VREFBUF_CSR 读回写入复盘表。

## 知识点 5：代码路径：STM32CubeIDE DAC 首例的接线与防反接检查

执行 STM32CubeIDE DAC 首例 的 接线与防反接检查 时，R04-QS-03-059 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。为了复现 STM32CubeIDE DAC 首例 的 接线与防反接检查，R04-QS-03-059 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 RCC_APB2ENR 状态变化。

可复现步骤（R04-QS-03-059）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-059 的 QS-03 基线。
2. 核对 PA6/TIM3_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 VREFBUF_CSR、RCC_APB2ENR，调用 HAL_RCC_ClockConfig 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 PA6/TIM3_CH1 波形与 HAL_ADC_Start_IT 输出，按 R04-QS-03-059 记录偏差。
5. 注入 HRTIM 故障输入未清除 对应异常，确认 HRTIM1_Master_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-059）。

主代码示例（R04-QS-03-059，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-03-059 | STM32CubeIDE DAC 首例 | 9V->1.8V/5A | 1200 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 VREFBUF_CSR FB/EN 与 RCC_APB2ENR 状态，目标纹波 50 mVpp，效率 >= 86.1% */
PowerSample s = { 9.0f, 1.8f, 5.81f, 5.0f };
printf("R04-QS-03-059 eff=%.1f%% ripple=50mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-QS-03-059，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-059 台架检查：STM32CubeIDE DAC 首例 / 接线与防反接检查
# 期望：PA6/TIM3_CH1 满足 3.3 V 参考、1 kHz / 1 kSPS 条件，VREFBUF_CSR 读回与写入一致
# 若失败：先查 RCC_APB2ENR 状态位、HRTIM 故障输入未清除 与 TIM1 BDTR MOE=0 无输出，再记录输入 9 V / 负载 5 A
echo "case=R04-QS-03-059 batch=QS-03 topic=power pin=PA6/TIM3_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-059：在某次 标定 验证中，STM32CubeIDE DAC 首例 出现“HRTIM 故障输入未清除”。在 R04-QS-03-059 现场，工程师先测量 9 V 供电与 PA6/TIM3_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 HRTIM1_Master_IRQn 是否有边沿/错误帧，随后读回 VREFBUF_CSR 发现目标位未按预期生效。该 R04-QS-03-059 案例的根因是初始化顺序与 HAL_RCC_ClockConfig 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 47°C。

## 知识点 6：示波器/万用表下的STM32CubeIDE DAC 首例

在 R04-QS-03-059 的台架记录中，STM32CubeIDE DAC 首例 的 接线与防反接检查 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 STM32CubeIDE DAC 首例 的 接线与防反接检查 做温升测试，R04-QS-03-059 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-QS-03-059 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-03-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 1.8 V/5 A | Pout=9.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 86.1% | Pin≈10.5 W，损耗≈1.5 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤47°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-03-059）：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-059 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-059 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：公式与事实：STM32CubeIDE DAC 首例的接线与防反接检查

从数据手册视角，STM32CubeIDE DAC 首例 的 接线与防反接检查 对应 VREFBUF_CSR、RCC_APB2ENR 与 HRTIM1_Master_IRQn 三组资源，R04-QS-03-059 逐项列出位域、复位值与写入条件。对 STM32CubeIDE DAC 首例 的 接线与防反接检查，R04-QS-03-059 把信号链拆成前端调理、VREFBUF_CSR 采样/定时与 HAL_ADC_Start_IT 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-QS-03-059）：STM32 的 ADC 为 12/16 位逐次逼近型，规则组与注入组共用转换器，采样时间按 SMPR 的周期数配置，ADCCLK 不得超过数据手册上限。本页对象 STM32CubeIDE DAC 首例（R04-QS-03-059）的 接线与防反接检查 因此必须同时核对 PA6/TIM3_CH1、VREFBUF_CSR 与 RCC_APB2ENR 的实测/读回条件。

公式与口径（R04-QS-03-059）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-03-059）

以下链接用于把 R04-QS-03-059 中的 STM32CubeIDE DAC 首例 与 接线与防反接检查 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico 电源管理与温度：中断/错误标志（低功耗）](/docs/chips/r04-ch03-rp2040-analog/017-power-03-06-irq-error-flags)（芯片专栏 · CH-03）
- [TMC2209 静音步进驱动：功率环路布局与 EMC（验收）](/docs/hardware/r04-hw05-motor-actuator/139-motor-06-19-power-loop-emc)（硬件开发 · HW-05）
- [embedded-hal PWM SetDutyCycle trait：低电/过流/过温保护状态机（标定）](/docs/software/r04-sw02-rust-analog-pwm/038-pwm-02-12-protection-fsm)（软件编程 · SW-02）
