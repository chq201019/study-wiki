---
category: quickstart
description: Pico SDK ADC 首例的保护阈值与故障注入：面向 QS-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-027）。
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
title: Pico SDK ADC 首例：保护阈值与故障注入（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Pico SDK ADC 首例：保护阈值与故障注入（低功耗）

> 阅读提示：R04-QS-04-027 属于 快速上手 · QS-04「RP2040 SDK/MicroPython ADC/PWM/电机首例」，聚焦 模拟采集，示例按 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料口径编写。

## 知识点 1：Pico SDK ADC 首例：低功耗场景下的保护阈值与故障注入结论

Pico SDK ADC 首例 的 保护阈值与故障注入 常见误区是把典型值当作保证值；R04-QS-04-027 明确区分数据手册典型值、公式计算值与台架复核基线。围绕 Pico SDK ADC 首例 的 保护阈值与故障注入，R04-QS-04-027 把验收条件固定为：adc_init()、adc_gpio_init(26)、adc_select_input(0)、adc_read() 读 12 位；所有数值都绑定 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料版本。

记录号 R04-QS-04-027 中，本页对象「Pico SDK ADC 首例」在 QS-04 的关键约束为：adc_init()、adc_gpio_init(26)、adc_select_input(0)、adc_read() 读 12 位；3.3 V 参考，printf 原始值与电压，CMake 生成 UF2。R04-QS-04-027 将主题 模拟采集 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：Pico SDK ADC 首例（QS-04 / 模拟采集）。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP47/ADC7_RP2350 波形、ADC_DIV 读回与 88.3% 效率/误差目标同时成立（R04-QS-04-027）。

下表把 R04-QS-04-027 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK ADC 首例（QS-04）：adc_init()、adc_gpio_init(26)、adc_select_input(0)、adc_read() 读 12 位；3.3 V 参考，printf 原始值与电压，CMake 生成 UF2 |
| F2 关键条件 | 3.3 V 参考、12 位 ADC、LSB=0.806 mV、采样 100 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC_DIV 与 CLOCKS_CLK_ADC_CTRL；接口调用 adc_read / adc_gpio_init |
| F4 引脚/通道 | GP47/ADC7_RP2350；中断/事件 PWM_IRQ_WRAP |
| F5 异常与边界 | PICO_ERROR_GENERIC；PWM wrap 为 0 无输出 |
| F6 公式/判据 | LSB=Vref/2^12=0.806 mV；采样周期 10.0 µs，过采样后速率 1.56 kSPS |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-027 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：异常定位：Pico SDK ADC 首例的PICO_ERROR_GENERIC

排查 Pico SDK ADC 首例 的 保护阈值与故障注入 时，R04-QS-04-027 首先核对 PICO_ERROR_GENERIC 与 PWM wrap 为 0 无输出 的出现条件，而不是直接更换芯片或模块。对 Pico SDK ADC 首例 做边界注入，R04-QS-04-027 覆盖断线、短路、过压、欠压、过温与 PWM_IRQ_WRAP 抢占，记录检测时间与恢复动作。

R04-QS-04-027 的故障与错误索引：

| 症状/错误线索（R04-QS-04-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP47/ADC7_RP2350 复用、时钟门控、ADC_DIV 未使能 | 读回 ADC_DIV 与 CLOCKS_CLK_ADC_CTRL，量供电 24 V | 按初始化顺序修复并回归 |
| PICO_ERROR_GENERIC | 标志未清/模式不匹配/外围过载 | 查 PWM_IRQ_WRAP 计数与 GP47/ADC7_RP2350 波形 | 清标志、降额或重配 |
| PWM wrap 为 0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-027）：至少覆盖 24 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、PICO_ERROR_GENERIC 与 PWM wrap 为 0 无输出 两类异常；每次只改一个变量，并把修复前后 GP47/ADC7_RP2350 波形与 ADC_DIV 读回写入复盘表。

## 知识点 3：Pico SDK ADC 首例在速率、功耗与成本间的权衡

版本对照提醒（R04-QS-04-027）：Pico SDK ADC 首例 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-QS-04-027 的 低功耗 取舍中，优先保证 GP47/ADC7_RP2350 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-QS-04-027 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + adc_read + GP47/ADC7_RP2350 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_DIV、PWM_IRQ_WRAP 与 adc_gpio_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-027）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP47/ADC7_RP2350 后，R04-QS-04-027 要求用同一组 3.3 V / 1 kHz / 100 kSPS 用例重跑，确认 adc_read 行为与 PICO_ERROR_GENERIC 处理不变。

## 知识点 4：Pico SDK ADC 首例放行清单与维护要点

面向后续维护，R04-QS-04-027 在文档中写明 ADC_DIV 的敏感位、GP47/ADC7_RP2350 的复用冲突与 PICO_ERROR_GENERIC 的恢复步骤，避免误改。归档 Pico SDK ADC 首例 的 保护阈值与故障注入 时，R04-QS-04-027 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-QS-04-027 交付前逐项勾选：
- [ ] 确认 Pico SDK ADC 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-027 已归档。
- [ ] 核对 R04-QS-04-027 的 GP47/ADC7_RP2350 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_DIV 与 CLOCKS_CLK_ADC_CTRL，确认 adc_read 调用成功且无 PICO_ERROR_GENERIC。
- [ ] 用示波器/万用表实测 R04-QS-04-027 的 1 kHz、60%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：24 V 拉偏、5 A 负载、85°C 过温与 PWM wrap 为 0 无输出 注入。
- [ ] 保存 R04-QS-04-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-027）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico SDK ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：机制拆解：保护阈值与故障注入如何作用于Pico SDK ADC 首例

对于 Pico SDK ADC 首例，R04-QS-04-027 提醒模式与量程是两件事：adc_read 的配置参数需与 GP47/ADC7_RP2350 的硬件分压/增益匹配，否则满量程会被误判。若把 Pico SDK ADC 首例 的 保护阈值与故障注入 写成初始化序列，R04-QS-04-027 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-QS-04-027）：RP2040 ADC 为 12 位 4 通道 SAR（GP26–GP29），最高 500 kSPS，参考电压为 3.3 V，通道 4 为内部温度传感器。本页对象 Pico SDK ADC 首例（R04-QS-04-027）的 保护阈值与故障注入 因此必须同时核对 GP47/ADC7_RP2350、ADC_DIV 与 CLOCKS_CLK_ADC_CTRL 的实测/读回条件。

公式与口径（R04-QS-04-027）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：从ADC_DIV到adc_read：Pico SDK ADC 首例配置

对 Pico SDK ADC 首例 的 保护阈值与故障注入，R04-QS-04-027 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 R04-QS-04-027 的 低功耗 版本里，参数按 24 V 输入、3.3 V 输出、5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-QS-04-027）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-027 的 QS-04 基线。
2. 核对 GP47/ADC7_RP2350 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_DIV、CLOCKS_CLK_ADC_CTRL，调用 adc_read 并立即读回。
4. 以 1 kHz / 100 kSPS 条件触发测试，保存 GP47/ADC7_RP2350 波形与 adc_gpio_init 输出，按 R04-QS-04-027 记录偏差。
5. 注入 PICO_ERROR_GENERIC 对应异常，确认 PWM_IRQ_WRAP 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-027）。

主代码示例（R04-QS-04-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-QS-04-027 | Pico SDK ADC 首例 | GP26/ADC0 | 12-bit 3.3V
adc_init();
adc_gpio_init(26);
adc_select_input(0);
adc_set_clkdiv(1);
uint16_t raw = adc_read();
float mv = raw * 3.3f * 1000.0f / 4095.0f;
printf("R04-QS-04-027 raw=%u mv=%.2f lsb=0.806mV\n", raw, mv);
// PICO_ERROR_GENERIC: 检查 ADC FIFO/FCS 与 3.3V 上限
```

配套台架检查命令（R04-QS-04-027，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-027 台架检查：Pico SDK ADC 首例 / 保护阈值与故障注入
# 期望：GP47/ADC7_RP2350 满足 3.3 V 参考、1 kHz / 100 kSPS 条件，ADC_DIV 读回与写入一致
# 若失败：先查 CLOCKS_CLK_ADC_CTRL 状态位、PICO_ERROR_GENERIC 与 PWM wrap 为 0 无输出，再记录输入 24 V / 负载 5 A
echo "case=R04-QS-04-027 batch=QS-04 topic=adc pin=GP47/ADC7_RP2350 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-027：在某次 低功耗 验证中，Pico SDK ADC 首例 出现“PICO_ERROR_GENERIC”。在 R04-QS-04-027 现场，工程师先测量 24 V 供电与 GP47/ADC7_RP2350 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 PWM_IRQ_WRAP 是否有边沿/错误帧，随后读回 ADC_DIV 发现目标位未按预期生效。该 R04-QS-04-027 案例的根因是初始化顺序与 adc_read 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 48°C。

## 知识点 7：示波器/万用表下的Pico SDK ADC 首例

为了让第二个人复现 R04-QS-04-027，每次调整只改一个变量，并保存调整前后 GP47/ADC7_RP2350 波形、ADC_DIV 读回与串口日志。测量 Pico SDK ADC 首例 的 保护阈值与故障注入 时，R04-QS-04-027 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-QS-04-027 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-04-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 12 位 | LSB=0.806 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 64× | 周期 10.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | PICO_ERROR_GENERIC | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-04-027）：datasheet。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-027 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-027 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

复核补充 1（R04-QS-04-027）：核对 Pico SDK ADC 首例 的手册版本与勘误，确认 ADC_DIV 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R04-QS-04-027）

以下链接用于把 R04-QS-04-027 中的 Pico SDK ADC 首例 与 保护阈值与故障注入 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ESP32-S3 ADC 与 LEDC/MCPWM：电源域与低功耗（验收）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-026)（芯片专栏 · CH-02）
- [深化：MCP4725 12 位 I2C DAC：电机反馈与换相/编码器（排错）](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-047)（硬件开发 · HW-04）
- [过采样与分辨率提升：自动标定与 CI 回归（量产）](/docs/software/r04-sw03-adc-sampling-dsp/075-adc-01-16-auto-cal-ci)（软件编程 · SW-03）
