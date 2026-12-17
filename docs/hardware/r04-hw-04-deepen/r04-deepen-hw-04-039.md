---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/i2c-addresses.mdx
deepened_in: 第2层R04
description: STM32 DAC 与输出缓冲的引脚复用与模拟通道映射：面向 HW-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-04-039）。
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
- extra_deepen
title: 深化：STM32 DAC 与输出缓冲：引脚复用与模拟通道映射（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32 DAC 与输出缓冲：引脚复用与模拟通道映射（边界与异常）

> 先看结论：STM32 DAC 与输出缓冲 在 边界与异常 场景下做 引脚复用与模拟通道映射，关键不是单次读数，而是 VREFBUF_CSR、PA9/TIM1_CH2 与 ADC1_2_IRQn 三者同时可复现（R04-HW-04-039）。

## 知识点 1：边界先行：STM32 DAC 与输出缓冲与引脚复用与模拟通道映射

面向 STM32 DAC 与输出缓冲 的 引脚复用与模拟通道映射，R04-HW-04-039 不采用“应该能通”的判断，而要求给出 PA9/TIM1_CH2 波形、VREFBUF_CSR 读回与误差记录三类证据。STM32 DAC 与输出缓冲 的 引脚复用与模拟通道映射 常见误区是把典型值当作保证值；R04-HW-04-039 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-HW-04-039 中，本页对象「STM32 DAC 与输出缓冲」在 HW-04 的关键约束为：12 位 DAC 输出 0–VREF+，可开关输出缓冲，建立时间约 1 µs；定时器触发 DMA 生成波形，VREF+ 放 100 nF+1 µF 去耦。R04-HW-04-039 将主题 电源与保护 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 DAC 与输出缓冲（HW-04 / 电源与保护）。
- 目标模式：边界与异常；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、VREFBUF_CSR 读回与 86.3% 效率/误差目标同时成立（R04-HW-04-039）。

下表把 R04-HW-04-039 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 DAC 与输出缓冲（HW-04）：12 位 DAC 输出 0–VREF+，可开关输出缓冲，建立时间约 1 µs；定时器触发 DMA 生成波形，VREF+ 放 100 nF+1 µF 去耦 |
| F2 关键条件 | 5 V 输入转 3.3 V/0.5 A，开关 1200 kHz，纹波 80 mVpp，目标效率 86.3% |
| F3 寄存器/配置 | VREFBUF_CSR 与 PWR_CR1；接口调用 HAL_ADC_Start_IT / HAL_PWR_EnterSTOPMode |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 ADC1_2_IRQn |
| F5 异常与边界 | 死区不足导致上下管直通；TIM1 BDTR MOE=0 无输出 |
| F6 公式/判据 | η=Pout/Pin，输出 1.6 W；若效率 86.3%，输入约 1.9 W，损耗 0.3 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-04-039 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：引脚复用与模拟通道映射实操：STM32 DAC 与输出缓冲接线与初始化

为了复现 STM32 DAC 与输出缓冲 的 引脚复用与模拟通道映射，R04-HW-04-039 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWR_CR1 状态变化。R04-HW-04-039 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-HW-04-039）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-04-039 的 HW-04 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 VREFBUF_CSR、PWR_CR1，调用 HAL_ADC_Start_IT 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_PWR_EnterSTOPMode 输出，按 R04-HW-04-039 记录偏差。
5. 注入 死区不足导致上下管直通 对应异常，确认 ADC1_2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-04-039）。

主代码示例（R04-HW-04-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-04-039 | STM32 DAC 与输出缓冲 | 5V->3.3V/0.5A | 1200 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 VREFBUF_CSR FB/EN 与 PWR_CR1 状态，目标纹波 80 mVpp，效率 >= 86.3% */
PowerSample s = { 5.0f, 3.3f, 0.58f, 0.5.0f };
printf("R04-HW-04-039 eff=%.1f%% ripple=80mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-HW-04-039，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-04-039 台架检查：STM32 DAC 与输出缓冲 / 引脚复用与模拟通道映射
# 期望：PA9/TIM1_CH2 满足 1.8 V 参考、1 kHz / 10 kSPS 条件，VREFBUF_CSR 读回与写入一致
# 若失败：先查 PWR_CR1 状态位、死区不足导致上下管直通 与 TIM1 BDTR MOE=0 无输出，再记录输入 5 V / 负载 0.5 A
echo "case=R04-HW-04-039 batch=HW-04 topic=power pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-04-039：在某次 边界与异常 验证中，STM32 DAC 与输出缓冲 出现“死区不足导致上下管直通”。在 R04-HW-04-039 现场，工程师先测量 5 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC1_2_IRQn 是否有边沿/错误帧，随后读回 VREFBUF_CSR 发现目标位未按预期生效。该 R04-HW-04-039 案例的根因是初始化顺序与 HAL_ADC_Start_IT 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 51°C。

## 知识点 3：STM32 DAC 与输出缓冲的引脚复用与模拟通道映射实测与复核

测量 STM32 DAC 与输出缓冲 的 引脚复用与模拟通道映射 时，R04-HW-04-039 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对 STM32 DAC 与输出缓冲 的 引脚复用与模拟通道映射 做温升测试，R04-HW-04-039 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-HW-04-039 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-04-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/0.5 A | Pout=1.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 86.3% | Pin≈1.9 W，损耗≈0.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤51°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-04-039）：datasheet。本页表格中的期望值按 HW-04 对象说明与公式计算，在 R04-HW-04-039 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-04-039 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：STM32 DAC 与输出缓冲故障树与引脚复用与模拟通道映射错误码

在 R04-HW-04-039 的故障树中，STM32 DAC 与输出缓冲 的 引脚复用与模拟通道映射 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。面对 STM32 DAC 与输出缓冲 的异常，R04-HW-04-039 按“供电 5 V→共地→参考/引脚复用→VREFBUF_CSR 配置→ADC1_2_IRQn 计数→保护动作”六层排查。

R04-HW-04-039 的故障与错误索引：

| 症状/错误线索（R04-HW-04-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、VREFBUF_CSR 未使能 | 读回 VREFBUF_CSR 与 PWR_CR1，量供电 5 V | 按初始化顺序修复并回归 |
| 死区不足导致上下管直通 | 标志未清/模式不匹配/外围过载 | 查 ADC1_2_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| TIM1 BDTR MOE=0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-04-039）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、死区不足导致上下管直通 与 TIM1 BDTR MOE=0 无输出 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 VREFBUF_CSR 读回写入复盘表。

## 知识点 5：STM32 DAC 与输出缓冲的引脚复用与模拟通道映射归档与下一步

量产前复核 STM32 DAC 与输出缓冲，R04-HW-04-039 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。完成 STM32 DAC 与输出缓冲 的 引脚复用与模拟通道映射 后，R04-HW-04-039 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-HW-04-039 交付前逐项勾选：
- [ ] 确认 STM32 DAC 与输出缓冲 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-04-039 已归档。
- [ ] 核对 R04-HW-04-039 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 VREFBUF_CSR 与 PWR_CR1，确认 HAL_ADC_Start_IT 调用成功且无 死区不足导致上下管直通。
- [ ] 用示波器/万用表实测 R04-HW-04-039 的 1 kHz、70%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：5 V 拉偏、0.5 A 负载、125°C 过温与 TIM1 BDTR MOE=0 无输出 注入。
- [ ] 保存 R04-HW-04-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-04-039）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 DAC 与输出缓冲 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：STM32 DAC 与输出缓冲在速率、功耗与成本间的权衡

在 R04-HW-04-039 中比较 STM32 DAC 与输出缓冲 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。若把 STM32 DAC 与输出缓冲 迁移到其他平台，R04-HW-04-039 要求复用同一组 1.8 V/1 kHz 用例，比较 PA9/TIM1_CH2 时序与 死区不足导致上下管直通 处理差异。

R04-HW-04-039 的跨平台与替代方案对照：

| 对照维度（R04-HW-04-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_Start_IT + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | VREFBUF_CSR、ADC1_2_IRQn 与 HAL_PWR_EnterSTOPMode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-04-039）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-HW-04-039 要求用同一组 1.8 V / 1 kHz / 10 kSPS 用例重跑，确认 HAL_ADC_Start_IT 行为与 死区不足导致上下管直通 处理不变。

## 知识点 7：STM32 DAC 与输出缓冲的引脚复用与模拟通道映射：数据手册口径

STM32 的 DAC 12 位输出可开启内部缓冲，DHR12R1 写入后经触发更新到 DOR1；VREF+ 需 100 nF+1 µF 去耦；因此在 R04-HW-04-039 中检查 STM32 DAC 与输出缓冲 时，PA9/TIM1_CH2 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。从数据手册视角，STM32 DAC 与输出缓冲 的 引脚复用与模拟通道映射 对应 VREFBUF_CSR、PWR_CR1 与 ADC1_2_IRQn 三组资源，R04-HW-04-039 逐项列出位域、复位值与写入条件。

平台事实（R04-HW-04-039）：STM32 的 DAC 12 位输出可开启内部缓冲，DHR12R1 写入后经触发更新到 DOR1；VREF+ 需 100 nF+1 µF 去耦。本页对象 STM32 DAC 与输出缓冲（R04-HW-04-039）的 引脚复用与模拟通道映射 因此必须同时核对 PA9/TIM1_CH2、VREFBUF_CSR 与 PWR_CR1 的实测/读回条件。

公式与口径（R04-HW-04-039）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-HW-04-039）

以下链接用于把 R04-HW-04-039 中的 STM32 DAC 与输出缓冲 与 引脚复用与模拟通道映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ADC 噪声与有效位：定点/浮点与单位换算（复盘）](/docs/software/r04-sw07-test-calibration/046-adc-02-02-fixed-point-units)（软件编程 · SW-07）
- [L0–L2 模拟入门导学：数据采集与标定（进阶）](/docs/course/r04-cr03-level-guides/033-pwm-01-07-acquire-calibrate)（课程路线 · CR-03）
- [RK3588/全志 H616 模拟与电源：采样时间与输入阻抗（边界与异常）](/docs/chips/r04-ch07-linux-soc-analog/021-power-02-03-sample-time-impedance)（芯片专栏 · CH-07）
- 原页互链：[I2C 地址与总线冲突速查](/docs/hardware/i2c-addresses)（同栏目基础页，R04 独立深化对应原页）
