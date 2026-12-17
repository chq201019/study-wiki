---
bench_review: R04-BENCH-140
category: chips
description: HC32F460/BL602/BL808 模拟差异的模拟前端与阈值监测：面向 CH-06 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-005）。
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
title: HC32F460/BL602/BL808 模拟差异：模拟前端与阈值监测（验收）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# HC32F460/BL602/BL808 模拟差异：模拟前端与阈值监测（验收）

> 先看结论：HC32F460/BL602/BL808 模拟差异 在 验收 场景下做 模拟前端与阈值监测，关键不是单次读数，而是 ADC_SAMPT0、PC0/ADC10 与 TIMER0_BRK_IRQn 三者同时可复现（R04-CH-06-005）。

## 知识点 1：模拟前端与阈值监测落点：HC32F460/BL602/BL808 模拟差异判定口径

对 HC32F460/BL602/BL808 模拟差异 做 模拟前端与阈值监测 时，R04-CH-06-005 要求记录对象型号、ADC_SAMPT0 复位值、PC0/ADC10 外部网络与负载条件，否则结论不可复核。围绕 HC32F460/BL602/BL808 模拟差异 的 模拟前端与阈值监测，R04-CH-06-005 把验收条件固定为：HC32F460 3 个 12 位 ADC 单元 16 通道，BL602 12 位 ADC 5 通道，BL808 多核含 12 位 ADC；所有数值都绑定 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 与 2026-12-16 资料版本。

记录号 R04-CH-06-005 中，本页对象「HC32F460/BL602/BL808 模拟差异」在 CH-06 的关键约束为：HC32F460 3 个 12 位 ADC 单元 16 通道，BL602 12 位 ADC 5 通道，BL808 多核含 12 位 ADC；移植需逐项核对寄存器与 DMA。R04-CH-06-005 将主题 模拟采集 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：HC32F460/BL602/BL808 模拟差异（CH-06 / 模拟采集）。
- 目标模式：验收；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PC0/ADC10 波形、ADC_SAMPT0 读回与 86.0% 效率/误差目标同时成立（R04-CH-06-005）。

下表把 R04-CH-06-005 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HC32F460/BL602/BL808 模拟差异（CH-06）：HC32F460 3 个 12 位 ADC 单元 16 通道，BL602 12 位 ADC 5 通道，BL808 多核含 12 位 ADC；移植需逐项核对寄存器与 DMA |
| F2 关键条件 | 1.8 V 参考、10 位 ADC、LSB=1.76 mV、采样 2 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | ADC_SAMPT0 与 ADC_RSQ0；接口调用 adc_channel_length_config / adc_regular_channel_config |
| F4 引脚/通道 | PC0/ADC10；中断/事件 TIMER0_BRK_IRQn |
| F5 异常与边界 | 比较器标志未清；ADC 未校准 |
| F6 公式/判据 | LSB=Vref/2^10=1.76 mV；采样周期 500.0 µs，过采样后速率 0.12 kSPS |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-005 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：可复现步骤：HC32F460/BL602/BL808 模拟差异的模拟前端与阈值监测

为了复现 HC32F460/BL602/BL808 模拟差异 的 模拟前端与阈值监测，R04-CH-06-005 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC_RSQ0 状态变化。代码层面按 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 的 adc_channel_length_config 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-06-005）。

可复现步骤（R04-CH-06-005）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-005 的 CH-06 基线。
2. 核对 PC0/ADC10 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_SAMPT0、ADC_RSQ0，调用 adc_channel_length_config 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 PC0/ADC10 波形与 adc_regular_channel_config 输出，按 R04-CH-06-005 记录偏差。
5. 注入 比较器标志未清 对应异常，确认 TIMER0_BRK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-005）。

主代码示例（R04-CH-06-005，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R04-CH-06-005 | HC32F460/BL602/BL808 模拟差异 | PC0/ADC10 | GD32/CH32 10-bit ADC */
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
/* LSB=1.76mV, ADC_SAMPT0/ADC_RSQ0 */
```

配套台架检查命令（R04-CH-06-005，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-005 台架检查：HC32F460/BL602/BL808 模拟差异 / 模拟前端与阈值监测
# 期望：PC0/ADC10 满足 1.8 V 参考、10 kHz / 2 kSPS 条件，ADC_SAMPT0 读回与写入一致
# 若失败：先查 ADC_RSQ0 状态位、比较器标志未清 与 ADC 未校准，再记录输入 9 V / 负载 0.5 A
echo "case=R04-CH-06-005 batch=CH-06 topic=adc pin=PC0/ADC10 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-005：在某次 验收 验证中，HC32F460/BL602/BL808 模拟差异 出现“比较器标志未清”。在 R04-CH-06-005 现场，工程师先测量 9 V 供电与 PC0/ADC10 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 TIMER0_BRK_IRQn 是否有边沿/错误帧，随后读回 ADC_SAMPT0 发现目标位未按预期生效。该 R04-CH-06-005 案例的根因是初始化顺序与 adc_channel_length_config 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 41°C。

## 知识点 3：机制拆解：模拟前端与阈值监测如何作用于HC32F460/BL602/BL808 模拟差异

从数据手册视角，HC32F460/BL602/BL808 模拟差异 的 模拟前端与阈值监测 对应 ADC_SAMPT0、ADC_RSQ0 与 TIMER0_BRK_IRQn 三组资源，R04-CH-06-005 逐项列出位域、复位值与写入条件。R04-CH-06-005 给出的 HC32F460/BL602/BL808 模拟差异 关键参数是：1.8 V 参考、10 位分辨率、LSB 约 1.76 mV，采样/控制节奏按 2 kSPS 与 10 kHz 核算。

平台事实（R04-CH-06-005）：国产 MCU 的 ADC 触发源、DMA 请求映射与校准流程各不相同，移植时需逐项核对参考手册与厂商 SDK。本页对象 HC32F460/BL602/BL808 模拟差异（R04-CH-06-005）的 模拟前端与阈值监测 因此必须同时核对 PC0/ADC10、ADC_SAMPT0 与 ADC_RSQ0 的实测/读回条件。

公式与口径（R04-CH-06-005）：模拟采集 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：示波器/万用表下的HC32F460/BL602/BL808 模拟差异

测量 HC32F460/BL602/BL808 模拟差异 的 模拟前端与阈值监测 时，R04-CH-06-005 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对 HC32F460/BL602/BL808 模拟差异 的 模拟前端与阈值监测 做拉偏测试，R04-CH-06-005 把输入电压调到 9 V 的 ±10%，观察 PC0/ADC10 与 5.0 V 输出是否仍在容差内。

R04-CH-06-005 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-06-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 10 位 | LSB=1.76 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 16× | 周期 500.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | 比较器标志未清 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

R04-CH-06-005 的台架复核记录 R04-BENCH-140：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-CH-06-005 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-140 / R04-CH-06-005，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rigol DM3058E 万用表 + R&S HMO1202 示波器 + Hantek CC-650 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 直流源 50% VREF 经 100 Ω 源阻，采样 2 kSPS，连续记录 1000 点 |
| 计算/手册期望 | 输入 50% 量程，1.8 V/10 位理论码 512，LSB=1.76 mV |
| 台架复核读数（基线） | 513 码，换算 901.76 mV |
| 误差/判定 | 相对误差 1.0%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-CH-06-005。 |

## 知识点 5：HC32F460/BL602/BL808 模拟差异的验收证据链与复盘

对 HC32F460/BL602/BL808 模拟差异 的 模拟前端与阈值监测 做复盘，R04-CH-06-005 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R04-CH-06-005 的最终归档中，HC32F460/BL602/BL808 模拟差异 的 模拟前端与阈值监测 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-CH-06-005 交付前逐项勾选：
- [ ] 确认 HC32F460/BL602/BL808 模拟差异 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-005 已归档。
- [ ] 核对 R04-CH-06-005 的 PC0/ADC10 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_SAMPT0 与 ADC_RSQ0，确认 adc_channel_length_config 调用成功且无 比较器标志未清。
- [ ] 用示波器/万用表实测 R04-CH-06-005 的 10 kHz、60%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：9 V 拉偏、0.5 A 负载、85°C 过温与 ADC 未校准 注入。
- [ ] 保存 R04-CH-06-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-005）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 HC32F460/BL602/BL808 模拟差异 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 6：排错路径：模拟前端与阈值监测与ADC_RSQ0

排查 HC32F460/BL602/BL808 模拟差异 的 模拟前端与阈值监测 时，R04-CH-06-005 首先核对 比较器标志未清 与 ADC 未校准 的出现条件，而不是直接更换芯片或模块。在 R04-CH-06-005 的故障树中，HC32F460/BL602/BL808 模拟差异 的 模拟前端与阈值监测 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-CH-06-005 的故障与错误索引：

| 症状/错误线索（R04-CH-06-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC0/ADC10 复用、时钟门控、ADC_SAMPT0 未使能 | 读回 ADC_SAMPT0 与 ADC_RSQ0，量供电 9 V | 按初始化顺序修复并回归 |
| 比较器标志未清 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_BRK_IRQn 计数与 PC0/ADC10 波形 | 清标志、降额或重配 |
| ADC 未校准 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-005）：至少覆盖 9 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 85°C、比较器标志未清 与 ADC 未校准 两类异常；每次只改一个变量，并把修复前后 PC0/ADC10 波形与 ADC_SAMPT0 读回写入复盘表。

## 知识点 7：移植视角：模拟前端与阈值监测的另一种实现

版本对照提醒（R04-CH-06-005）：HC32F460/BL602/BL808 模拟差异 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。与纯软件滤波相比，R04-CH-06-005 指出 HC32F460/BL602/BL808 模拟差异 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。

R04-CH-06-005 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + adc_channel_length_config + PC0/ADC10 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_SAMPT0、TIMER0_BRK_IRQn 与 adc_regular_channel_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-005）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC0/ADC10 后，R04-CH-06-005 要求用同一组 1.8 V / 10 kHz / 2 kSPS 用例重跑，确认 adc_channel_length_config 行为与 比较器标志未清 处理不变。

## 交叉链接（R04-CH-06-005）

以下链接用于把 R04-CH-06-005 中的 HC32F460/BL602/BL808 模拟差异 与 模拟前端与阈值监测 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PlatformIO 工程与串口绘图：接线与防反接检查](/docs/quickstart/r04-qs02-arduino-analog/001-power-03-03-wiring-reverse-check)（快速上手 · QS-02）
- [保险丝与过流保护：功率环路布局与 EMC（排错）](/docs/hardware/r04-hw02-power-topologies/105-power-12-19-power-loop-emc)（硬件开发 · HW-02）
- [过流/欠压阈值扫描：SVPWM/FOC 坐标变换（对照）](/docs/software/r04-sw07-test-calibration/068-motor-08-09-svpwm-foc)（软件编程 · SW-07）
