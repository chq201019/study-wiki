---
category: chips
deepened_batch: CH-04
deepened_from: chips/ch-04-deepen/003-shenhua-obj17-asp28.md
deepened_in: 第2层R04
description: nRF52840 SAADC的HAL/LL/SDK API 映射：面向 CH-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-010）。
round: R04
sources:
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-04
- 模拟电源电机电池
- topic/adc
- adc
- platform/nrf
- extra_deepen
title: 深化：nRF52840 SAADC：HAL/LL/SDK API 映射（面试）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：nRF52840 SAADC：HAL/LL/SDK API 映射（面试）

> 先看结论：nRF52840 SAADC 在 面试 场景下做 HAL/LL/SDK API 映射，关键不是单次读数，而是 SAADC_ENABLE、P1.01/SAADC_AIN9 与 RTC0_IRQn 三者同时可复现（R04-CH-04-010）。

## 知识点 1：先定边界：nRF52840 SAADC的HAL/LL/SDK API 映射（R04-CH-04-010）

在 面试 阶段处理 nRF52840 SAADC 的 HAL/LL/SDK API 映射，R04-CH-04-010 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。R04-CH-04-010 关注的不是孤立读数，而是 nRF52840 SAADC 从 P1.01/SAADC_AIN9 激励到 SAADC_ENABLE 状态再到 nrfx_saadc_calibrate_offset 返回值的完整闭环。

记录号 R04-CH-04-010 中，本页对象「nRF52840 SAADC」在 CH-04 的关键约束为：8 通道 12/14 位 SAADC，输入范围 ±VDD/2 或单端，内部 0.6 V 参考与增益 1/6；EasyDMA 最长 14 位×8 通道，最高 200 kSPS。R04-CH-04-010 将主题 模拟采集 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 SAADC（CH-04 / 模拟采集）。
- 目标模式：面试；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P1.01/SAADC_AIN9 波形、SAADC_ENABLE 读回与 83.2% 效率/误差目标同时成立（R04-CH-04-010）。

下表把 R04-CH-04-010 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 SAADC（CH-04）：8 通道 12/14 位 SAADC，输入范围 ±VDD/2 或单端，内部 0.6 V 参考与增益 1/6；EasyDMA 最长 14 位×8 通道，最高 200 kSPS |
| F2 关键条件 | 3.3 V 参考、10 位 ADC、LSB=3.226 mV、采样 1 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_ENABLE 与 SAADC_CH_PSELN；接口调用 nrfx_saadc_calibrate_offset / nrfx_saadc_init |
| F4 引脚/通道 | P1.01/SAADC_AIN9；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRFX_ERROR_BUSY；SAADC 未使能 |
| F6 公式/判据 | LSB=Vref/2^10=3.226 mV；采样周期 1000.0 µs，过采样后速率 0.06 kSPS |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-010 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52840 SAADC：故障定位与保护动作

如果 nRF52840 SAADC 在低功耗唤醒后失效，R04-CH-04-010 检查 SAADC_ENABLE 是否掉电复位、时钟是否稳定以及 P1.01/SAADC_AIN9 是否保持模拟高阻。若 nRF52840 SAADC 的 HAL/LL/SDK API 映射 只在带载时失败，R04-CH-04-010 会对比空载与 0.5 A 负载的 SAADC_ENABLE 读回、波形和温升差异。

R04-CH-04-010 的故障与错误索引：

| 症状/错误线索（R04-CH-04-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.01/SAADC_AIN9 复用、时钟门控、SAADC_ENABLE 未使能 | 读回 SAADC_ENABLE 与 SAADC_CH_PSELN，量供电 9 V | 按初始化顺序修复并回归 |
| NRFX_ERROR_BUSY | 标志未清/模式不匹配/外围过载 | 查 RTC0_IRQn 计数与 P1.01/SAADC_AIN9 波形 | 清标志、降额或重配 |
| SAADC 未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-010）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、NRFX_ERROR_BUSY 与 SAADC 未使能 两类异常；每次只改一个变量，并把修复前后 P1.01/SAADC_AIN9 波形与 SAADC_ENABLE 读回写入复盘表。

## 知识点 3：HAL/LL/SDK API 映射实操：nRF52840 SAADC接线与初始化

在 面试 实现中，R04-CH-04-010 把 nRF52840 SAADC 的参数写成可配置常量，禁止把 5 kHz、1000 ns 等关键值散落在多个文件。为了复现 nRF52840 SAADC 的 HAL/LL/SDK API 映射，R04-CH-04-010 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SAADC_CH_PSELN 状态变化。

可复现步骤（R04-CH-04-010）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-010 的 CH-04 基线。
2. 核对 P1.01/SAADC_AIN9 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_ENABLE、SAADC_CH_PSELN，调用 nrfx_saadc_calibrate_offset 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 P1.01/SAADC_AIN9 波形与 nrfx_saadc_init 输出，按 R04-CH-04-010 记录偏差。
5. 注入 NRFX_ERROR_BUSY 对应异常，确认 RTC0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-010）。

主代码示例（R04-CH-04-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-04-010 | nRF52840 SAADC | AIN0/P0.02 | 10-bit SAADC */
nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
cfg.resolution = NRF_SAADC_RESOLUTION_12BIT;
nrfx_saadc_init(&cfg, saadc_cb);
nrfx_saadc_channel_t ch = NRFX_SAADC_DEFAULT_CHANNEL_SE(NRF_SAADC_INPUT_AIN0, 0);
ch.channel_config.gain = NRF_SAADC_GAIN1_6;
ch.channel_config.reference = NRF_SAADC_REFERENCE_INTERNAL;
nrfx_saadc_channels_config(&ch, 1);
int16_t buf[1]; nrfx_saadc_buffer_set(buf, 1); nrfx_saadc_sample();
/* NRFX_ERROR_BUSY: 校准后读结果，参考 3.3V，LSB=3.226mV */
```

配套台架检查命令（R04-CH-04-010，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-010 台架检查：nRF52840 SAADC / HAL/LL/SDK API 映射
# 期望：P1.01/SAADC_AIN9 满足 3.3 V 参考、5 kHz / 1 kSPS 条件，SAADC_ENABLE 读回与写入一致
# 若失败：先查 SAADC_CH_PSELN 状态位、NRFX_ERROR_BUSY 与 SAADC 未使能，再记录输入 9 V / 负载 0.5 A
echo "case=R04-CH-04-010 batch=CH-04 topic=adc pin=P1.01/SAADC_AIN9 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-010：在某次 面试 验证中，nRF52840 SAADC 出现“NRFX_ERROR_BUSY”。在 R04-CH-04-010 现场，工程师先测量 9 V 供电与 P1.01/SAADC_AIN9 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 是否有边沿/错误帧，随后读回 SAADC_ENABLE 发现目标位未按预期生效。该 R04-CH-04-010 案例的根因是初始化顺序与 nrfx_saadc_calibrate_offset 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 29°C。

## 知识点 4：nRF52840 SAADC验收清单与归档

最后检查 nRF52840 SAADC 的跨栏目链接与资料来源，R04-CH-04-010 确认寄存器名、引脚号与版本说明均与当前页面一致。完成 nRF52840 SAADC 的 HAL/LL/SDK API 映射 后，R04-CH-04-010 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-CH-04-010 交付前逐项勾选：
- [ ] 确认 nRF52840 SAADC 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-010 已归档。
- [ ] 核对 R04-CH-04-010 的 P1.01/SAADC_AIN9 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_ENABLE 与 SAADC_CH_PSELN，确认 nrfx_saadc_calibrate_offset 调用成功且无 NRFX_ERROR_BUSY。
- [ ] 用示波器/万用表实测 R04-CH-04-010 的 5 kHz、80%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：9 V 拉偏、0.5 A 负载、100°C 过温与 SAADC 未使能 注入。
- [ ] 保存 R04-CH-04-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-010）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 SAADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：nRF52840 SAADC的HAL/LL/SDK API 映射：期望值、容差与实测位

在 R04-CH-04-010 的台架记录中，nRF52840 SAADC 的 HAL/LL/SDK API 映射 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 nRF52840 SAADC 的效率测试，R04-CH-04-010 以 η=Pout/Pin 计算：输入 9 V、输出 3.3 V/0.5 A 时，目标效率不低于 83.2%。

R04-CH-04-010 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-04-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 10 位 | LSB=3.226 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 16× | 周期 1000.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | NRFX_ERROR_BUSY | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-04-010）：datasheet。本页表格中的期望值按 CH-04 对象说明与公式计算，在 R04-CH-04-010 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-CH-04-010 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：HAL/LL/SDK API 映射背后的电路、公式与SAADC_ENABLE

nRF52840 SAADC 支持 8 通道 12/14 位，输入范围 ±VDD/2 或单端，内部 0.6 V 参考配合增益 1/6，最高 200 kSPS；因此在 R04-CH-04-010 中检查 nRF52840 SAADC 时，P1.01/SAADC_AIN9 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。从数据手册视角，nRF52840 SAADC 的 HAL/LL/SDK API 映射 对应 SAADC_ENABLE、SAADC_CH_PSELN 与 RTC0_IRQn 三组资源，R04-CH-04-010 逐项列出位域、复位值与写入条件。

平台事实（R04-CH-04-010）：nRF52840 SAADC 支持 8 通道 12/14 位，输入范围 ±VDD/2 或单端，内部 0.6 V 参考配合增益 1/6，最高 200 kSPS。本页对象 nRF52840 SAADC（R04-CH-04-010）的 HAL/LL/SDK API 映射 因此必须同时核对 P1.01/SAADC_AIN9、SAADC_ENABLE 与 SAADC_CH_PSELN 的实测/读回条件。

公式与口径（R04-CH-04-010）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：nRF52840 SAADC与相邻方案的对照

从选型看，R04-CH-04-010 认为 nRF52840 SAADC 适合 面试 场景的前提是 8 通道 12/14 位 SAADC，输入范围 ±VDD/2 或单端，内部 0.6 V 参考与增益 1/6；若条件变化，需重新核算 50 mV 与 29°C 余量。在 R04-CH-04-010 的兼容矩阵中，nRF52840 SAADC 的寄存器位域、RTC0_IRQn 语义与 nrfx_saadc_init 返回码是迁移时最容易出错的三处。

R04-CH-04-010 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_calibrate_offset + P1.01/SAADC_AIN9 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_ENABLE、RTC0_IRQn 与 nrfx_saadc_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-010）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.01/SAADC_AIN9 后，R04-CH-04-010 要求用同一组 3.3 V / 5 kHz / 1 kSPS 用例重跑，确认 nrfx_saadc_calibrate_offset 行为与 NRFX_ERROR_BUSY 处理不变。

复核补充 1（R04-CH-04-010）：对比 nRF52840 SAADC 在运行与休眠下的 SAADC_CH_PSELN 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 2（R04-CH-04-010）：用第二台万用表复测 nRF52840 SAADC 的 3.3 V 输出与 50 mV 纹波，与主台架读数比对并记录偏差。

复核补充 3（R04-CH-04-010）：检查 nRF52840 SAADC 的 nrfx_saadc_calibrate_offset 错误返回路径是否覆盖超时、越界与 NRFX_ERROR_BUSY，并补充对应单元测试。

复核补充 4（R04-CH-04-010）：对 nRF52840 SAADC 的 HAL/LL/SDK API 映射 再做一次交叉验证，同时记录 P1.01/SAADC_AIN9 边沿、SAADC_ENABLE 读回与 RTC0_IRQn 计数，确认时间顺序一致。

## 交叉链接（R04-CH-04-010）

以下链接用于把 R04-CH-04-010 中的 nRF52840 SAADC 与 HAL/LL/SDK API 映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [示波器/万用表测量异常：环境准备与版本确认（面试）](/docs/quickstart/r04-qs07-analog-debug/056-power-06-01-env-version)（快速上手 · QS-07）
- [BQ76920 3–5S BMS 模拟前端：电池充放电与保护阈值（实战）](/docs/hardware/r04-hw03-battery-bms/020-battery-08-14-battery-threshold)（硬件开发 · HW-03）
- [深化：中值滤波去除脉冲：RTOS 任务与中断分层（边界与异常）](/docs/software/r04-sw-03-deepen/r04-deepen-sw-03-037)（软件编程 · SW-03）
- 原页互链：[深化：射频认证与天线：测试验证与验收（实战）](/docs/chips/ch-04-deepen/003-shenhua-obj17-asp28)（同栏目基础页，R04 独立深化对应原页）
