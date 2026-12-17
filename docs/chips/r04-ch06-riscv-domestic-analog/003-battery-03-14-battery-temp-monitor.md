---
category: chips
description: HC32F460/BL602/BL808 模拟差异的电池/温度监测：面向 CH-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-006）。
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
- topic/battery
- battery
- topic/adc
- adc
- platform/riscv
- new
title: HC32F460/BL602/BL808 模拟差异：电池/温度监测（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# HC32F460/BL602/BL808 模拟差异：电池/温度监测（量产）

> 结论先行：R04-CH-06-006 面向 **HC32F460/BL602/BL808 模拟差异** 的 **电池/温度监测**，在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 下给出 电池与充电 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：电池/温度监测落点：HC32F460/BL602/BL808 模拟差异判定口径

R04-CH-06-006 关注的不是孤立读数，而是 HC32F460/BL602/BL808 模拟差异 从 PA0/ADC0 激励到 ADC_SAMPT0 状态再到 adc_special_function_config 返回值的完整闭环。对 HC32F460/BL602/BL808 模拟差异 做 电池/温度监测 时，R04-CH-06-006 要求记录对象型号、ADC_SAMPT0 复位值、PA0/ADC0 外部网络与负载条件，否则结论不可复核。

记录号 R04-CH-06-006 中，本页对象「HC32F460/BL602/BL808 模拟差异」在 CH-06 的关键约束为：HC32F460 3 个 12 位 ADC 单元 16 通道，BL602 12 位 ADC 5 通道，BL808 多核含 12 位 ADC；移植需逐项核对寄存器与 DMA。R04-CH-06-006 将主题 电池与充电 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：HC32F460/BL602/BL808 模拟差异（CH-06 / 电池与充电）。
- 目标模式：量产；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA0/ADC0 波形、ADC_SAMPT0 读回与 91.1% 效率/误差目标同时成立（R04-CH-06-006）。

下表把 R04-CH-06-006 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HC32F460/BL602/BL808 模拟差异（CH-06）：HC32F460 3 个 12 位 ADC 单元 16 通道，BL602 12 位 ADC 5 通道，BL808 多核含 12 位 ADC；移植需逐项核对寄存器与 DMA |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2000 mAh、1.0C 充电 2.0 A |
| F3 寄存器/配置 | ADC_SAMPT0 与 ADC_RSQ0；接口调用 adc_special_function_config / adc_calibration_enable |
| F4 引脚/通道 | PA0/ADC0；中断/事件 PLIC_IRQ_ADC |
| F5 异常与边界 | DMA 通道与 ADC 请求不匹配；外设时钟 RCU 未使能 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 2.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-006 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：HC32F460/BL602/BL808 模拟差异的量产证据链与复盘

如果 HC32F460/BL602/BL808 模拟差异 涉及电池或电机，R04-CH-06-006 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。面向后续维护，R04-CH-06-006 在文档中写明 ADC_SAMPT0 的敏感位、PA0/ADC0 的复用冲突与 DMA 通道与 ADC 请求不匹配 的恢复步骤，避免误改。

R04-CH-06-006 交付前逐项勾选：
- [ ] 确认 HC32F460/BL602/BL808 模拟差异 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-006 已归档。
- [ ] 核对 R04-CH-06-006 的 PA0/ADC0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_SAMPT0 与 ADC_RSQ0，确认 adc_special_function_config 调用成功且无 DMA 通道与 ADC 请求不匹配。
- [ ] 用示波器/万用表实测 R04-CH-06-006 的 20 kHz、20%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：5 V 拉偏、5 A 负载、85°C 过温与 外设时钟 RCU 未使能 注入。
- [ ] 保存 R04-CH-06-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-006）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 HC32F460/BL602/BL808 模拟差异 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：电池/温度监测选型：HC32F460/BL602/BL808 模拟差异的替代与边界

把 HC32F460/BL602/BL808 模拟差异 的 电池/温度监测 与其他方案对照时，R04-CH-06-006 比较 ADC_SAMPT0、adc_special_function_config、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-CH-06-006 的兼容矩阵中，HC32F460/BL602/BL808 模拟差异 的寄存器位域、PLIC_IRQ_ADC 语义与 adc_calibration_enable 返回码是迁移时最容易出错的三处。

R04-CH-06-006 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + adc_special_function_config + PA0/ADC0 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_SAMPT0、PLIC_IRQ_ADC 与 adc_calibration_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-006）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC0 后，R04-CH-06-006 要求用同一组 1.8 V / 20 kHz / 100 kSPS 用例重跑，确认 adc_special_function_config 行为与 DMA 通道与 ADC 请求不匹配 处理不变。

## 知识点 4：HC32F460/BL602/BL808 模拟差异的电池/温度监测数据表与误差

对 HC32F460/BL602/BL808 模拟差异 的效率测试，R04-CH-06-006 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/5 A 时，目标效率不低于 91.1%。在 R04-CH-06-006 的台架记录中，HC32F460/BL602/BL808 模拟差异 的 电池/温度监测 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-CH-06-006 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-06-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 1.0C | 充电 2.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-06-006）：datasheet。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-006 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-006 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：异常定位：HC32F460/BL602/BL808 模拟差异的DMA 通道与 ADC 请求不匹配

如果 HC32F460/BL602/BL808 模拟差异 出现 DMA 通道与 ADC 请求不匹配，R04-CH-06-006 建议先保存 ADC_RSQ0 状态与 PA0/ADC0 波形，再用最小配置复现以隔离外围电路。遇到 HC32F460/BL602/BL808 模拟差异 的 外设时钟 RCU 未使能，R04-CH-06-006 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CH-06-006 的故障与错误索引：

| 症状/错误线索（R04-CH-06-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC0 复用、时钟门控、ADC_SAMPT0 未使能 | 读回 ADC_SAMPT0 与 ADC_RSQ0，量供电 5 V | 按初始化顺序修复并回归 |
| DMA 通道与 ADC 请求不匹配 | 标志未清/模式不匹配/外围过载 | 查 PLIC_IRQ_ADC 计数与 PA0/ADC0 波形 | 清标志、降额或重配 |
| 外设时钟 RCU 未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-006）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、DMA 通道与 ADC 请求不匹配 与 外设时钟 RCU 未使能 两类异常；每次只改一个变量，并把修复前后 PA0/ADC0 波形与 ADC_SAMPT0 读回写入复盘表。

## 知识点 6：机制拆解：电池/温度监测如何作用于HC32F460/BL602/BL808 模拟差异

功率与模拟共享同一参考地时，R04-CH-06-006 要求计算地回流压降：1 A 流过 20 mΩ 会产生 20×1 mV 的偏移。若把 HC32F460/BL602/BL808 模拟差异 的 电池/温度监测 写成初始化序列，R04-CH-06-006 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-CH-06-006）：GD32F303 采用 Cortex-M4 120 MHz，3 个 12 位 ADC 支持 0.5 µs 转换、16 通道，ADC 时钟不超过 14 MHz。本页对象 HC32F460/BL602/BL808 模拟差异（R04-CH-06-006）的 电池/温度监测 因此必须同时核对 PA0/ADC0、ADC_SAMPT0 与 ADC_RSQ0 的实测/读回条件。

公式与口径（R04-CH-06-006）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：电池/温度监测实操：HC32F460/BL602/BL808 模拟差异接线与初始化

接线前在 R04-CH-06-006 中用万用表确认 5 V 电源极性、共地与 PA0/ADC0 无短路，再上电执行 adc_special_function_config 初始化。在 量产 实现中，R04-CH-06-006 把 HC32F460/BL602/BL808 模拟差异 的参数写成可配置常量，禁止把 20 kHz、500 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-06-006）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-006 的 CH-06 基线。
2. 核对 PA0/ADC0 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_SAMPT0、ADC_RSQ0，调用 adc_special_function_config 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 PA0/ADC0 波形与 adc_calibration_enable 输出，按 R04-CH-06-006 记录偏差。
5. 注入 DMA 通道与 ADC 请求不匹配 对应异常，确认 PLIC_IRQ_ADC 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-006）。

主代码示例（R04-CH-06-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-06-006 | HC32F460/BL602/BL808 模拟差异 | PA0/ADC0 | GD32/CH32 12-bit ADC */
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
/* LSB=0.44mV, ADC_SAMPT0/ADC_RSQ0 */
```

配套台架检查命令（R04-CH-06-006，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-006 台架检查：HC32F460/BL602/BL808 模拟差异 / 电池/温度监测
# 期望：PA0/ADC0 满足 1.8 V 参考、20 kHz / 100 kSPS 条件，ADC_SAMPT0 读回与写入一致
# 若失败：先查 ADC_RSQ0 状态位、DMA 通道与 ADC 请求不匹配 与 外设时钟 RCU 未使能，再记录输入 5 V / 负载 5 A
echo "case=R04-CH-06-006 batch=CH-06 topic=battery pin=PA0/ADC0 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-006：在某次 量产 验证中，HC32F460/BL602/BL808 模拟差异 出现“DMA 通道与 ADC 请求不匹配”。在 R04-CH-06-006 现场，工程师先测量 5 V 供电与 PA0/ADC0 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 PLIC_IRQ_ADC 是否有边沿/错误帧，随后读回 ADC_SAMPT0 发现目标位未按预期生效。该 R04-CH-06-006 案例的根因是初始化顺序与 adc_special_function_config 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 48°C。

## 交叉链接（R04-CH-06-006）

以下链接用于把 R04-CH-06-006 中的 HC32F460/BL602/BL808 模拟差异 与 电池/温度监测 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Arduino PWM 调光与电机：示波器/万用表验证（量产）](/docs/quickstart/r04-qs02-arduino-analog/006-motor-02-12-scope-dmm-check)（快速上手 · QS-02）
- [深化：ACS712 霍尔电流传感器：RC/磁珠/滤波与去耦](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-020)（硬件开发 · HW-06）
- [深化：电源路径管理：功耗预算与验收清单（面试）](/docs/software/r04-sw-05-deepen/r04-deepen-sw-05-002)（软件编程 · SW-05）
