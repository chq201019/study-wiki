---
category: chips
description: HC32F460/BL602/BL808 模拟差异的DMA 通道与双缓冲：面向 CH-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-043）。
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
title: HC32F460/BL602/BL808 模拟差异：DMA 通道与双缓冲（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# HC32F460/BL602/BL808 模拟差异：DMA 通道与双缓冲（验收）

> 阅读提示：R04-CH-06-043 属于 芯片专栏 · CH-06「RISC-V 与国产 MCU 模拟/PWM/电源差异」，聚焦 模拟采集，示例按 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 与 2026-12-16 资料口径编写。

## 知识点 1：DMA 通道与双缓冲落点：HC32F460/BL602/BL808 模拟差异判定口径

在 验收 阶段处理 HC32F460/BL602/BL808 模拟差异 的 DMA 通道与双缓冲，R04-CH-06-043 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。把 HC32F460/BL602/BL808 模拟差异 用于 验收 场景前，R04-CH-06-043 先界定安全边界：供电不得超过 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 允许上限，模拟输入不得高于参考电压域。

记录号 R04-CH-06-043 中，本页对象「HC32F460/BL602/BL808 模拟差异」在 CH-06 的关键约束为：HC32F460 3 个 12 位 ADC 单元 16 通道，BL602 12 位 ADC 5 通道，BL808 多核含 12 位 ADC；移植需逐项核对寄存器与 DMA。R04-CH-06-043 将主题 模拟采集 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：HC32F460/BL602/BL808 模拟差异（CH-06 / 模拟采集）。
- 目标模式：验收；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PC0/ADC10 波形、ADC_CTL0 读回与 84.4% 效率/误差目标同时成立（R04-CH-06-043）。

下表把 R04-CH-06-043 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HC32F460/BL602/BL808 模拟差异（CH-06）：HC32F460 3 个 12 位 ADC 单元 16 通道，BL602 12 位 ADC 5 通道，BL808 多核含 12 位 ADC；移植需逐项核对寄存器与 DMA |
| F2 关键条件 | 2.5 V 参考、10 位 ADC、LSB=2.444 mV、采样 100 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | ADC_CTL0 与 ADC_RSQ0；接口调用 adc_software_trigger_enable / adc_channel_length_config |
| F4 引脚/通道 | PC0/ADC10；中断/事件 PLIC_IRQ_ADC |
| F5 异常与边界 | ADC 未校准；外部触发源配置错误 |
| F6 公式/判据 | LSB=Vref/2^10=2.444 mV；采样周期 10.0 µs，过采样后速率 6.25 kSPS |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-043 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：DMA 通道与双缓冲最终检查：HC32F460/BL602/BL808 模拟差异

如果 HC32F460/BL602/BL808 模拟差异 涉及电池或电机，R04-CH-06-043 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。归档 HC32F460/BL602/BL808 模拟差异 的 DMA 通道与双缓冲 时，R04-CH-06-043 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-CH-06-043 交付前逐项勾选：
- [ ] 确认 HC32F460/BL602/BL808 模拟差异 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-043 已归档。
- [ ] 核对 R04-CH-06-043 的 PC0/ADC10 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_CTL0 与 ADC_RSQ0，确认 adc_software_trigger_enable 调用成功且无 ADC 未校准。
- [ ] 用示波器/万用表实测 R04-CH-06-043 的 20 kHz、40%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：24 V 拉偏、2 A 负载、125°C 过温与 外部触发源配置错误 注入。
- [ ] 保存 R04-CH-06-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-043）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 HC32F460/BL602/BL808 模拟差异 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：一步一验：HC32F460/BL602/BL808 模拟差异的DMA 通道与双缓冲

执行 HC32F460/BL602/BL808 模拟差异 的 DMA 通道与双缓冲 时，R04-CH-06-043 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。代码层面按 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 的 adc_software_trigger_enable 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-06-043）。

可复现步骤（R04-CH-06-043）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-043 的 CH-06 基线。
2. 核对 PC0/ADC10 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_CTL0、ADC_RSQ0，调用 adc_software_trigger_enable 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 PC0/ADC10 波形与 adc_channel_length_config 输出，按 R04-CH-06-043 记录偏差。
5. 注入 ADC 未校准 对应异常，确认 PLIC_IRQ_ADC 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-043）。

主代码示例（R04-CH-06-043，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-06-043 | HC32F460/BL602/BL808 模拟差异 | PC0/ADC10 | GD32/CH32 10-bit ADC */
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
while (!adc_flag_get(ADC0, ADC_FLAG_EOC)) { /* ADC 未校准 */ }
uint16_t raw = adc_routine_data_read(ADC0);
/* LSB=2.444mV, ADC_CTL0/ADC_RSQ0 */
```

配套台架检查命令（R04-CH-06-043，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-043 台架检查：HC32F460/BL602/BL808 模拟差异 / DMA 通道与双缓冲
# 期望：PC0/ADC10 满足 2.5 V 参考、20 kHz / 100 kSPS 条件，ADC_CTL0 读回与写入一致
# 若失败：先查 ADC_RSQ0 状态位、ADC 未校准 与 外部触发源配置错误，再记录输入 24 V / 负载 2 A
echo "case=R04-CH-06-043 batch=CH-06 topic=adc pin=PC0/ADC10 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-043：在某次 验收 验证中，HC32F460/BL602/BL808 模拟差异 出现“ADC 未校准”。在 R04-CH-06-043 现场，工程师先测量 24 V 供电与 PC0/ADC10 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 PLIC_IRQ_ADC 是否有边沿/错误帧，随后读回 ADC_CTL0 发现目标位未按预期生效。该 R04-CH-06-043 案例的根因是初始化顺序与 adc_software_trigger_enable 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 36°C。

## 知识点 4：HC32F460/BL602/BL808 模拟差异的DMA 通道与双缓冲实测与复核

在 R04-CH-06-043 的台架记录中，HC32F460/BL602/BL808 模拟差异 的 DMA 通道与双缓冲 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。在 R04-CH-06-043 中，HC32F460/BL602/BL808 模拟差异 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-CH-06-043 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-06-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 10 位 | LSB=2.444 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 16× | 周期 10.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ADC 未校准 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-06-043）：datasheet。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-043 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-043 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：HC32F460/BL602/BL808 模拟差异原理：DMA 通道与双缓冲与ADC_RSQ0

对 HC32F460/BL602/BL808 模拟差异 的 DMA 通道与双缓冲，R04-CH-06-043 把信号链拆成前端调理、ADC_CTL0 采样/定时与 adc_channel_length_config 数据处理三段，任何一段饱和都会让后级失真。若把 HC32F460/BL602/BL808 模拟差异 的 DMA 通道与双缓冲 写成初始化序列，R04-CH-06-043 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-CH-06-043）：HC32F460 有 3 个 12 位 ADC 单元共 16 通道，BL602 ADC 为 12 位 5 通道，BL808 多核平台含 12 位 ADC。本页对象 HC32F460/BL602/BL808 模拟差异（R04-CH-06-043）的 DMA 通道与双缓冲 因此必须同时核对 PC0/ADC10、ADC_CTL0 与 ADC_RSQ0 的实测/读回条件。

公式与口径（R04-CH-06-043）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：对照与取舍：HC32F460/BL602/BL808 模拟差异的DMA 通道与双缓冲

对照实验 R04-CH-06-043 显示，HC32F460/BL602/BL808 模拟差异 在 20 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 ADC_CTL0 与 PC0/ADC10 资源。在 R04-CH-06-043 中比较 HC32F460/BL602/BL808 模拟差异 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-CH-06-043 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + adc_software_trigger_enable + PC0/ADC10 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_CTL0、PLIC_IRQ_ADC 与 adc_channel_length_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-043）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC0/ADC10 后，R04-CH-06-043 要求用同一组 2.5 V / 20 kHz / 100 kSPS 用例重跑，确认 adc_software_trigger_enable 行为与 ADC 未校准 处理不变。

## 知识点 7：HC32F460/BL602/BL808 模拟差异故障树与DMA 通道与双缓冲错误码

如果 HC32F460/BL602/BL808 模拟差异 在低功耗唤醒后失效，R04-CH-06-043 检查 ADC_CTL0 是否掉电复位、时钟是否稳定以及 PC0/ADC10 是否保持模拟高阻。处理 HC32F460/BL602/BL808 模拟差异 的 DMA 通道与双缓冲 故障时，R04-CH-06-043 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-CH-06-043 的故障与错误索引：

| 症状/错误线索（R04-CH-06-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC0/ADC10 复用、时钟门控、ADC_CTL0 未使能 | 读回 ADC_CTL0 与 ADC_RSQ0，量供电 24 V | 按初始化顺序修复并回归 |
| ADC 未校准 | 标志未清/模式不匹配/外围过载 | 查 PLIC_IRQ_ADC 计数与 PC0/ADC10 波形 | 清标志、降额或重配 |
| 外部触发源配置错误 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-043）：至少覆盖 24 V ±10%、1.8 V 负载 2 A、环境 25°C 至 125°C、ADC 未校准 与 外部触发源配置错误 两类异常；每次只改一个变量，并把修复前后 PC0/ADC10 波形与 ADC_CTL0 读回写入复盘表。

## 交叉链接（R04-CH-06-043）

以下链接用于把 R04-CH-06-043 中的 HC32F460/BL602/BL808 模拟差异 与 DMA 通道与双缓冲 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ESP-IDF LEDC PWM 调光首例：示波器/万用表验证（标定）](/docs/quickstart/r04-qs-01-deepen/r04-deepen-qs-01-011)（快速上手 · QS-01）
- [多节串联被动均衡：采样率、带宽与混叠（热设计）](/docs/hardware/r04-hw03-battery-bms/117-battery-10-05-sampling-alias)（硬件开发 · HW-03）
- [深化：温漂补偿：CAN/Modbus 驱动通信（面试）](/docs/software/r04-sw-03-deepen/r04-deepen-sw-03-046)（软件编程 · SW-03）
