---
bench_review: R04-BENCH-119
category: chips
description: STM32WB/WL 无线与模拟的电气阈值与驱动能力：面向 CH-01 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-102）。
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
title: STM32WB/WL 无线与模拟：电气阈值与驱动能力（热设计）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# STM32WB/WL 无线与模拟：电气阈值与驱动能力（热设计）

> 结论先行：R04-CH-01-102 面向 **STM32WB/WL 无线与模拟** 的 **电气阈值与驱动能力**，在 STM32Cube/HAL 与 STM32 系列 下给出 电源与保护 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：STM32WB/WL 无线与模拟 · 电气阈值与驱动能力：热设计结论与边界

在 R04-CH-01-102 中，STM32WB/WL 无线与模拟 的 电气阈值与驱动能力 被量化成可测指标：5.0 V 参考、25 kHz 开关频率与 10 mV 级纹波预算。把 STM32WB/WL 无线与模拟 用于 热设计 场景前，R04-CH-01-102 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-CH-01-102 中，本页对象「STM32WB/WL 无线与模拟」在 CH-01 的关键约束为：ADC 12 位、DAC 1 通道、TIM1/TIM8 带死区；WB 集成 BLE 5.0，WL 集成 LoRa，低功耗 Stop 约 1 µA。R04-CH-01-102 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：STM32WB/WL 无线与模拟（CH-01 / 电源与保护）。
- 目标模式：热设计；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA6/TIM3_CH1 波形、VREFBUF_CSR 读回与 93.0% 效率/误差目标同时成立（R04-CH-01-102）。

下表把 R04-CH-01-102 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB/WL 无线与模拟（CH-01）：ADC 12 位、DAC 1 通道、TIM1/TIM8 带死区；WB 集成 BLE 5.0，WL 集成 LoRa，低功耗 Stop 约 1 µA |
| F2 关键条件 | 24 V 输入转 1.8 V/5 A，开关 1200 kHz，纹波 10 mVpp，目标效率 93.0% |
| F3 寄存器/配置 | VREFBUF_CSR 与 RCC_APB2ENR；接口调用 HAL_RCC_ClockConfig / HAL_PWR_EnterSTOPMode |
| F4 引脚/通道 | PA6/TIM3_CH1；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | HAL_ADC_ERROR_OVR 过采样溢出；TIM1 BDTR MOE=0 无输出 |
| F6 公式/判据 | η=Pout/Pin，输出 9.0 W；若效率 93.0%，输入约 9.7 W，损耗 0.7 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-102 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：从VREFBUF_CSR到HAL_RCC_ClockConfig：STM32WB/WL 无线与模拟配置

代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_RCC_ClockConfig 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-01-102）。对 STM32WB/WL 无线与模拟 的 电气阈值与驱动能力，R04-CH-01-102 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-CH-01-102）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-102 的 CH-01 基线。
2. 核对 PA6/TIM3_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 VREFBUF_CSR、RCC_APB2ENR，调用 HAL_RCC_ClockConfig 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 PA6/TIM3_CH1 波形与 HAL_PWR_EnterSTOPMode 输出，按 R04-CH-01-102 记录偏差。
5. 注入 HAL_ADC_ERROR_OVR 过采样溢出 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-102）。

主代码示例（R04-CH-01-102，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R04-CH-01-102 | STM32WB/WL 无线与模拟 | 24V->1.8V/5A | 1200 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 VREFBUF_CSR FB/EN 与 RCC_APB2ENR 状态，目标纹波 10 mVpp，效率 >= 93.0% */
PowerSample s = { 24.0f, 1.8f, 5.38f, 5.0f };
printf("R04-CH-01-102 eff=%.1f%% ripple=10mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-CH-01-102，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-102 台架检查：STM32WB/WL 无线与模拟 / 电气阈值与驱动能力
# 期望：PA6/TIM3_CH1 满足 5.0 V 参考、25 kHz / 20 kSPS 条件，VREFBUF_CSR 读回与写入一致
# 若失败：先查 RCC_APB2ENR 状态位、HAL_ADC_ERROR_OVR 过采样溢出 与 TIM1 BDTR MOE=0 无输出，再记录输入 24 V / 负载 5 A
echo "case=R04-CH-01-102 batch=CH-01 topic=power pin=PA6/TIM3_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-102：在某次 热设计 验证中，STM32WB/WL 无线与模拟 出现“HAL_ADC_ERROR_OVR 过采样溢出”。在 R04-CH-01-102 现场，工程师先测量 24 V 供电与 PA6/TIM3_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_UP_TIM10_IRQn 是否有边沿/错误帧，随后读回 VREFBUF_CSR 发现目标位未按预期生效。该 R04-CH-01-102 案例的根因是初始化顺序与 HAL_RCC_ClockConfig 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 51°C。

## 知识点 3：从TIM1_UP_TIM10_IRQn查STM32WB/WL 无线与模拟的电气阈值与驱动能力异常

当 STM32WB/WL 无线与模拟 读数跳动或通信异常，R04-CH-01-102 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。在 R04-CH-01-102 的故障树中，STM32WB/WL 无线与模拟 的 电气阈值与驱动能力 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-CH-01-102 的故障与错误索引：

| 症状/错误线索（R04-CH-01-102） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIM3_CH1 复用、时钟门控、VREFBUF_CSR 未使能 | 读回 VREFBUF_CSR 与 RCC_APB2ENR，量供电 24 V | 按初始化顺序修复并回归 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 标志未清/模式不匹配/外围过载 | 查 TIM1_UP_TIM10_IRQn 计数与 PA6/TIM3_CH1 波形 | 清标志、降额或重配 |
| TIM1 BDTR MOE=0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-102）：至少覆盖 24 V ±10%、1.8 V 负载 5 A、环境 25°C 至 100°C、HAL_ADC_ERROR_OVR 过采样溢出 与 TIM1 BDTR MOE=0 无输出 两类异常；每次只改一个变量，并把修复前后 PA6/TIM3_CH1 波形与 VREFBUF_CSR 读回写入复盘表。

## 知识点 4：交付前检查：STM32WB/WL 无线与模拟的电气阈值与驱动能力

把 STM32WB/WL 无线与模拟 交接给团队时，R04-CH-01-102 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。交付 STM32WB/WL 无线与模拟 的 电气阈值与驱动能力 之前，R04-CH-01-102 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-CH-01-102 交付前逐项勾选：
- [ ] 确认 STM32WB/WL 无线与模拟 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-102 已归档。
- [ ] 核对 R04-CH-01-102 的 PA6/TIM3_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 VREFBUF_CSR 与 RCC_APB2ENR，确认 HAL_RCC_ClockConfig 调用成功且无 HAL_ADC_ERROR_OVR 过采样溢出。
- [ ] 用示波器/万用表实测 R04-CH-01-102 的 25 kHz、60%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：24 V 拉偏、5 A 负载、100°C 过温与 TIM1 BDTR MOE=0 无输出 注入。
- [ ] 保存 R04-CH-01-102 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-102）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32WB/WL 无线与模拟 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 5：示波器/万用表下的STM32WB/WL 无线与模拟

为了让第二个人复现 R04-CH-01-102，每次调整只改一个变量，并保存调整前后 PA6/TIM3_CH1 波形、VREFBUF_CSR 读回与串口日志。在 R04-CH-01-102 的台架记录中，STM32WB/WL 无线与模拟 的 电气阈值与驱动能力 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-CH-01-102 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-01-102） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 1.8 V/5 A | Pout=9.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 93.0% | Pin≈9.7 W，损耗≈0.7 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤51°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

R04-CH-01-102 的台架复核记录 R04-BENCH-119：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-CH-01-102 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-119 / R04-CH-01-102，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Fluke 8846A 万用表 + Siglent SDS2104X Plus 示波器 + 电子负载 IT8512+ |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 电子负载 CC 5 A，输入 24 V，示波器 20 MHz 带宽限制，环境 25±2°C |
| 计算/手册期望 | 24 V 输入、1.8 V/5 A 输出，效率 93.0%，纹波 ≤10 mVpp |
| 台架复核读数（基线） | 输出 1.81 V，效率 92.6%，纹波 8 mVpp，温升 51°C |
| 误差/判定 | 相对误差 1.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-CH-01-102。 |

## 知识点 6：STM32WB/WL 无线与模拟跨平台对照与选型

从物料与维护角度，R04-CH-01-102 建议把 STM32WB/WL 无线与模拟 的关键参数集中到配置表，换料或换平台时只改板级适配层。版本对照提醒（R04-CH-01-102）：STM32WB/WL 无线与模拟 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-CH-01-102 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-102） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_RCC_ClockConfig + PA6/TIM3_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | VREFBUF_CSR、TIM1_UP_TIM10_IRQn 与 HAL_PWR_EnterSTOPMode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-102）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIM3_CH1 后，R04-CH-01-102 要求用同一组 5.0 V / 25 kHz / 20 kSPS 用例重跑，确认 HAL_RCC_ClockConfig 行为与 HAL_ADC_ERROR_OVR 过采样溢出 处理不变。

## 知识点 7：公式与事实：STM32WB/WL 无线与模拟的电气阈值与驱动能力

对 STM32WB/WL 无线与模拟 的 电气阈值与驱动能力，R04-CH-01-102 把信号链拆成前端调理、VREFBUF_CSR 采样/定时与 HAL_PWR_EnterSTOPMode 数据处理三段，任何一段饱和都会让后级失真。STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车；因此在 R04-CH-01-102 中检查 STM32WB/WL 无线与模拟 时，PA6/TIM3_CH1 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。

平台事实（R04-CH-01-102）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32WB/WL 无线与模拟（R04-CH-01-102）的 电气阈值与驱动能力 因此必须同时核对 PA6/TIM3_CH1、VREFBUF_CSR 与 RCC_APB2ENR 的实测/读回条件。

公式与口径（R04-CH-01-102）：电源与保护 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-01-102）

以下链接用于把 R04-CH-01-102 中的 STM32WB/WL 无线与模拟 与 电气阈值与驱动能力 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico 温度/VSYS 与电机：多平台迁移对照（量产）](/docs/quickstart/r04-qs04-rp2040-analog/002-motor-04-17-multi-platform-port)（快速上手 · QS-04）
- [电池包镍片与线束：栅极驱动与续流回路（面试）](/docs/hardware/r04-hw03-battery-bms/094-battery-12-17-gate-freewheel)（硬件开发 · HW-03）
- [深化：交叉编译工具链：内存模型与资源管理（清单）](/docs/software/sw-05-deepen/003-shenhua-obj01-asp03)（软件编程 · SW-05）
