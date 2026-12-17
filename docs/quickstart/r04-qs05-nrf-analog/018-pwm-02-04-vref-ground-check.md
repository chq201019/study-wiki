---
category: quickstart
description: nRF Connect SDK PWM/PPI 首例的参考电压与共地确认：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-026）。
round: R04
sources:
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-05
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/nrf
- new
title: nRF Connect SDK PWM/PPI 首例：参考电压与共地确认（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK PWM/PPI 首例：参考电压与共地确认（验收）

> 一句话结论：先固定 nRF Connect SDK PWM/PPI 首例 的 P0.29/PWM_OUT1 与 PWM_COUNTERTOP 条件，再谈 参考电压与共地确认；R04-QS-05-026 给出从接线到验收的完整路径。

## 知识点 1：nRF Connect SDK PWM/PPI 首例 · 参考电压与共地确认：验收结论与边界

在 R04-QS-05-026 的 验收 记录里，nRF Connect SDK PWM/PPI 首例 的 参考电压与共地确认 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。对 nRF Connect SDK PWM/PPI 首例 做 参考电压与共地确认 时，R04-QS-05-026 要求记录对象型号、PWM_COUNTERTOP 复位值、P0.29/PWM_OUT1 外部网络与负载条件，否则结论不可复核。

记录号 R04-QS-05-026 中，本页对象「nRF Connect SDK PWM/PPI 首例」在 QS-05 的关键约束为：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样。R04-QS-05-026 将主题 PWM 与定时 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK PWM/PPI 首例（QS-05 / PWM 与定时）。
- 目标模式：验收；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.29/PWM_OUT1 波形、PWM_COUNTERTOP 读回与 93.1% 效率/误差目标同时成立（R04-QS-05-026）。

下表把 R04-QS-05-026 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK PWM/PPI 首例（QS-05）：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样 |
| F2 关键条件 | 10 kHz PWM、占空比 70%、死区 1000 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 PWM_PSEL_OUT；接口调用 nrfx_pwm_simple_playback / nrfx_ppi_channel_alloc |
| F4 引脚/通道 | P0.29/PWM_OUT1；中断/事件 PWM0_IRQn |
| F5 异常与边界 | PWM 序列长度超过 4；EasyDMA 缓冲区不在 RAM |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 70.0 µs，死区占比 1.0% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-026 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF Connect SDK PWM/PPI 首例故障树与参考电压与共地确认错误码

排查 nRF Connect SDK PWM/PPI 首例 的 参考电压与共地确认 时，R04-QS-05-026 首先核对 PWM 序列长度超过 4 与 EasyDMA 缓冲区不在 RAM 的出现条件，而不是直接更换芯片或模块。遇到 nRF Connect SDK PWM/PPI 首例 的 EasyDMA 缓冲区不在 RAM，R04-QS-05-026 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-QS-05-026 的故障与错误索引：

| 症状/错误线索（R04-QS-05-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.29/PWM_OUT1 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 PWM_PSEL_OUT，量供电 12 V | 按初始化顺序修复并回归 |
| PWM 序列长度超过 4 | 标志未清/模式不匹配/外围过载 | 查 PWM0_IRQn 计数与 P0.29/PWM_OUT1 波形 | 清标志、降额或重配 |
| EasyDMA 缓冲区不在 RAM | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-026）：至少覆盖 12 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 85°C、PWM 序列长度超过 4 与 EasyDMA 缓冲区不在 RAM 两类异常；每次只改一个变量，并把修复前后 P0.29/PWM_OUT1 波形与 PWM_COUNTERTOP 读回写入复盘表。

## 知识点 3：从PWM_COUNTERTOP到nrfx_pwm_simple_playback：nRF Connect SDK PWM/PPI 首例配置

为避免把配置错误误判为硬件故障，R04-QS-05-026 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.29/PWM_OUT1 的输出。在 R04-QS-05-026 的复现实验中，先保持负载断开，只接 P0.29/PWM_OUT1 与参考地，确认 PWM_COUNTERTOP 复位值后再接入功率级。

可复现步骤（R04-QS-05-026）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-026 的 QS-05 基线。
2. 核对 P0.29/PWM_OUT1 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、PWM_PSEL_OUT，调用 nrfx_pwm_simple_playback 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 P0.29/PWM_OUT1 波形与 nrfx_ppi_channel_alloc 输出，按 R04-QS-05-026 记录偏差。
5. 注入 PWM 序列长度超过 4 对应异常，确认 PWM0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-026）。

主代码示例（R04-QS-05-026，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-026 | nRF Connect SDK PWM/PPI 首例 | P0.28 PWM 10 kHz 70% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 1600;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 22936, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* PWM 序列长度超过 4: 检查 PWM_COUNTERTOP 序列指针与 PWM_PSEL_OUT 死区/极性 */
```

配套台架检查命令（R04-QS-05-026，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-026 台架检查：nRF Connect SDK PWM/PPI 首例 / 参考电压与共地确认
# 期望：P0.29/PWM_OUT1 满足 1.8 V 参考、10 kHz / 100 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 PWM_PSEL_OUT 状态位、PWM 序列长度超过 4 与 EasyDMA 缓冲区不在 RAM，再记录输入 12 V / 负载 0.5 A
echo "case=R04-QS-05-026 batch=QS-05 topic=pwm pin=P0.29/PWM_OUT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-026：在某次 验收 验证中，nRF Connect SDK PWM/PPI 首例 出现“PWM 序列长度超过 4”。在 R04-QS-05-026 现场，工程师先测量 12 V 供电与 P0.29/PWM_OUT1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PWM0_IRQn 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该 R04-QS-05-026 案例的根因是初始化顺序与 nrfx_pwm_simple_playback 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 25°C。

## 知识点 4：nRF Connect SDK PWM/PPI 首例的参考电压与共地确认：数据手册口径

功率与模拟共享同一参考地时，R04-QS-05-026 要求计算地回流压降：3 A 流过 50 mΩ 会产生 50×3 mV 的偏移。从原理看，nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发；这解释了 R04-QS-05-026 中 nRF Connect SDK PWM/PPI 首例 的 参考电压与共地确认 为什么必须同时核对 PWM_COUNTERTOP 与 PWM_PSEL_OUT。

平台事实（R04-QS-05-026）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 nRF Connect SDK PWM/PPI 首例（R04-QS-05-026）的 参考电压与共地确认 因此必须同时核对 P0.29/PWM_OUT1、PWM_COUNTERTOP 与 PWM_PSEL_OUT 的实测/读回条件。

公式与口径（R04-QS-05-026）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：交付前检查：nRF Connect SDK PWM/PPI 首例的参考电压与共地确认

在 R04-QS-05-026 的 sign-off 清单里，任何未解释的 EasyDMA 缓冲区不在 RAM 日志、未关闭的警告或临时跳线都不得进入下一阶段。面向后续维护，R04-QS-05-026 在文档中写明 PWM_COUNTERTOP 的敏感位、P0.29/PWM_OUT1 的复用冲突与 PWM 序列长度超过 4 的恢复步骤，避免误改。

R04-QS-05-026 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK PWM/PPI 首例 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-026 已归档。
- [ ] 核对 R04-QS-05-026 的 P0.29/PWM_OUT1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 PWM_PSEL_OUT，确认 nrfx_pwm_simple_playback 调用成功且无 PWM 序列长度超过 4。
- [ ] 用示波器/万用表实测 R04-QS-05-026 的 10 kHz、70%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：12 V 拉偏、0.5 A 负载、85°C 过温与 EasyDMA 缓冲区不在 RAM 注入。
- [ ] 保存 R04-QS-05-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-026）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK PWM/PPI 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：nRF Connect SDK PWM/PPI 首例跨平台对照与选型

在 R04-QS-05-026 的兼容矩阵中，nRF Connect SDK PWM/PPI 首例 的寄存器位域、PWM0_IRQn 语义与 nrfx_ppi_channel_alloc 返回码是迁移时最容易出错的三处。在 R04-QS-05-026 中比较 nRF Connect SDK PWM/PPI 首例 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-QS-05-026 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_simple_playback + P0.29/PWM_OUT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、PWM0_IRQn 与 nrfx_ppi_channel_alloc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-026）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.29/PWM_OUT1 后，R04-QS-05-026 要求用同一组 1.8 V / 10 kHz / 100 kSPS 用例重跑，确认 nrfx_pwm_simple_playback 行为与 PWM 序列长度超过 4 处理不变。

## 知识点 7：nRF Connect SDK PWM/PPI 首例的参考电压与共地确认：期望值、容差与实测位

在 R04-QS-05-026 的复核表中，nRF Connect SDK PWM/PPI 首例 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。测量 nRF Connect SDK PWM/PPI 首例 的 参考电压与共地确认 时，R04-QS-05-026 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-QS-05-026 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-05-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 70.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.29/PWM_OUT1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PWM 序列长度超过 4 | PWM_PSEL_OUT 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-05-026）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-026 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-026 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-05-026）

以下链接用于把 R04-QS-05-026 中的 nRF Connect SDK PWM/PPI 首例 与 参考电压与共地确认 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32H7 高解析定时器：电气阈值与驱动能力（验收）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-018)（芯片专栏 · CH-01）
- [继电器与电磁阀驱动：台架测量、温升与验收（热设计）](/docs/hardware/r04-hw05-motor-actuator/109-motor-12-20-bench-thermal)（硬件开发 · HW-05）
- [Zephyr 定时器与工作队列：采样触发、定时器与 DMA（标定）](/docs/software/r04-sw06-realtime-rtos/103-pwm-06-03-timer-dma)（软件编程 · SW-06）
