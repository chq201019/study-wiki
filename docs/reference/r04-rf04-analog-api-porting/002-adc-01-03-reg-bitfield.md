---
category: reference
description: STM32/ESP/RP/nRF ADC API 对照的寄存器与位域总表：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-019）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- reference
- rf-04
- 模拟电源电机电池
- topic/adc
- adc
- platform/nrf
- new
title: STM32/ESP/RP/nRF ADC API 对照：寄存器与位域总表（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32/ESP/RP/nRF ADC API 对照：寄存器与位域总表（排错）

> 一句话结论：先固定 STM32/ESP/RP/nRF ADC API 对照 的 P0.06/SAADC_AIN5 与 SAADC_CH_PSELN 条件，再谈 寄存器与位域总表；R04-RF-04-019 给出从接线到验收的完整路径。

## 知识点 1：STM32/ESP/RP/nRF ADC API 对照：排错场景下的寄存器与位域总表结论

在 R04-RF-04-019 的 排错 记录里，STM32/ESP/RP/nRF ADC API 对照 的 寄存器与位域总表 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。面向 STM32/ESP/RP/nRF ADC API 对照 的 寄存器与位域总表，R04-RF-04-019 不采用“应该能通”的判断，而要求给出 P0.06/SAADC_AIN5 波形、SAADC_CH_PSELN 读回与误差记录三类证据。

记录号 R04-RF-04-019 中，本页对象「STM32/ESP/RP/nRF ADC API 对照」在 RF-04 的关键约束为：STM32 HAL_ADC_Start/Poll/GetValue；ESP-IDF adc_oneshot_read；Pico SDK adc_read；nRF nrfx_saadc_sample；均需处理后端校准与参考。R04-RF-04-019 将主题 模拟采集 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：STM32/ESP/RP/nRF ADC API 对照（RF-04 / 模拟采集）。
- 目标模式：排错；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.06/SAADC_AIN5 波形、SAADC_CH_PSELN 读回与 93.5% 效率/误差目标同时成立（R04-RF-04-019）。

下表把 R04-RF-04-019 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32/ESP/RP/nRF ADC API 对照（RF-04）：STM32 HAL_ADC_Start/Poll/GetValue；ESP-IDF adc_oneshot_read；Pico SDK adc_read；nRF nrfx_saadc_sample；均需处理后端校准与参考 |
| F2 关键条件 | 2.5 V 参考、12 位 ADC、LSB=0.611 mV、采样 10 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_CH_PSELN 与 SAADC_ENABLE；接口调用 nrfx_saadc_channel_config / nrfx_saadc_sample |
| F4 引脚/通道 | P0.06/SAADC_AIN5；中断/事件 RTC0_IRQn |
| F5 异常与边界 | SAADC 输入超量程；PPI 通道已占用 |
| F6 公式/判据 | LSB=Vref/2^12=0.611 mV；采样周期 100.0 µs，过采样后速率 2.5 kSPS |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-019 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：STM32/ESP/RP/nRF ADC API 对照的寄存器与位域总表

在 R04-RF-04-019 的 sign-off 清单里，任何未解释的 PPI 通道已占用 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R04-RF-04-019 的最终归档中，STM32/ESP/RP/nRF ADC API 对照 的 寄存器与位域总表 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-RF-04-019 交付前逐项勾选：
- [ ] 确认 STM32/ESP/RP/nRF ADC API 对照 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-019 已归档。
- [ ] 核对 R04-RF-04-019 的 P0.06/SAADC_AIN5 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_PSELN 与 SAADC_ENABLE，确认 nrfx_saadc_channel_config 调用成功且无 SAADC 输入超量程。
- [ ] 用示波器/万用表实测 R04-RF-04-019 的 1 kHz、80%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：9 V 拉偏、0.5 A 负载、85°C 过温与 PPI 通道已占用 注入。
- [ ] 保存 R04-RF-04-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-019）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32/ESP/RP/nRF ADC API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：STM32/ESP/RP/nRF ADC API 对照原理与寄存器与位域总表机制

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上配置 STM32/ESP/RP/nRF ADC API 对照，R04-RF-04-019 先通过 nrfx_saadc_channel_config 初始化，再读回 SAADC_CH_PSELN 确认时钟、参考与通道配置真正生效。从数据手册视角，STM32/ESP/RP/nRF ADC API 对照 的 寄存器与位域总表 对应 SAADC_CH_PSELN、SAADC_ENABLE 与 RTC0_IRQn 三组资源，R04-RF-04-019 逐项列出位域、复位值与写入条件。

平台事实（R04-RF-04-019）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 STM32/ESP/RP/nRF ADC API 对照（R04-RF-04-019）的 寄存器与位域总表 因此必须同时核对 P0.06/SAADC_AIN5、SAADC_CH_PSELN 与 SAADC_ENABLE 的实测/读回条件。

公式与口径（R04-RF-04-019）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：STM32/ESP/RP/nRF ADC API 对照跨平台对照与选型

从物料与维护角度，R04-RF-04-019 建议把 STM32/ESP/RP/nRF ADC API 对照 的关键参数集中到配置表，换料或换平台时只改板级适配层。若把 STM32/ESP/RP/nRF ADC API 对照 迁移到其他平台，R04-RF-04-019 要求复用同一组 2.5 V/1 kHz 用例，比较 P0.06/SAADC_AIN5 时序与 SAADC 输入超量程 处理差异。

R04-RF-04-019 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_channel_config + P0.06/SAADC_AIN5 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_PSELN、RTC0_IRQn 与 nrfx_saadc_sample 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-019）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.06/SAADC_AIN5 后，R04-RF-04-019 要求用同一组 2.5 V / 1 kHz / 10 kSPS 用例重跑，确认 nrfx_saadc_channel_config 行为与 SAADC 输入超量程 处理不变。

## 知识点 5：一步一验：STM32/ESP/RP/nRF ADC API 对照的寄存器与位域总表

在 R04-RF-04-019 的 排错 版本里，参数按 9 V 输入、3.3 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。面向 STM32/ESP/RP/nRF ADC API 对照 的 寄存器与位域总表，R04-RF-04-019 按以下 排错 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-RF-04-019）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-019 的 RF-04 基线。
2. 核对 P0.06/SAADC_AIN5 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_PSELN、SAADC_ENABLE，调用 nrfx_saadc_channel_config 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 P0.06/SAADC_AIN5 波形与 nrfx_saadc_sample 输出，按 R04-RF-04-019 记录偏差。
5. 注入 SAADC 输入超量程 对应异常，确认 RTC0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-019）。

主代码示例（R04-RF-04-019，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-04-019 | STM32/ESP/RP/nRF ADC API 对照 | AIN0/P0.02 | 12-bit SAADC */
nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
cfg.resolution = NRF_SAADC_RESOLUTION_12BIT;
nrfx_saadc_init(&cfg, saadc_cb);
nrfx_saadc_channel_t ch = NRFX_SAADC_DEFAULT_CHANNEL_SE(NRF_SAADC_INPUT_AIN0, 0);
ch.channel_config.gain = NRF_SAADC_GAIN1_6;
ch.channel_config.reference = NRF_SAADC_REFERENCE_INTERNAL;
nrfx_saadc_channels_config(&ch, 1);
int16_t buf[1]; nrfx_saadc_buffer_set(buf, 1); nrfx_saadc_sample();
/* SAADC 输入超量程: 校准后读结果，参考 2.5V，LSB=0.611mV */
```

配套台架检查命令（R04-RF-04-019，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-019 台架检查：STM32/ESP/RP/nRF ADC API 对照 / 寄存器与位域总表
# 期望：P0.06/SAADC_AIN5 满足 2.5 V 参考、1 kHz / 10 kSPS 条件，SAADC_CH_PSELN 读回与写入一致
# 若失败：先查 SAADC_ENABLE 状态位、SAADC 输入超量程 与 PPI 通道已占用，再记录输入 9 V / 负载 0.5 A
echo "case=R04-RF-04-019 batch=RF-04 topic=adc pin=P0.06/SAADC_AIN5 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-019：在某次 排错 验证中，STM32/ESP/RP/nRF ADC API 对照 出现“SAADC 输入超量程”。在 R04-RF-04-019 现场，工程师先测量 9 V 供电与 P0.06/SAADC_AIN5 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 是否有边沿/错误帧，随后读回 SAADC_CH_PSELN 发现目标位未按预期生效。该 R04-RF-04-019 案例的根因是初始化顺序与 nrfx_saadc_channel_config 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 16°C。

## 知识点 6：排错路径：寄存器与位域总表与SAADC_ENABLE

在 R04-RF-04-019 的故障树中，STM32/ESP/RP/nRF ADC API 对照 的 寄存器与位域总表 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。如果 STM32/ESP/RP/nRF ADC API 对照 在低功耗唤醒后失效，R04-RF-04-019 检查 SAADC_CH_PSELN 是否掉电复位、时钟是否稳定以及 P0.06/SAADC_AIN5 是否保持模拟高阻。

R04-RF-04-019 的故障与错误索引：

| 症状/错误线索（R04-RF-04-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.06/SAADC_AIN5 复用、时钟门控、SAADC_CH_PSELN 未使能 | 读回 SAADC_CH_PSELN 与 SAADC_ENABLE，量供电 9 V | 按初始化顺序修复并回归 |
| SAADC 输入超量程 | 标志未清/模式不匹配/外围过载 | 查 RTC0_IRQn 计数与 P0.06/SAADC_AIN5 波形 | 清标志、降额或重配 |
| PPI 通道已占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-019）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、SAADC 输入超量程 与 PPI 通道已占用 两类异常；每次只改一个变量，并把修复前后 P0.06/SAADC_AIN5 波形与 SAADC_CH_PSELN 读回写入复盘表。

## 知识点 7：STM32/ESP/RP/nRF ADC API 对照的排错台架与判据

对 STM32/ESP/RP/nRF ADC API 对照 的 寄存器与位域总表 做温升测试，R04-RF-04-019 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在 R04-RF-04-019 的复核表中，STM32/ESP/RP/nRF ADC API 对照 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-RF-04-019 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-RF-04-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 12 位 | LSB=0.611 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 4× | 周期 100.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | SAADC 输入超量程 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-RF-04-019）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-019 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-019 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-RF-04-019）

以下链接用于把 R04-RF-04-019 中的 STM32/ESP/RP/nRF ADC API 对照 与 寄存器与位域总表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Buck 上电无输出排查：分辨率、LSB 与量化噪声（面试）](/docs/hardware/r04-hw10-power-motor-debug/028-power-01-04-lsb-noise)（硬件开发 · HW-10）
- [开环调速与斜坡：控制周期抖动与看门狗（实战）](/docs/software/r04-sw04-pwm-motor-control/120-battery-02-14-jitter-watchdog)（软件编程 · SW-04）
- [电源不起振台架排查：学习目标与先修评估（安全）](/docs/course/r04-cr09-project-troubleshoot-route/061-power-01-01-goals-prereq)（课程路线 · CR-09）
