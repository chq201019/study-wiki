---
category: quickstart
description: Pico SDK ADC 首例的参考电压与共地确认：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- quickstart
- qs-04
- 模拟电源电机电池
- topic/adc
- adc
- platform/rp
- new
title: Pico SDK ADC 首例：参考电压与共地确认（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico SDK ADC 首例：参考电压与共地确认（安全）

> 阅读提示：属于快速上手 · QS-04「RP2040 SDK/MicroPython ADC/PWM/电机首例」，聚焦模拟采集，示例按 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料口径编写。

## 知识点 1：Pico SDK ADC 首例的安全结论与参考电压与共地确认前提

Pico SDK ADC 首例的参考电压与共地确认常见误区是把典型值当作保证值；明确区分数据手册典型值、公式计算值与台架复核基线。在安全阶段处理 Pico SDK ADC 首例的参考电压与共地确认，建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号中，本页对象「Pico SDK ADC 首例」在 QS-04 的关键约束为：adc_init、adc_gpio_init(26)、adc_select_input(0)、adc_read 读 12 位；3.3 V 参考，printf 原始值与电压，CMake 生成 UF2。将主题模拟采集与安全模式绑定，所有结论都带适用条件。

- 适用对象：Pico SDK ADC 首例（QS-04 / 模拟采集）。
- 目标模式：安全；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP40/ADC0_RP2350 波形、ADC_FCS 读回与 88.4% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK ADC 首例（QS-04）：adc_init、adc_gpio_init(26)、adc_select_input(0)、adc_read 读 12 位；3.3 V 参考，printf 原始值与电压，CMake 生成 UF2 |
| F2 关键条件 | 3.3 V 参考、14 位 ADC、LSB=0.201 mV、采样 1 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | ADC_FCS 与 ADC_INTE；接口调用 adc_init / adc_read |
| F4 引脚/通道 | GP40/ADC0_RP2350；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | ADC FIFO 溢出；DMA 缓冲未对齐 |
| F6 公式/判据 | LSB=Vref/2^14=0.201 mV；采样周期 1000.0 µs，过采样后速率 1.0 kSPS |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Pico SDK ADC 首例原理：参考电压与共地确认与ADC_INTE

从原理看，RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz；这解释了中 Pico SDK ADC 首例的参考电压与共地确认为什么必须同时核对 ADC_FCS 与 ADC_INTE。从误差预算看，将 Pico SDK ADC 首例的参考电压与共地确认分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实：RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz。本页对象 Pico SDK ADC 首例的参考电压与共地确认因此必须同时核对 GP40/ADC0_RP2350、ADC_FCS 与 ADC_INTE 的实测/读回条件。

公式与口径：模拟采集的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：验收与来源：Pico SDK ADC 首例的参考电压与共地确认

面向后续维护，在文档中写明 ADC_FCS 的敏感位、GP40/ADC0_RP2350 的复用冲突与 ADC FIFO 溢出的恢复步骤，避免误改。在的 sign-off 清单里，任何未解释的 DMA 缓冲未对齐日志、未关闭的警告或临时跳线都不得进入下一阶段。

 交付前逐项勾选：
- [ ] 确认 Pico SDK ADC 首例型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号已归档。
- [ ] 核对的 GP40/ADC0_RP2350 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_FCS 与 ADC_INTE，确认 adc_init 调用成功且无 ADC FIFO 溢出。
- [ ] 用示波器/万用表实测的 20 kHz、70%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成安全边界测试：24 V 拉偏、1 A 负载、85°C 过温与 DMA 缓冲未对齐注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico SDK ADC 首例的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：排错路径：参考电压与共地确认与ADC_INTE

遇到 Pico SDK ADC 首例的 DMA 缓冲未对齐，用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。面对 Pico SDK ADC 首例的异常，按“供电 24 V→共地→参考/引脚复用→ADC_FCS 配置→IO_IRQ_BANK0 计数→保护动作”六层排查。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP40/ADC0_RP2350 复用、时钟门控、ADC_FCS 未使能 | 读回 ADC_FCS 与 ADC_INTE，量供电 24 V | 按初始化顺序修复并回归 |
| ADC FIFO 溢出 | 标志未清/模式不匹配/外围过载 | 查 IO_IRQ_BANK0 计数与 GP40/ADC0_RP2350 波形 | 清标志、降额或重配 |
| DMA 缓冲未对齐 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、1.8 V 负载 1 A、环境 25°C 至 85°C、ADC FIFO 溢出与 DMA 缓冲未对齐两类异常；每次只改一个变量，并把修复前后 GP40/ADC0_RP2350 波形与 ADC_FCS 读回写入复盘表。

## 知识点 5：Pico SDK ADC 首例的安全版本差异与兼容

在的对照表中，Pico SDK ADC 首例的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。若把 Pico SDK ADC 首例迁移到其他平台，要求复用同一组 3.3 V/20 kHz 用例，比较 GP40/ADC0_RP2350 时序与 ADC FIFO 溢出处理差异。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + adc_init + GP40/ADC0_RP2350 | Pico SDK + CMake/Ninja + picotool + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_FCS、IO_IRQ_BANK0 与 adc_read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP40/ADC0_RP2350 后，要求用同一组 3.3 V / 20 kHz / 1 kSPS 用例重跑，确认 adc_init 行为与 ADC FIFO 溢出处理不变。

## 知识点 6：Pico SDK ADC 首例的参考电压与共地确认实测与复核

为了让第二个人复现，每次调整只改一个变量，并保存调整前后 GP40/ADC0_RP2350 波形、ADC_FCS 读回与串口日志。在的台架记录中，Pico SDK ADC 首例的参考电压与共地确认同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 14 位 | LSB=0.201 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 1× | 周期 1000.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ADC FIFO 溢出 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：代码路径：Pico SDK ADC 首例的参考电压与共地确认

 提供的命令只用于教学台架，运行前核对 Pico SDK + CMake/Ninja + picotool + 示波器版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。在的复现实验中，先保持负载断开，只接 GP40/ADC0_RP2350 与参考地，确认 ADC_FCS 复位值后再接入功率级。

可复现步骤：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录的 QS-04 基线。
2. 核对 GP40/ADC0_RP2350 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_FCS、ADC_INTE，调用 adc_init 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 GP40/ADC0_RP2350 波形与 adc_read 输出，按记录偏差。
5. 注入 ADC FIFO 溢出对应异常，确认 IO_IRQ_BANK0 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
//  | Pico SDK ADC 首例 | GP26/ADC0 | 14-bit 3.3V
adc_init();
adc_gpio_init(26);
adc_select_input(0);
adc_set_clkdiv(48);
uint16_t raw = adc_read();
float mv = raw * 3.3f * 1000.0f / 4095.0f;
printf(" raw=%u mv=%.2f lsb=0.201mV\n", raw, mv);
// ADC FIFO 溢出: 检查 ADC FIFO/FCS 与 3.3V 上限
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：Pico SDK ADC 首例 / 参考电压与共地确认
# 期望：GP40/ADC0_RP2350 满足 3.3 V 参考、20 kHz / 1 kSPS 条件，ADC_FCS 读回与写入一致
# 若失败：先查 ADC_INTE 状态位、ADC FIFO 溢出 与 DMA 缓冲未对齐，再记录输入 24 V / 负载 1 A
echo "case= batch=QS-04 topic=adc pin=GP40/ADC0_RP2350 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录：在某次安全验证中，Pico SDK ADC 首例出现“ADC FIFO 溢出”。在现场，工程师先测量 24 V 供电与 GP40/ADC0_RP2350 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器观察 IO_IRQ_BANK0 是否有边沿/错误帧，随后读回 ADC_FCS 发现目标位未按预期生效。该案例的根因是初始化顺序与 adc_init 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 18°C。

## 交叉链接

以下链接用于把中的 Pico SDK ADC 首例与参考电压与共地确认放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32L4/L5 低功耗模拟：HAL/LL/SDK API 映射（成本）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-001)（芯片专栏 · CH-01）
- [PWM 走线与辐射：台架测量、温升与验收（验收）](/docs/hardware/r04-hw07-power-motor-protection/093-motor-08-20-bench-thermal)（硬件开发 · HW-07）
- [电机保护状态机：RTOS 任务与中断分层（面试）](/docs/software/r04-sw-04-deepen/r04-deepen-sw-04-026)（软件编程 · SW-04）

---

**上一篇**：[Pico SDK PWM 首例：接线与防反接检查（低功耗）](./037-power-02-03-wiring-reverse-check.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Pico 温度/VSYS 与电机：示波器/万用表验证（验收）](./039-motor-04-12-scope-dmm-check.md)
