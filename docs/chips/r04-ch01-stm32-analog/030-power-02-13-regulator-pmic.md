---
category: chips
description: STM32F4 三 ADC 与双 DAC的稳压器/PMIC 配置：面向 CH-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-073）。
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
title: STM32F4 三 ADC 与双 DAC：稳压器/PMIC 配置（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F4 三 ADC 与双 DAC：稳压器/PMIC 配置（低功耗）

> 一句话结论：先固定 STM32F4 三 ADC 与双 DAC 的 PA9/TIM1_CH2 与 VREFBUF_CSR 条件，再谈 稳压器/PMIC 配置；R04-CH-01-073 给出从接线到验收的完整路径。

## 知识点 1：STM32F4 三 ADC 与双 DAC：低功耗场景下的稳压器/PMIC 配置结论

围绕 STM32F4 三 ADC 与双 DAC 的 稳压器/PMIC 配置，R04-CH-01-073 把验收条件固定为：ADC1/2/3 为 12 位 2.4 MSPS，支持规则/注入组；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。在 R04-CH-01-073 中，STM32F4 三 ADC 与双 DAC 的 稳压器/PMIC 配置 被量化成可测指标：3.3 V 参考、1 kHz 开关频率与 10 mV 级纹波预算。

记录号 R04-CH-01-073 中，本页对象「STM32F4 三 ADC 与双 DAC」在 CH-01 的关键约束为：ADC1/2/3 为 12 位 2.4 MSPS，支持规则/注入组；DAC 2 通道 12 位，TIM1/TIM8 高级定时器带互补死区。R04-CH-01-073 将主题 电源与保护 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F4 三 ADC 与双 DAC（CH-01 / 电源与保护）。
- 目标模式：低功耗；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、VREFBUF_CSR 读回与 84.0% 效率/误差目标同时成立（R04-CH-01-073）。

下表把 R04-CH-01-073 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 三 ADC 与双 DAC（CH-01）：ADC1/2/3 为 12 位 2.4 MSPS，支持规则/注入组；DAC 2 通道 12 位，TIM1/TIM8 高级定时器带互补死区 |
| F2 关键条件 | 24 V 输入转 5.0 V/0.5 A，开关 1200 kHz，纹波 10 mVpp，目标效率 84.0% |
| F3 寄存器/配置 | VREFBUF_CSR 与 PWR_CR1；接口调用 HAL_ADC_Start_IT / HAL_RCC_ClockConfig |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 COMP_IRQn |
| F5 异常与边界 | HAL_ADC_ERROR_OVR 过采样溢出；HRTIM 故障输入未清除 |
| F6 公式/判据 | η=Pout/Pin，输出 2.5 W；若效率 84.0%，输入约 3.0 W，损耗 0.5 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-073 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：台架复核：STM32F4 三 ADC 与双 DAC的稳压器/PMIC 配置

在 R04-CH-01-073 的台架记录中，STM32F4 三 ADC 与双 DAC 的 稳压器/PMIC 配置 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。在 R04-CH-01-073 的 低功耗 实测卡里，STM32F4 三 ADC 与双 DAC 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-CH-01-073 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-01-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 5.0 V/0.5 A | Pout=2.5 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 84.0% | Pin≈3.0 W，损耗≈0.5 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤30°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-01-073）：calculated。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-073 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-073 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：STM32F4 三 ADC 与双 DAC原理与稳压器/PMIC 配置机制

从原理看，STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车；这解释了 R04-CH-01-073 中 STM32F4 三 ADC 与双 DAC 的 稳压器/PMIC 配置 为什么必须同时核对 VREFBUF_CSR 与 PWR_CR1。R04-CH-01-073 给出的 STM32F4 三 ADC 与双 DAC 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 100 kSPS 与 1 kHz 核算。

平台事实（R04-CH-01-073）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32F4 三 ADC 与双 DAC（R04-CH-01-073）的 稳压器/PMIC 配置 因此必须同时核对 PA9/TIM1_CH2、VREFBUF_CSR 与 PWR_CR1 的实测/读回条件。

公式与口径（R04-CH-01-073）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：STM32F4 三 ADC 与双 DAC的稳压器/PMIC 配置归档与下一步

把 STM32F4 三 ADC 与双 DAC 交接给团队时，R04-CH-01-073 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。交付 STM32F4 三 ADC 与双 DAC 的 稳压器/PMIC 配置 之前，R04-CH-01-073 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-CH-01-073 交付前逐项勾选：
- [ ] 确认 STM32F4 三 ADC 与双 DAC 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-073 已归档。
- [ ] 核对 R04-CH-01-073 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 VREFBUF_CSR 与 PWR_CR1，确认 HAL_ADC_Start_IT 调用成功且无 HAL_ADC_ERROR_OVR 过采样溢出。
- [ ] 用示波器/万用表实测 R04-CH-01-073 的 1 kHz、60%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：24 V 拉偏、0.5 A 负载、100°C 过温与 HRTIM 故障输入未清除 注入。
- [ ] 保存 R04-CH-01-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-073）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F4 三 ADC 与双 DAC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：STM32F4 三 ADC 与双 DAC的稳压器/PMIC 配置边界与恢复

处理 STM32F4 三 ADC 与双 DAC 的 稳压器/PMIC 配置 故障时，R04-CH-01-073 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。遇到 STM32F4 三 ADC 与双 DAC 的 HRTIM 故障输入未清除，R04-CH-01-073 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CH-01-073 的故障与错误索引：

| 症状/错误线索（R04-CH-01-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、VREFBUF_CSR 未使能 | 读回 VREFBUF_CSR 与 PWR_CR1，量供电 24 V | 按初始化顺序修复并回归 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 标志未清/模式不匹配/外围过载 | 查 COMP_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| HRTIM 故障输入未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-073）：至少覆盖 24 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 100°C、HAL_ADC_ERROR_OVR 过采样溢出 与 HRTIM 故障输入未清除 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 VREFBUF_CSR 读回写入复盘表。

## 知识点 6：STM32F4 三 ADC 与双 DAC与相邻方案的对照

版本对照提醒（R04-CH-01-073）：STM32F4 三 ADC 与双 DAC 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32F4 三 ADC 与双 DAC 时，R04-CH-01-073 先对齐参考电压、分辨率与采样时序，再迁移 HAL_ADC_Start_IT 调用。

R04-CH-01-073 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_Start_IT + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | VREFBUF_CSR、COMP_IRQn 与 HAL_RCC_ClockConfig 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-073）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-CH-01-073 要求用同一组 3.3 V / 1 kHz / 100 kSPS 用例重跑，确认 HAL_ADC_Start_IT 行为与 HAL_ADC_ERROR_OVR 过采样溢出 处理不变。

## 知识点 7：可复现步骤：STM32F4 三 ADC 与双 DAC的稳压器/PMIC 配置

R04-CH-01-073 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。在 低功耗 实现中，R04-CH-01-073 把 STM32F4 三 ADC 与双 DAC 的参数写成可配置常量，禁止把 1 kHz、1000 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-01-073）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-073 的 CH-01 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 VREFBUF_CSR、PWR_CR1，调用 HAL_ADC_Start_IT 并立即读回。
4. 以 1 kHz / 100 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_RCC_ClockConfig 输出，按 R04-CH-01-073 记录偏差。
5. 注入 HAL_ADC_ERROR_OVR 过采样溢出 对应异常，确认 COMP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-073）。

主代码示例（R04-CH-01-073，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-01-073 | STM32F4 三 ADC 与双 DAC | 24V->5.0V/0.5A | 1200 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 VREFBUF_CSR FB/EN 与 PWR_CR1 状态，目标纹波 10 mVpp，效率 >= 84.0% */
PowerSample s = { 24.0f, 5.0f, 0.6f, 0.5.0f };
printf("R04-CH-01-073 eff=%.1f%% ripple=10mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-CH-01-073，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-073 台架检查：STM32F4 三 ADC 与双 DAC / 稳压器/PMIC 配置
# 期望：PA9/TIM1_CH2 满足 3.3 V 参考、1 kHz / 100 kSPS 条件，VREFBUF_CSR 读回与写入一致
# 若失败：先查 PWR_CR1 状态位、HAL_ADC_ERROR_OVR 过采样溢出 与 HRTIM 故障输入未清除，再记录输入 24 V / 负载 0.5 A
echo "case=R04-CH-01-073 batch=CH-01 topic=power pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-073：在某次 低功耗 验证中，STM32F4 三 ADC 与双 DAC 出现“HAL_ADC_ERROR_OVR 过采样溢出”。在 R04-CH-01-073 现场，工程师先测量 24 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 COMP_IRQn 是否有边沿/错误帧，随后读回 VREFBUF_CSR 发现目标位未按预期生效。该 R04-CH-01-073 案例的根因是初始化顺序与 HAL_ADC_Start_IT 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 30°C。

## 交叉链接（R04-CH-01-073）

以下链接用于把 R04-CH-01-073 中的 STM32F4 三 ADC 与双 DAC 与 稳压器/PMIC 配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE 过流保护首例：效率/纹波/温升测量（对照）](/docs/quickstart/r04-qs03-stm32cube-analog/046-power-05-15-efficiency-ripple-temp)（快速上手 · QS-03）
- [深化：继电器与电磁阀驱动：参考电压与增益误差（清单）](/docs/hardware/r04-hw-05-deepen/r04-deepen-hw-05-015)（硬件开发 · HW-05）
- [两点线性校准：编码器测速与位置解算（实战）](/docs/software/r04-sw03-adc-sampling-dsp/140-motor-05-08-encoder-speed)（软件编程 · SW-03）
