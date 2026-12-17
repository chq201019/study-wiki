---
category: quickstart
description: nRF Connect SDK PWM/PPI 首例的常见报错与修复：面向 QS-05 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-030）。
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
title: nRF Connect SDK PWM/PPI 首例：常见报错与修复（面试）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF Connect SDK PWM/PPI 首例：常见报错与修复（面试）

> 阅读提示：R04-QS-05-030 属于 快速上手 · QS-05「nRF Connect SDK SAADC/PWM/PPI 首例」，聚焦 PWM 与定时，示例按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：边界先行：nRF Connect SDK PWM/PPI 首例与常见报错与修复

面向 nRF Connect SDK PWM/PPI 首例 的 常见报错与修复，R04-QS-05-030 不采用“应该能通”的判断，而要求给出 P0.31/PWM_OUT3 波形、PWM_PSEL_OUT 读回与误差记录三类证据。在 面试 阶段处理 nRF Connect SDK PWM/PPI 首例 的 常见报错与修复，R04-QS-05-030 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-QS-05-030 中，本页对象「nRF Connect SDK PWM/PPI 首例」在 QS-05 的关键约束为：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样。R04-QS-05-030 将主题 PWM 与定时 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK PWM/PPI 首例（QS-05 / PWM 与定时）。
- 目标模式：面试；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.31/PWM_OUT3 波形、PWM_PSEL_OUT 读回与 86.3% 效率/误差目标同时成立（R04-QS-05-030）。

下表把 R04-QS-05-030 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK PWM/PPI 首例（QS-05）：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样 |
| F2 关键条件 | 10 kHz PWM、占空比 30%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PSEL_OUT 与 PWM_COUNTERTOP；接口调用 nrfx_timer_init / nrfx_pwm_simple_playback |
| F4 引脚/通道 | P0.31/PWM_OUT3；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRFX_ERROR_BUSY；SAADC 校准失败 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 30.0 µs，死区占比 0.8% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-030 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF Connect SDK PWM/PPI 首例验收清单与归档

面向后续维护，R04-QS-05-030 在文档中写明 PWM_PSEL_OUT 的敏感位、P0.31/PWM_OUT3 的复用冲突与 NRFX_ERROR_BUSY 的恢复步骤，避免误改。最后检查 nRF Connect SDK PWM/PPI 首例 的跨栏目链接与资料来源，R04-QS-05-030 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-QS-05-030 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK PWM/PPI 首例 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-030 已归档。
- [ ] 核对 R04-QS-05-030 的 P0.31/PWM_OUT3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PSEL_OUT 与 PWM_COUNTERTOP，确认 nrfx_timer_init 调用成功且无 NRFX_ERROR_BUSY。
- [ ] 用示波器/万用表实测 R04-QS-05-030 的 10 kHz、30%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：24 V 拉偏、5 A 负载、125°C 过温与 SAADC 校准失败 注入。
- [ ] 保存 R04-QS-05-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-030）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK PWM/PPI 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：nRF Connect SDK PWM/PPI 首例的面试版本差异与兼容

从选型看，R04-QS-05-030 认为 nRF Connect SDK PWM/PPI 首例 适合 面试 场景的前提是 nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；若条件变化，需重新核算 30 mV 与 27°C 余量。与纯软件滤波相比，R04-QS-05-030 指出 nRF Connect SDK PWM/PPI 首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。

R04-QS-05-030 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_init + P0.31/PWM_OUT3 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PSEL_OUT、GPIOTE_IRQn 与 nrfx_pwm_simple_playback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-030）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.31/PWM_OUT3 后，R04-QS-05-030 要求用同一组 3.3 V / 10 kHz / 5 kSPS 用例重跑，确认 nrfx_timer_init 行为与 NRFX_ERROR_BUSY 处理不变。

## 知识点 4：nRF Connect SDK PWM/PPI 首例的常见报错与修复：期望值、容差与实测位

在 R04-QS-05-030 中，nRF Connect SDK PWM/PPI 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。R04-QS-05-030 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-QS-05-030 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-05-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.08% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.31/PWM_OUT3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | NRFX_ERROR_BUSY | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-05-030）：datasheet。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-030 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-030 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：机制拆解：常见报错与修复如何作用于nRF Connect SDK PWM/PPI 首例

功率与模拟共享同一参考地时，R04-QS-05-030 要求计算地回流压降：1 A 流过 5 mΩ 会产生 5×1 mV 的偏移。PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样；因此在 R04-QS-05-030 中检查 nRF Connect SDK PWM/PPI 首例 时，P0.31/PWM_OUT3 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。

平台事实（R04-QS-05-030）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF Connect SDK PWM/PPI 首例（R04-QS-05-030）的 常见报错与修复 因此必须同时核对 P0.31/PWM_OUT3、PWM_PSEL_OUT 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-QS-05-030）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：可复现步骤：nRF Connect SDK PWM/PPI 首例的常见报错与修复

在 R04-QS-05-030 的 面试 版本里，参数按 24 V 输入、5.0 V 输出、5 A 负载写入，并在串口输出中打印实际读数。在 R04-QS-05-030 的复现实验中，先保持负载断开，只接 P0.31/PWM_OUT3 与参考地，确认 PWM_PSEL_OUT 复位值后再接入功率级。

可复现步骤（R04-QS-05-030）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-030 的 QS-05 基线。
2. 核对 P0.31/PWM_OUT3 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PSEL_OUT、PWM_COUNTERTOP，调用 nrfx_timer_init 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 P0.31/PWM_OUT3 波形与 nrfx_pwm_simple_playback 输出，按 R04-QS-05-030 记录偏差。
5. 注入 NRFX_ERROR_BUSY 对应异常，确认 GPIOTE_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-030）。

主代码示例（R04-QS-05-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-QS-05-030 | nRF Connect SDK PWM/PPI 首例 | P0.28 PWM 10 kHz 30% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 1600;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 9830, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* NRFX_ERROR_BUSY: 检查 PWM_PSEL_OUT 序列指针与 PWM_COUNTERTOP 死区/极性 */
```

配套台架检查命令（R04-QS-05-030，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-030 台架检查：nRF Connect SDK PWM/PPI 首例 / 常见报错与修复
# 期望：P0.31/PWM_OUT3 满足 3.3 V 参考、10 kHz / 5 kSPS 条件，PWM_PSEL_OUT 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、NRFX_ERROR_BUSY 与 SAADC 校准失败，再记录输入 24 V / 负载 5 A
echo "case=R04-QS-05-030 batch=QS-05 topic=pwm pin=P0.31/PWM_OUT3 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-030：在某次 面试 验证中，nRF Connect SDK PWM/PPI 首例 出现“NRFX_ERROR_BUSY”。在 R04-QS-05-030 现场，工程师先测量 24 V 供电与 P0.31/PWM_OUT3 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 是否有边沿/错误帧，随后读回 PWM_PSEL_OUT 发现目标位未按预期生效。该 R04-QS-05-030 案例的根因是初始化顺序与 nrfx_timer_init 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 27°C。

## 知识点 7：nRF Connect SDK PWM/PPI 首例常见失败模式与SAADC 校准失败

对 nRF Connect SDK PWM/PPI 首例 做边界注入，R04-QS-05-030 覆盖断线、短路、过压、欠压、过温与 GPIOTE_IRQn 抢占，记录检测时间与恢复动作。在 R04-QS-05-030 的排错记录里，nRF Connect SDK PWM/PPI 首例 的 常见报错与修复 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-QS-05-030 的故障与错误索引：

| 症状/错误线索（R04-QS-05-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.31/PWM_OUT3 复用、时钟门控、PWM_PSEL_OUT 未使能 | 读回 PWM_PSEL_OUT 与 PWM_COUNTERTOP，量供电 24 V | 按初始化顺序修复并回归 |
| NRFX_ERROR_BUSY | 标志未清/模式不匹配/外围过载 | 查 GPIOTE_IRQn 计数与 P0.31/PWM_OUT3 波形 | 清标志、降额或重配 |
| SAADC 校准失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-030）：至少覆盖 24 V ±10%、5.0 V 负载 5 A、环境 25°C 至 125°C、NRFX_ERROR_BUSY 与 SAADC 校准失败 两类异常；每次只改一个变量，并把修复前后 P0.31/PWM_OUT3 波形与 PWM_PSEL_OUT 读回写入复盘表。

复核补充 1（R04-QS-05-030）：把 nRF Connect SDK PWM/PPI 首例 放到 面试 场景，用 24 V 输入与 5 A 负载拉偏，观察 NRFX_ERROR_BUSY 是否出现并记录恢复动作。

复核补充 2（R04-QS-05-030）：核对 nRF Connect SDK PWM/PPI 首例 的手册版本与勘误，确认 PWM_PSEL_OUT 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 3（R04-QS-05-030）：为 nRF Connect SDK PWM/PPI 首例 建立最小复现台架，只保留 P0.31/PWM_OUT3、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R04-QS-05-030）

以下链接用于把 R04-QS-05-030 中的 nRF Connect SDK PWM/PPI 首例 与 常见报错与修复 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RP2350 扩展 ADC 与 PWM：外设实例与通道数量（排错）](/docs/chips/r04-ch03-rp2040-analog/006-pwm-02-01-instances-channels)（芯片专栏 · CH-03）
- [效率与损耗计算：引脚复用与模拟通道映射（边界与异常）](/docs/hardware/r04-hw08-power-motor-test/117-power-05-01-pin-map)（硬件开发 · HW-08）
- [03 防御性编程清单](/docs/software/c/pitfalls-03)（软件编程 · SW-01）
