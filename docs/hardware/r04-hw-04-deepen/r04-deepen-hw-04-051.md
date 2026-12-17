---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/038-shenhua-obj16-asp11.md
deepened_in: 第2层R04
description: 采样保持与源阻抗匹配的RC/磁珠/滤波与去耦：面向 HW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-04-051）。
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
title: 深化：采样保持与源阻抗匹配：RC/磁珠/滤波与去耦（面试）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：采样保持与源阻抗匹配：RC/磁珠/滤波与去耦（面试）

> 结论先行：R04-HW-04-051 面向 **采样保持与源阻抗匹配** 的 **RC/磁珠/滤波与去耦**，在 STM32Cube/HAL 与 STM32 系列 下给出 电源与保护 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：采样保持与源阻抗匹配与RC/磁珠/滤波与去耦

如果只保留一条关于 采样保持与源阻抗匹配 的结论，R04-HW-04-051 认为是先把 PA9/TIM1_CH2 的物理条件量清楚，再读回 VREFBUF_CSR，不要直接在软件里反复改参数。采样保持与源阻抗匹配 的 RC/磁珠/滤波与去耦 常见误区是把典型值当作保证值；R04-HW-04-051 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-HW-04-051 中，本页对象「采样保持与源阻抗匹配」在 HW-04 的关键约束为：SAR ADC 采样电容几 pF，源阻与采样开关形成 RC；STM32 采样 12 周期@30 MHz=0.4 µs，高源阻需加长采样或缓冲。R04-HW-04-051 将主题 电源与保护 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：采样保持与源阻抗匹配（HW-04 / 电源与保护）。
- 目标模式：面试；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、VREFBUF_CSR 读回与 87.6% 效率/误差目标同时成立（R04-HW-04-051）。

下表把 R04-HW-04-051 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 采样保持与源阻抗匹配（HW-04）：SAR ADC 采样电容几 pF，源阻与采样开关形成 RC；STM32 采样 12 周期@30 MHz=0.4 µs，高源阻需加长采样或缓冲 |
| F2 关键条件 | 9 V 输入转 1.8 V/0.5 A，开关 150 kHz，纹波 10 mVpp，目标效率 87.6% |
| F3 寄存器/配置 | VREFBUF_CSR 与 RCC_APB2ENR；接口调用 HAL_RCC_ClockConfig / HAL_ADC_Start_IT |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 HRTIM1_Master_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；OPAMP 输出饱和 |
| F6 公式/判据 | η=Pout/Pin，输出 0.9 W；若效率 87.6%，输入约 1.0 W，损耗 0.1 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-04-051 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从VREFBUF_CSR看采样保持与源阻抗匹配的RC/磁珠/滤波与去耦

对于 采样保持与源阻抗匹配，R04-HW-04-051 提醒模式与量程是两件事：HAL_RCC_ClockConfig 的配置参数需与 PA9/TIM1_CH2 的硬件分压/增益匹配，否则满量程会被误判。从数据手册视角，采样保持与源阻抗匹配 的 RC/磁珠/滤波与去耦 对应 VREFBUF_CSR、RCC_APB2ENR 与 HRTIM1_Master_IRQn 三组资源，R04-HW-04-051 逐项列出位域、复位值与写入条件。

平台事实（R04-HW-04-051）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 采样保持与源阻抗匹配（R04-HW-04-051）的 RC/磁珠/滤波与去耦 因此必须同时核对 PA9/TIM1_CH2、VREFBUF_CSR 与 RCC_APB2ENR 的实测/读回条件。

公式与口径（R04-HW-04-051）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：采样保持与源阻抗匹配常见失败模式与OPAMP 输出饱和

在 R04-HW-04-051 中，采样保持与源阻抗匹配 的 ADC 校准失败或 VREFINT 超时 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。面对 采样保持与源阻抗匹配 的异常，R04-HW-04-051 按“供电 9 V→共地→参考/引脚复用→VREFBUF_CSR 配置→HRTIM1_Master_IRQn 计数→保护动作”六层排查。

R04-HW-04-051 的故障与错误索引：

| 症状/错误线索（R04-HW-04-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、VREFBUF_CSR 未使能 | 读回 VREFBUF_CSR 与 RCC_APB2ENR，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 HRTIM1_Master_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| OPAMP 输出饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-04-051）：至少覆盖 9 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 100°C、ADC 校准失败或 VREFINT 超时 与 OPAMP 输出饱和 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 VREFBUF_CSR 读回写入复盘表。

## 知识点 4：RC/磁珠/滤波与去耦选型：采样保持与源阻抗匹配的替代与边界

在 R04-HW-04-051 中比较 采样保持与源阻抗匹配 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。与纯软件滤波相比，R04-HW-04-051 指出 采样保持与源阻抗匹配 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。

R04-HW-04-051 的跨平台与替代方案对照：

| 对照维度（R04-HW-04-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_RCC_ClockConfig + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | VREFBUF_CSR、HRTIM1_Master_IRQn 与 HAL_ADC_Start_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-04-051）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-HW-04-051 要求用同一组 5.0 V / 5 kHz / 2 kSPS 用例重跑，确认 HAL_RCC_ClockConfig 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 知识点 5：采样保持与源阻抗匹配的面试证据链与复盘

完成 采样保持与源阻抗匹配 的 RC/磁珠/滤波与去耦 后，R04-HW-04-051 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。在 R04-HW-04-051 的最终归档中，采样保持与源阻抗匹配 的 RC/磁珠/滤波与去耦 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-HW-04-051 交付前逐项勾选：
- [ ] 确认 采样保持与源阻抗匹配 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-04-051 已归档。
- [ ] 核对 R04-HW-04-051 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 VREFBUF_CSR 与 RCC_APB2ENR，确认 HAL_RCC_ClockConfig 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-HW-04-051 的 5 kHz、60%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：9 V 拉偏、0.5 A 负载、100°C 过温与 OPAMP 输出饱和 注入。
- [ ] 保存 R04-HW-04-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-04-051）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 采样保持与源阻抗匹配 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：采样保持与源阻抗匹配的面试台架与判据

为了让第二个人复现 R04-HW-04-051，每次调整只改一个变量，并保存调整前后 PA9/TIM1_CH2 波形、VREFBUF_CSR 读回与串口日志。对 采样保持与源阻抗匹配 的 RC/磁珠/滤波与去耦 做拉偏测试，R04-HW-04-051 把输入电压调到 9 V 的 ±10%，观察 PA9/TIM1_CH2 与 1.8 V 输出是否仍在容差内。

R04-HW-04-051 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-04-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 1.8 V/0.5 A | Pout=0.9 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 87.6% | Pin≈1.0 W，损耗≈0.1 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤51°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-04-051）：calculated。本页表格中的期望值按 HW-04 对象说明与公式计算，在 R04-HW-04-051 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-04-051 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：RC/磁珠/滤波与去耦实操：采样保持与源阻抗匹配接线与初始化

代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_RCC_ClockConfig 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-HW-04-051）。接线前在 R04-HW-04-051 中用万用表确认 9 V 电源极性、共地与 PA9/TIM1_CH2 无短路，再上电执行 HAL_RCC_ClockConfig 初始化。

可复现步骤（R04-HW-04-051）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-04-051 的 HW-04 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 VREFBUF_CSR、RCC_APB2ENR，调用 HAL_RCC_ClockConfig 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_ADC_Start_IT 输出，按 R04-HW-04-051 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 HRTIM1_Master_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-04-051）。

主代码示例（R04-HW-04-051，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-HW-04-051 | 采样保持与源阻抗匹配 | 9V->1.8V/0.5A | 150 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 VREFBUF_CSR FB/EN 与 RCC_APB2ENR 状态，目标纹波 10 mVpp，效率 >= 87.6% */
PowerSample s = { 9.0f, 1.8f, 0.57f, 0.5.0f };
printf("R04-HW-04-051 eff=%.1f%% ripple=10mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-HW-04-051，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-04-051 台架检查：采样保持与源阻抗匹配 / RC/磁珠/滤波与去耦
# 期望：PA9/TIM1_CH2 满足 5.0 V 参考、5 kHz / 2 kSPS 条件，VREFBUF_CSR 读回与写入一致
# 若失败：先查 RCC_APB2ENR 状态位、ADC 校准失败或 VREFINT 超时 与 OPAMP 输出饱和，再记录输入 9 V / 负载 0.5 A
echo "case=R04-HW-04-051 batch=HW-04 topic=power pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-04-051：在某次 面试 验证中，采样保持与源阻抗匹配 出现“ADC 校准失败或 VREFINT 超时”。在 R04-HW-04-051 现场，工程师先测量 9 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 HRTIM1_Master_IRQn 是否有边沿/错误帧，随后读回 VREFBUF_CSR 发现目标位未按预期生效。该 R04-HW-04-051 案例的根因是初始化顺序与 HAL_RCC_ClockConfig 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 51°C。

## 交叉链接（R04-HW-04-051）

以下链接用于把 R04-HW-04-051 中的 采样保持与源阻抗匹配 与 RC/磁珠/滤波与去耦 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [C 定点 PID 实现：寄存器与 HAL 双实现（量产）](/docs/software/r04-sw01-analog-motor-basics/049-motor-09-01-reg-hal)（软件编程 · SW-01）
- [Embassy 异步控制：案例拆解与对照（安全）](/docs/course/r04-cr06-rust-analog-route/002-pwm-03-18-case-compare)（课程路线 · CR-06）
- [CH32V307 RISC-V 模拟外设：电源域与低功耗（成本）](/docs/chips/r04-ch06-riscv-domestic-analog/023-power-02-12-power-domain-lowpower)（芯片专栏 · CH-06）
- 原页互链：[深化：光电编码器：驱动配置与寄存器（进阶）](/docs/hardware/hw-04-deepen/038-shenhua-obj16-asp11)（同栏目基础页，R04 独立深化对应原页）
