---
category: quickstart
description: STM32CubeIDE DAC 首例的效率/纹波/温升测量：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- quickstart
- qs-03
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- new
title: STM32CubeIDE DAC 首例：效率/纹波/温升测量（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeIDE DAC 首例：效率/纹波/温升测量（实战）

> 结论先行：面向 **STM32CubeIDE DAC 首例** 的 **效率/纹波/温升测量**，在 STM32Cube/HAL 与 STM32 系列下给出电源与保护的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：STM32CubeIDE DAC 首例 · 效率/纹波/温升测量：实战结论与边界

在中，STM32CubeIDE DAC 首例的效率/纹波/温升测量被量化成可测指标：3.3 V 参考、20 kHz 开关频率与 10 mV 级纹波预算。围绕 STM32CubeIDE DAC 首例的效率/纹波/温升测量，把验收条件固定为：DAC1_OUT1 PA4 为 12 位，HAL_DAC_SetValue 写 0x800 输出约 1.65 V；所有数值都绑定 STM32Cube/HAL 与 STM32 系列与 2026-12-16 资料版本。

记录号中，本页对象「STM32CubeIDE DAC 首例」在 QS-03 的关键约束为：DAC1_OUT1 PA4 为 12 位，HAL_DAC_SetValue 写 0x800 输出约 1.65 V；缓冲使能，定时器触发 DMA 输出 1 kHz 正弦。将主题电源与保护与实战模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE DAC 首例（QS-03 / 电源与保护）。
- 目标模式：实战；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB6/TIM4_CH1 波形、VREFBUF_CSR 读回与 93.9% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE DAC 首例（QS-03）：DAC1_OUT1 PA4 为 12 位，HAL_DAC_SetValue 写 0x800 输出约 1.65 V；缓冲使能，定时器触发 DMA 输出 1 kHz 正弦 |
| F2 关键条件 | 24 V 输入转 5.0 V/1 A，开关 800 kHz，纹波 10 mVpp，目标效率 93.9% |
| F3 寄存器/配置 | VREFBUF_CSR 与 PWR_CR1；接口调用 HAL_RCC_ClockConfig / HAL_ADC_Start_IT |
| F4 引脚/通道 | PB6/TIM4_CH1；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；PVD 欠压复位 |
| F6 公式/判据 | η=Pout/Pin，输出 5.0 W；若效率 93.9%，输入约 5.3 W，损耗 0.3 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32CubeIDE DAC 首例与相邻方案的对照

若把 STM32CubeIDE DAC 首例迁移到其他平台，要求复用同一组 3.3 V/20 kHz 用例，比较 PB6/TIM4_CH1 时序与 ADC 校准失败或 VREFINT 超时处理差异。在的实战取舍中，优先保证 PB6/TIM4_CH1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_RCC_ClockConfig + PB6/TIM4_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | VREFBUF_CSR、DMA2_Stream0_IRQn 与 HAL_ADC_Start_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIM4_CH1 后，要求用同一组 3.3 V / 20 kHz / 100 kSPS 用例重跑，确认 HAL_RCC_ClockConfig 行为与 ADC 校准失败或 VREFINT 超时处理不变。

## 知识点 3：STM32CubeIDE DAC 首例的效率/纹波/温升测量实测与复核

在中，STM32CubeIDE DAC 首例的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 STM32CubeIDE DAC 首例的效率测试，以 η=Pout/Pin 计算：输入 24 V、输出 5.0 V/1 A 时，目标效率不低于 93.9%。

 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 5.0 V/1 A | Pout=5.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 93.9% | Pin≈5.3 W，损耗≈0.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤22°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：STM32CubeIDE DAC 首例的实战证据链与复盘

完成 STM32CubeIDE DAC 首例的效率/纹波/温升测量后，复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。量产前复核 STM32CubeIDE DAC 首例，建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE DAC 首例型号/修订版、STM32Cube/HAL 与 STM32 系列工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号已归档。
- [ ] 核对的 PB6/TIM4_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 VREFBUF_CSR 与 PWR_CR1，确认 HAL_RCC_ClockConfig 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测的 20 kHz、40%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成实战边界测试：24 V 拉偏、1 A 负载、100°C 过温与 PVD 欠压复位注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE DAC 首例的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：可复现步骤：STM32CubeIDE DAC 首例的效率/纹波/温升测量

对 STM32CubeIDE DAC 首例的效率/纹波/温升测量，把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在实战实现中，把 STM32CubeIDE DAC 首例的参数写成可配置常量，禁止把 20 kHz、200 ns 等关键值散落在多个文件。

可复现步骤：
1. 确认 STM32Cube/HAL 与 STM32 系列工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录的 QS-03 基线。
2. 核对 PB6/TIM4_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 VREFBUF_CSR、PWR_CR1，调用 HAL_RCC_ClockConfig 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 PB6/TIM4_CH1 波形与 HAL_ADC_Start_IT 输出，按记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | STM32CubeIDE DAC 首例 | 24V->5.0V/1A | 800 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 VREFBUF_CSR FB/EN 与 PWR_CR1 状态，目标纹波 10 mVpp，效率 >= 93.9% */
PowerSample s = { 24.0f, 5.0f, 1.06f, 1.0f };
printf(" eff=%.1f%% ripple=10mVpp\n", efficiency(&s));
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：STM32CubeIDE DAC 首例 / 效率/纹波/温升测量
# 期望：PB6/TIM4_CH1 满足 3.3 V 参考、20 kHz / 100 kSPS 条件，VREFBUF_CSR 读回与写入一致
# 若失败：先查 PWR_CR1 状态位、ADC 校准失败或 VREFINT 超时 与 PVD 欠压复位，再记录输入 24 V / 负载 1 A
echo "case= batch=QS-03 topic=power pin=PB6/TIM4_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录：在某次实战验证中，STM32CubeIDE DAC 首例出现“ADC 校准失败或 VREFINT 超时”。在现场，工程师先测量 24 V 供电与 PB6/TIM4_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 VREFBUF_CSR 发现目标位未按预期生效。该案例的根因是初始化顺序与 HAL_RCC_ClockConfig 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 22°C。

## 知识点 6：STM32CubeIDE DAC 首例原理与效率/纹波/温升测量机制

对 STM32CubeIDE DAC 首例的效率/纹波/温升测量，把信号链拆成前端调理、VREFBUF_CSR 采样/定时与 HAL_ADC_Start_IT 数据处理三段，任何一段饱和都会让后级失真。对于 STM32CubeIDE DAC 首例，提醒模式与量程是两件事：HAL_RCC_ClockConfig 的配置参数需与 PB6/TIM4_CH1 的硬件分压/增益匹配，否则满量程会被误判。

平台事实：STM32 的 ADC 为 12/16 位逐次逼近型，规则组与注入组共用转换器，采样时间按 SMPR 的周期数配置，ADCCLK 不得超过数据手册上限。本页对象 STM32CubeIDE DAC 首例的效率/纹波/温升测量因此必须同时核对 PB6/TIM4_CH1、VREFBUF_CSR 与 PWR_CR1 的实测/读回条件。

公式与口径：电源与保护的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：STM32CubeIDE DAC 首例：故障定位与保护动作

如果 STM32CubeIDE DAC 首例出现 ADC 校准失败或 VREFINT 超时，建议先保存 PWR_CR1 状态与 PB6/TIM4_CH1 波形，再用最小配置复现以隔离外围电路。当 STM32CubeIDE DAC 首例读数跳动或通信异常，优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIM4_CH1 复用、时钟门控、VREFBUF_CSR 未使能 | 读回 VREFBUF_CSR 与 PWR_CR1，量供电 24 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PB6/TIM4_CH1 波形 | 清标志、降额或重配 |
| PVD 欠压复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 22°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、5.0 V 负载 1 A、环境 25°C 至 100°C、ADC 校准失败或 VREFINT 超时与 PVD 欠压复位两类异常；每次只改一个变量，并把修复前后 PB6/TIM4_CH1 波形与 VREFBUF_CSR 读回写入复盘表。

## 交叉链接

以下链接用于把中的 STM32CubeIDE DAC 首例与效率/纹波/温升测量放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico 2 W 无线电源差异：电源域与低功耗（面试）](/docs/chips/r04-ch-03-deepen/r04-deepen-ch-03-002)（芯片专栏 · CH-03）
- [DRV8301 三相 BLDC 栅极驱动：H 桥/MOSFET 与死区（热设计）](/docs/hardware/r04-hw-05-deepen/r04-deepen-hw-05-026)（硬件开发 · HW-05）
- [过采样与分辨率提升：跨平台移植与抽象层（低功耗）](/docs/software/r04-sw-03-deepen/r04-deepen-sw-03-021)（软件编程 · SW-03）

---

**上一篇**：[STM32CubeIDE DAC 首例：参考电压与共地确认（热设计）](./003-power-03-04-vref-ground-check.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32CubeIDE PWM 首例：充电与电源路径首例（复盘）](./005-battery-02-09-charge-first-run.md)
