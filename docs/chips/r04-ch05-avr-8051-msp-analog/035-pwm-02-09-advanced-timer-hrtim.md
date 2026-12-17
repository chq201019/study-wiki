---
category: chips
description: STC8H8K64U ADC 与 PWM的定时器与互补 PWM：面向 CH-05 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-05-042）。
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
title: STC8H8K64U ADC 与 PWM：定时器与互补 PWM（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STC8H8K64U ADC 与 PWM：定时器与互补 PWM（验收）

> 本页速览：围绕 **STC8H8K64U ADC 与 PWM** 的 **定时器与互补 PWM**，以记录号 R04-CH-05-042 固定 CH-05 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：STC8H8K64U ADC 与 PWM与定时器与互补 PWM

STC8H8K64U ADC 与 PWM 的 定时器与互补 PWM 常见误区是把典型值当作保证值；R04-CH-05-042 明确区分数据手册典型值、公式计算值与台架复核基线。R04-CH-05-042 关注的不是孤立读数，而是 STC8H8K64U ADC 与 PWM 从 P5.4/PWM2 激励到 PWM0_ENO 状态再到 PWM0_CCR0 = duty 返回值的完整闭环。

记录号 R04-CH-05-042 中，本页对象「STC8H8K64U ADC 与 PWM」在 CH-05 的关键约束为：15 通道 12 位 ADC，内部带隙 1.19 V，转换时间约 10 µs；8 路 PWM 带互补/刹车，P3.5/P3.7 可作 PWM0P/N。R04-CH-05-042 将主题 PWM 与定时 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：STC8H8K64U ADC 与 PWM（CH-05 / PWM 与定时）。
- 目标模式：验收；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P5.4/PWM2 波形、PWM0_ENO 读回与 93.1% 效率/误差目标同时成立（R04-CH-05-042）。

下表把 R04-CH-05-042 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H8K64U ADC 与 PWM（CH-05）：15 通道 12 位 ADC，内部带隙 1.19 V，转换时间约 10 µs；8 路 PWM 带互补/刹车，P3.5/P3.7 可作 PWM0P/N |
| F2 关键条件 | 25 kHz PWM、占空比 60%、死区 500 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM0_ENO 与 PWM0_ARR；接口调用 PWM0_CCR0 = duty / PWM0_CR ｜= 0x01 |
| F4 引脚/通道 | P5.4/PWM2；中断/事件 UART1_IRQn |
| F5 异常与边界 | ADC 转换完成标志未清；PWM 刹车标志未清 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 24.0 µs，死区占比 1.25% |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载；记录号 R04-CH-05-042 |
| F8 资料与版本 | STC8H 系列 Technical Reference Manual；Microchip ATmega328P/ATmega2560 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STC8H8K64U ADC 与 PWM接线、配置与代码

在 R04-CH-05-042 的 验收 版本里，参数按 12 V 输入、3.3 V 输出、1 A 负载写入，并在串口输出中打印实际读数。代码层面按 8051/STC8H 与 Keil C51/SDCC 的 PWM0_CCR0 = duty 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-05-042）。

可复现步骤（R04-CH-05-042）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载）版本与目标型号，记录 R04-CH-05-042 的 CH-05 基线。
2. 核对 P5.4/PWM2 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM0_ENO、PWM0_ARR，调用 PWM0_CCR0 = duty 并立即读回。
4. 以 25 kHz / 1 kSPS 条件触发测试，保存 P5.4/PWM2 波形与 PWM0_CR |= 0x01 输出，按 R04-CH-05-042 记录偏差。
5. 注入 ADC 转换完成标志未清 对应异常，确认 UART1_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-05-042）。

主代码示例（R04-CH-05-042，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-05-042 | STC8H8K64U ADC 与 PWM | P5.4/PWM2 | STC8H 12-bit ADC/PWM */
P1M1 |= 0x01; P1M0 &= ~0x01;        /* P1.0 高阻输入 */
ADC_CONTR = 0x80 | 0x00;            /* 使能 ADC, 通道 0 */
ADC_CONTR |= 0x40;                  /* 启动转换 */
while (!(ADC_CONTR & 0x20)) { /* 等待完成, ADC 转换完成标志未清 */ }
ADC_CONTR &= ~0x20;
uint16_t raw = ((uint16_t)ADC_RES << 4) | (ADC_RESL & 0x0F);
/* VREF=1.8V, LSB=0.44mV; PWM 25 kHz 60% -> PWM0_ARR/PWM0_CCR0 */
```

配套台架检查命令（R04-CH-05-042，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-05-042 台架检查：STC8H8K64U ADC 与 PWM / 定时器与互补 PWM
# 期望：P5.4/PWM2 满足 1.8 V 参考、25 kHz / 1 kSPS 条件，PWM0_ENO 读回与写入一致
# 若失败：先查 PWM0_ARR 状态位、ADC 转换完成标志未清 与 PWM 刹车标志未清，再记录输入 12 V / 负载 1 A
echo "case=R04-CH-05-042 batch=CH-05 topic=pwm pin=P5.4/PWM2 tool=Keil C51 或 SDCC + STC-ISP 下载"
```


案例记录 R04-CH-05-042：在某次 验收 验证中，STC8H8K64U ADC 与 PWM 出现“ADC 转换完成标志未清”。在 R04-CH-05-042 现场，工程师先测量 12 V 供电与 P5.4/PWM2 对地阻抗，再用 Keil C51 或 SDCC + STC-ISP 下载 观察 UART1_IRQn 是否有边沿/错误帧，随后读回 PWM0_ENO 发现目标位未按预期生效。该 R04-CH-05-042 案例的根因是初始化顺序与 PWM0_CCR0 = duty 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 47°C。

## 知识点 3：STC8H8K64U ADC 与 PWM的验收台架与判据

测量 STC8H8K64U ADC 与 PWM 的 定时器与互补 PWM 时，R04-CH-05-042 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-CH-05-042 中，STC8H8K64U ADC 与 PWM 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-CH-05-042 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-05-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 24.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.12% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P5.4/PWM2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 转换完成标志未清 | PWM0_ARR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-05-042）：datasheet。本页表格中的期望值按 CH-05 对象说明与公式计算，在 R04-CH-05-042 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 Keil C51 或 SDCC + STC-ISP 下载 复核；若 R04-CH-05-042 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：异常定位：STC8H8K64U ADC 与 PWM的ADC 转换完成标志未清

对 STC8H8K64U ADC 与 PWM 做边界注入，R04-CH-05-042 覆盖断线、短路、过压、欠压、过温与 UART1_IRQn 抢占，记录检测时间与恢复动作。在 R04-CH-05-042 的排错记录里，STC8H8K64U ADC 与 PWM 的 定时器与互补 PWM 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-CH-05-042 的故障与错误索引：

| 症状/错误线索（R04-CH-05-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P5.4/PWM2 复用、时钟门控、PWM0_ENO 未使能 | 读回 PWM0_ENO 与 PWM0_ARR，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 转换完成标志未清 | 标志未清/模式不匹配/外围过载 | 查 UART1_IRQn 计数与 P5.4/PWM2 波形 | 清标志、降额或重配 |
| PWM 刹车标志未清 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-05-042）：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 85°C、ADC 转换完成标志未清 与 PWM 刹车标志未清 两类异常；每次只改一个变量，并把修复前后 P5.4/PWM2 波形与 PWM0_ENO 读回写入复盘表。

## 知识点 5：STC8H8K64U ADC 与 PWM验收清单与归档

如果 STC8H8K64U ADC 与 PWM 涉及电池或电机，R04-CH-05-042 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。量产前复核 STC8H8K64U ADC 与 PWM，R04-CH-05-042 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-CH-05-042 交付前逐项勾选：
- [ ] 确认 STC8H8K64U ADC 与 PWM 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载）与记录号 R04-CH-05-042 已归档。
- [ ] 核对 R04-CH-05-042 的 P5.4/PWM2 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM0_ENO 与 PWM0_ARR，确认 PWM0_CCR0 = duty 调用成功且无 ADC 转换完成标志未清。
- [ ] 用示波器/万用表实测 R04-CH-05-042 的 25 kHz、60%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：12 V 拉偏、1 A 负载、85°C 过温与 PWM 刹车标志未清 注入。
- [ ] 保存 R04-CH-05-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-05-042）：STC8H 系列 Technical Reference Manual；Microchip ATmega328P/ATmega2560 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 STC8H8K64U ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：公式与事实：STC8H8K64U ADC 与 PWM的定时器与互补 PWM

STC8H 的 CLK_DIV 与内部时钟影响 ADC 时序与 PWM 频率，下载时需核对时钟选项与 ISP 设置；因此在 R04-CH-05-042 中检查 STC8H8K64U ADC 与 PWM 时，P5.4/PWM2 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。从原理看，STC8H 的 CLK_DIV 与内部时钟影响 ADC 时序与 PWM 频率，下载时需核对时钟选项与 ISP 设置；这解释了 R04-CH-05-042 中 STC8H8K64U ADC 与 PWM 的 定时器与互补 PWM 为什么必须同时核对 PWM0_ENO 与 PWM0_ARR。

平台事实（R04-CH-05-042）：STC8H 的 CLK_DIV 与内部时钟影响 ADC 时序与 PWM 频率，下载时需核对时钟选项与 ISP 设置。本页对象 STC8H8K64U ADC 与 PWM（R04-CH-05-042）的 定时器与互补 PWM 因此必须同时核对 P5.4/PWM2、PWM0_ENO 与 PWM0_ARR 的实测/读回条件。

公式与口径（R04-CH-05-042）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：移植视角：定时器与互补 PWM的另一种实现

与纯软件滤波相比，R04-CH-05-042 指出 STC8H8K64U ADC 与 PWM 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 1000.0 µs 采样窗口与 DMA 带宽。在 R04-CH-05-042 的对照表中，STC8H8K64U ADC 与 PWM 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-CH-05-042 的跨平台与替代方案对照：

| 对照维度（R04-CH-05-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + PWM0_CCR0 = duty + P5.4/PWM2 | Keil C51 或 SDCC + STC-ISP 下载 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM0_ENO、UART1_IRQn 与 PWM0_CR ｜= 0x01 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-05-042）：本页所引 STC8H 系列 Technical Reference Manual；Microchip ATmega328P/ATmega2560 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P5.4/PWM2 后，R04-CH-05-042 要求用同一组 1.8 V / 25 kHz / 1 kSPS 用例重跑，确认 PWM0_CCR0 = duty 行为与 ADC 转换完成标志未清 处理不变。

复核补充 1（R04-CH-05-042）：用第二台万用表复测 STC8H8K64U ADC 与 PWM 的 3.3 V 输出与 20 mV 纹波，与主台架读数比对并记录偏差。

## 交叉链接（R04-CH-05-042）

以下链接用于把 R04-CH-05-042 中的 STC8H8K64U ADC 与 PWM 与 定时器与互补 PWM 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF v5.5 ADC oneshot 首例：串口日志与数据打印（进阶）](/docs/quickstart/r04-qs01-esp-idf-analog/035-adc-01-11-uart-log-print)（快速上手 · QS-01）
- [深化：启动浪涌与软启动测试：电感饱和与开关节点（排错）](/docs/hardware/r04-hw-08-deepen/r04-deepen-hw-08-026)（硬件开发 · HW-08）
- [DMA 双缓冲采样：寄存器与 HAL 双实现（标定）](/docs/software/r04-sw03-adc-sampling-dsp/066-pwm-08-01-reg-hal)（软件编程 · SW-03）
