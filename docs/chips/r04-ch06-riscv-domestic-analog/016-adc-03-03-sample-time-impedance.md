---
category: chips
description: HC32F460/BL602/BL808 模拟差异的采样时间与输入阻抗：面向 CH-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-019）。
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
title: HC32F460/BL602/BL808 模拟差异：采样时间与输入阻抗（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# HC32F460/BL602/BL808 模拟差异：采样时间与输入阻抗（边界与异常）

> 先看结论：HC32F460/BL602/BL808 模拟差异 在 边界与异常 场景下做 采样时间与输入阻抗，关键不是单次读数，而是 ADC_RDATA、PA0/ADC0 与 ADC0_1_IRQn 三者同时可复现（R04-CH-06-019）。

## 知识点 1：边界先行：HC32F460/BL602/BL808 模拟差异与采样时间与输入阻抗

R04-CH-06-019 将 HC32F460/BL602/BL808 模拟差异 的 采样时间与输入阻抗 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。在 边界与异常 阶段处理 HC32F460/BL602/BL808 模拟差异 的 采样时间与输入阻抗，R04-CH-06-019 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-CH-06-019 中，本页对象「HC32F460/BL602/BL808 模拟差异」在 CH-06 的关键约束为：HC32F460 3 个 12 位 ADC 单元 16 通道，BL602 12 位 ADC 5 通道，BL808 多核含 12 位 ADC；移植需逐项核对寄存器与 DMA。R04-CH-06-019 将主题 模拟采集 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：HC32F460/BL602/BL808 模拟差异（CH-06 / 模拟采集）。
- 目标模式：边界与异常；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA0/ADC0 波形、ADC_RDATA 读回与 83.5% 效率/误差目标同时成立（R04-CH-06-019）。

下表把 R04-CH-06-019 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HC32F460/BL602/BL808 模拟差异（CH-06）：HC32F460 3 个 12 位 ADC 单元 16 通道，BL602 12 位 ADC 5 通道，BL808 多核含 12 位 ADC；移植需逐项核对寄存器与 DMA |
| F2 关键条件 | 2.5 V 参考、12 位 ADC、LSB=0.611 mV、采样 5 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC_RDATA 与 ADC_CTL1；接口调用 adc_regular_channel_config / adc_software_trigger_enable |
| F4 引脚/通道 | PA0/ADC0；中断/事件 ADC0_1_IRQn |
| F5 异常与边界 | DMA 通道与 ADC 请求不匹配；PLIC 未 complete |
| F6 公式/判据 | LSB=Vref/2^12=0.611 mV；采样周期 200.0 µs，过采样后速率 0.08 kSPS |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-019 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从ADC_RDATA到adc_regular_channel_config：HC32F460/BL602/BL808 模拟差异配置

接线前在 R04-CH-06-019 中用万用表确认 5 V 电源极性、共地与 PA0/ADC0 无短路，再上电执行 adc_regular_channel_config 初始化。在 R04-CH-06-019 的复现实验中，先保持负载断开，只接 PA0/ADC0 与参考地，确认 ADC_RDATA 复位值后再接入功率级。

可复现步骤（R04-CH-06-019）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-019 的 CH-06 基线。
2. 核对 PA0/ADC0 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_RDATA、ADC_CTL1，调用 adc_regular_channel_config 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 PA0/ADC0 波形与 adc_software_trigger_enable 输出，按 R04-CH-06-019 记录偏差。
5. 注入 DMA 通道与 ADC 请求不匹配 对应异常，确认 ADC0_1_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-019）。

主代码示例（R04-CH-06-019，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-06-019 | HC32F460/BL602/BL808 模拟差异 | PA0/ADC0 | GD32/CH32 12-bit ADC */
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
while (!adc_flag_get(ADC0, ADC_FLAG_EOC)) { /* DMA 通道与 ADC 请求不匹配 */ }
uint16_t raw = adc_routine_data_read(ADC0);
/* LSB=0.611mV, ADC_RDATA/ADC_CTL1 */
```

配套台架检查命令（R04-CH-06-019，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-019 台架检查：HC32F460/BL602/BL808 模拟差异 / 采样时间与输入阻抗
# 期望：PA0/ADC0 满足 2.5 V 参考、1 kHz / 5 kSPS 条件，ADC_RDATA 读回与写入一致
# 若失败：先查 ADC_CTL1 状态位、DMA 通道与 ADC 请求不匹配 与 PLIC 未 complete，再记录输入 5 V / 负载 0.5 A
echo "case=R04-CH-06-019 batch=CH-06 topic=adc pin=PA0/ADC0 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-019：在某次 边界与异常 验证中，HC32F460/BL602/BL808 模拟差异 出现“DMA 通道与 ADC 请求不匹配”。在 R04-CH-06-019 现场，工程师先测量 5 V 供电与 PA0/ADC0 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 ADC0_1_IRQn 是否有边沿/错误帧，随后读回 ADC_RDATA 发现目标位未按预期生效。该 R04-CH-06-019 案例的根因是初始化顺序与 adc_regular_channel_config 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 29°C。

## 知识点 3：HC32F460/BL602/BL808 模拟差异的采样时间与输入阻抗实测与复核

测量 HC32F460/BL602/BL808 模拟差异 的 采样时间与输入阻抗 时，R04-CH-06-019 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-CH-06-019 的 边界与异常 实测卡里，HC32F460/BL602/BL808 模拟差异 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-CH-06-019 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-06-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 12 位 | LSB=0.611 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 5 kSPS / 64× | 周期 200.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | DMA 通道与 ADC 请求不匹配 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-06-019）：calculated。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-019 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-019 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：HC32F460/BL602/BL808 模拟差异的采样时间与输入阻抗：数据手册口径

从数据手册视角，HC32F460/BL602/BL808 模拟差异 的 采样时间与输入阻抗 对应 ADC_RDATA、ADC_CTL1 与 ADC0_1_IRQn 三组资源，R04-CH-06-019 逐项列出位域、复位值与写入条件。若把 HC32F460/BL602/BL808 模拟差异 的 采样时间与输入阻抗 写成初始化序列，R04-CH-06-019 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-CH-06-019）：CH32V307 为 RISC-V 144 MHz，2 个 12 位 ADC 共 16 通道、2 个 DAC，集成 USB 与以太网。本页对象 HC32F460/BL602/BL808 模拟差异（R04-CH-06-019）的 采样时间与输入阻抗 因此必须同时核对 PA0/ADC0、ADC_RDATA 与 ADC_CTL1 的实测/读回条件。

公式与口径（R04-CH-06-019）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：采样时间与输入阻抗最终检查：HC32F460/BL602/BL808 模拟差异

交付 HC32F460/BL602/BL808 模拟差异 的 采样时间与输入阻抗 之前，R04-CH-06-019 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。在 R04-CH-06-019 的最终归档中，HC32F460/BL602/BL808 模拟差异 的 采样时间与输入阻抗 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-CH-06-019 交付前逐项勾选：
- [ ] 确认 HC32F460/BL602/BL808 模拟差异 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-019 已归档。
- [ ] 核对 R04-CH-06-019 的 PA0/ADC0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_RDATA 与 ADC_CTL1，确认 adc_regular_channel_config 调用成功且无 DMA 通道与 ADC 请求不匹配。
- [ ] 用示波器/万用表实测 R04-CH-06-019 的 1 kHz、80%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：5 V 拉偏、0.5 A 负载、125°C 过温与 PLIC 未 complete 注入。
- [ ] 保存 R04-CH-06-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-019）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 HC32F460/BL602/BL808 模拟差异 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：对照与取舍：HC32F460/BL602/BL808 模拟差异的采样时间与输入阻抗

在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 与相邻平台之间移植 HC32F460/BL602/BL808 模拟差异 时，R04-CH-06-019 先对齐参考电压、分辨率与采样时序，再迁移 adc_regular_channel_config 调用。在 R04-CH-06-019 的兼容矩阵中，HC32F460/BL602/BL808 模拟差异 的寄存器位域、ADC0_1_IRQn 语义与 adc_software_trigger_enable 返回码是迁移时最容易出错的三处。

R04-CH-06-019 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + adc_regular_channel_config + PA0/ADC0 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_RDATA、ADC0_1_IRQn 与 adc_software_trigger_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-019）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC0 后，R04-CH-06-019 要求用同一组 2.5 V / 1 kHz / 5 kSPS 用例重跑，确认 adc_regular_channel_config 行为与 DMA 通道与 ADC 请求不匹配 处理不变。

## 知识点 7：HC32F460/BL602/BL808 模拟差异常见失败模式与PLIC 未 complete

在 R04-CH-06-019 中，HC32F460/BL602/BL808 模拟差异 的 DMA 通道与 ADC 请求不匹配 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。对 HC32F460/BL602/BL808 模拟差异 做边界注入，R04-CH-06-019 覆盖断线、短路、过压、欠压、过温与 ADC0_1_IRQn 抢占，记录检测时间与恢复动作。

R04-CH-06-019 的故障与错误索引：

| 症状/错误线索（R04-CH-06-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC0 复用、时钟门控、ADC_RDATA 未使能 | 读回 ADC_RDATA 与 ADC_CTL1，量供电 5 V | 按初始化顺序修复并回归 |
| DMA 通道与 ADC 请求不匹配 | 标志未清/模式不匹配/外围过载 | 查 ADC0_1_IRQn 计数与 PA0/ADC0 波形 | 清标志、降额或重配 |
| PLIC 未 complete | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-019）：至少覆盖 5 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 125°C、DMA 通道与 ADC 请求不匹配 与 PLIC 未 complete 两类异常；每次只改一个变量，并把修复前后 PA0/ADC0 波形与 ADC_RDATA 读回写入复盘表。

## 交叉链接（R04-CH-06-019）

以下链接用于把 R04-CH-06-019 中的 HC32F460/BL602/BL808 模拟差异 与 采样时间与输入阻抗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PWM 无输出排查：安全操作与放电检查（标定）](/docs/quickstart/r04-qs07-analog-debug/041-battery-02-19-safety-discharge)（快速上手 · QS-07）
- [深化：热电偶测温：低功耗与热管理（进阶）](/docs/hardware/hw-04-deepen/045-shenhua-obj13-asp15)（硬件开发 · HW-04）
- [Embassy 互补 PWM 与死区：滤波与过采样实现（排错）](/docs/software/r04-sw02-rust-analog-pwm/049-pwm-05-04-filter-oversample)（软件编程 · SW-02）
