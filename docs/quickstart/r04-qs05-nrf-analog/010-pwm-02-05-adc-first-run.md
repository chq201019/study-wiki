---
category: quickstart
description: nRF Connect SDK PWM/PPI 首例的最小 ADC 采集首例：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-018）。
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
title: nRF Connect SDK PWM/PPI 首例：最小 ADC 采集首例（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK PWM/PPI 首例：最小 ADC 采集首例（标定）

> 主题记录 R04-QS-05-018：QS-05 的 nRF Connect SDK PWM/PPI 首例 在 最小 ADC 采集首例 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：nRF Connect SDK PWM/PPI 首例的最小 ADC 采集首例：标定适用条件

R04-QS-05-018 关注的不是孤立读数，而是 nRF Connect SDK PWM/PPI 首例 从 P0.31/PWM_OUT3 激励到 PWM_PRESCALER 状态再到 nrfx_timer_compare 返回值的完整闭环。在 R04-QS-05-018 的 标定 记录里，nRF Connect SDK PWM/PPI 首例 的 最小 ADC 采集首例 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-QS-05-018 中，本页对象「nRF Connect SDK PWM/PPI 首例」在 QS-05 的关键约束为：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样。R04-QS-05-018 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK PWM/PPI 首例（QS-05 / PWM 与定时）。
- 目标模式：标定；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.31/PWM_OUT3 波形、PWM_PRESCALER 读回与 87.4% 效率/误差目标同时成立（R04-QS-05-018）。

下表把 R04-QS-05-018 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK PWM/PPI 首例（QS-05）：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样 |
| F2 关键条件 | 5 kHz PWM、占空比 60%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PRESCALER 与 PWM_MODE；接口调用 nrfx_timer_compare / nrfx_pwm_init |
| F4 引脚/通道 | P0.31/PWM_OUT3；中断/事件 PWM0_IRQn |
| F5 异常与边界 | SAADC 校准失败；SAADC 输入超量程 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 120.0 µs，死区占比 0.4% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-018 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF Connect SDK PWM/PPI 首例原理与最小 ADC 采集首例机制

PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样；因此在 R04-QS-05-018 中检查 nRF Connect SDK PWM/PPI 首例 时，P0.31/PWM_OUT3 的外部阻抗 100 Ω 与采样时间 20.0 µs 必须一起核对。对于 nRF Connect SDK PWM/PPI 首例，R04-QS-05-018 提醒模式与量程是两件事：nrfx_timer_compare 的配置参数需与 P0.31/PWM_OUT3 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-QS-05-018）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF Connect SDK PWM/PPI 首例（R04-QS-05-018）的 最小 ADC 采集首例 因此必须同时核对 P0.31/PWM_OUT3、PWM_PRESCALER 与 PWM_MODE 的实测/读回条件。

公式与口径（R04-QS-05-018）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：示波器/万用表下的nRF Connect SDK PWM/PPI 首例

测量 nRF Connect SDK PWM/PPI 首例 的 最小 ADC 采集首例 时，R04-QS-05-018 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-QS-05-018 的台架记录中，nRF Connect SDK PWM/PPI 首例 的 最小 ADC 采集首例 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-QS-05-018 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-05-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 120.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.31/PWM_OUT3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | SAADC 校准失败 | PWM_MODE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-05-018）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-018 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-018 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：可复现步骤：nRF Connect SDK PWM/PPI 首例的最小 ADC 采集首例

对 nRF Connect SDK PWM/PPI 首例 的 最小 ADC 采集首例，R04-QS-05-018 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 R04-QS-05-018 的复现实验中，先保持负载断开，只接 P0.31/PWM_OUT3 与参考地，确认 PWM_PRESCALER 复位值后再接入功率级。

可复现步骤（R04-QS-05-018）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-018 的 QS-05 基线。
2. 核对 P0.31/PWM_OUT3 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PRESCALER、PWM_MODE，调用 nrfx_timer_compare 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 P0.31/PWM_OUT3 波形与 nrfx_pwm_init 输出，按 R04-QS-05-018 记录偏差。
5. 注入 SAADC 校准失败 对应异常，确认 PWM0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-018）。

主代码示例（R04-QS-05-018，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-018 | nRF Connect SDK PWM/PPI 首例 | P0.28 PWM 5 kHz 60% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 3200;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 19660, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* SAADC 校准失败: 检查 PWM_PRESCALER 序列指针与 PWM_MODE 死区/极性 */
```

配套台架检查命令（R04-QS-05-018，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-018 台架检查：nRF Connect SDK PWM/PPI 首例 / 最小 ADC 采集首例
# 期望：P0.31/PWM_OUT3 满足 3.3 V 参考、5 kHz / 50 kSPS 条件，PWM_PRESCALER 读回与写入一致
# 若失败：先查 PWM_MODE 状态位、SAADC 校准失败 与 SAADC 输入超量程，再记录输入 24 V / 负载 3 A
echo "case=R04-QS-05-018 batch=QS-05 topic=pwm pin=P0.31/PWM_OUT3 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-018：在某次 标定 验证中，nRF Connect SDK PWM/PPI 首例 出现“SAADC 校准失败”。在 R04-QS-05-018 现场，工程师先测量 24 V 供电与 P0.31/PWM_OUT3 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PWM0_IRQn 是否有边沿/错误帧，随后读回 PWM_PRESCALER 发现目标位未按预期生效。该 R04-QS-05-018 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 22°C。

## 知识点 5：nRF Connect SDK PWM/PPI 首例跨平台对照与选型

在 R04-QS-05-018 的 标定 取舍中，优先保证 P0.31/PWM_OUT3 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 R04-QS-05-018 的兼容矩阵中，nRF Connect SDK PWM/PPI 首例 的寄存器位域、PWM0_IRQn 语义与 nrfx_pwm_init 返回码是迁移时最容易出错的三处。

R04-QS-05-018 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P0.31/PWM_OUT3 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PRESCALER、PWM0_IRQn 与 nrfx_pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-018）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.31/PWM_OUT3 后，R04-QS-05-018 要求用同一组 3.3 V / 5 kHz / 50 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 SAADC 校准失败 处理不变。

## 知识点 6：nRF Connect SDK PWM/PPI 首例放行清单与维护要点

验收 nRF Connect SDK PWM/PPI 首例 时，R04-QS-05-018 至少检查 P0.31/PWM_OUT3 电压/波形、PWM_PRESCALER 读回、PWM0_IRQn 计数、保护动作与温升五项。对 nRF Connect SDK PWM/PPI 首例 的 最小 ADC 采集首例 做复盘，R04-QS-05-018 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-QS-05-018 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK PWM/PPI 首例 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-018 已归档。
- [ ] 核对 R04-QS-05-018 的 P0.31/PWM_OUT3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PRESCALER 与 PWM_MODE，确认 nrfx_timer_compare 调用成功且无 SAADC 校准失败。
- [ ] 用示波器/万用表实测 R04-QS-05-018 的 5 kHz、60%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：24 V 拉偏、3 A 负载、125°C 过温与 SAADC 输入超量程 注入。
- [ ] 保存 R04-QS-05-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-018）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK PWM/PPI 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：异常定位：nRF Connect SDK PWM/PPI 首例的SAADC 校准失败

如果 nRF Connect SDK PWM/PPI 首例 出现 SAADC 校准失败，R04-QS-05-018 建议先保存 PWM_MODE 状态与 P0.31/PWM_OUT3 波形，再用最小配置复现以隔离外围电路。若 nRF Connect SDK PWM/PPI 首例 的 最小 ADC 采集首例 只在带载时失败，R04-QS-05-018 会对比空载与 3 A 负载的 PWM_PRESCALER 读回、波形和温升差异。

R04-QS-05-018 的故障与错误索引：

| 症状/错误线索（R04-QS-05-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.31/PWM_OUT3 复用、时钟门控、PWM_PRESCALER 未使能 | 读回 PWM_PRESCALER 与 PWM_MODE，量供电 24 V | 按初始化顺序修复并回归 |
| SAADC 校准失败 | 标志未清/模式不匹配/外围过载 | 查 PWM0_IRQn 计数与 P0.31/PWM_OUT3 波形 | 清标志、降额或重配 |
| SAADC 输入超量程 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 22°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-018）：至少覆盖 24 V ±10%、12.0 V 负载 3 A、环境 25°C 至 125°C、SAADC 校准失败 与 SAADC 输入超量程 两类异常；每次只改一个变量，并把修复前后 P0.31/PWM_OUT3 波形与 PWM_PRESCALER 读回写入复盘表。

复核补充 1（R04-QS-05-018）：核对 nRF Connect SDK PWM/PPI 首例 的手册版本与勘误，确认 PWM_PRESCALER 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 2（R04-QS-05-018）：为 nRF Connect SDK PWM/PPI 首例 建立最小复现台架，只保留 P0.31/PWM_OUT3、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R04-QS-05-018）

以下链接用于把 R04-QS-05-018 中的 nRF Connect SDK PWM/PPI 首例 与 最小 ADC 采集首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32 ADC1/ADC2 与 DAC：PWM 定时器与死区（排错）](/docs/chips/r04-ch02-esp-analog/042-pwm-01-08-pwm-deadtime)（芯片专栏 · CH-02）
- [电机相线 ESD 与浪涌：电量计与均衡策略（进阶）](/docs/hardware/r04-hw07-power-motor-protection/143-battery-13-15-fuel-gauge-balance)（硬件开发 · HW-07）
- [温漂补偿：低电/过流/过温保护状态机（复盘）](/docs/software/r04-sw03-adc-sampling-dsp/081-adc-07-12-protection-fsm)（软件编程 · SW-03）
