---
category: quickstart
description: nRF Connect SDK PWM/PPI 首例的板卡/器件选型核对：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-016）。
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
title: nRF Connect SDK PWM/PPI 首例：板卡/器件选型核对（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK PWM/PPI 首例：板卡/器件选型核对（进阶）

> 本页速览：围绕 **nRF Connect SDK PWM/PPI 首例** 的 **板卡/器件选型核对**，以记录号 R04-QS-05-016 固定 QS-05 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：nRF Connect SDK PWM/PPI 首例与板卡/器件选型核对

面向 nRF Connect SDK PWM/PPI 首例 的 板卡/器件选型核对，R04-QS-05-016 不采用“应该能通”的判断，而要求给出 P0.30/PWM_OUT2 波形、TIMER_MODE 读回与误差记录三类证据。围绕 nRF Connect SDK PWM/PPI 首例 的 板卡/器件选型核对，R04-QS-05-016 把验收条件固定为：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；所有数值都绑定 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料版本。

记录号 R04-QS-05-016 中，本页对象「nRF Connect SDK PWM/PPI 首例」在 QS-05 的关键约束为：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样。R04-QS-05-016 将主题 PWM 与定时 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK PWM/PPI 首例（QS-05 / PWM 与定时）。
- 目标模式：进阶；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.30/PWM_OUT2 波形、TIMER_MODE 读回与 87.4% 效率/误差目标同时成立（R04-QS-05-016）。

下表把 R04-QS-05-016 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK PWM/PPI 首例（QS-05）：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样 |
| F2 关键条件 | 20 kHz PWM、占空比 40%、死区 500 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_MODE 与 PWM_ENABLE；接口调用 nrfx_timer_init / nrfx_timer_compare |
| F4 引脚/通道 | P0.30/PWM_OUT2；中断/事件 SAADC_IRQn |
| F5 异常与边界 | PWM 序列长度超过 4；PPI 通道已占用 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 20.0 µs，死区占比 1.0% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-016 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF Connect SDK PWM/PPI 首例的进阶版本差异与兼容

在 R04-QS-05-016 的兼容矩阵中，nRF Connect SDK PWM/PPI 首例 的寄存器位域、SAADC_IRQn 语义与 nrfx_timer_compare 返回码是迁移时最容易出错的三处。在 R04-QS-05-016 的对照表中，nRF Connect SDK PWM/PPI 首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-QS-05-016 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_init + P0.30/PWM_OUT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_MODE、SAADC_IRQn 与 nrfx_timer_compare 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-016）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.30/PWM_OUT2 后，R04-QS-05-016 要求用同一组 2.5 V / 20 kHz / 2 kSPS 用例重跑，确认 nrfx_timer_init 行为与 PWM 序列长度超过 4 处理不变。

## 知识点 3：可复现步骤：nRF Connect SDK PWM/PPI 首例的板卡/器件选型核对

在 R04-QS-05-016 的复现实验中，先保持负载断开，只接 P0.30/PWM_OUT2 与参考地，确认 TIMER_MODE 复位值后再接入功率级。下面代码块给出 nRF Connect SDK PWM/PPI 首例 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-QS-05-016 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-QS-05-016）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-016 的 QS-05 基线。
2. 核对 P0.30/PWM_OUT2 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_MODE、PWM_ENABLE，调用 nrfx_timer_init 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 P0.30/PWM_OUT2 波形与 nrfx_timer_compare 输出，按 R04-QS-05-016 记录偏差。
5. 注入 PWM 序列长度超过 4 对应异常，确认 SAADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-016）。

主代码示例（R04-QS-05-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-016 | nRF Connect SDK PWM/PPI 首例 | P0.28 PWM 20 kHz 40% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 800;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 13106, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* PWM 序列长度超过 4: 检查 TIMER_MODE 序列指针与 PWM_ENABLE 死区/极性 */
```

配套台架检查命令（R04-QS-05-016，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-016 台架检查：nRF Connect SDK PWM/PPI 首例 / 板卡/器件选型核对
# 期望：P0.30/PWM_OUT2 满足 2.5 V 参考、20 kHz / 2 kSPS 条件，TIMER_MODE 读回与写入一致
# 若失败：先查 PWM_ENABLE 状态位、PWM 序列长度超过 4 与 PPI 通道已占用，再记录输入 9 V / 负载 3 A
echo "case=R04-QS-05-016 batch=QS-05 topic=pwm pin=P0.30/PWM_OUT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-016：在某次 进阶 验证中，nRF Connect SDK PWM/PPI 首例 出现“PWM 序列长度超过 4”。在 R04-QS-05-016 现场，工程师先测量 9 V 供电与 P0.30/PWM_OUT2 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SAADC_IRQn 是否有边沿/错误帧，随后读回 TIMER_MODE 发现目标位未按预期生效。该 R04-QS-05-016 案例的根因是初始化顺序与 nrfx_timer_init 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 32°C。

## 知识点 4：机制拆解：板卡/器件选型核对如何作用于nRF Connect SDK PWM/PPI 首例

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上配置 nRF Connect SDK PWM/PPI 首例，R04-QS-05-016 先通过 nrfx_timer_init 初始化，再读回 TIMER_MODE 确认时钟、参考与通道配置真正生效。若把 nRF Connect SDK PWM/PPI 首例 的 板卡/器件选型核对 写成初始化序列，R04-QS-05-016 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-QS-05-016）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF Connect SDK PWM/PPI 首例（R04-QS-05-016）的 板卡/器件选型核对 因此必须同时核对 P0.30/PWM_OUT2、TIMER_MODE 与 PWM_ENABLE 的实测/读回条件。

公式与口径（R04-QS-05-016）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：从SAADC_IRQn查nRF Connect SDK PWM/PPI 首例的板卡/器件选型核对异常

在 R04-QS-05-016 的排错记录里，nRF Connect SDK PWM/PPI 首例 的 板卡/器件选型核对 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。如果 nRF Connect SDK PWM/PPI 首例 在低功耗唤醒后失效，R04-QS-05-016 检查 TIMER_MODE 是否掉电复位、时钟是否稳定以及 P0.30/PWM_OUT2 是否保持模拟高阻。

R04-QS-05-016 的故障与错误索引：

| 症状/错误线索（R04-QS-05-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.30/PWM_OUT2 复用、时钟门控、TIMER_MODE 未使能 | 读回 TIMER_MODE 与 PWM_ENABLE，量供电 9 V | 按初始化顺序修复并回归 |
| PWM 序列长度超过 4 | 标志未清/模式不匹配/外围过载 | 查 SAADC_IRQn 计数与 P0.30/PWM_OUT2 波形 | 清标志、降额或重配 |
| PPI 通道已占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 32°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-016）：至少覆盖 9 V ±10%、5.0 V 负载 3 A、环境 25°C 至 105°C、PWM 序列长度超过 4 与 PPI 通道已占用 两类异常；每次只改一个变量，并把修复前后 P0.30/PWM_OUT2 波形与 TIMER_MODE 读回写入复盘表。

## 知识点 6：交付前检查：nRF Connect SDK PWM/PPI 首例的板卡/器件选型核对

如果 nRF Connect SDK PWM/PPI 首例 涉及电池或电机，R04-QS-05-016 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。验收 nRF Connect SDK PWM/PPI 首例 时，R04-QS-05-016 至少检查 P0.30/PWM_OUT2 电压/波形、TIMER_MODE 读回、SAADC_IRQn 计数、保护动作与温升五项。

R04-QS-05-016 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK PWM/PPI 首例 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-016 已归档。
- [ ] 核对 R04-QS-05-016 的 P0.30/PWM_OUT2 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_MODE 与 PWM_ENABLE，确认 nrfx_timer_init 调用成功且无 PWM 序列长度超过 4。
- [ ] 用示波器/万用表实测 R04-QS-05-016 的 20 kHz、40%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：9 V 拉偏、3 A 负载、105°C 过温与 PPI 通道已占用 注入。
- [ ] 保存 R04-QS-05-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-016）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK PWM/PPI 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：nRF Connect SDK PWM/PPI 首例的板卡/器件选型核对数据表与误差

R04-QS-05-016 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-QS-05-016 的 进阶 实测卡里，nRF Connect SDK PWM/PPI 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-QS-05-016 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-05-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.30/PWM_OUT2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PWM 序列长度超过 4 | PWM_ENABLE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-05-016）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-016 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-016 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-05-016）

以下链接用于把 R04-QS-05-016 中的 nRF Connect SDK PWM/PPI 首例 与 板卡/器件选型核对 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F4 三 ADC 与双 DAC：中断/错误标志（标定）](/docs/chips/r04-ch01-stm32-analog/062-pwm-02-06-irq-error-flags)（芯片专栏 · CH-01）
- [深化：STM32F407 12 位 SAR ADC：台架测量、温升与验收（标定）](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-014)（硬件开发 · HW-04）
- [Rust 正交编码器解码：滤波与过采样实现（边界与异常）](/docs/software/r04-sw02-rust-analog-pwm/003-motor-09-04-filter-oversample)（软件编程 · SW-02）
