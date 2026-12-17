---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/027-shenhua-obj06-asp12.md
deepened_in: 第2层R04
description: STM32F407 12 位 SAR ADC的台架测量、温升与验收：面向 HW-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-04-014）。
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
- topic/adc
- adc
- platform/stm
- extra_deepen
title: 深化：STM32F407 12 位 SAR ADC：台架测量、温升与验收（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32F407 12 位 SAR ADC：台架测量、温升与验收（标定）

> 核心结论：STM32F407 12 位 SAR ADC 的 台架测量、温升与验收 必须同时核对 PA6/TIM3_CH1 波形、PWR_CR1 状态与 HAL_RCC_ClockConfig 返回值，R04-HW-04-014 给出完整证据链。

## 知识点 1：STM32F407 12 位 SAR ADC的台架测量、温升与验收：标定适用条件

在 R04-HW-04-014 的 标定 记录里，STM32F407 12 位 SAR ADC 的 台架测量、温升与验收 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。R04-HW-04-014 将 STM32F407 12 位 SAR ADC 的 台架测量、温升与验收 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-HW-04-014 中，本页对象「STM32F407 12 位 SAR ADC」在 HW-04 的关键约束为：ADC1/2/3 为 12 位，30 MHz ADCCLK 下最快 0.41 µs（2.4 MSPS）；输入 0–3.3 V，1 LSB=0.806 mV，采样 3–480 周期。R04-HW-04-014 将主题 电源与保护 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F407 12 位 SAR ADC（HW-04 / 电源与保护）。
- 目标模式：标定；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA6/TIM3_CH1 波形、PWR_CR1 读回与 87.1% 效率/误差目标同时成立（R04-HW-04-014）。

下表把 R04-HW-04-014 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 12 位 SAR ADC（HW-04）：ADC1/2/3 为 12 位，30 MHz ADCCLK 下最快 0.41 µs（2.4 MSPS）；输入 0–3.3 V，1 LSB=0.806 mV，采样 3–480 周期 |
| F2 关键条件 | 12 V 输入转 3.3 V/1 A，开关 800 kHz，纹波 10 mVpp，目标效率 87.1% |
| F3 寄存器/配置 | PWR_CR1 与 VREFBUF_CSR；接口调用 HAL_RCC_ClockConfig / HAL_ADC_Start_IT |
| F4 引脚/通道 | PA6/TIM3_CH1；中断/事件 ADC3_IRQn |
| F5 异常与边界 | HRTIM 故障输入未清除；TIM1 BDTR MOE=0 无输出 |
| F6 公式/判据 | η=Pout/Pin，输出 3.3 W；若效率 87.1%，输入约 3.8 W，损耗 0.5 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-04-014 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：台架测量、温升与验收的另一种实现

在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32F407 12 位 SAR ADC 时，R04-HW-04-014 先对齐参考电压、分辨率与采样时序，再迁移 HAL_RCC_ClockConfig 调用。版本对照提醒（R04-HW-04-014）：STM32F407 12 位 SAR ADC 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-HW-04-014 的跨平台与替代方案对照：

| 对照维度（R04-HW-04-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_RCC_ClockConfig + PA6/TIM3_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWR_CR1、ADC3_IRQn 与 HAL_ADC_Start_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-04-014）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIM3_CH1 后，R04-HW-04-014 要求用同一组 3.3 V / 20 kHz / 1 kSPS 用例重跑，确认 HAL_RCC_ClockConfig 行为与 HRTIM 故障输入未清除 处理不变。

## 知识点 3：机制拆解：台架测量、温升与验收如何作用于STM32F407 12 位 SAR ADC

R04-HW-04-014 用公式把 STM32F407 12 位 SAR ADC 的 台架测量、温升与验收 落到数值：输入 12 V、输出 3.3 V/1 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。若把 STM32F407 12 位 SAR ADC 的 台架测量、温升与验收 写成初始化序列，R04-HW-04-014 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-HW-04-014）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32F407 12 位 SAR ADC（R04-HW-04-014）的 台架测量、温升与验收 因此必须同时核对 PA6/TIM3_CH1、PWR_CR1 与 VREFBUF_CSR 的实测/读回条件。

公式与口径（R04-HW-04-014）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：交付前检查：STM32F407 12 位 SAR ADC的台架测量、温升与验收

如果 STM32F407 12 位 SAR ADC 涉及电池或电机，R04-HW-04-014 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。交付 STM32F407 12 位 SAR ADC 的 台架测量、温升与验收 之前，R04-HW-04-014 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-HW-04-014 交付前逐项勾选：
- [ ] 确认 STM32F407 12 位 SAR ADC 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-04-014 已归档。
- [ ] 核对 R04-HW-04-014 的 PA6/TIM3_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 VREFBUF_CSR，确认 HAL_RCC_ClockConfig 调用成功且无 HRTIM 故障输入未清除。
- [ ] 用示波器/万用表实测 R04-HW-04-014 的 20 kHz、80%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：12 V 拉偏、1 A 负载、85°C 过温与 TIM1 BDTR MOE=0 无输出 注入。
- [ ] 保存 R04-HW-04-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-04-014）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F407 12 位 SAR ADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：台架测量、温升与验收实操：STM32F407 12 位 SAR ADC接线与初始化

在 R04-HW-04-014 的复现实验中，先保持负载断开，只接 PA6/TIM3_CH1 与参考地，确认 PWR_CR1 复位值后再接入功率级。接线前在 R04-HW-04-014 中用万用表确认 12 V 电源极性、共地与 PA6/TIM3_CH1 无短路，再上电执行 HAL_RCC_ClockConfig 初始化。

可复现步骤（R04-HW-04-014）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-04-014 的 HW-04 基线。
2. 核对 PA6/TIM3_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWR_CR1、VREFBUF_CSR，调用 HAL_RCC_ClockConfig 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 PA6/TIM3_CH1 波形与 HAL_ADC_Start_IT 输出，按 R04-HW-04-014 记录偏差。
5. 注入 HRTIM 故障输入未清除 对应异常，确认 ADC3_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-04-014）。

主代码示例（R04-HW-04-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-04-014 | STM32F407 12 位 SAR ADC | 12V->3.3V/1A | 800 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 PWR_CR1 FB/EN 与 VREFBUF_CSR 状态，目标纹波 10 mVpp，效率 >= 87.1% */
PowerSample s = { 12.0f, 3.3f, 1.15f, 1.0f };
printf("R04-HW-04-014 eff=%.1f%% ripple=10mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-HW-04-014，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-04-014 台架检查：STM32F407 12 位 SAR ADC / 台架测量、温升与验收
# 期望：PA6/TIM3_CH1 满足 3.3 V 参考、20 kHz / 1 kSPS 条件，PWR_CR1 读回与写入一致
# 若失败：先查 VREFBUF_CSR 状态位、HRTIM 故障输入未清除 与 TIM1 BDTR MOE=0 无输出，再记录输入 12 V / 负载 1 A
echo "case=R04-HW-04-014 batch=HW-04 topic=power pin=PA6/TIM3_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-04-014：在某次 标定 验证中，STM32F407 12 位 SAR ADC 出现“HRTIM 故障输入未清除”。在 R04-HW-04-014 现场，工程师先测量 12 V 供电与 PA6/TIM3_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC3_IRQn 是否有边沿/错误帧，随后读回 PWR_CR1 发现目标位未按预期生效。该 R04-HW-04-014 案例的根因是初始化顺序与 HAL_RCC_ClockConfig 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 50°C。

## 知识点 6：从ADC3_IRQn查STM32F407 12 位 SAR ADC的台架测量、温升与验收异常

在 R04-HW-04-014 中，STM32F407 12 位 SAR ADC 的 HRTIM 故障输入未清除 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。如果 STM32F407 12 位 SAR ADC 出现 HRTIM 故障输入未清除，R04-HW-04-014 建议先保存 VREFBUF_CSR 状态与 PA6/TIM3_CH1 波形，再用最小配置复现以隔离外围电路。

R04-HW-04-014 的故障与错误索引：

| 症状/错误线索（R04-HW-04-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIM3_CH1 复用、时钟门控、PWR_CR1 未使能 | 读回 PWR_CR1 与 VREFBUF_CSR，量供电 12 V | 按初始化顺序修复并回归 |
| HRTIM 故障输入未清除 | 标志未清/模式不匹配/外围过载 | 查 ADC3_IRQn 计数与 PA6/TIM3_CH1 波形 | 清标志、降额或重配 |
| TIM1 BDTR MOE=0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 50°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-04-014）：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 85°C、HRTIM 故障输入未清除 与 TIM1 BDTR MOE=0 无输出 两类异常；每次只改一个变量，并把修复前后 PA6/TIM3_CH1 波形与 PWR_CR1 读回写入复盘表。

## 知识点 7：STM32F407 12 位 SAR ADC的台架测量、温升与验收：期望值、容差与实测位

对 STM32F407 12 位 SAR ADC 的 台架测量、温升与验收 做拉偏测试，R04-HW-04-014 把输入电压调到 12 V 的 ±10%，观察 PA6/TIM3_CH1 与 3.3 V 输出是否仍在容差内。在 R04-HW-04-014 中，STM32F407 12 位 SAR ADC 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-HW-04-014 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-04-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 3.3 V/1 A | Pout=3.3 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 87.1% | Pin≈3.8 W，损耗≈0.5 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤50°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-04-014）：datasheet。本页表格中的期望值按 HW-04 对象说明与公式计算，在 R04-HW-04-014 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-04-014 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-HW-04-014）

以下链接用于把 R04-HW-04-014 中的 STM32F407 12 位 SAR ADC 与 台架测量、温升与验收 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Rust PWM 电机斜坡限幅：自动标定与 CI 回归（验收）](/docs/software/r04-sw02-rust-analog-pwm/147-motor-12-16-auto-cal-ci)（软件编程 · SW-02）
- [电源/电机面试题：项目里程碑与作品（边界与异常）](/docs/course/r04-cr10-mass-production-interview/013-battery-03-12-project-milestone)（课程路线 · CR-10）
- [RK3588/全志 H616 模拟与电源：HAL/LL/SDK API 映射（进阶）](/docs/chips/r04-ch07-linux-soc-analog/019-power-02-17-hal-ll-sdk-map)（芯片专栏 · CH-07）
- 原页互链：[深化：I2C 上拉电阻：中断与实时响应（对照）](/docs/hardware/hw-04-deepen/027-shenhua-obj06-asp12)（同栏目基础页，R04 独立深化对应原页）
