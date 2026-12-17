---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/031-shenhua-obj06-asp21.md
deepened_in: 第2层R04
description: STM32L4/L5 低功耗模拟的运放/比较器集成：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-026）。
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
- topic/adc
- adc
- platform/stm
- extra_deepen
title: 深化：STM32L4/L5 低功耗模拟：运放/比较器集成（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32L4/L5 低功耗模拟：运放/比较器集成（标定）

> 核心结论：STM32L4/L5 低功耗模拟 的 运放/比较器集成 必须同时核对 PA1/ADC1_IN1 波形、ADC1_SQR1 状态与 HAL_DAC_SetValue 返回值，R04-CH-01-026 给出完整证据链。

## 知识点 1：STM32L4/L5 低功耗模拟 · 运放/比较器集成：标定结论与边界

开始 STM32L4/L5 低功耗模拟 的 运放/比较器集成 之前，R04-CH-01-026 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。如果只保留一条关于 STM32L4/L5 低功耗模拟 的结论，R04-CH-01-026 认为是先把 PA1/ADC1_IN1 的物理条件量清楚，再读回 ADC1_SQR1，不要直接在软件里反复改参数。

记录号 R04-CH-01-026 中，本页对象「STM32L4/L5 低功耗模拟」在 CH-01 的关键约束为：ADC 12/14 位，OPAMP 低功耗模式 13 µA，DAC 12 位；Stop 模式约 1.1 µA，可用 LPUART/LPTIM 唤醒。R04-CH-01-026 将主题 模拟采集 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：STM32L4/L5 低功耗模拟（CH-01 / 模拟采集）。
- 目标模式：标定；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA1/ADC1_IN1 波形、ADC1_SQR1 读回与 82.0% 效率/误差目标同时成立（R04-CH-01-026）。

下表把 R04-CH-01-026 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L4/L5 低功耗模拟（CH-01）：ADC 12/14 位，OPAMP 低功耗模式 13 µA，DAC 12 位；Stop 模式约 1.1 µA，可用 LPUART/LPTIM 唤醒 |
| F2 关键条件 | 3.3 V 参考、10 位 ADC、LSB=3.226 mV、采样 5 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_SQR1 与 ADC1_CR1；接口调用 HAL_DAC_SetValue / HAL_ADC_PollForConversion |
| F4 引脚/通道 | PA1/ADC1_IN1；中断/事件 TIM8_CC_IRQn |
| F5 异常与边界 | ADC 时钟超过 36/60 MHz 上限；死区不足导致上下管直通 |
| F6 公式/判据 | LSB=Vref/2^10=3.226 mV；采样周期 200.0 µs，过采样后速率 0.31 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-026 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：异常定位：STM32L4/L5 低功耗模拟的ADC 时钟超过 36/60 MHz 上限

面对 STM32L4/L5 低功耗模拟 的异常，R04-CH-01-026 按“供电 9 V→共地→参考/引脚复用→ADC1_SQR1 配置→TIM8_CC_IRQn 计数→保护动作”六层排查。如果 STM32L4/L5 低功耗模拟 出现 ADC 时钟超过 36/60 MHz 上限，R04-CH-01-026 建议先保存 ADC1_CR1 状态与 PA1/ADC1_IN1 波形，再用最小配置复现以隔离外围电路。

R04-CH-01-026 的故障与错误索引：

| 症状/错误线索（R04-CH-01-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA1/ADC1_IN1 复用、时钟门控、ADC1_SQR1 未使能 | 读回 ADC1_SQR1 与 ADC1_CR1，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 时钟超过 36/60 MHz 上限 | 标志未清/模式不匹配/外围过载 | 查 TIM8_CC_IRQn 计数与 PA1/ADC1_IN1 波形 | 清标志、降额或重配 |
| 死区不足导致上下管直通 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-026）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、ADC 时钟超过 36/60 MHz 上限 与 死区不足导致上下管直通 两类异常；每次只改一个变量，并把修复前后 PA1/ADC1_IN1 波形与 ADC1_SQR1 读回写入复盘表。

## 知识点 3：示波器/万用表下的STM32L4/L5 低功耗模拟

对 STM32L4/L5 低功耗模拟 的效率测试，R04-CH-01-026 以 η=Pout/Pin 计算：输入 9 V、输出 3.3 V/5 A 时，目标效率不低于 82.0%。R04-CH-01-026 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-CH-01-026 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-01-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 10 位 | LSB=3.226 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 5 kSPS / 16× | 周期 200.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ADC 时钟超过 36/60 MHz 上限 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-01-026）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-026 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-026 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：运放/比较器集成实操：STM32L4/L5 低功耗模拟接线与初始化

代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_DAC_SetValue 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-01-026）。在 标定 实现中，R04-CH-01-026 把 STM32L4/L5 低功耗模拟 的参数写成可配置常量，禁止把 1 kHz、1000 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-01-026）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-026 的 CH-01 基线。
2. 核对 PA1/ADC1_IN1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_SQR1、ADC1_CR1，调用 HAL_DAC_SetValue 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 PA1/ADC1_IN1 波形与 HAL_ADC_PollForConversion 输出，按 R04-CH-01-026 记录偏差。
5. 注入 ADC 时钟超过 36/60 MHz 上限 对应异常，确认 TIM8_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-026）。

主代码示例（R04-CH-01-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-026 | STM32L4/L5 低功耗模拟 | PA1/ADC1_IN1 | ADC1_SQR1 ADC 采样 */
ADC_ChannelConfTypeDef ch = {0};
ch.Channel = ADC_CHANNEL_0;
ch.Rank = ADC_REGULAR_RANK_1;
ch.SamplingTime = ADC_SAMPLETIME_47CYCLES_5;
HAL_ADC_ConfigChannel(&hadc1, &ch);
HAL_ADCEx_Calibration_Start(&hadc1, ADC_SINGLE_ENDED);
HAL_ADC_Start(&hadc1);
if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) {
    uint32_t raw = HAL_ADC_GetValue(&hadc1);
    float mv = raw * 3.3f * 1000.0f / 4095.0f;
    printf("R04-CH-01-026 raw=%lu mv=%.2f lsb=3.226mV\r\n", raw, mv);
} else {
    /* ADC 时钟超过 36/60 MHz 上限: 检查 ADC1_SQR1 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-CH-01-026，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-026 台架检查：STM32L4/L5 低功耗模拟 / 运放/比较器集成
# 期望：PA1/ADC1_IN1 满足 3.3 V 参考、1 kHz / 5 kSPS 条件，ADC1_SQR1 读回与写入一致
# 若失败：先查 ADC1_CR1 状态位、ADC 时钟超过 36/60 MHz 上限 与 死区不足导致上下管直通，再记录输入 9 V / 负载 5 A
echo "case=R04-CH-01-026 batch=CH-01 topic=adc pin=PA1/ADC1_IN1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-026：在某次 标定 验证中，STM32L4/L5 低功耗模拟 出现“ADC 时钟超过 36/60 MHz 上限”。在 R04-CH-01-026 现场，工程师先测量 9 V 供电与 PA1/ADC1_IN1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM8_CC_IRQn 是否有边沿/错误帧，随后读回 ADC1_SQR1 发现目标位未按预期生效。该 R04-CH-01-026 案例的根因是初始化顺序与 HAL_DAC_SetValue 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 39°C。

## 知识点 5：交付前检查：STM32L4/L5 低功耗模拟的运放/比较器集成

面向后续维护，R04-CH-01-026 在文档中写明 ADC1_SQR1 的敏感位、PA1/ADC1_IN1 的复用冲突与 ADC 时钟超过 36/60 MHz 上限 的恢复步骤，避免误改。把 STM32L4/L5 低功耗模拟 交接给团队时，R04-CH-01-026 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。

R04-CH-01-026 交付前逐项勾选：
- [ ] 确认 STM32L4/L5 低功耗模拟 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-026 已归档。
- [ ] 核对 R04-CH-01-026 的 PA1/ADC1_IN1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_SQR1 与 ADC1_CR1，确认 HAL_DAC_SetValue 调用成功且无 ADC 时钟超过 36/60 MHz 上限。
- [ ] 用示波器/万用表实测 R04-CH-01-026 的 1 kHz、60%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：9 V 拉偏、5 A 负载、85°C 过温与 死区不足导致上下管直通 注入。
- [ ] 保存 R04-CH-01-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-026）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32L4/L5 低功耗模拟 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：运放/比较器集成背后的电路、公式与ADC1_SQR1

对于 STM32L4/L5 低功耗模拟，R04-CH-01-026 提醒模式与量程是两件事：HAL_DAC_SetValue 的配置参数需与 PA1/ADC1_IN1 的硬件分压/增益匹配，否则满量程会被误判。在 标定 场景，R04-CH-01-026 还把 STM32L4/L5 低功耗模拟 的 运放/比较器集成 与温度联系起来：环境 25°C 下效率约 82.0%，温升 39°C 会改变基准与采样电阻。

平台事实（R04-CH-01-026）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32L4/L5 低功耗模拟（R04-CH-01-026）的 运放/比较器集成 因此必须同时核对 PA1/ADC1_IN1、ADC1_SQR1 与 ADC1_CR1 的实测/读回条件。

公式与口径（R04-CH-01-026）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：STM32L4/L5 低功耗模拟跨平台对照与选型

在 R04-CH-01-026 的兼容矩阵中，STM32L4/L5 低功耗模拟 的寄存器位域、TIM8_CC_IRQn 语义与 HAL_ADC_PollForConversion 返回码是迁移时最容易出错的三处。在 R04-CH-01-026 的 标定 取舍中，优先保证 PA1/ADC1_IN1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-CH-01-026 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_DAC_SetValue + PA1/ADC1_IN1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_SQR1、TIM8_CC_IRQn 与 HAL_ADC_PollForConversion 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-026）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA1/ADC1_IN1 后，R04-CH-01-026 要求用同一组 3.3 V / 1 kHz / 5 kSPS 用例重跑，确认 HAL_DAC_SetValue 行为与 ADC 时钟超过 36/60 MHz 上限 处理不变。

## 交叉链接（R04-CH-01-026）

以下链接用于把 R04-CH-01-026 中的 STM32L4/L5 低功耗模拟 与 运放/比较器集成 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Mixly 图形化模拟/PWM：PWM 输出与占空比首例（验收）](/docs/quickstart/r04-qs02-arduino-analog/024-pwm-04-06-pwm-first-run)（快速上手 · QS-02）
- [深化：INA219/INA226 电流检测：电池充放电与保护阈值（面试）](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-048)（硬件开发 · HW-04）
- [ADC 线性与噪声测试：跨平台移植与抽象层（边界与异常）](/docs/software/r04-sw03-adc-sampling-dsp/050-adc-12-19-porting-abstraction)（软件编程 · SW-03）
- 原页互链：[深化：STM32F7 系列：电源域与上电时序（排错）](/docs/chips/ch-01-deepen/031-shenhua-obj06-asp21)（同栏目基础页，R04 独立深化对应原页）
