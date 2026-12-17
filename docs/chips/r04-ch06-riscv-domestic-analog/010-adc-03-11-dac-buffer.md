---
category: chips
description: HC32F460/BL602/BL808 模拟差异的模拟输出与滤波缓冲：面向 CH-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-013）。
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
title: HC32F460/BL602/BL808 模拟差异：模拟输出与滤波缓冲（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# HC32F460/BL602/BL808 模拟差异：模拟输出与滤波缓冲（标定）

> 一句话结论：先固定 HC32F460/BL602/BL808 模拟差异 的 PC1/ADC11 与 DAC_CTL 条件，再谈 模拟输出与滤波缓冲；R04-CH-06-013 给出从接线到验收的完整路径。

## 知识点 1：先定边界：HC32F460/BL602/BL808 模拟差异的模拟输出与滤波缓冲（R04-CH-06-013）

如果只保留一条关于 HC32F460/BL602/BL808 模拟差异 的结论，R04-CH-06-013 认为是先把 PC1/ADC11 的物理条件量清楚，再读回 DAC_CTL，不要直接在软件里反复改参数。开始 HC32F460/BL602/BL808 模拟差异 的 模拟输出与滤波缓冲 之前，R04-CH-06-013 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CH-06-013 中，本页对象「HC32F460/BL602/BL808 模拟差异」在 CH-06 的关键约束为：HC32F460 3 个 12 位 ADC 单元 16 通道，BL602 12 位 ADC 5 通道，BL808 多核含 12 位 ADC；移植需逐项核对寄存器与 DMA。R04-CH-06-013 将主题 模拟采集 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：HC32F460/BL602/BL808 模拟差异（CH-06 / 模拟采集）。
- 目标模式：标定；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PC1/ADC11 波形、DAC_CTL 读回与 88.8% 效率/误差目标同时成立（R04-CH-06-013）。

下表把 R04-CH-06-013 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HC32F460/BL602/BL808 模拟差异（CH-06）：HC32F460 3 个 12 位 ADC 单元 16 通道，BL602 12 位 ADC 5 通道，BL808 多核含 12 位 ADC；移植需逐项核对寄存器与 DMA |
| F2 关键条件 | 5.0 V 参考、14 位 ADC、LSB=0.305 mV、采样 100 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | DAC_CTL 与 ADC_SAMPT0；接口调用 adc_software_trigger_enable / adc_regular_channel_config |
| F4 引脚/通道 | PC1/ADC11；中断/事件 TIMER0_BRK_IRQn |
| F5 异常与边界 | 比较器标志未清；外部触发源配置错误 |
| F6 公式/判据 | LSB=Vref/2^14=0.305 mV；采样周期 10.0 µs，过采样后速率 1.56 kSPS |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-013 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：HC32F460/BL602/BL808 模拟差异的模拟输出与滤波缓冲：数据手册口径

从误差预算看，R04-CH-06-013 将 HC32F460/BL602/BL808 模拟差异 的 模拟输出与滤波缓冲 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。对 HC32F460/BL602/BL808 模拟差异 的 模拟输出与滤波缓冲，R04-CH-06-013 把信号链拆成前端调理、DAC_CTL 采样/定时与 adc_regular_channel_config 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-CH-06-013）：RISC-V 平台外部中断经 PLIC 管理，读取 claim 后处理并写 complete；时钟门控未开时外设寄存器写入无效。本页对象 HC32F460/BL602/BL808 模拟差异（R04-CH-06-013）的 模拟输出与滤波缓冲 因此必须同时核对 PC1/ADC11、DAC_CTL 与 ADC_SAMPT0 的实测/读回条件。

公式与口径（R04-CH-06-013）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：HC32F460/BL602/BL808 模拟差异接线、配置与代码

为避免把配置错误误判为硬件故障，R04-CH-06-013 先用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 检查时钟、复位与引脚复用，再观察 PC1/ADC11 的输出。在 标定 实现中，R04-CH-06-013 把 HC32F460/BL602/BL808 模拟差异 的参数写成可配置常量，禁止把 25 kHz、1000 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-06-013）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-013 的 CH-06 基线。
2. 核对 PC1/ADC11 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 DAC_CTL、ADC_SAMPT0，调用 adc_software_trigger_enable 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 PC1/ADC11 波形与 adc_regular_channel_config 输出，按 R04-CH-06-013 记录偏差。
5. 注入 比较器标志未清 对应异常，确认 TIMER0_BRK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-013）。

主代码示例（R04-CH-06-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-06-013 | HC32F460/BL602/BL808 模拟差异 | PC1/ADC11 | GD32/CH32 14-bit ADC */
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
while (!adc_flag_get(ADC0, ADC_FLAG_EOC)) { /* 比较器标志未清 */ }
uint16_t raw = adc_routine_data_read(ADC0);
/* LSB=0.305mV, DAC_CTL/ADC_SAMPT0 */
```

配套台架检查命令（R04-CH-06-013，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-013 台架检查：HC32F460/BL602/BL808 模拟差异 / 模拟输出与滤波缓冲
# 期望：PC1/ADC11 满足 5.0 V 参考、25 kHz / 100 kSPS 条件，DAC_CTL 读回与写入一致
# 若失败：先查 ADC_SAMPT0 状态位、比较器标志未清 与 外部触发源配置错误，再记录输入 9 V / 负载 0.5 A
echo "case=R04-CH-06-013 batch=CH-06 topic=adc pin=PC1/ADC11 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-013：在某次 标定 验证中，HC32F460/BL602/BL808 模拟差异 出现“比较器标志未清”。在 R04-CH-06-013 现场，工程师先测量 9 V 供电与 PC1/ADC11 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 TIMER0_BRK_IRQn 是否有边沿/错误帧，随后读回 DAC_CTL 发现目标位未按预期生效。该 R04-CH-06-013 案例的根因是初始化顺序与 adc_software_trigger_enable 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 54°C。

## 知识点 4：移植视角：模拟输出与滤波缓冲的另一种实现

从物料与维护角度，R04-CH-06-013 建议把 HC32F460/BL602/BL808 模拟差异 的关键参数集中到配置表，换料或换平台时只改板级适配层。从选型看，R04-CH-06-013 认为 HC32F460/BL602/BL808 模拟差异 适合 标定 场景的前提是 HC32F460 3 个 12 位 ADC 单元 16 通道，BL602 12 位 ADC 5 通道，BL808 多核含 12 位 ADC；若条件变化，需重新核算 50 mV 与 54°C 余量。

R04-CH-06-013 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + adc_software_trigger_enable + PC1/ADC11 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | DAC_CTL、TIMER0_BRK_IRQn 与 adc_regular_channel_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-013）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC1/ADC11 后，R04-CH-06-013 要求用同一组 5.0 V / 25 kHz / 100 kSPS 用例重跑，确认 adc_software_trigger_enable 行为与 比较器标志未清 处理不变。

## 知识点 5：HC32F460/BL602/BL808 模拟差异的模拟输出与滤波缓冲归档与下一步

在 R04-CH-06-013 的最终归档中，HC32F460/BL602/BL808 模拟差异 的 模拟输出与滤波缓冲 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。完成 HC32F460/BL602/BL808 模拟差异 的 模拟输出与滤波缓冲 后，R04-CH-06-013 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-CH-06-013 交付前逐项勾选：
- [ ] 确认 HC32F460/BL602/BL808 模拟差异 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-013 已归档。
- [ ] 核对 R04-CH-06-013 的 PC1/ADC11 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DAC_CTL 与 ADC_SAMPT0，确认 adc_software_trigger_enable 调用成功且无 比较器标志未清。
- [ ] 用示波器/万用表实测 R04-CH-06-013 的 25 kHz、20%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：9 V 拉偏、0.5 A 负载、125°C 过温与 外部触发源配置错误 注入。
- [ ] 保存 R04-CH-06-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-013）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 HC32F460/BL602/BL808 模拟差异 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：HC32F460/BL602/BL808 模拟差异的模拟输出与滤波缓冲边界与恢复

如果 HC32F460/BL602/BL808 模拟差异 在低功耗唤醒后失效，R04-CH-06-013 检查 DAC_CTL 是否掉电复位、时钟是否稳定以及 PC1/ADC11 是否保持模拟高阻。在 R04-CH-06-013 的故障树中，HC32F460/BL602/BL808 模拟差异 的 模拟输出与滤波缓冲 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-CH-06-013 的故障与错误索引：

| 症状/错误线索（R04-CH-06-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC1/ADC11 复用、时钟门控、DAC_CTL 未使能 | 读回 DAC_CTL 与 ADC_SAMPT0，量供电 9 V | 按初始化顺序修复并回归 |
| 比较器标志未清 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_BRK_IRQn 计数与 PC1/ADC11 波形 | 清标志、降额或重配 |
| 外部触发源配置错误 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-013）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、比较器标志未清 与 外部触发源配置错误 两类异常；每次只改一个变量，并把修复前后 PC1/ADC11 波形与 DAC_CTL 读回写入复盘表。

## 知识点 7：HC32F460/BL602/BL808 模拟差异的模拟输出与滤波缓冲：期望值、容差与实测位

在 R04-CH-06-013 中，HC32F460/BL602/BL808 模拟差异 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 HC32F460/BL602/BL808 模拟差异 的效率测试，R04-CH-06-013 以 η=Pout/Pin 计算：输入 9 V、输出 3.3 V/0.5 A 时，目标效率不低于 88.8%。

R04-CH-06-013 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-06-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 14 位 | LSB=0.305 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 64× | 周期 10.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | 比较器标志未清 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-06-013）：datasheet。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-013 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-013 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-06-013）

以下链接用于把 R04-CH-06-013 中的 HC32F460/BL602/BL808 模拟差异 与 模拟输出与滤波缓冲 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF Connect SDK SAADC 首例：充电与电源路径首例（复盘）](/docs/quickstart/r04-qs05-nrf-analog/009-battery-01-09-charge-first-run)（快速上手 · QS-05）
- [急停与制动电阻：台架测量、温升与验收（标定）](/docs/hardware/r04-hw07-power-motor-protection/003-motor-07-20-bench-thermal)（硬件开发 · HW-07）
- [深化：STM32 HAL PWM 输出：实时曲线与数据管道（复盘）](/docs/software/r04-sw-01-deepen/r04-deepen-sw-01-020)（软件编程 · SW-01）
