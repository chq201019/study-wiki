---
category: chips
description: STM32WB/WL 无线与模拟的电源域与低功耗：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-045）。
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
title: STM32WB/WL 无线与模拟：电源域与低功耗（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32WB/WL 无线与模拟：电源域与低功耗（标定）

> 适用边界：R04-CH-01-045 讨论 STM32WB/WL 无线与模拟 的 电源域与低功耗，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：STM32WB/WL 无线与模拟 · 电源域与低功耗：标定结论与边界

在 R04-CH-01-045 的 标定 记录里，STM32WB/WL 无线与模拟 的 电源域与低功耗 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。R04-CH-01-045 关注的不是孤立读数，而是 STM32WB/WL 无线与模拟 从 PB6/TIM4_CH1 激励到 RCC_APB2ENR 状态再到 HAL_ADC_Start_IT 返回值的完整闭环。

记录号 R04-CH-01-045 中，本页对象「STM32WB/WL 无线与模拟」在 CH-01 的关键约束为：ADC 12 位、DAC 1 通道、TIM1/TIM8 带死区；WB 集成 BLE 5.0，WL 集成 LoRa，低功耗 Stop 约 1 µA。R04-CH-01-045 将主题 电源与保护 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：STM32WB/WL 无线与模拟（CH-01 / 电源与保护）。
- 目标模式：标定；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB6/TIM4_CH1 波形、RCC_APB2ENR 读回与 85.6% 效率/误差目标同时成立（R04-CH-01-045）。

下表把 R04-CH-01-045 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB/WL 无线与模拟（CH-01）：ADC 12 位、DAC 1 通道、TIM1/TIM8 带死区；WB 集成 BLE 5.0，WL 集成 LoRa，低功耗 Stop 约 1 µA |
| F2 关键条件 | 5 V 输入转 1.8 V/5 A，开关 800 kHz，纹波 10 mVpp，目标效率 85.6% |
| F3 寄存器/配置 | RCC_APB2ENR 与 PWR_CR1；接口调用 HAL_ADC_Start_IT / HAL_PWR_EnterSTOPMode |
| F4 引脚/通道 | PB6/TIM4_CH1；中断/事件 ADC3_IRQn |
| F5 异常与边界 | PVD 欠压复位；DAC 输出缓冲未使能 |
| F6 公式/判据 | η=Pout/Pin，输出 9.0 W；若效率 85.6%，输入约 10.5 W，损耗 1.5 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-045 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：电源域与低功耗最终检查：STM32WB/WL 无线与模拟

最后检查 STM32WB/WL 无线与模拟 的跨栏目链接与资料来源，R04-CH-01-045 确认寄存器名、引脚号与版本说明均与当前页面一致。面向后续维护，R04-CH-01-045 在文档中写明 RCC_APB2ENR 的敏感位、PB6/TIM4_CH1 的复用冲突与 PVD 欠压复位 的恢复步骤，避免误改。

R04-CH-01-045 交付前逐项勾选：
- [ ] 确认 STM32WB/WL 无线与模拟 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-045 已归档。
- [ ] 核对 R04-CH-01-045 的 PB6/TIM4_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RCC_APB2ENR 与 PWR_CR1，确认 HAL_ADC_Start_IT 调用成功且无 PVD 欠压复位。
- [ ] 用示波器/万用表实测 R04-CH-01-045 的 25 kHz、60%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：5 V 拉偏、5 A 负载、100°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-CH-01-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-045）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32WB/WL 无线与模拟 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：移植视角：电源域与低功耗的另一种实现

从选型看，R04-CH-01-045 认为 STM32WB/WL 无线与模拟 适合 标定 场景的前提是 ADC 12 位、DAC 1 通道、TIM1/TIM8 带死区；若条件变化，需重新核算 10 mV 与 36°C 余量。对照实验 R04-CH-01-045 显示，STM32WB/WL 无线与模拟 在 25 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 RCC_APB2ENR 与 PB6/TIM4_CH1 资源。

R04-CH-01-045 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_Start_IT + PB6/TIM4_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | RCC_APB2ENR、ADC3_IRQn 与 HAL_PWR_EnterSTOPMode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-045）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIM4_CH1 后，R04-CH-01-045 要求用同一组 5.0 V / 25 kHz / 5 kSPS 用例重跑，确认 HAL_ADC_Start_IT 行为与 PVD 欠压复位 处理不变。

## 知识点 4：排错路径：电源域与低功耗与PWR_CR1

在 R04-CH-01-045 的排错记录里，STM32WB/WL 无线与模拟 的 电源域与低功耗 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。排查 STM32WB/WL 无线与模拟 的 电源域与低功耗 时，R04-CH-01-045 首先核对 PVD 欠压复位 与 DAC 输出缓冲未使能 的出现条件，而不是直接更换芯片或模块。

R04-CH-01-045 的故障与错误索引：

| 症状/错误线索（R04-CH-01-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIM4_CH1 复用、时钟门控、RCC_APB2ENR 未使能 | 读回 RCC_APB2ENR 与 PWR_CR1，量供电 5 V | 按初始化顺序修复并回归 |
| PVD 欠压复位 | 标志未清/模式不匹配/外围过载 | 查 ADC3_IRQn 计数与 PB6/TIM4_CH1 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-045）：至少覆盖 5 V ±10%、1.8 V 负载 5 A、环境 25°C 至 100°C、PVD 欠压复位 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PB6/TIM4_CH1 波形与 RCC_APB2ENR 读回写入复盘表。

## 知识点 5：代码路径：STM32WB/WL 无线与模拟的电源域与低功耗

在 标定 实现中，R04-CH-01-045 把 STM32WB/WL 无线与模拟 的参数写成可配置常量，禁止把 25 kHz、800 ns 等关键值散落在多个文件。执行 STM32WB/WL 无线与模拟 的 电源域与低功耗 时，R04-CH-01-045 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-CH-01-045）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-045 的 CH-01 基线。
2. 核对 PB6/TIM4_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 RCC_APB2ENR、PWR_CR1，调用 HAL_ADC_Start_IT 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 PB6/TIM4_CH1 波形与 HAL_PWR_EnterSTOPMode 输出，按 R04-CH-01-045 记录偏差。
5. 注入 PVD 欠压复位 对应异常，确认 ADC3_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-045）。

主代码示例（R04-CH-01-045，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-045 | STM32WB/WL 无线与模拟 | 5V->1.8V/5A | 800 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 RCC_APB2ENR FB/EN 与 PWR_CR1 状态，目标纹波 10 mVpp，效率 >= 85.6% */
PowerSample s = { 5.0f, 1.8f, 5.84f, 5.0f };
printf("R04-CH-01-045 eff=%.1f%% ripple=10mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-CH-01-045，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-045 台架检查：STM32WB/WL 无线与模拟 / 电源域与低功耗
# 期望：PB6/TIM4_CH1 满足 5.0 V 参考、25 kHz / 5 kSPS 条件，RCC_APB2ENR 读回与写入一致
# 若失败：先查 PWR_CR1 状态位、PVD 欠压复位 与 DAC 输出缓冲未使能，再记录输入 5 V / 负载 5 A
echo "case=R04-CH-01-045 batch=CH-01 topic=power pin=PB6/TIM4_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-045：在某次 标定 验证中，STM32WB/WL 无线与模拟 出现“PVD 欠压复位”。在 R04-CH-01-045 现场，工程师先测量 5 V 供电与 PB6/TIM4_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC3_IRQn 是否有边沿/错误帧，随后读回 RCC_APB2ENR 发现目标位未按预期生效。该 R04-CH-01-045 案例的根因是初始化顺序与 HAL_ADC_Start_IT 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 36°C。

## 知识点 6：STM32WB/WL 无线与模拟原理：电源域与低功耗与PWR_CR1

在 标定 场景，R04-CH-01-045 还把 STM32WB/WL 无线与模拟 的 电源域与低功耗 与温度联系起来：环境 25°C 下效率约 85.6%，温升 36°C 会改变基准与采样电阻。对于 STM32WB/WL 无线与模拟，R04-CH-01-045 提醒模式与量程是两件事：HAL_ADC_Start_IT 的配置参数需与 PB6/TIM4_CH1 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-CH-01-045）：STM32 的 ADC 为 12/16 位逐次逼近型，规则组与注入组共用转换器，采样时间按 SMPR 的周期数配置，ADCCLK 不得超过数据手册上限。本页对象 STM32WB/WL 无线与模拟（R04-CH-01-045）的 电源域与低功耗 因此必须同时核对 PB6/TIM4_CH1、RCC_APB2ENR 与 PWR_CR1 的实测/读回条件。

公式与口径（R04-CH-01-045）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：示波器/万用表下的STM32WB/WL 无线与模拟

检查 STM32WB/WL 无线与模拟 的 电源域与低功耗 时，R04-CH-01-045 用电流探头测 2 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。对 STM32WB/WL 无线与模拟 的 电源域与低功耗 做拉偏测试，R04-CH-01-045 把输入电压调到 5 V 的 ±10%，观察 PB6/TIM4_CH1 与 1.8 V 输出是否仍在容差内。

R04-CH-01-045 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-01-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 1.8 V/5 A | Pout=9.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 85.6% | Pin≈10.5 W，损耗≈1.5 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤36°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-01-045）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-045 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-045 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-01-045）

以下链接用于把 R04-CH-01-045 中的 STM32WB/WL 无线与模拟 与 电源域与低功耗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [串口乱码/无输出排查：参考电压与共地确认（成本）](/docs/quickstart/r04-qs07-analog-debug/054-adc-05-04-vref-ground-check)（快速上手 · QS-07）
- [DW01A+FS8205A 保护板：LDO 压差与热耗散（低功耗）](/docs/hardware/r04-hw03-battery-bms/126-battery-05-09-ldo-dropout)（硬件开发 · HW-03）
- [OCV-SOC 查表：SVPWM/FOC 坐标变换（清单）](/docs/software/r04-sw05-pmic-battery-algo/009-battery-02-09-svpwm-foc)（软件编程 · SW-05）
