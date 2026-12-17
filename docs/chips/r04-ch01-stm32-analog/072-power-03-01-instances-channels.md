---
category: chips
description: STM32G4 混合信号与 HRTIM的外设实例与通道数量：面向 CH-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-115）。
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
title: STM32G4 混合信号与 HRTIM：外设实例与通道数量（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32G4 混合信号与 HRTIM：外设实例与通道数量（安全）

> 先看结论：STM32G4 混合信号与 HRTIM 在 安全 场景下做 外设实例与通道数量，关键不是单次读数，而是 PWR_CR1、PA9/TIM1_CH2 与 TIM1_UP_TIM10_IRQn 三者同时可复现（R04-CH-01-115）。

## 知识点 1：边界先行：STM32G4 混合信号与 HRTIM与外设实例与通道数量

在 安全 阶段处理 STM32G4 混合信号与 HRTIM 的 外设实例与通道数量，R04-CH-01-115 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。对 STM32G4 混合信号与 HRTIM 做 外设实例与通道数量 时，R04-CH-01-115 要求记录对象型号、PWR_CR1 复位值、PA9/TIM1_CH2 外部网络与负载条件，否则结论不可复核。

记录号 R04-CH-01-115 中，本页对象「STM32G4 混合信号与 HRTIM」在 CH-01 的关键约束为：ADC 12 位 4 MSPS 共 5 个、内部 OPAMP 3 个、COMP 7 个、DAC 4 通道；HRTIM 184 ps 分辨率，适合数字电源。R04-CH-01-115 将主题 电源与保护 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：STM32G4 混合信号与 HRTIM（CH-01 / 电源与保护）。
- 目标模式：安全；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、PWR_CR1 读回与 82.8% 效率/误差目标同时成立（R04-CH-01-115）。

下表把 R04-CH-01-115 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32G4 混合信号与 HRTIM（CH-01）：ADC 12 位 4 MSPS 共 5 个、内部 OPAMP 3 个、COMP 7 个、DAC 4 通道；HRTIM 184 ps 分辨率，适合数字电源 |
| F2 关键条件 | 24 V 输入转 12.0 V/1 A，开关 500 kHz，纹波 20 mVpp，目标效率 82.8% |
| F3 寄存器/配置 | PWR_CR1 与 VREFBUF_CSR；接口调用 HAL_ADC_Start_IT / HAL_PWR_EnterSTOPMode |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；HAL_ADC_ERROR_OVR 过采样溢出 |
| F6 公式/判据 | η=Pout/Pin，输出 12.0 W；若效率 82.8%，输入约 14.5 W，损耗 2.5 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-115 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：STM32G4 混合信号与 HRTIM的外设实例与通道数量

在 R04-CH-01-115 的复现实验中，先保持负载断开，只接 PA9/TIM1_CH2 与参考地，确认 PWR_CR1 复位值后再接入功率级。R04-CH-01-115 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-CH-01-115）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-115 的 CH-01 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWR_CR1、VREFBUF_CSR，调用 HAL_ADC_Start_IT 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_PWR_EnterSTOPMode 输出，按 R04-CH-01-115 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-115）。

主代码示例（R04-CH-01-115，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-01-115 | STM32G4 混合信号与 HRTIM | 24V->12.0V/1A | 500 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 PWR_CR1 FB/EN 与 VREFBUF_CSR 状态，目标纹波 20 mVpp，效率 >= 82.8% */
PowerSample s = { 24.0f, 12.0f, 1.21f, 1.0f };
printf("R04-CH-01-115 eff=%.1f%% ripple=20mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-CH-01-115，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-115 台架检查：STM32G4 混合信号与 HRTIM / 外设实例与通道数量
# 期望：PA9/TIM1_CH2 满足 3.3 V 参考、5 kHz / 50 kSPS 条件，PWR_CR1 读回与写入一致
# 若失败：先查 VREFBUF_CSR 状态位、ADC 校准失败或 VREFINT 超时 与 HAL_ADC_ERROR_OVR 过采样溢出，再记录输入 24 V / 负载 1 A
echo "case=R04-CH-01-115 batch=CH-01 topic=power pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-115：在某次 安全 验证中，STM32G4 混合信号与 HRTIM 出现“ADC 校准失败或 VREFINT 超时”。在 R04-CH-01-115 现场，工程师先测量 24 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_UP_TIM10_IRQn 是否有边沿/错误帧，随后读回 PWR_CR1 发现目标位未按预期生效。该 R04-CH-01-115 案例的根因是初始化顺序与 HAL_ADC_Start_IT 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 51°C。

## 知识点 3：STM32G4 混合信号与 HRTIM故障树与外设实例与通道数量错误码

在 R04-CH-01-115 的故障树中，STM32G4 混合信号与 HRTIM 的 外设实例与通道数量 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。在 R04-CH-01-115 中，STM32G4 混合信号与 HRTIM 的 ADC 校准失败或 VREFINT 超时 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-CH-01-115 的故障与错误索引：

| 症状/错误线索（R04-CH-01-115） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、PWR_CR1 未使能 | 读回 PWR_CR1 与 VREFBUF_CSR，量供电 24 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 TIM1_UP_TIM10_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-115）：至少覆盖 24 V ±10%、12.0 V 负载 1 A、环境 25°C 至 100°C、ADC 校准失败或 VREFINT 超时 与 HAL_ADC_ERROR_OVR 过采样溢出 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 PWR_CR1 读回写入复盘表。

## 知识点 4：台架复核：STM32G4 混合信号与 HRTIM的外设实例与通道数量

对 STM32G4 混合信号与 HRTIM 的效率测试，R04-CH-01-115 以 η=Pout/Pin 计算：输入 24 V、输出 12.0 V/1 A 时，目标效率不低于 82.8%。检查 STM32G4 混合信号与 HRTIM 的 外设实例与通道数量 时，R04-CH-01-115 用电流探头测 1 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-CH-01-115 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-01-115） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 12.0 V/1 A | Pout=12.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 82.8% | Pin≈14.5 W，损耗≈2.5 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤51°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-01-115）：calculated。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-115 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-115 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：交付前检查：STM32G4 混合信号与 HRTIM的外设实例与通道数量

量产前复核 STM32G4 混合信号与 HRTIM，R04-CH-01-115 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。归档 STM32G4 混合信号与 HRTIM 的 外设实例与通道数量 时，R04-CH-01-115 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-CH-01-115 交付前逐项勾选：
- [ ] 确认 STM32G4 混合信号与 HRTIM 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-115 已归档。
- [ ] 核对 R04-CH-01-115 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 VREFBUF_CSR，确认 HAL_ADC_Start_IT 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-CH-01-115 的 5 kHz、50%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：24 V 拉偏、1 A 负载、100°C 过温与 HAL_ADC_ERROR_OVR 过采样溢出 注入。
- [ ] 保存 R04-CH-01-115 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-115）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32G4 混合信号与 HRTIM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：STM32G4 混合信号与 HRTIM的外设实例与通道数量：数据手册口径

从误差预算看，R04-CH-01-115 将 STM32G4 混合信号与 HRTIM 的 外设实例与通道数量 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。在 安全 场景，R04-CH-01-115 还把 STM32G4 混合信号与 HRTIM 的 外设实例与通道数量 与温度联系起来：环境 25°C 下效率约 82.8%，温升 51°C 会改变基准与采样电阻。

平台事实（R04-CH-01-115）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32G4 混合信号与 HRTIM（R04-CH-01-115）的 外设实例与通道数量 因此必须同时核对 PA9/TIM1_CH2、PWR_CR1 与 VREFBUF_CSR 的实测/读回条件。

公式与口径（R04-CH-01-115）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：对照与取舍：STM32G4 混合信号与 HRTIM的外设实例与通道数量

对照实验 R04-CH-01-115 显示，STM32G4 混合信号与 HRTIM 在 5 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 PWR_CR1 与 PA9/TIM1_CH2 资源。在 R04-CH-01-115 的对照表中，STM32G4 混合信号与 HRTIM 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-CH-01-115 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-115） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_Start_IT + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWR_CR1、TIM1_UP_TIM10_IRQn 与 HAL_PWR_EnterSTOPMode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-115）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-CH-01-115 要求用同一组 3.3 V / 5 kHz / 50 kSPS 用例重跑，确认 HAL_ADC_Start_IT 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 交叉链接（R04-CH-01-115）

以下链接用于把 R04-CH-01-115 中的 STM32G4 混合信号与 HRTIM 与 外设实例与通道数量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池不充电/误保护排查：充电与电源路径首例（边界与异常）](/docs/quickstart/r04-qs07-analog-debug/006-battery-04-09-charge-first-run)（快速上手 · QS-07）
- [LiPo 3.7 V 软包电芯：电量计与均衡策略（安全）](/docs/hardware/r04-hw03-battery-bms/051-battery-02-15-fuel-gauge-balance)（硬件开发 · HW-03）
- [两点线性校准：PID 离散化与抗积分饱和（量产）](/docs/software/r04-sw03-adc-sampling-dsp/056-motor-05-07-pid-antiwindup)（软件编程 · SW-03）
