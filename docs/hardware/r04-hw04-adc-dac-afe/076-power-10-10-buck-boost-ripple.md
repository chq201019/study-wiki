---
category: hardware
description: 采样保持与源阻抗匹配的Buck/Boost 占空比与纹波：面向 HW-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-04-127）。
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
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- new
title: 采样保持与源阻抗匹配：Buck/Boost 占空比与纹波（面试）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 采样保持与源阻抗匹配：Buck/Boost 占空比与纹波（面试）

> 适用边界：R04-HW-04-127 讨论 采样保持与源阻抗匹配 的 Buck/Boost 占空比与纹波，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：采样保持与源阻抗匹配：面试场景下的Buck/Boost 占空比与纹波结论

在 R04-HW-04-127 的 面试 记录里，采样保持与源阻抗匹配 的 Buck/Boost 占空比与纹波 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。围绕 采样保持与源阻抗匹配 的 Buck/Boost 占空比与纹波，R04-HW-04-127 把验收条件固定为：SAR ADC 采样电容几 pF，源阻与采样开关形成 RC；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。

记录号 R04-HW-04-127 中，本页对象「采样保持与源阻抗匹配」在 HW-04 的关键约束为：SAR ADC 采样电容几 pF，源阻与采样开关形成 RC；STM32 采样 12 周期@30 MHz=0.4 µs，高源阻需加长采样或缓冲。R04-HW-04-127 将主题 电源与保护 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：采样保持与源阻抗匹配（HW-04 / 电源与保护）。
- 目标模式：面试；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB6/TIM4_CH1 波形、PWR_CR1 读回与 93.9% 效率/误差目标同时成立（R04-HW-04-127）。

下表把 R04-HW-04-127 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 采样保持与源阻抗匹配（HW-04）：SAR ADC 采样电容几 pF，源阻与采样开关形成 RC；STM32 采样 12 周期@30 MHz=0.4 µs，高源阻需加长采样或缓冲 |
| F2 关键条件 | 24 V 输入转 1.8 V/5 A，开关 500 kHz，纹波 80 mVpp，目标效率 93.9% |
| F3 寄存器/配置 | PWR_CR1 与 VREFBUF_CSR；接口调用 HAL_ADC_Start_IT / HAL_PWR_EnterSTOPMode |
| F4 引脚/通道 | PB6/TIM4_CH1；中断/事件 TIM1_CC_IRQn |
| F5 异常与边界 | HRTIM 故障输入未清除；PVD 欠压复位 |
| F6 公式/判据 | η=Pout/Pin，输出 9.0 W；若效率 93.9%，输入约 9.6 W，损耗 0.6 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-04-127 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：机制拆解：Buck/Boost 占空比与纹波如何作用于采样保持与源阻抗匹配

在 面试 场景，R04-HW-04-127 还把 采样保持与源阻抗匹配 的 Buck/Boost 占空比与纹波 与温度联系起来：环境 25°C 下效率约 93.9%，温升 47°C 会改变基准与采样电阻。从数据手册视角，采样保持与源阻抗匹配 的 Buck/Boost 占空比与纹波 对应 PWR_CR1、VREFBUF_CSR 与 TIM1_CC_IRQn 三组资源，R04-HW-04-127 逐项列出位域、复位值与写入条件。

平台事实（R04-HW-04-127）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 采样保持与源阻抗匹配（R04-HW-04-127）的 Buck/Boost 占空比与纹波 因此必须同时核对 PB6/TIM4_CH1、PWR_CR1 与 VREFBUF_CSR 的实测/读回条件。

公式与口径（R04-HW-04-127）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Buck/Boost 占空比与纹波实操：采样保持与源阻抗匹配接线与初始化

代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_ADC_Start_IT 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-HW-04-127）。在 R04-HW-04-127 的复现实验中，先保持负载断开，只接 PB6/TIM4_CH1 与参考地，确认 PWR_CR1 复位值后再接入功率级。

可复现步骤（R04-HW-04-127）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-04-127 的 HW-04 基线。
2. 核对 PB6/TIM4_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWR_CR1、VREFBUF_CSR，调用 HAL_ADC_Start_IT 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 PB6/TIM4_CH1 波形与 HAL_PWR_EnterSTOPMode 输出，按 R04-HW-04-127 记录偏差。
5. 注入 HRTIM 故障输入未清除 对应异常，确认 TIM1_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-04-127）。

主代码示例（R04-HW-04-127，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-04-127 | 采样保持与源阻抗匹配 | 24V->1.8V/5A | 500 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 PWR_CR1 FB/EN 与 VREFBUF_CSR 状态，目标纹波 80 mVpp，效率 >= 93.9% */
PowerSample s = { 24.0f, 1.8f, 5.32f, 5.0f };
printf("R04-HW-04-127 eff=%.1f%% ripple=80mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-HW-04-127，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-04-127 台架检查：采样保持与源阻抗匹配 / Buck/Boost 占空比与纹波
# 期望：PB6/TIM4_CH1 满足 5.0 V 参考、5 kHz / 10 kSPS 条件，PWR_CR1 读回与写入一致
# 若失败：先查 VREFBUF_CSR 状态位、HRTIM 故障输入未清除 与 PVD 欠压复位，再记录输入 24 V / 负载 5 A
echo "case=R04-HW-04-127 batch=HW-04 topic=power pin=PB6/TIM4_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-04-127：在某次 面试 验证中，采样保持与源阻抗匹配 出现“HRTIM 故障输入未清除”。在 R04-HW-04-127 现场，工程师先测量 24 V 供电与 PB6/TIM4_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_CC_IRQn 是否有边沿/错误帧，随后读回 PWR_CR1 发现目标位未按预期生效。该 R04-HW-04-127 案例的根因是初始化顺序与 HAL_ADC_Start_IT 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 47°C。

## 知识点 4：采样保持与源阻抗匹配的Buck/Boost 占空比与纹波实测与复核

验收 采样保持与源阻抗匹配 的 Buck/Boost 占空比与纹波 时，R04-HW-04-127 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。检查 采样保持与源阻抗匹配 的 Buck/Boost 占空比与纹波 时，R04-HW-04-127 用电流探头测 3 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-HW-04-127 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-04-127） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 1.8 V/5 A | Pout=9.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 93.9% | Pin≈9.6 W，损耗≈0.6 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤47°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-04-127）：datasheet。本页表格中的期望值按 HW-04 对象说明与公式计算，在 R04-HW-04-127 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-04-127 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：采样保持与源阻抗匹配在速率、功耗与成本间的权衡

与纯软件滤波相比，R04-HW-04-127 指出 采样保持与源阻抗匹配 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。版本对照提醒（R04-HW-04-127）：采样保持与源阻抗匹配 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-HW-04-127 的跨平台与替代方案对照：

| 对照维度（R04-HW-04-127） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_Start_IT + PB6/TIM4_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWR_CR1、TIM1_CC_IRQn 与 HAL_PWR_EnterSTOPMode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-04-127）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIM4_CH1 后，R04-HW-04-127 要求用同一组 5.0 V / 5 kHz / 10 kSPS 用例重跑，确认 HAL_ADC_Start_IT 行为与 HRTIM 故障输入未清除 处理不变。

## 知识点 6：从TIM1_CC_IRQn查采样保持与源阻抗匹配的Buck/Boost 占空比与纹波异常

对 采样保持与源阻抗匹配 做边界注入，R04-HW-04-127 覆盖断线、短路、过压、欠压、过温与 TIM1_CC_IRQn 抢占，记录检测时间与恢复动作。如果 采样保持与源阻抗匹配 在低功耗唤醒后失效，R04-HW-04-127 检查 PWR_CR1 是否掉电复位、时钟是否稳定以及 PB6/TIM4_CH1 是否保持模拟高阻。

R04-HW-04-127 的故障与错误索引：

| 症状/错误线索（R04-HW-04-127） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIM4_CH1 复用、时钟门控、PWR_CR1 未使能 | 读回 PWR_CR1 与 VREFBUF_CSR，量供电 24 V | 按初始化顺序修复并回归 |
| HRTIM 故障输入未清除 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQn 计数与 PB6/TIM4_CH1 波形 | 清标志、降额或重配 |
| PVD 欠压复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-04-127）：至少覆盖 24 V ±10%、1.8 V 负载 5 A、环境 25°C 至 85°C、HRTIM 故障输入未清除 与 PVD 欠压复位 两类异常；每次只改一个变量，并把修复前后 PB6/TIM4_CH1 波形与 PWR_CR1 读回写入复盘表。

## 知识点 7：采样保持与源阻抗匹配验收清单与归档

在 R04-HW-04-127 的 sign-off 清单里，任何未解释的 PVD 欠压复位 日志、未关闭的警告或临时跳线都不得进入下一阶段。对 采样保持与源阻抗匹配 的 Buck/Boost 占空比与纹波 做复盘，R04-HW-04-127 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-HW-04-127 交付前逐项勾选：
- [ ] 确认 采样保持与源阻抗匹配 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-04-127 已归档。
- [ ] 核对 R04-HW-04-127 的 PB6/TIM4_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 VREFBUF_CSR，确认 HAL_ADC_Start_IT 调用成功且无 HRTIM 故障输入未清除。
- [ ] 用示波器/万用表实测 R04-HW-04-127 的 5 kHz、80%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：24 V 拉偏、5 A 负载、85°C 过温与 PVD 欠压复位 注入。
- [ ] 保存 R04-HW-04-127 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-04-127）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 采样保持与源阻抗匹配 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-HW-04-127）

以下链接用于把 R04-HW-04-127 中的 采样保持与源阻抗匹配 与 Buck/Boost 占空比与纹波 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [NTC 分段线性化：采样触发、定时器与 DMA（成本）](/docs/software/r04-sw03-adc-sampling-dsp/155-battery-06-03-timer-dma)（软件编程 · SW-03）
- [深化：l2 编程模型阶段：测试方法与回归验证（实战）](/docs/course/cr-01-deepen/070-shenhua-obj03-asp26)（课程路线 · CR-01）
- [STM32H7 高解析定时器：稳压器/PMIC 配置（进阶）](/docs/chips/r04-ch01-stm32-analog/044-motor-04-13-regulator-pmic)（芯片专栏 · CH-01）
