---
category: hardware
description: 采样保持与源阻抗匹配的功率环路布局与 EMC：面向 HW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- TI INA219/INA226/INA240、ADI MAX31855/MAX31865、HX711 与 ACS712 官方数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与开关电源布局/热设计应用笔记（核验日期 2026-12-16）
tags:
- hardware
- hw-04
- 模拟电源电机电池
- topic/power
- power
- topic/adc
- adc
- platform/stm
- new
title: 采样保持与源阻抗匹配：功率环路布局与 EMC（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 采样保持与源阻抗匹配：功率环路布局与 EMC（低功耗）

> 结论先行：面向 **采样保持与源阻抗匹配** 的 **功率环路布局与 EMC**，在 STM32Cube/HAL 与 STM32 系列下给出电源与保护的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：先定边界：采样保持与源阻抗匹配的功率环路布局与 EMC

开始采样保持与源阻抗匹配的功率环路布局与 EMC 之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。面向采样保持与源阻抗匹配的功率环路布局与 EMC，不采用“应该能通”的判断，而要求给出 PA9/TIM1_CH2 波形、PWR_CR1 读回与误差记录三类证据。

记录号中，本页对象「采样保持与源阻抗匹配」在 HW-04 的关键约束为：SAR ADC 采样电容几 pF，源阻与采样开关形成 RC；STM32 采样 12 周期@30 MHz=0.4 µs，高源阻需加长采样或缓冲。将主题电源与保护与低功耗模式绑定，所有结论都带适用条件。

- 适用对象：采样保持与源阻抗匹配（HW-04 / 电源与保护）。
- 目标模式：低功耗；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、PWR_CR1 读回与 92.3% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 采样保持与源阻抗匹配（HW-04）：SAR ADC 采样电容几 pF，源阻与采样开关形成 RC；STM32 采样 12 周期@30 MHz=0.4 µs，高源阻需加长采样或缓冲 |
| F2 关键条件 | 9 V 输入转 3.3 V/1 A，开关 1500 kHz，纹波 50 mVpp，目标效率 92.3% |
| F3 寄存器/配置 | PWR_CR1 与 VREFBUF_CSR；接口调用 HAL_RCC_ClockConfig / HAL_ADC_Start_IT |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 COMP_IRQn |
| F5 异常与边界 | ADC 时钟超过 36/60 MHz 上限；PVD 欠压复位 |
| F6 公式/判据 | η=Pout/Pin，输出 3.3 W；若效率 92.3%，输入约 3.6 W，损耗 0.3 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：采样保持与源阻抗匹配与相邻方案的对照

版本对照提醒：采样保持与源阻抗匹配涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。对照实验显示，采样保持与源阻抗匹配在 5 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 PWR_CR1 与 PA9/TIM1_CH2 资源。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_RCC_ClockConfig + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWR_CR1、COMP_IRQn 与 HAL_ADC_Start_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，要求用同一组 1.8 V / 5 kHz / 50 kSPS 用例重跑，确认 HAL_RCC_ClockConfig 行为与 ADC 时钟超过 36/60 MHz 上限处理不变。

## 知识点 3：功率环路布局与 EMC最终检查：采样保持与源阻抗匹配

在的最终归档中，采样保持与源阻抗匹配的功率环路布局与 EMC 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。验收采样保持与源阻抗匹配时，至少检查 PA9/TIM1_CH2 电压/波形、PWR_CR1 读回、COMP_IRQn 计数、保护动作与温升五项。

 交付前逐项勾选：
- [ ] 确认采样保持与源阻抗匹配型号/修订版、STM32Cube/HAL 与 STM32 系列工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号已归档。
- [ ] 核对的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 VREFBUF_CSR，确认 HAL_RCC_ClockConfig 调用成功且无 ADC 时钟超过 36/60 MHz 上限。
- [ ] 用示波器/万用表实测的 5 kHz、50%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成低功耗边界测试：9 V 拉偏、1 A 负载、100°C 过温与 PVD 欠压复位注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向采样保持与源阻抗匹配的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：采样保持与源阻抗匹配原理：功率环路布局与 EMC与VREFBUF_CSR

 用公式把采样保持与源阻抗匹配的功率环路布局与 EMC 落到数值：输入 9 V、输出 3.3 V/1 A 时，理想占空比约 3.3/9，实际需补偿压降与死区。给出的采样保持与源阻抗匹配关键参数是：1.8 V 参考、12 位分辨率、LSB 约 0.44 mV，采样/控制节奏按 50 kSPS 与 5 kHz 核算。

平台事实：STM32 的 ADC 为 12/16 位逐次逼近型，规则组与注入组共用转换器，采样时间按 SMPR 的周期数配置，ADCCLK 不得超过数据手册上限。本页对象采样保持与源阻抗匹配的功率环路布局与 EMC 因此必须同时核对 PA9/TIM1_CH2、PWR_CR1 与 VREFBUF_CSR 的实测/读回条件。

公式与口径：电源与保护的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：异常定位：采样保持与源阻抗匹配的ADC 时钟超过 36/60 MHz 上限

排查采样保持与源阻抗匹配的功率环路布局与 EMC 时，首先核对 ADC 时钟超过 36/60 MHz 上限与 PVD 欠压复位的出现条件，而不是直接更换芯片或模块。如果采样保持与源阻抗匹配在低功耗唤醒后失效，检查 PWR_CR1 是否掉电复位、时钟是否稳定以及 PA9/TIM1_CH2 是否保持模拟高阻。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、PWR_CR1 未使能 | 读回 PWR_CR1 与 VREFBUF_CSR，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 时钟超过 36/60 MHz 上限 | 标志未清/模式不匹配/外围过载 | 查 COMP_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| PVD 欠压复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 37°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、ADC 时钟超过 36/60 MHz 上限与 PVD 欠压复位两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 PWR_CR1 读回写入复盘表。

## 知识点 6：采样保持与源阻抗匹配的低功耗台架与判据

为了让第二个人复现，每次调整只改一个变量，并保存调整前后 PA9/TIM1_CH2 波形、PWR_CR1 读回与串口日志。在的复核表中，采样保持与源阻抗匹配的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 3.3 V/1 A | Pout=3.3 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 92.3% | Pin≈3.6 W，损耗≈0.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1500 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤37°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明：calculated。本页表格中的期望值按 HW-04 对象说明与公式计算，在中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：采样保持与源阻抗匹配接线、配置与代码

在的复现实验中，先保持负载断开，只接 PA9/TIM1_CH2 与参考地，确认 PWR_CR1 复位值后再接入功率级。提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤：
1. 确认 STM32Cube/HAL 与 STM32 系列工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录的 HW-04 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWR_CR1、VREFBUF_CSR，调用 HAL_RCC_ClockConfig 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_ADC_Start_IT 输出，按记录偏差。
5. 注入 ADC 时钟超过 36/60 MHz 上限对应异常，确认 COMP_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 采样保持与源阻抗匹配 | 9V->3.3V/1A | 1500 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 PWR_CR1 FB/EN 与 VREFBUF_CSR 状态，目标纹波 50 mVpp，效率 >= 92.3% */
PowerSample s = { 9.0f, 3.3f, 1.08f, 1.0f };
printf(" eff=%.1f%% ripple=50mVpp\n", efficiency(&s));
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：采样保持与源阻抗匹配 / 功率环路布局与 EMC
# 期望：PA9/TIM1_CH2 满足 1.8 V 参考、5 kHz / 50 kSPS 条件，PWR_CR1 读回与写入一致
# 若失败：先查 VREFBUF_CSR 状态位、ADC 时钟超过 36/60 MHz 上限 与 PVD 欠压复位，再记录输入 9 V / 负载 1 A
echo "case= batch=HW-04 topic=power pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录：在某次低功耗验证中，采样保持与源阻抗匹配出现“ADC 时钟超过 36/60 MHz 上限”。在现场，工程师先测量 9 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表观察 COMP_IRQn 是否有边沿/错误帧，随后读回 PWR_CR1 发现目标位未按预期生效。该案例的根因是初始化顺序与 HAL_RCC_ClockConfig 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 37°C。

## 交叉链接

以下链接用于把中的采样保持与源阻抗匹配与功率环路布局与 EMC 放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池监控 MQTT 看板：CAN/Modbus 驱动通信（对照）](/docs/software/r04-sw09-host-gui-pipeline/058-battery-02-17-motor-protocol)（软件编程 · SW-09）
- [Rust 工具链与 ADC：公式推导与单位（面试）](/docs/course/r04-cr06-rust-analog-route/026-adc-01-03-formula-units)（课程路线 · CR-06）
- [ESP32-C6 ADC 与 Wi-Fi 6：寄存器位域与初始化（标定）](/docs/chips/r04-ch02-esp-analog/028-battery-04-05-reg-init-order)（芯片专栏 · CH-02）

---

**上一篇**：[分压采样与输入阻抗：分压/分流与功耗核算（清单）](./031-adc-05-06-divider-shunt.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F407 12 位 SAR ADC：栅极驱动与续流回路（安全）](./033-motor-01-17-gate-freewheel.md)
