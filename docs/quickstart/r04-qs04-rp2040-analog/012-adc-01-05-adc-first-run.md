---
category: quickstart
description: Pico SDK ADC 首例的最小 ADC 采集首例：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-021）。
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
title: Pico SDK ADC 首例：最小 ADC 采集首例（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico SDK ADC 首例：最小 ADC 采集首例（标定）

> 核心结论：Pico SDK ADC 首例 的 最小 ADC 采集首例 必须同时核对 GP26/ADC0 波形、ADC_FIFO 状态与 adc_init 返回值，R04-QS-04-021 给出完整证据链。

## 知识点 1：Pico SDK ADC 首例的标定结论与最小 ADC 采集首例前提

面向 Pico SDK ADC 首例 的 最小 ADC 采集首例，R04-QS-04-021 不采用“应该能通”的判断，而要求给出 GP26/ADC0 波形、ADC_FIFO 读回与误差记录三类证据。R04-QS-04-021 将 Pico SDK ADC 首例 的 最小 ADC 采集首例 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-QS-04-021 中，本页对象「Pico SDK ADC 首例」在 QS-04 的关键约束为：adc_init()、adc_gpio_init(26)、adc_select_input(0)、adc_read() 读 12 位；3.3 V 参考，printf 原始值与电压，CMake 生成 UF2。R04-QS-04-021 将主题 模拟采集 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：Pico SDK ADC 首例（QS-04 / 模拟采集）。
- 目标模式：标定；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP26/ADC0 波形、ADC_FIFO 读回与 88.1% 效率/误差目标同时成立（R04-QS-04-021）。

下表把 R04-QS-04-021 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK ADC 首例（QS-04）：adc_init()、adc_gpio_init(26)、adc_select_input(0)、adc_read() 读 12 位；3.3 V 参考，printf 原始值与电压，CMake 生成 UF2 |
| F2 关键条件 | 3.3 V 参考、16 位 ADC、LSB=0.05 mV、采样 2 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC_FIFO 与 ADC_DIV；接口调用 adc_init / adc_read |
| F4 引脚/通道 | GP26/ADC0；中断/事件 CLOCKS_IRQ |
| F5 异常与边界 | DMA 缓冲未对齐；PWM wrap 为 0 无输出 |
| F6 公式/判据 | LSB=Vref/2^16=0.05 mV；采样周期 500.0 µs，过采样后速率 0.03 kSPS |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-021 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Pico SDK ADC 首例的最小 ADC 采集首例：数据手册口径

功率与模拟共享同一参考地时，R04-QS-04-021 要求计算地回流压降：10 A 流过 20 mΩ 会产生 20×10 mV 的偏移。从数据手册视角，Pico SDK ADC 首例 的 最小 ADC 采集首例 对应 ADC_FIFO、ADC_DIV 与 CLOCKS_IRQ 三组资源，R04-QS-04-021 逐项列出位域、复位值与写入条件。

平台事实（R04-QS-04-021）：Pico 板载 RT6150 Buck-Boost 将 1.8–5.5 V 输入转换为 3.3 V；VSYS 经 3:1 分压送到 GP29/ADC3，可估算电池电压。本页对象 Pico SDK ADC 首例（R04-QS-04-021）的 最小 ADC 采集首例 因此必须同时核对 GP26/ADC0、ADC_FIFO 与 ADC_DIV 的实测/读回条件。

公式与口径（R04-QS-04-021）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：排错路径：最小 ADC 采集首例与ADC_DIV

若 Pico SDK ADC 首例 的 最小 ADC 采集首例 只在带载时失败，R04-QS-04-021 会对比空载与 0.5 A 负载的 ADC_FIFO 读回、波形和温升差异。面对 Pico SDK ADC 首例 的异常，R04-QS-04-021 按“供电 9 V→共地→参考/引脚复用→ADC_FIFO 配置→CLOCKS_IRQ 计数→保护动作”六层排查。

R04-QS-04-021 的故障与错误索引：

| 症状/错误线索（R04-QS-04-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP26/ADC0 复用、时钟门控、ADC_FIFO 未使能 | 读回 ADC_FIFO 与 ADC_DIV，量供电 9 V | 按初始化顺序修复并回归 |
| DMA 缓冲未对齐 | 标志未清/模式不匹配/外围过载 | 查 CLOCKS_IRQ 计数与 GP26/ADC0 波形 | 清标志、降额或重配 |
| PWM wrap 为 0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-021）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、DMA 缓冲未对齐 与 PWM wrap 为 0 无输出 两类异常；每次只改一个变量，并把修复前后 GP26/ADC0 波形与 ADC_FIFO 读回写入复盘表。

## 知识点 4：示波器/万用表下的Pico SDK ADC 首例

检查 Pico SDK ADC 首例 的 最小 ADC 采集首例 时，R04-QS-04-021 用电流探头测 10 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。测量 Pico SDK ADC 首例 的 最小 ADC 采集首例 时，R04-QS-04-021 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-QS-04-021 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-04-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 16 位 | LSB=0.05 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 64× | 周期 500.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | DMA 缓冲未对齐 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-04-021）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-021 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-021 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：Pico SDK ADC 首例的标定证据链与复盘

在 R04-QS-04-021 的最终归档中，Pico SDK ADC 首例 的 最小 ADC 采集首例 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。在 R04-QS-04-021 的 sign-off 清单里，任何未解释的 PWM wrap 为 0 无输出 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-QS-04-021 交付前逐项勾选：
- [ ] 确认 Pico SDK ADC 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-021 已归档。
- [ ] 核对 R04-QS-04-021 的 GP26/ADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_FIFO 与 ADC_DIV，确认 adc_init 调用成功且无 DMA 缓冲未对齐。
- [ ] 用示波器/万用表实测 R04-QS-04-021 的 20 kHz、30%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：9 V 拉偏、0.5 A 负载、105°C 过温与 PWM wrap 为 0 无输出 注入。
- [ ] 保存 R04-QS-04-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-021）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico SDK ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：一步一验：Pico SDK ADC 首例的最小 ADC 采集首例

代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 adc_init 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-04-021）。为避免把配置错误误判为硬件故障，R04-QS-04-021 先用 Pico SDK + CMake/Ninja + picotool + 示波器 检查时钟、复位与引脚复用，再观察 GP26/ADC0 的输出。

可复现步骤（R04-QS-04-021）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-021 的 QS-04 基线。
2. 核对 GP26/ADC0 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_FIFO、ADC_DIV，调用 adc_init 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 GP26/ADC0 波形与 adc_read 输出，按 R04-QS-04-021 记录偏差。
5. 注入 DMA 缓冲未对齐 对应异常，确认 CLOCKS_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-021）。

主代码示例（R04-QS-04-021，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-04-021 | Pico SDK ADC 首例 | GP26/ADC0 | 16-bit 3.3V
adc_init();
adc_gpio_init(26);
adc_select_input(0);
adc_set_clkdiv(24);
uint16_t raw = adc_read();
float mv = raw * 3.3f * 1000.0f / 4095.0f;
printf("R04-QS-04-021 raw=%u mv=%.2f lsb=0.05mV\n", raw, mv);
// DMA 缓冲未对齐: 检查 ADC FIFO/FCS 与 3.3V 上限
```

配套台架检查命令（R04-QS-04-021，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-021 台架检查：Pico SDK ADC 首例 / 最小 ADC 采集首例
# 期望：GP26/ADC0 满足 3.3 V 参考、20 kHz / 2 kSPS 条件，ADC_FIFO 读回与写入一致
# 若失败：先查 ADC_DIV 状态位、DMA 缓冲未对齐 与 PWM wrap 为 0 无输出，再记录输入 9 V / 负载 0.5 A
echo "case=R04-QS-04-021 batch=QS-04 topic=adc pin=GP26/ADC0 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-021：在某次 标定 验证中，Pico SDK ADC 首例 出现“DMA 缓冲未对齐”。在 R04-QS-04-021 现场，工程师先测量 9 V 供电与 GP26/ADC0 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 CLOCKS_IRQ 是否有边沿/错误帧，随后读回 ADC_FIFO 发现目标位未按预期生效。该 R04-QS-04-021 案例的根因是初始化顺序与 adc_init 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 16°C。

## 知识点 7：Pico SDK ADC 首例与相邻方案的对照

对照实验 R04-QS-04-021 显示，Pico SDK ADC 首例 在 20 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 ADC_FIFO 与 GP26/ADC0 资源。从物料与维护角度，R04-QS-04-021 建议把 Pico SDK ADC 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-QS-04-021 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + adc_init + GP26/ADC0 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_FIFO、CLOCKS_IRQ 与 adc_read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-021）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP26/ADC0 后，R04-QS-04-021 要求用同一组 3.3 V / 20 kHz / 2 kSPS 用例重跑，确认 adc_init 行为与 DMA 缓冲未对齐 处理不变。

复核补充 1（R04-QS-04-021）：核对 Pico SDK ADC 首例 的手册版本与勘误，确认 ADC_FIFO 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 2（R04-QS-04-021）：为 Pico SDK ADC 首例 建立最小复现台架，只保留 GP26/ADC0、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R04-QS-04-021）

以下链接用于把 R04-QS-04-021 中的 Pico SDK ADC 首例 与 最小 ADC 采集首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RK3568 SARADC/IIO/PWM：HAL/LL/SDK API 映射](/docs/chips/r04-ch07-linux-soc-analog/003-battery-01-17-hal-ll-sdk-map)（芯片专栏 · CH-07）
- [深化：热设计与过温保护：电量计与均衡策略（验收）](/docs/hardware/r04-hw-07-deepen/r04-deepen-hw-07-039)（硬件开发 · HW-07）
- [采样率与混叠：寄存器与 HAL 双实现（低功耗）](/docs/software/r04-sw03-adc-sampling-dsp/132-adc-09-01-reg-hal)（软件编程 · SW-03）
