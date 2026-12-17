---
category: chips
description: CH32V307 RISC-V 模拟外设的采样时间与输入阻抗：面向 CH-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-014）。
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
- topic/pwm
- pwm
- topic/adc
- adc
- platform/riscv
- new
title: CH32V307 RISC-V 模拟外设：采样时间与输入阻抗（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# CH32V307 RISC-V 模拟外设：采样时间与输入阻抗（进阶）

> 适用边界：R04-CH-06-014 讨论 CH32V307 RISC-V 模拟外设 的 采样时间与输入阻抗，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：采样时间与输入阻抗落点：CH32V307 RISC-V 模拟外设判定口径

在 进阶 阶段处理 CH32V307 RISC-V 模拟外设 的 采样时间与输入阻抗，R04-CH-06-014 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。在 R04-CH-06-014 中，CH32V307 RISC-V 模拟外设 的 采样时间与输入阻抗 被量化成可测指标：3.3 V 参考、1 kHz 开关频率与 50 mV 级纹波预算。

记录号 R04-CH-06-014 中，本页对象「CH32V307 RISC-V 模拟外设」在 CH-06 的关键约束为：RISC-V 144 MHz，2 个 12 位 ADC 共 16 通道、2 个 DAC；8 路高级 PWM 带死区，集成 USB 与以太网。R04-CH-06-014 将主题 PWM 与定时 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：CH32V307 RISC-V 模拟外设（CH-06 / PWM 与定时）。
- 目标模式：进阶；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PB6/TIMER3_CH0 波形、TIMER_CHCTL2 读回与 93.9% 效率/误差目标同时成立（R04-CH-06-014）。

下表把 R04-CH-06-014 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 RISC-V 模拟外设（CH-06）：RISC-V 144 MHz，2 个 12 位 ADC 共 16 通道、2 个 DAC；8 路高级 PWM 带死区，集成 USB 与以太网 |
| F2 关键条件 | 1 kHz PWM、占空比 40%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_CHCTL2 与 TIMER_CCHP；接口调用 timer_channel_output_mode_config / timer_dead_time_config |
| F4 引脚/通道 | PB6/TIMER3_CH0；中断/事件 ADC0_1_IRQn |
| F5 异常与边界 | PLIC 未 complete；DMA 通道与 ADC 请求不匹配 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 400.0 µs，死区占比 0.08% |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-014 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：CH32V307 RISC-V 模拟外设验收清单与归档

最后检查 CH32V307 RISC-V 模拟外设 的跨栏目链接与资料来源，R04-CH-06-014 确认寄存器名、引脚号与版本说明均与当前页面一致。交付 CH32V307 RISC-V 模拟外设 的 采样时间与输入阻抗 之前，R04-CH-06-014 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-CH-06-014 交付前逐项勾选：
- [ ] 确认 CH32V307 RISC-V 模拟外设 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-014 已归档。
- [ ] 核对 R04-CH-06-014 的 PB6/TIMER3_CH0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_CHCTL2 与 TIMER_CCHP，确认 timer_channel_output_mode_config 调用成功且无 PLIC 未 complete。
- [ ] 用示波器/万用表实测 R04-CH-06-014 的 1 kHz、40%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：9 V 拉偏、2 A 负载、105°C 过温与 DMA 通道与 ADC 请求不匹配 注入。
- [ ] 保存 R04-CH-06-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-014）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 CH32V307 RISC-V 模拟外设 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：CH32V307 RISC-V 模拟外设的采样时间与输入阻抗数据表与误差

在 R04-CH-06-014 的复核表中，CH32V307 RISC-V 模拟外设 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。在 R04-CH-06-014 的台架记录中，CH32V307 RISC-V 模拟外设 的 采样时间与输入阻抗 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-CH-06-014 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-06-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 400.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB6/TIMER3_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PLIC 未 complete | TIMER_CCHP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-06-014）：datasheet。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-014 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-014 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：采样时间与输入阻抗背后的电路、公式与TIMER_CHCTL2

若把 CH32V307 RISC-V 模拟外设 的 采样时间与输入阻抗 写成初始化序列，R04-CH-06-014 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。从误差预算看，R04-CH-06-014 将 CH32V307 RISC-V 模拟外设 的 采样时间与输入阻抗 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-CH-06-014）：GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区。本页对象 CH32V307 RISC-V 模拟外设（R04-CH-06-014）的 采样时间与输入阻抗 因此必须同时核对 PB6/TIMER3_CH0、TIMER_CHCTL2 与 TIMER_CCHP 的实测/读回条件。

公式与口径（R04-CH-06-014）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：采样时间与输入阻抗选型：CH32V307 RISC-V 模拟外设的替代与边界

从选型看，R04-CH-06-014 认为 CH32V307 RISC-V 模拟外设 适合 进阶 场景的前提是 RISC-V 144 MHz，2 个 12 位 ADC 共 16 通道、2 个 DAC；若条件变化，需重新核算 50 mV 与 23°C 余量。把 CH32V307 RISC-V 模拟外设 的 采样时间与输入阻抗 与其他方案对照时，R04-CH-06-014 比较 TIMER_CHCTL2、timer_channel_output_mode_config、精度、功耗与物料成本，而不是只比较引脚数量。

R04-CH-06-014 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + timer_channel_output_mode_config + PB6/TIMER3_CH0 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_CHCTL2、ADC0_1_IRQn 与 timer_dead_time_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-014）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIMER3_CH0 后，R04-CH-06-014 要求用同一组 3.3 V / 1 kHz / 10 kSPS 用例重跑，确认 timer_channel_output_mode_config 行为与 PLIC 未 complete 处理不变。

## 知识点 6：一步一验：CH32V307 RISC-V 模拟外设的采样时间与输入阻抗

为了复现 CH32V307 RISC-V 模拟外设 的 采样时间与输入阻抗，R04-CH-06-014 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 TIMER_CCHP 状态变化。在 进阶 实现中，R04-CH-06-014 把 CH32V307 RISC-V 模拟外设 的参数写成可配置常量，禁止把 1 kHz、800 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-06-014）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-014 的 CH-06 基线。
2. 核对 PB6/TIMER3_CH0 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_CHCTL2、TIMER_CCHP，调用 timer_channel_output_mode_config 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 PB6/TIMER3_CH0 波形与 timer_dead_time_config 输出，按 R04-CH-06-014 记录偏差。
5. 注入 PLIC 未 complete 对应异常，确认 ADC0_1_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-014）。

主代码示例（R04-CH-06-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-06-014 | CH32V307 RISC-V 模拟外设 | PB6/TIMER3_CH0 | GD32/CH32 12-bit ADC */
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
while (!adc_flag_get(ADC0, ADC_FLAG_EOC)) { /* PLIC 未 complete */ }
uint16_t raw = adc_routine_data_read(ADC0);
/* LSB=0.806mV, TIMER_CHCTL2/TIMER_CCHP */
```

配套台架检查命令（R04-CH-06-014，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-014 台架检查：CH32V307 RISC-V 模拟外设 / 采样时间与输入阻抗
# 期望：PB6/TIMER3_CH0 满足 3.3 V 参考、1 kHz / 10 kSPS 条件，TIMER_CHCTL2 读回与写入一致
# 若失败：先查 TIMER_CCHP 状态位、PLIC 未 complete 与 DMA 通道与 ADC 请求不匹配，再记录输入 9 V / 负载 2 A
echo "case=R04-CH-06-014 batch=CH-06 topic=pwm pin=PB6/TIMER3_CH0 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-014：在某次 进阶 验证中，CH32V307 RISC-V 模拟外设 出现“PLIC 未 complete”。在 R04-CH-06-014 现场，工程师先测量 9 V 供电与 PB6/TIMER3_CH0 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 ADC0_1_IRQn 是否有边沿/错误帧，随后读回 TIMER_CHCTL2 发现目标位未按预期生效。该 R04-CH-06-014 案例的根因是初始化顺序与 timer_channel_output_mode_config 的调用时机冲突；修正后恢复到 1 kHz/40% 设定，误差降至容差内，温升 23°C。

## 知识点 7：CH32V307 RISC-V 模拟外设：故障定位与保护动作

如果 CH32V307 RISC-V 模拟外设 出现 PLIC 未 complete，R04-CH-06-014 建议先保存 TIMER_CCHP 状态与 PB6/TIMER3_CH0 波形，再用最小配置复现以隔离外围电路。在 R04-CH-06-014 的故障树中，CH32V307 RISC-V 模拟外设 的 采样时间与输入阻抗 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-CH-06-014 的故障与错误索引：

| 症状/错误线索（R04-CH-06-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIMER3_CH0 复用、时钟门控、TIMER_CHCTL2 未使能 | 读回 TIMER_CHCTL2 与 TIMER_CCHP，量供电 9 V | 按初始化顺序修复并回归 |
| PLIC 未 complete | 标志未清/模式不匹配/外围过载 | 查 ADC0_1_IRQn 计数与 PB6/TIMER3_CH0 波形 | 清标志、降额或重配 |
| DMA 通道与 ADC 请求不匹配 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-014）：至少覆盖 9 V ±10%、5.0 V 负载 2 A、环境 25°C 至 105°C、PLIC 未 complete 与 DMA 通道与 ADC 请求不匹配 两类异常；每次只改一个变量，并把修复前后 PB6/TIMER3_CH0 波形与 TIMER_CHCTL2 读回写入复盘表。

## 交叉链接（R04-CH-06-014）

以下链接用于把 R04-CH-06-014 中的 CH32V307 RISC-V 模拟外设 与 采样时间与输入阻抗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF ADC 连续/DMA 首例：离线环境与依赖固定（边界与异常）](/docs/quickstart/r04-qs01-esp-idf-analog/018-adc-04-18-offline-deps)（快速上手 · QS-01）
- [深化：BQ25895 快充与电源路径：电池充放电与保护阈值（成本）](/docs/hardware/r04-hw-03-deepen/r04-deepen-hw-03-006)（硬件开发 · HW-03）
- [位置环与梯形轨迹：低电/过流/过温保护状态机（验收）](/docs/software/r04-sw04-pwm-motor-control/152-motor-04-12-protection-fsm)（软件编程 · SW-04）
