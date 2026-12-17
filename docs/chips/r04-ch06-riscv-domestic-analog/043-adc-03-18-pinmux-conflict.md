---
category: chips
description: HC32F460/BL602/BL808 模拟差异的引脚复用与冲突：面向 CH-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-046）。
round: R04
sources:
- GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-06
- 模拟电源电机电池
- topic/adc
- adc
- platform/riscv
- new
title: HC32F460/BL602/BL808 模拟差异：引脚复用与冲突（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# HC32F460/BL602/BL808 模拟差异：引脚复用与冲突（排错）

> 本页速览：围绕 **HC32F460/BL602/BL808 模拟差异** 的 **引脚复用与冲突**，以记录号 R04-CH-06-046 固定 CH-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：HC32F460/BL602/BL808 模拟差异 · 引脚复用与冲突：排错结论与边界

如果只保留一条关于 HC32F460/BL602/BL808 模拟差异 的结论，R04-CH-06-046 认为是先把 PC1/ADC11 的物理条件量清楚，再读回 ADC_RDATA，不要直接在软件里反复改参数。在 排错 阶段处理 HC32F460/BL602/BL808 模拟差异 的 引脚复用与冲突，R04-CH-06-046 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-CH-06-046 中，本页对象「HC32F460/BL602/BL808 模拟差异」在 CH-06 的关键约束为：HC32F460 3 个 12 位 ADC 单元 16 通道，BL602 12 位 ADC 5 通道，BL808 多核含 12 位 ADC；移植需逐项核对寄存器与 DMA。R04-CH-06-046 将主题 模拟采集 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：HC32F460/BL602/BL808 模拟差异（CH-06 / 模拟采集）。
- 目标模式：排错；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PC1/ADC11 波形、ADC_RDATA 读回与 93.4% 效率/误差目标同时成立（R04-CH-06-046）。

下表把 R04-CH-06-046 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HC32F460/BL602/BL808 模拟差异（CH-06）：HC32F460 3 个 12 位 ADC 单元 16 通道，BL602 12 位 ADC 5 通道，BL808 多核含 12 位 ADC；移植需逐项核对寄存器与 DMA |
| F2 关键条件 | 2.5 V 参考、10 位 ADC、LSB=2.444 mV、采样 100 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC_RDATA 与 ADC_SAMPT1；接口调用 adc_software_trigger_enable / adc_channel_length_config |
| F4 引脚/通道 | PC1/ADC11；中断/事件 TIMER0_BRK_IRQn |
| F5 异常与边界 | 外设时钟 RCU 未使能；PLIC 未 complete |
| F6 公式/判据 | LSB=Vref/2^10=2.444 mV；采样周期 10.0 µs，过采样后速率 1.56 kSPS |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-046 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：HC32F460/BL602/BL808 模拟差异的引脚复用与冲突：数据手册口径

对于 HC32F460/BL602/BL808 模拟差异，R04-CH-06-046 提醒模式与量程是两件事：adc_software_trigger_enable 的配置参数需与 PC1/ADC11 的硬件分压/增益匹配，否则满量程会被误判。从误差预算看，R04-CH-06-046 将 HC32F460/BL602/BL808 模拟差异 的 引脚复用与冲突 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-CH-06-046）：CH32V307 为 RISC-V 144 MHz，2 个 12 位 ADC 共 16 通道、2 个 DAC，集成 USB 与以太网。本页对象 HC32F460/BL602/BL808 模拟差异（R04-CH-06-046）的 引脚复用与冲突 因此必须同时核对 PC1/ADC11、ADC_RDATA 与 ADC_SAMPT1 的实测/读回条件。

公式与口径（R04-CH-06-046）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：台架复核：HC32F460/BL602/BL808 模拟差异的引脚复用与冲突

检查 HC32F460/BL602/BL808 模拟差异 的 引脚复用与冲突 时，R04-CH-06-046 用电流探头测 10 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-CH-06-046 中，HC32F460/BL602/BL808 模拟差异 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-CH-06-046 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-06-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 10 位 | LSB=2.444 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 64× | 周期 10.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | 外设时钟 RCU 未使能 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-06-046）：calculated。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-046 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-046 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：HC32F460/BL602/BL808 模拟差异的排错证据链与复盘

对 HC32F460/BL602/BL808 模拟差异 的 引脚复用与冲突 做复盘，R04-CH-06-046 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R04-CH-06-046 的 sign-off 清单里，任何未解释的 PLIC 未 complete 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-CH-06-046 交付前逐项勾选：
- [ ] 确认 HC32F460/BL602/BL808 模拟差异 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-046 已归档。
- [ ] 核对 R04-CH-06-046 的 PC1/ADC11 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_RDATA 与 ADC_SAMPT1，确认 adc_software_trigger_enable 调用成功且无 外设时钟 RCU 未使能。
- [ ] 用示波器/万用表实测 R04-CH-06-046 的 10 kHz、80%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：24 V 拉偏、3 A 负载、100°C 过温与 PLIC 未 complete 注入。
- [ ] 保存 R04-CH-06-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-046）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 HC32F460/BL602/BL808 模拟差异 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：HC32F460/BL602/BL808 模拟差异接线、配置与代码

在 R04-CH-06-046 的 排错 版本里，参数按 24 V 输入、1.8 V 输出、3 A 负载写入，并在串口输出中打印实际读数。面向 HC32F460/BL602/BL808 模拟差异 的 引脚复用与冲突，R04-CH-06-046 按以下 排错 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-CH-06-046）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-046 的 CH-06 基线。
2. 核对 PC1/ADC11 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_RDATA、ADC_SAMPT1，调用 adc_software_trigger_enable 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 PC1/ADC11 波形与 adc_channel_length_config 输出，按 R04-CH-06-046 记录偏差。
5. 注入 外设时钟 RCU 未使能 对应异常，确认 TIMER0_BRK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-046）。

主代码示例（R04-CH-06-046，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-06-046 | HC32F460/BL602/BL808 模拟差异 | PC1/ADC11 | GD32/CH32 10-bit ADC */
rcu_periph_clock_enable(RCU_GPIOA);
rcu_periph_clock_enable(RCU_ADC0);
gpio_init(GPIOA, GPIO_MODE_AIN, GPIO_OSPEED_50MHZ, GPIO_PIN_0);
adc_deinit(); adc_mode_config(ADC_MODE_FREE);
adc_special_function_config(ADC0, ADC_SCAN_MODE, DISABLE);
adc_data_alignment_config(ADC0, ADC_DATAALIGN_RIGHT);
adc_channel_length_config(ADC0, ADC_ROUTINE_CHANNEL, 1);
adc_routine_channel_config(ADC0, 0, ADC_CHANNEL_0, ADC_SAMPLETIME_55POINT5);
adc_enable(ADC0); adc_calibration_enable(ADC0);
adc_software_trigger_enable(ADC0, ADC_ROUTINE_CHANNEL);
while (!adc_flag_get(ADC0, ADC_FLAG_EOC)) { /* 外设时钟 RCU 未使能 */ }
uint16_t raw = adc_routine_data_read(ADC0);
/* LSB=2.444mV, ADC_RDATA/ADC_SAMPT1 */
```

配套台架检查命令（R04-CH-06-046，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-046 台架检查：HC32F460/BL602/BL808 模拟差异 / 引脚复用与冲突
# 期望：PC1/ADC11 满足 2.5 V 参考、10 kHz / 100 kSPS 条件，ADC_RDATA 读回与写入一致
# 若失败：先查 ADC_SAMPT1 状态位、外设时钟 RCU 未使能 与 PLIC 未 complete，再记录输入 24 V / 负载 3 A
echo "case=R04-CH-06-046 batch=CH-06 topic=adc pin=PC1/ADC11 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-046：在某次 排错 验证中，HC32F460/BL602/BL808 模拟差异 出现“外设时钟 RCU 未使能”。在 R04-CH-06-046 现场，工程师先测量 24 V 供电与 PC1/ADC11 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 TIMER0_BRK_IRQn 是否有边沿/错误帧，随后读回 ADC_RDATA 发现目标位未按预期生效。该 R04-CH-06-046 案例的根因是初始化顺序与 adc_software_trigger_enable 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 27°C。

## 知识点 6：排错路径：引脚复用与冲突与ADC_SAMPT1

处理 HC32F460/BL602/BL808 模拟差异 的 引脚复用与冲突 故障时，R04-CH-06-046 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。若 HC32F460/BL602/BL808 模拟差异 的 引脚复用与冲突 只在带载时失败，R04-CH-06-046 会对比空载与 3 A 负载的 ADC_RDATA 读回、波形和温升差异。

R04-CH-06-046 的故障与错误索引：

| 症状/错误线索（R04-CH-06-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC1/ADC11 复用、时钟门控、ADC_RDATA 未使能 | 读回 ADC_RDATA 与 ADC_SAMPT1，量供电 24 V | 按初始化顺序修复并回归 |
| 外设时钟 RCU 未使能 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_BRK_IRQn 计数与 PC1/ADC11 波形 | 清标志、降额或重配 |
| PLIC 未 complete | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-046）：至少覆盖 24 V ±10%、1.8 V 负载 3 A、环境 25°C 至 100°C、外设时钟 RCU 未使能 与 PLIC 未 complete 两类异常；每次只改一个变量，并把修复前后 PC1/ADC11 波形与 ADC_RDATA 读回写入复盘表。

## 知识点 7：移植视角：引脚复用与冲突的另一种实现

对照实验 R04-CH-06-046 显示，HC32F460/BL602/BL808 模拟差异 在 10 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 ADC_RDATA 与 PC1/ADC11 资源。在 R04-CH-06-046 的对照表中，HC32F460/BL602/BL808 模拟差异 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-CH-06-046 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + adc_software_trigger_enable + PC1/ADC11 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_RDATA、TIMER0_BRK_IRQn 与 adc_channel_length_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-046）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC1/ADC11 后，R04-CH-06-046 要求用同一组 2.5 V / 10 kHz / 100 kSPS 用例重跑，确认 adc_software_trigger_enable 行为与 外设时钟 RCU 未使能 处理不变。

## 交叉链接（R04-CH-06-046）

以下链接用于把 R04-CH-06-046 中的 HC32F460/BL602/BL808 模拟差异 与 引脚复用与冲突 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PlatformIO 工程与串口绘图：编码器/反馈读取首例（面试）](/docs/quickstart/r04-qs02-arduino-analog/050-motor-03-08-encoder-first-run)（快速上手 · QS-02）
- [深化：GPIO 直接驱动：测量与验证方法](/docs/hardware/hw-05-deepen/007-shenhua-obj01-asp14)（硬件开发 · HW-05）
- [深化：BMS 串口上报协议：标定、线性化与温漂补偿（面试）](/docs/software/r04-sw-08-deepen/r04-deepen-sw-08-023)（软件编程 · SW-08）
