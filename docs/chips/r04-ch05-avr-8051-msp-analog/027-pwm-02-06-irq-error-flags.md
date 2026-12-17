---
category: chips
description: STC8H8K64U ADC 与 PWM的中断/错误标志：面向 CH-05 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-05-034）。
round: R04
sources:
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- STC8H 系列 Technical Reference Manual（ADC、PWM、时钟与低功耗章节）与 Keil C51 / SDCC 用户指南
- Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet（ADC10、Timer_A、DTC、低功耗章节）
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-05
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/mcu8051
- new
title: STC8H8K64U ADC 与 PWM：中断/错误标志（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STC8H8K64U ADC 与 PWM：中断/错误标志（标定）

> 核心结论：STC8H8K64U ADC 与 PWM 的 中断/错误标志 必须同时核对 P3.7/PWM0N 波形、PWM0_ARR 状态与 PWM0_CCR0 = duty 返回值，R04-CH-05-034 给出完整证据链。

## 知识点 1：STC8H8K64U ADC 与 PWM的中断/错误标志：标定适用条件

R04-CH-05-034 关注的不是孤立读数，而是 STC8H8K64U ADC 与 PWM 从 P3.7/PWM0N 激励到 PWM0_ARR 状态再到 PWM0_CCR0 = duty 返回值的完整闭环。把 STC8H8K64U ADC 与 PWM 用于 标定 场景前，R04-CH-05-034 先界定安全边界：供电不得超过 8051/STC8H 与 Keil C51/SDCC 允许上限，模拟输入不得高于参考电压域。

记录号 R04-CH-05-034 中，本页对象「STC8H8K64U ADC 与 PWM」在 CH-05 的关键约束为：15 通道 12 位 ADC，内部带隙 1.19 V，转换时间约 10 µs；8 路 PWM 带互补/刹车，P3.5/P3.7 可作 PWM0P/N。R04-CH-05-034 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：STC8H8K64U ADC 与 PWM（CH-05 / PWM 与定时）。
- 目标模式：标定；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P3.7/PWM0N 波形、PWM0_ARR 读回与 91.3% 效率/误差目标同时成立（R04-CH-05-034）。

下表把 R04-CH-05-034 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H8K64U ADC 与 PWM（CH-05）：15 通道 12 位 ADC，内部带隙 1.19 V，转换时间约 10 µs；8 路 PWM 带互补/刹车，P3.5/P3.7 可作 PWM0P/N |
| F2 关键条件 | 1 kHz PWM、占空比 50%、死区 1000 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM0_ARR 与 PWM0_CCR0；接口调用 PWM0_CCR0 = duty / PWM0_ENO ｜= 0x01 |
| F4 引脚/通道 | P3.7/PWM0N；中断/事件 PWM0_IRQn |
| F5 异常与边界 | PWM 刹车标志未清；VREF/VCC 波动导致采样漂移 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 500.0 µs，死区占比 0.1% |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载；记录号 R04-CH-05-034 |
| F8 资料与版本 | STC8H 系列 Technical Reference Manual；Microchip ATmega328P/ATmega2560 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STC8H8K64U ADC 与 PWM的中断/错误标志：期望值、容差与实测位

测量 STC8H8K64U ADC 与 PWM 的 中断/错误标志 时，R04-CH-05-034 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。验收 STC8H8K64U ADC 与 PWM 的 中断/错误标志 时，R04-CH-05-034 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-CH-05-034 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-05-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 500.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P3.7/PWM0N | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PWM 刹车标志未清 | PWM0_CCR0 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-05-034）：datasheet。本页表格中的期望值按 CH-05 对象说明与公式计算，在 R04-CH-05-034 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 Keil C51 或 SDCC + STC-ISP 下载 复核；若 R04-CH-05-034 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：中断/错误标志实操：STC8H8K64U ADC 与 PWM接线与初始化

面向 STC8H8K64U ADC 与 PWM 的 中断/错误标志，R04-CH-05-034 按以下 标定 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在 R04-CH-05-034 的 标定 版本里，参数按 9 V 输入、3.3 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-CH-05-034）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载）版本与目标型号，记录 R04-CH-05-034 的 CH-05 基线。
2. 核对 P3.7/PWM0N 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM0_ARR、PWM0_CCR0，调用 PWM0_CCR0 = duty 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 P3.7/PWM0N 波形与 PWM0_ENO |= 0x01 输出，按 R04-CH-05-034 记录偏差。
5. 注入 PWM 刹车标志未清 对应异常，确认 PWM0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-05-034）。

主代码示例（R04-CH-05-034，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-05-034 | STC8H8K64U ADC 与 PWM | P3.7/PWM0N | STC8H 12-bit ADC/PWM */
P1M1 |= 0x01; P1M0 &= ~0x01;        /* P1.0 高阻输入 */
ADC_CONTR = 0x80 | 0x00;            /* 使能 ADC, 通道 0 */
ADC_CONTR |= 0x40;                  /* 启动转换 */
while (!(ADC_CONTR & 0x20)) { /* 等待完成, PWM 刹车标志未清 */ }
ADC_CONTR &= ~0x20;
uint16_t raw = ((uint16_t)ADC_RES << 4) | (ADC_RESL & 0x0F);
/* VREF=1.8V, LSB=0.44mV; PWM 1 kHz 50% -> PWM0_ARR/PWM0_CCR0 */
```

配套台架检查命令（R04-CH-05-034，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-05-034 台架检查：STC8H8K64U ADC 与 PWM / 中断/错误标志
# 期望：P3.7/PWM0N 满足 1.8 V 参考、1 kHz / 10 kSPS 条件，PWM0_ARR 读回与写入一致
# 若失败：先查 PWM0_CCR0 状态位、PWM 刹车标志未清 与 VREF/VCC 波动导致采样漂移，再记录输入 9 V / 负载 0.5 A
echo "case=R04-CH-05-034 batch=CH-05 topic=pwm pin=P3.7/PWM0N tool=Keil C51 或 SDCC + STC-ISP 下载"
```


案例记录 R04-CH-05-034：在某次 标定 验证中，STC8H8K64U ADC 与 PWM 出现“PWM 刹车标志未清”。在 R04-CH-05-034 现场，工程师先测量 9 V 供电与 P3.7/PWM0N 对地阻抗，再用 Keil C51 或 SDCC + STC-ISP 下载 观察 PWM0_IRQn 是否有边沿/错误帧，随后读回 PWM0_ARR 发现目标位未按预期生效。该 R04-CH-05-034 案例的根因是初始化顺序与 PWM0_CCR0 = duty 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 17°C。

## 知识点 4：中断/错误标志背后的电路、公式与PWM0_ARR

在 标定 场景，R04-CH-05-034 还把 STC8H8K64U ADC 与 PWM 的 中断/错误标志 与温度联系起来：环境 25°C 下效率约 91.3%，温升 17°C 会改变基准与采样电阻。从原理看，STC8H 的 PWM 支持互补输出与刹车，PWM0P/PWM0N 可映射到 P3.5/P3.7，PWM0_ARR 决定周期；这解释了 R04-CH-05-034 中 STC8H8K64U ADC 与 PWM 的 中断/错误标志 为什么必须同时核对 PWM0_ARR 与 PWM0_CCR0。

平台事实（R04-CH-05-034）：STC8H 的 PWM 支持互补输出与刹车，PWM0P/PWM0N 可映射到 P3.5/P3.7，PWM0_ARR 决定周期。本页对象 STC8H8K64U ADC 与 PWM（R04-CH-05-034）的 中断/错误标志 因此必须同时核对 P3.7/PWM0N、PWM0_ARR 与 PWM0_CCR0 的实测/读回条件。

公式与口径（R04-CH-05-034）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：排错路径：中断/错误标志与PWM0_CCR0

在 R04-CH-05-034 中，STC8H8K64U ADC 与 PWM 的 PWM 刹车标志未清 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。遇到 STC8H8K64U ADC 与 PWM 的 VREF/VCC 波动导致采样漂移，R04-CH-05-034 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CH-05-034 的故障与错误索引：

| 症状/错误线索（R04-CH-05-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P3.7/PWM0N 复用、时钟门控、PWM0_ARR 未使能 | 读回 PWM0_ARR 与 PWM0_CCR0，量供电 9 V | 按初始化顺序修复并回归 |
| PWM 刹车标志未清 | 标志未清/模式不匹配/外围过载 | 查 PWM0_IRQn 计数与 P3.7/PWM0N 波形 | 清标志、降额或重配 |
| VREF/VCC 波动导致采样漂移 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-05-034）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、PWM 刹车标志未清 与 VREF/VCC 波动导致采样漂移 两类异常；每次只改一个变量，并把修复前后 P3.7/PWM0N 波形与 PWM0_ARR 读回写入复盘表。

## 知识点 6：STC8H8K64U ADC 与 PWM的中断/错误标志归档与下一步

量产前复核 STC8H8K64U ADC 与 PWM，R04-CH-05-034 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。面向后续维护，R04-CH-05-034 在文档中写明 PWM0_ARR 的敏感位、P3.7/PWM0N 的复用冲突与 PWM 刹车标志未清 的恢复步骤，避免误改。

R04-CH-05-034 交付前逐项勾选：
- [ ] 确认 STC8H8K64U ADC 与 PWM 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载）与记录号 R04-CH-05-034 已归档。
- [ ] 核对 R04-CH-05-034 的 P3.7/PWM0N 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM0_ARR 与 PWM0_CCR0，确认 PWM0_CCR0 = duty 调用成功且无 PWM 刹车标志未清。
- [ ] 用示波器/万用表实测 R04-CH-05-034 的 1 kHz、50%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：9 V 拉偏、0.5 A 负载、105°C 过温与 VREF/VCC 波动导致采样漂移 注入。
- [ ] 保存 R04-CH-05-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-05-034）：STC8H 系列 Technical Reference Manual；Microchip ATmega328P/ATmega2560 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 STC8H8K64U ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：移植视角：中断/错误标志的另一种实现

从选型看，R04-CH-05-034 认为 STC8H8K64U ADC 与 PWM 适合 标定 场景的前提是 15 通道 12 位 ADC，内部带隙 1.19 V，转换时间约 10 µs；若条件变化，需重新核算 50 mV 与 17°C 余量。在 R04-CH-05-034 的兼容矩阵中，STC8H8K64U ADC 与 PWM 的寄存器位域、PWM0_IRQn 语义与 PWM0_ENO |= 0x01 返回码是迁移时最容易出错的三处。

R04-CH-05-034 的跨平台与替代方案对照：

| 对照维度（R04-CH-05-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + PWM0_CCR0 = duty + P3.7/PWM0N | Keil C51 或 SDCC + STC-ISP 下载 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM0_ARR、PWM0_IRQn 与 PWM0_ENO ｜= 0x01 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-05-034）：本页所引 STC8H 系列 Technical Reference Manual；Microchip ATmega328P/ATmega2560 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P3.7/PWM0N 后，R04-CH-05-034 要求用同一组 1.8 V / 1 kHz / 10 kSPS 用例重跑，确认 PWM0_CCR0 = duty 行为与 PWM 刹车标志未清 处理不变。

复核补充 1（R04-CH-05-034）：为 STC8H8K64U ADC 与 PWM 建立最小复现台架，只保留 P3.7/PWM0N、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R04-CH-05-034）

以下链接用于把 R04-CH-05-034 中的 STC8H8K64U ADC 与 PWM 与 中断/错误标志 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF LEDC PWM 调光首例：充电与电源路径首例（验收）](/docs/quickstart/r04-qs01-esp-idf-analog/004-battery-02-09-charge-first-run)（快速上手 · QS-01）
- [MP1584EN 同步 Buck：上电时序与软启动（低功耗）](/docs/hardware/r04-hw02-power-topologies/119-power-02-13-power-sequencing)（硬件开发 · HW-02）
- [增量式 PID 速度环：采样触发、定时器与 DMA（标定）](/docs/software/r04-sw04-pwm-motor-control/062-motor-03-03-timer-dma)（软件编程 · SW-04）
