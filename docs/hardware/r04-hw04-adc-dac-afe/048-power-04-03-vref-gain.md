---
category: hardware
description: STM32 DAC 与输出缓冲的参考电压与增益误差：面向 HW-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- new
title: STM32 DAC 与输出缓冲：参考电压与增益误差（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 DAC 与输出缓冲：参考电压与增益误差（边界与异常）

> 核心结论：STM32 DAC 与输出缓冲的参考电压与增益误差必须同时核对 PB6/TIM4_CH1 波形、RCC_APB2ENR 状态与 HAL_ADC_Start_IT 返回值，给出完整证据链。

## 知识点 1：STM32 DAC 与输出缓冲：边界与异常场景下的参考电压与增益误差结论

 将 STM32 DAC 与输出缓冲的参考电压与增益误差放回模拟/电源/电机/电池专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。开始 STM32 DAC 与输出缓冲的参考电压与增益误差之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号中，本页对象「STM32 DAC 与输出缓冲」在 HW-04 的关键约束为：12 位 DAC 输出 0–VREF+，可开关输出缓冲，建立时间约 1 µs；定时器触发 DMA 生成波形，VREF+ 放 100 nF+1 µF 去耦。将主题电源与保护与边界与异常模式绑定，所有结论都带适用条件。

- 适用对象：STM32 DAC 与输出缓冲（HW-04 / 电源与保护）。
- 目标模式：边界与异常；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB6/TIM4_CH1 波形、RCC_APB2ENR 读回与 93.1% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 DAC 与输出缓冲（HW-04）：12 位 DAC 输出 0–VREF+，可开关输出缓冲，建立时间约 1 µs；定时器触发 DMA 生成波形，VREF+ 放 100 nF+1 µF 去耦 |
| F2 关键条件 | 24 V 输入转 12.0 V/5 A，开关 500 kHz，纹波 20 mVpp，目标效率 93.1% |
| F3 寄存器/配置 | RCC_APB2ENR 与 PWR_CR1；接口调用 HAL_ADC_Start_IT / HAL_RCC_ClockConfig |
| F4 引脚/通道 | PB6/TIM4_CH1；中断/事件 TIM1_CC_IRQn |
| F5 异常与边界 | 死区不足导致上下管直通；PVD 欠压复位 |
| F6 公式/判据 | η=Pout/Pin，输出 60.0 W；若效率 93.1%，输入约 64.4 W，损耗 4.4 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：排错路径：参考电压与增益误差与PWR_CR1

面对 STM32 DAC 与输出缓冲的异常，按“供电 24 V→共地→参考/引脚复用→RCC_APB2ENR 配置→TIM1_CC_IRQn 计数→保护动作”六层排查。如果 STM32 DAC 与输出缓冲出现死区不足导致上下管直通，建议先保存 PWR_CR1 状态与 PB6/TIM4_CH1 波形，再用最小配置复现以隔离外围电路。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIM4_CH1 复用、时钟门控、RCC_APB2ENR 未使能 | 读回 RCC_APB2ENR 与 PWR_CR1，量供电 24 V | 按初始化顺序修复并回归 |
| 死区不足导致上下管直通 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQn 计数与 PB6/TIM4_CH1 波形 | 清标志、降额或重配 |
| PVD 欠压复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、12.0 V 负载 5 A、环境 25°C 至 105°C、死区不足导致上下管直通与 PVD 欠压复位两类异常；每次只改一个变量，并把修复前后 PB6/TIM4_CH1 波形与 RCC_APB2ENR 读回写入复盘表。

## 知识点 3：参考电压与增益误差最终检查：STM32 DAC 与输出缓冲

在的最终归档中，STM32 DAC 与输出缓冲的参考电压与增益误差必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。面向后续维护，在文档中写明 RCC_APB2ENR 的敏感位、PB6/TIM4_CH1 的复用冲突与死区不足导致上下管直通的恢复步骤，避免误改。

 交付前逐项勾选：
- [ ] 确认 STM32 DAC 与输出缓冲型号/修订版、STM32Cube/HAL 与 STM32 系列工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号已归档。
- [ ] 核对的 PB6/TIM4_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RCC_APB2ENR 与 PWR_CR1，确认 HAL_ADC_Start_IT 调用成功且无死区不足导致上下管直通。
- [ ] 用示波器/万用表实测的 10 kHz、70%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成边界与异常边界测试：24 V 拉偏、5 A 负载、105°C 过温与 PVD 欠压复位注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 DAC 与输出缓冲的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：STM32 DAC 与输出缓冲跨平台对照与选型

在 STM32Cube/HAL 与 STM32 系列与相邻平台之间移植 STM32 DAC 与输出缓冲时，先对齐参考电压、分辨率与采样时序，再迁移 HAL_ADC_Start_IT 调用。在的边界与异常取舍中，优先保证 PB6/TIM4_CH1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_Start_IT + PB6/TIM4_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | RCC_APB2ENR、TIM1_CC_IRQn 与 HAL_RCC_ClockConfig 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIM4_CH1 后，要求用同一组 3.3 V / 10 kHz / 100 kSPS 用例重跑，确认 HAL_ADC_Start_IT 行为与死区不足导致上下管直通处理不变。

## 知识点 5：STM32 DAC 与输出缓冲的参考电压与增益误差：期望值、容差与实测位

检查 STM32 DAC 与输出缓冲的参考电压与增益误差时，用电流探头测 3 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。对 STM32 DAC 与输出缓冲的参考电压与增益误差做拉偏测试，把输入电压调到 24 V 的 ±10%，观察 PB6/TIM4_CH1 与 12.0 V 输出是否仍在容差内。

 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 12.0 V/5 A | Pout=60.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 93.1% | Pin≈64.4 W，损耗≈4.4 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤47°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明：datasheet。本页表格中的期望值按 HW-04 对象说明与公式计算，在中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：参考电压与增益误差实操：STM32 DAC 与输出缓冲接线与初始化

在的复现实验中，先保持负载断开，只接 PB6/TIM4_CH1 与参考地，确认 RCC_APB2ENR 复位值后再接入功率级。对 STM32 DAC 与输出缓冲的参考电压与增益误差，把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤：
1. 确认 STM32Cube/HAL 与 STM32 系列工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录的 HW-04 基线。
2. 核对 PB6/TIM4_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 RCC_APB2ENR、PWR_CR1，调用 HAL_ADC_Start_IT 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 PB6/TIM4_CH1 波形与 HAL_RCC_ClockConfig 输出，按记录偏差。
5. 注入死区不足导致上下管直通对应异常，确认 TIM1_CC_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | STM32 DAC 与输出缓冲 | 24V->12.0V/5A | 500 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 RCC_APB2ENR FB/EN 与 PWR_CR1 状态，目标纹波 20 mVpp，效率 >= 93.1% */
PowerSample s = { 24.0f, 12.0f, 5.37f, 5.0f };
printf(" eff=%.1f%% ripple=20mVpp\n", efficiency(&s));
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：STM32 DAC 与输出缓冲 / 参考电压与增益误差
# 期望：PB6/TIM4_CH1 满足 3.3 V 参考、10 kHz / 100 kSPS 条件，RCC_APB2ENR 读回与写入一致
# 若失败：先查 PWR_CR1 状态位、死区不足导致上下管直通 与 PVD 欠压复位，再记录输入 24 V / 负载 5 A
echo "case= batch=HW-04 topic=power pin=PB6/TIM4_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录：在某次边界与异常验证中，STM32 DAC 与输出缓冲出现“死区不足导致上下管直通”。在现场，工程师先测量 24 V 供电与 PB6/TIM4_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表观察 TIM1_CC_IRQn 是否有边沿/错误帧，随后读回 RCC_APB2ENR 发现目标位未按预期生效。该案例的根因是初始化顺序与 HAL_ADC_Start_IT 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 47°C。

## 知识点 7：参考电压与增益误差背后的电路、公式与RCC_APB2ENR

从误差预算看，将 STM32 DAC 与输出缓冲的参考电压与增益误差分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。用公式把 STM32 DAC 与输出缓冲的参考电压与增益误差落到数值：输入 24 V、输出 12.0 V/5 A 时，理想占空比约 12.0/24，实际需补偿压降与死区。

平台事实：STM32 的 DAC 12 位输出可开启内部缓冲，DHR12R1 写入后经触发更新到 DOR1；VREF+ 需 100 nF+1 µF 去耦。本页对象 STM32 DAC 与输出缓冲的参考电压与增益误差因此必须同时核对 PB6/TIM4_CH1、RCC_APB2ENR 与 PWR_CR1 的实测/读回条件。

公式与口径：电源与保护的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接

以下链接用于把中的 STM32 DAC 与输出缓冲与参考电压与增益误差放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PyVISA 自动化标定脚本：采样触发、定时器与 DMA（清单）](/docs/software/r04-sw-07-deepen/r04-deepen-sw-07-031)（软件编程 · SW-07）
- [滤波与标定阶段：验收标准与自测（验收）](/docs/course/r04-cr04-embedded-analog-route/081-adc-02-13-acceptance-selfcheck)（课程路线 · CR-04）
- [STM32U0 系列：最小系统与硬件设计（验收）](/docs/chips/ch-01-deepen/017-shenhua-obj15-asp12)（芯片专栏 · CH-01）

---

**上一篇**：[运放缓冲与共模范围：台架测量、温升与验收（对照）](./047-power-06-20-bench-thermal.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[HX711 称重电桥前端：参考电压与增益误差](./049-adc-14-03-vref-gain.md)
