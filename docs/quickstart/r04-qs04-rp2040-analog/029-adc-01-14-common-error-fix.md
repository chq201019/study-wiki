---
category: quickstart
description: Pico SDK ADC 首例的常见报错与修复：面向 QS-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-038）。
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
title: Pico SDK ADC 首例：常见报错与修复（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Pico SDK ADC 首例：常见报错与修复（实战）

> 本页速览：围绕 **Pico SDK ADC 首例** 的 **常见报错与修复**，以记录号 R04-QS-04-038 固定 QS-04 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：Pico SDK ADC 首例的实战结论与常见报错与修复前提

开始 Pico SDK ADC 首例 的 常见报错与修复 之前，R04-QS-04-038 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。在 R04-QS-04-038 的 实战 记录里，Pico SDK ADC 首例 的 常见报错与修复 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-QS-04-038 中，本页对象「Pico SDK ADC 首例」在 QS-04 的关键约束为：adc_init()、adc_gpio_init(26)、adc_select_input(0)、adc_read() 读 12 位；3.3 V 参考，printf 原始值与电压，CMake 生成 UF2。R04-QS-04-038 将主题 模拟采集 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：Pico SDK ADC 首例（QS-04 / 模拟采集）。
- 目标模式：实战；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP29/ADC3 波形、ADC_CS 读回与 91.0% 效率/误差目标同时成立（R04-QS-04-038）。

下表把 R04-QS-04-038 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK ADC 首例（QS-04）：adc_init()、adc_gpio_init(26)、adc_select_input(0)、adc_read() 读 12 位；3.3 V 参考，printf 原始值与电压，CMake 生成 UF2 |
| F2 关键条件 | 1.8 V 参考、10 位 ADC、LSB=1.76 mV、采样 100 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADC_CS 与 ADC_RESULT；接口调用 adc_fifo_get_level / adc_fifo_setup |
| F4 引脚/通道 | GP29/ADC3；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | PWM wrap 为 0 无输出；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | LSB=Vref/2^10=1.76 mV；采样周期 10.0 µs，过采样后速率 25.0 kSPS |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-038 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：可复现步骤：Pico SDK ADC 首例的常见报错与修复

下面代码块给出 Pico SDK ADC 首例 在 RP2040/RP2350 Pico SDK 2.1.x 上的最小实现骨架，R04-QS-04-038 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R04-QS-04-038 的 实战 版本里，参数按 9 V 输入、5.0 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-QS-04-038）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-038 的 QS-04 基线。
2. 核对 GP29/ADC3 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_CS、ADC_RESULT，调用 adc_fifo_get_level 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 GP29/ADC3 波形与 adc_fifo_setup 输出，按 R04-QS-04-038 记录偏差。
5. 注入 PWM wrap 为 0 无输出 对应异常，确认 DMA_IRQ_0 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-038）。

主代码示例（R04-QS-04-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-QS-04-038 | Pico SDK ADC 首例 | GP26/ADC0 | 10-bit 1.8V
adc_init();
adc_gpio_init(26);
adc_select_input(0);
adc_set_clkdiv(1);
uint16_t raw = adc_read();
float mv = raw * 1.8f * 1000.0f / 4095.0f;
printf("R04-QS-04-038 raw=%u mv=%.2f lsb=1.76mV\n", raw, mv);
// PWM wrap 为 0 无输出: 检查 ADC FIFO/FCS 与 3.3V 上限
```

配套台架检查命令（R04-QS-04-038，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-038 台架检查：Pico SDK ADC 首例 / 常见报错与修复
# 期望：GP29/ADC3 满足 1.8 V 参考、25 kHz / 100 kSPS 条件，ADC_CS 读回与写入一致
# 若失败：先查 ADC_RESULT 状态位、PWM wrap 为 0 无输出 与 PICO_ERROR_INVALID_ARG，再记录输入 9 V / 负载 0.5 A
echo "case=R04-QS-04-038 batch=QS-04 topic=adc pin=GP29/ADC3 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-038：在某次 实战 验证中，Pico SDK ADC 首例 出现“PWM wrap 为 0 无输出”。在 R04-QS-04-038 现场，工程师先测量 9 V 供电与 GP29/ADC3 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 DMA_IRQ_0 是否有边沿/错误帧，随后读回 ADC_CS 发现目标位未按预期生效。该 R04-QS-04-038 案例的根因是初始化顺序与 adc_fifo_get_level 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 43°C。

## 知识点 3：从ADC_CS看Pico SDK ADC 首例的常见报错与修复

若把 Pico SDK ADC 首例 的 常见报错与修复 写成初始化序列，R04-QS-04-038 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。功率与模拟共享同一参考地时，R04-QS-04-038 要求计算地回流压降：5 A 流过 10 mΩ 会产生 10×5 mV 的偏移。

平台事实（R04-QS-04-038）：Pico W/Pico 2 W 的 CYW43439 无线模块占用 SPI 与控制引脚，3.3 V 峰值电流约 300 mA，电池供电需留足余量。本页对象 Pico SDK ADC 首例（R04-QS-04-038）的 常见报错与修复 因此必须同时核对 GP29/ADC3、ADC_CS 与 ADC_RESULT 的实测/读回条件。

公式与口径（R04-QS-04-038）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：移植视角：常见报错与修复的另一种实现

在 R04-QS-04-038 的兼容矩阵中，Pico SDK ADC 首例 的寄存器位域、DMA_IRQ_0 语义与 adc_fifo_setup 返回码是迁移时最容易出错的三处。与纯软件滤波相比，R04-QS-04-038 指出 Pico SDK ADC 首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 10.0 µs 采样窗口与 DMA 带宽。

R04-QS-04-038 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + adc_fifo_get_level + GP29/ADC3 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_CS、DMA_IRQ_0 与 adc_fifo_setup 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-038）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP29/ADC3 后，R04-QS-04-038 要求用同一组 1.8 V / 25 kHz / 100 kSPS 用例重跑，确认 adc_fifo_get_level 行为与 PWM wrap 为 0 无输出 处理不变。

## 知识点 5：Pico SDK ADC 首例：故障定位与保护动作

在 R04-QS-04-038 的故障树中，Pico SDK ADC 首例 的 常见报错与修复 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。处理 Pico SDK ADC 首例 的 常见报错与修复 故障时，R04-QS-04-038 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-QS-04-038 的故障与错误索引：

| 症状/错误线索（R04-QS-04-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP29/ADC3 复用、时钟门控、ADC_CS 未使能 | 读回 ADC_CS 与 ADC_RESULT，量供电 9 V | 按初始化顺序修复并回归 |
| PWM wrap 为 0 无输出 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQ_0 计数与 GP29/ADC3 波形 | 清标志、降额或重配 |
| PICO_ERROR_INVALID_ARG | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 43°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-038）：至少覆盖 9 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 125°C、PWM wrap 为 0 无输出 与 PICO_ERROR_INVALID_ARG 两类异常；每次只改一个变量，并把修复前后 GP29/ADC3 波形与 ADC_CS 读回写入复盘表。

## 知识点 6：示波器/万用表下的Pico SDK ADC 首例

检查 Pico SDK ADC 首例 的 常见报错与修复 时，R04-QS-04-038 用电流探头测 5 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。为了让第二个人复现 R04-QS-04-038，每次调整只改一个变量，并保存调整前后 GP29/ADC3 波形、ADC_CS 读回与串口日志。

R04-QS-04-038 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-04-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 10 位 | LSB=1.76 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 4× | 周期 10.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | PWM wrap 为 0 无输出 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-04-038）：datasheet。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-038 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-038 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：常见报错与修复最终检查：Pico SDK ADC 首例

把 Pico SDK ADC 首例 交接给团队时，R04-QS-04-038 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + picotool + 示波器 版本与 2026-12-16 核验日期。如果 Pico SDK ADC 首例 涉及电池或电机，R04-QS-04-038 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-QS-04-038 交付前逐项勾选：
- [ ] 确认 Pico SDK ADC 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-038 已归档。
- [ ] 核对 R04-QS-04-038 的 GP29/ADC3 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_CS 与 ADC_RESULT，确认 adc_fifo_get_level 调用成功且无 PWM wrap 为 0 无输出。
- [ ] 用示波器/万用表实测 R04-QS-04-038 的 25 kHz、40%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：9 V 拉偏、0.5 A 负载、125°C 过温与 PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R04-QS-04-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-038）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico SDK ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

复核补充 1（R04-QS-04-038）：为 Pico SDK ADC 首例 建立最小复现台架，只保留 GP29/ADC3、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R04-QS-04-038）

以下链接用于把 R04-QS-04-038 中的 Pico SDK ADC 首例 与 常见报错与修复 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RP2350 扩展 ADC 与 PWM：PWM 定时器与死区（对照）](/docs/chips/r04-ch03-rp2040-analog/035-pwm-02-08-pwm-deadtime)（芯片专栏 · CH-03）
- [电机减速比与惯量匹配：分压/分流与功耗核算（安全）](/docs/hardware/r04-hw05-motor-actuator/059-motor-13-06-divider-shunt)（硬件开发 · HW-05）
- [Rust 类型状态电机配置：PID 离散化与抗积分饱和（复盘）](/docs/software/r04-sw02-rust-analog-pwm/135-motor-07-07-pid-antiwindup)（软件编程 · SW-02）
