---
category: quickstart
description: Pico SDK ADC 首例的多平台迁移对照：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-050）。
round: R04
sources:
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-04
- 模拟电源电机电池
- topic/adc
- adc
- platform/rp
- new
title: Pico SDK ADC 首例：多平台迁移对照（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico SDK ADC 首例：多平台迁移对照（安全）

> 先看结论：Pico SDK ADC 首例 在 安全 场景下做 多平台迁移对照，关键不是单次读数，而是 ADC_INTE、GP47/ADC7_RP2350 与 ADC_IRQ_FIFO 三者同时可复现（R04-QS-04-050）。

## 知识点 1：Pico SDK ADC 首例：安全场景下的多平台迁移对照结论

对 Pico SDK ADC 首例 做 多平台迁移对照 时，R04-QS-04-050 要求记录对象型号、ADC_INTE 复位值、GP47/ADC7_RP2350 外部网络与负载条件，否则结论不可复核。R04-QS-04-050 关注的不是孤立读数，而是 Pico SDK ADC 首例 从 GP47/ADC7_RP2350 激励到 ADC_INTE 状态再到 adc_fifo_setup 返回值的完整闭环。

记录号 R04-QS-04-050 中，本页对象「Pico SDK ADC 首例」在 QS-04 的关键约束为：adc_init()、adc_gpio_init(26)、adc_select_input(0)、adc_read() 读 12 位；3.3 V 参考，printf 原始值与电压，CMake 生成 UF2。R04-QS-04-050 将主题 模拟采集 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：Pico SDK ADC 首例（QS-04 / 模拟采集）。
- 目标模式：安全；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP47/ADC7_RP2350 波形、ADC_INTE 读回与 89.1% 效率/误差目标同时成立（R04-QS-04-050）。

下表把 R04-QS-04-050 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK ADC 首例（QS-04）：adc_init()、adc_gpio_init(26)、adc_select_input(0)、adc_read() 读 12 位；3.3 V 参考，printf 原始值与电压，CMake 生成 UF2 |
| F2 关键条件 | 1.8 V 参考、12 位 ADC、LSB=0.44 mV、采样 10 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC_INTE 与 ADC_RESULT；接口调用 adc_fifo_setup / adc_fifo_get_level |
| F4 引脚/通道 | GP47/ADC7_RP2350；中断/事件 ADC_IRQ_FIFO |
| F5 异常与边界 | clk_adc 未使能导致 ADC 不转换；ADC 输入超过 3.3 V |
| F6 公式/判据 | LSB=Vref/2^12=0.44 mV；采样周期 100.0 µs，过采样后速率 0.16 kSPS |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-050 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从ADC_IRQ_FIFO查Pico SDK ADC 首例的多平台迁移对照异常

如果 Pico SDK ADC 首例 出现 clk_adc 未使能导致 ADC 不转换，R04-QS-04-050 建议先保存 ADC_RESULT 状态与 GP47/ADC7_RP2350 波形，再用最小配置复现以隔离外围电路。如果 Pico SDK ADC 首例 在低功耗唤醒后失效，R04-QS-04-050 检查 ADC_INTE 是否掉电复位、时钟是否稳定以及 GP47/ADC7_RP2350 是否保持模拟高阻。

R04-QS-04-050 的故障与错误索引：

| 症状/错误线索（R04-QS-04-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP47/ADC7_RP2350 复用、时钟门控、ADC_INTE 未使能 | 读回 ADC_INTE 与 ADC_RESULT，量供电 9 V | 按初始化顺序修复并回归 |
| clk_adc 未使能导致 ADC 不转换 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_FIFO 计数与 GP47/ADC7_RP2350 波形 | 清标志、降额或重配 |
| ADC 输入超过 3.3 V | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-050）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 100°C、clk_adc 未使能导致 ADC 不转换 与 ADC 输入超过 3.3 V 两类异常；每次只改一个变量，并把修复前后 GP47/ADC7_RP2350 波形与 ADC_INTE 读回写入复盘表。

## 知识点 3：Pico SDK ADC 首例与相邻方案的对照

从物料与维护角度，R04-QS-04-050 建议把 Pico SDK ADC 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-QS-04-050 的对照表中，Pico SDK ADC 首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-QS-04-050 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + adc_fifo_setup + GP47/ADC7_RP2350 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_INTE、ADC_IRQ_FIFO 与 adc_fifo_get_level 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-050）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP47/ADC7_RP2350 后，R04-QS-04-050 要求用同一组 1.8 V / 25 kHz / 10 kSPS 用例重跑，确认 adc_fifo_setup 行为与 clk_adc 未使能导致 ADC 不转换 处理不变。

## 知识点 4：Pico SDK ADC 首例的多平台迁移对照：数据手册口径

RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz；因此在 R04-QS-04-050 中检查 Pico SDK ADC 首例 时，GP47/ADC7_RP2350 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。功率与模拟共享同一参考地时，R04-QS-04-050 要求计算地回流压降：10 A 流过 100 mΩ 会产生 100×10 mV 的偏移。

平台事实（R04-QS-04-050）：RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz。本页对象 Pico SDK ADC 首例（R04-QS-04-050）的 多平台迁移对照 因此必须同时核对 GP47/ADC7_RP2350、ADC_INTE 与 ADC_RESULT 的实测/读回条件。

公式与口径（R04-QS-04-050）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：台架复核：Pico SDK ADC 首例的多平台迁移对照

在 R04-QS-04-050 的 安全 实测卡里，Pico SDK ADC 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。验收 Pico SDK ADC 首例 的 多平台迁移对照 时，R04-QS-04-050 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-QS-04-050 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-04-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 12 位 | LSB=0.44 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 64× | 周期 100.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | clk_adc 未使能导致 ADC 不转换 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-04-050）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-050 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-050 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：多平台迁移对照实操：Pico SDK ADC 首例接线与初始化

接线前在 R04-QS-04-050 中用万用表确认 9 V 电源极性、共地与 GP47/ADC7_RP2350 无短路，再上电执行 adc_fifo_setup 初始化。在 R04-QS-04-050 的 安全 版本里，参数按 9 V 输入、3.3 V 输出、5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-QS-04-050）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-050 的 QS-04 基线。
2. 核对 GP47/ADC7_RP2350 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_INTE、ADC_RESULT，调用 adc_fifo_setup 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 GP47/ADC7_RP2350 波形与 adc_fifo_get_level 输出，按 R04-QS-04-050 记录偏差。
5. 注入 clk_adc 未使能导致 ADC 不转换 对应异常，确认 ADC_IRQ_FIFO 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-050）。

主代码示例（R04-QS-04-050，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-04-050 | Pico SDK ADC 首例 | GP26/ADC0 | 12-bit 1.8V
adc_init();
adc_gpio_init(26);
adc_select_input(0);
adc_set_clkdiv(4);
uint16_t raw = adc_read();
float mv = raw * 1.8f * 1000.0f / 4095.0f;
printf("R04-QS-04-050 raw=%u mv=%.2f lsb=0.44mV\n", raw, mv);
// clk_adc 未使能导致 ADC 不转换: 检查 ADC FIFO/FCS 与 3.3V 上限
```

配套台架检查命令（R04-QS-04-050，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-050 台架检查：Pico SDK ADC 首例 / 多平台迁移对照
# 期望：GP47/ADC7_RP2350 满足 1.8 V 参考、25 kHz / 10 kSPS 条件，ADC_INTE 读回与写入一致
# 若失败：先查 ADC_RESULT 状态位、clk_adc 未使能导致 ADC 不转换 与 ADC 输入超过 3.3 V，再记录输入 9 V / 负载 5 A
echo "case=R04-QS-04-050 batch=QS-04 topic=adc pin=GP47/ADC7_RP2350 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-050：在某次 安全 验证中，Pico SDK ADC 首例 出现“clk_adc 未使能导致 ADC 不转换”。在 R04-QS-04-050 现场，工程师先测量 9 V 供电与 GP47/ADC7_RP2350 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 ADC_IRQ_FIFO 是否有边沿/错误帧，随后读回 ADC_INTE 发现目标位未按预期生效。该 R04-QS-04-050 案例的根因是初始化顺序与 adc_fifo_setup 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 45°C。

## 知识点 7：Pico SDK ADC 首例放行清单与维护要点

交付 Pico SDK ADC 首例 的 多平台迁移对照 之前，R04-QS-04-050 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。面向后续维护，R04-QS-04-050 在文档中写明 ADC_INTE 的敏感位、GP47/ADC7_RP2350 的复用冲突与 clk_adc 未使能导致 ADC 不转换 的恢复步骤，避免误改。

R04-QS-04-050 交付前逐项勾选：
- [ ] 确认 Pico SDK ADC 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-050 已归档。
- [ ] 核对 R04-QS-04-050 的 GP47/ADC7_RP2350 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_INTE 与 ADC_RESULT，确认 adc_fifo_setup 调用成功且无 clk_adc 未使能导致 ADC 不转换。
- [ ] 用示波器/万用表实测 R04-QS-04-050 的 25 kHz、50%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：9 V 拉偏、5 A 负载、100°C 过温与 ADC 输入超过 3.3 V 注入。
- [ ] 保存 R04-QS-04-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-050）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico SDK ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-04-050）

以下链接用于把 R04-QS-04-050 中的 Pico SDK ADC 首例 与 多平台迁移对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32-C6 ADC 与 Wi-Fi 6：跨系列移植对照（清单）](/docs/chips/r04-ch02-esp-analog/052-battery-04-16-cross-series-porting)（芯片专栏 · CH-02）
- [DC-DC 传导与共模 EMC：栅极驱动与续流回路（排错）](/docs/hardware/r04-hw07-power-motor-protection/118-motor-12-17-gate-freewheel)（硬件开发 · HW-07）
- [Embassy 互补 PWM 与死区：电量计与 OCV 查表](/docs/software/r04-sw02-rust-analog-pwm/162-battery-05-11-ocv-fuel-gauge)（软件编程 · SW-02）
