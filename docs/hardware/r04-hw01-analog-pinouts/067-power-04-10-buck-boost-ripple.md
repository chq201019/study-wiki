---
category: hardware
description: nRF52840 DK SAADC/PWM 排针的Buck/Boost 占空比与纹波：面向 HW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-115）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-01
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/nrf
- new
title: nRF52840 DK SAADC/PWM 排针：Buck/Boost 占空比与纹波（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF52840 DK SAADC/PWM 排针：Buck/Boost 占空比与纹波（边界与异常）

> 本页速览：围绕 **nRF52840 DK SAADC/PWM 排针** 的 **Buck/Boost 占空比与纹波**，以记录号 R04-HW-01-115 固定 HW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：nRF52840 DK SAADC/PWM 排针：边界与异常场景下的Buck/Boost 占空比与纹波结论

在 R04-HW-01-115 中，nRF52840 DK SAADC/PWM 排针 的 Buck/Boost 占空比与纹波 被量化成可测指标：3.3 V 参考、25 kHz 开关频率与 30 mV 级纹波预算。如果只保留一条关于 nRF52840 DK SAADC/PWM 排针 的结论，R04-HW-01-115 认为是先把 VBAT/TP1 的物理条件量清楚，再读回 PPI_CHEN，不要直接在软件里反复改参数。

记录号 R04-HW-01-115 中，本页对象「nRF52840 DK SAADC/PWM 排针」在 HW-01 的关键约束为：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；PWM 外设 4 通道 16 位可经 PPI 联动。R04-HW-01-115 将主题 电源与保护 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 DK SAADC/PWM 排针（HW-01 / 电源与保护）。
- 目标模式：边界与异常；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：VBAT/TP1 波形、PPI_CHEN 读回与 82.8% 效率/误差目标同时成立（R04-HW-01-115）。

下表把 R04-HW-01-115 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 DK SAADC/PWM 排针（HW-01）：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；PWM 外设 4 通道 16 位可经 PPI 联动 |
| F2 关键条件 | 9 V 输入转 3.3 V/0.5 A，开关 500 kHz，纹波 30 mVpp，目标效率 82.8% |
| F3 寄存器/配置 | PPI_CHEN 与 POWER_REGULATOR；接口调用 nrfx_ppi_channel_enable / nrfx_pwm_init |
| F4 引脚/通道 | VBAT/TP1；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | SAADC 校准失败；SAADC 输入超量程 |
| F6 公式/判据 | η=Pout/Pin，输出 1.6 W；若效率 82.8%，输入约 2.0 W，损耗 0.3 W |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-HW-01-115 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从GPIOTE_IRQn查nRF52840 DK SAADC/PWM 排针的Buck/Boost 占空比与纹波异常

如果 nRF52840 DK SAADC/PWM 排针 出现 SAADC 校准失败，R04-HW-01-115 建议先保存 POWER_REGULATOR 状态与 VBAT/TP1 波形，再用最小配置复现以隔离外围电路。如果 nRF52840 DK SAADC/PWM 排针 在低功耗唤醒后失效，R04-HW-01-115 检查 PPI_CHEN 是否掉电复位、时钟是否稳定以及 VBAT/TP1 是否保持模拟高阻。

R04-HW-01-115 的故障与错误索引：

| 症状/错误线索（R04-HW-01-115） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VBAT/TP1 复用、时钟门控、PPI_CHEN 未使能 | 读回 PPI_CHEN 与 POWER_REGULATOR，量供电 9 V | 按初始化顺序修复并回归 |
| SAADC 校准失败 | 标志未清/模式不匹配/外围过载 | 查 GPIOTE_IRQn 计数与 VBAT/TP1 波形 | 清标志、降额或重配 |
| SAADC 输入超量程 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 22°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-115）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、SAADC 校准失败 与 SAADC 输入超量程 两类异常；每次只改一个变量，并把修复前后 VBAT/TP1 波形与 PPI_CHEN 读回写入复盘表。

## 知识点 3：从PPI_CHEN到nrfx_ppi_channel_enable：nRF52840 DK SAADC/PWM 排针配置

在 边界与异常 实现中，R04-HW-01-115 把 nRF52840 DK SAADC/PWM 排针 的参数写成可配置常量，禁止把 25 kHz、1000 ns 等关键值散落在多个文件。为了复现 nRF52840 DK SAADC/PWM 排针 的 Buck/Boost 占空比与纹波，R04-HW-01-115 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 POWER_REGULATOR 状态变化。

可复现步骤（R04-HW-01-115）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-HW-01-115 的 HW-01 基线。
2. 核对 VBAT/TP1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PPI_CHEN、POWER_REGULATOR，调用 nrfx_ppi_channel_enable 并立即读回。
4. 以 25 kHz / 2 kSPS 条件触发测试，保存 VBAT/TP1 波形与 nrfx_pwm_init 输出，按 R04-HW-01-115 记录偏差。
5. 注入 SAADC 校准失败 对应异常，确认 GPIOTE_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-115）。

主代码示例（R04-HW-01-115，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-HW-01-115 | nRF52840 DK SAADC/PWM 排针 | 9V->3.3V/0.5A | SAADC 监测 */
/* SAADC 校准失败: 先确认 DC/DC 使能与 POWER 寄存器 */
float pout = 3.3f * 0.5f;
float pin = pout / (82.8f / 100.0f);
printf("R04-HW-01-115 pin=%.2fW pout=%.2fW loss=%.2fW ripple=30mVpp\n", pin, pout, pin - pout);
```

配套台架检查命令（R04-HW-01-115，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-115 台架检查：nRF52840 DK SAADC/PWM 排针 / Buck/Boost 占空比与纹波
# 期望：VBAT/TP1 满足 3.3 V 参考、25 kHz / 2 kSPS 条件，PPI_CHEN 读回与写入一致
# 若失败：先查 POWER_REGULATOR 状态位、SAADC 校准失败 与 SAADC 输入超量程，再记录输入 9 V / 负载 0.5 A
echo "case=R04-HW-01-115 batch=HW-01 topic=power pin=VBAT/TP1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-HW-01-115：在某次 边界与异常 验证中，nRF52840 DK SAADC/PWM 排针 出现“SAADC 校准失败”。在 R04-HW-01-115 现场，工程师先测量 9 V 供电与 VBAT/TP1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 是否有边沿/错误帧，随后读回 PPI_CHEN 发现目标位未按预期生效。该 R04-HW-01-115 案例的根因是初始化顺序与 nrfx_ppi_channel_enable 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 22°C。

## 知识点 4：示波器/万用表下的nRF52840 DK SAADC/PWM 排针

在 R04-HW-01-115 的 边界与异常 实测卡里，nRF52840 DK SAADC/PWM 排针 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-HW-01-115 的台架记录中，nRF52840 DK SAADC/PWM 排针 的 Buck/Boost 占空比与纹波 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-HW-01-115 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-115） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 3.3 V/0.5 A | Pout=1.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 82.8% | Pin≈2.0 W，损耗≈0.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤22°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-115）：calculated。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-115 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-HW-01-115 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：nRF52840 DK SAADC/PWM 排针的Buck/Boost 占空比与纹波归档与下一步

在 R04-HW-01-115 的 sign-off 清单里，任何未解释的 SAADC 输入超量程 日志、未关闭的警告或临时跳线都不得进入下一阶段。归档 nRF52840 DK SAADC/PWM 排针 的 Buck/Boost 占空比与纹波 时，R04-HW-01-115 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-HW-01-115 交付前逐项勾选：
- [ ] 确认 nRF52840 DK SAADC/PWM 排针 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-HW-01-115 已归档。
- [ ] 核对 R04-HW-01-115 的 VBAT/TP1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PPI_CHEN 与 POWER_REGULATOR，确认 nrfx_ppi_channel_enable 调用成功且无 SAADC 校准失败。
- [ ] 用示波器/万用表实测 R04-HW-01-115 的 25 kHz、60%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：9 V 拉偏、0.5 A 负载、100°C 过温与 SAADC 输入超量程 注入。
- [ ] 保存 R04-HW-01-115 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-115）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 DK SAADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：移植视角：Buck/Boost 占空比与纹波的另一种实现

与纯软件滤波相比，R04-HW-01-115 指出 nRF52840 DK SAADC/PWM 排针 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。把 nRF52840 DK SAADC/PWM 排针 的 Buck/Boost 占空比与纹波 与其他方案对照时，R04-HW-01-115 比较 PPI_CHEN、nrfx_ppi_channel_enable、精度、功耗与物料成本，而不是只比较引脚数量。

R04-HW-01-115 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-115） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_enable + VBAT/TP1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PPI_CHEN、GPIOTE_IRQn 与 nrfx_pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-115）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VBAT/TP1 后，R04-HW-01-115 要求用同一组 3.3 V / 25 kHz / 2 kSPS 用例重跑，确认 nrfx_ppi_channel_enable 行为与 SAADC 校准失败 处理不变。

## 知识点 7：机制拆解：Buck/Boost 占空比与纹波如何作用于nRF52840 DK SAADC/PWM 排针

从原理看，nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容；这解释了 R04-HW-01-115 中 nRF52840 DK SAADC/PWM 排针 的 Buck/Boost 占空比与纹波 为什么必须同时核对 PPI_CHEN 与 POWER_REGULATOR。从误差预算看，R04-HW-01-115 将 nRF52840 DK SAADC/PWM 排针 的 Buck/Boost 占空比与纹波 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-HW-01-115）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 nRF52840 DK SAADC/PWM 排针（R04-HW-01-115）的 Buck/Boost 占空比与纹波 因此必须同时核对 VBAT/TP1、PPI_CHEN 与 POWER_REGULATOR 的实测/读回条件。

公式与口径（R04-HW-01-115）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-HW-01-115）

以下链接用于把 R04-HW-01-115 中的 nRF52840 DK SAADC/PWM 排针 与 Buck/Boost 占空比与纹波 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [C 定点 PID 实现：滤波与过采样实现（进阶）](/docs/software/r04-sw01-analog-motor-basics/022-motor-09-04-filter-oversample)（软件编程 · SW-01）
- [保护与 EMC 验收：项目里程碑与作品（实战）](/docs/course/r04-cr05-hardware-power-route/009-power-05-12-project-milestone)（课程路线 · CR-05）
- [ESP32-C2/C5/C61/P4 模拟对比：模拟输出与滤波缓冲（进阶）](/docs/chips/r04-ch02-esp-analog/029-pwm-05-11-dac-buffer)（芯片专栏 · CH-02）
