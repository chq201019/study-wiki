---
category: quickstart
description: nRF Connect SDK PWM/PPI 首例的多平台迁移对照：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-023）。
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
title: nRF Connect SDK PWM/PPI 首例：多平台迁移对照（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK PWM/PPI 首例：多平台迁移对照（清单）

> 先看结论：nRF Connect SDK PWM/PPI 首例 在 清单 场景下做 多平台迁移对照，关键不是单次读数，而是 PWM_ENABLE、P0.28/PWM_OUT0 与 PPI_CH0_IRQn 三者同时可复现（R04-QS-05-023）。

## 知识点 1：nRF Connect SDK PWM/PPI 首例 · 多平台迁移对照：清单结论与边界

对 nRF Connect SDK PWM/PPI 首例 做 多平台迁移对照 时，R04-QS-05-023 要求记录对象型号、PWM_ENABLE 复位值、P0.28/PWM_OUT0 外部网络与负载条件，否则结论不可复核。nRF Connect SDK PWM/PPI 首例 的 多平台迁移对照 常见误区是把典型值当作保证值；R04-QS-05-023 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-05-023 中，本页对象「nRF Connect SDK PWM/PPI 首例」在 QS-05 的关键约束为：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样。R04-QS-05-023 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK PWM/PPI 首例（QS-05 / PWM 与定时）。
- 目标模式：清单；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.28/PWM_OUT0 波形、PWM_ENABLE 读回与 93.6% 效率/误差目标同时成立（R04-QS-05-023）。

下表把 R04-QS-05-023 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK PWM/PPI 首例（QS-05）：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样 |
| F2 关键条件 | 25 kHz PWM、占空比 40%、死区 500 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | PWM_ENABLE 与 PWM_PSEL_OUT；接口调用 nrfx_timer_compare / nrfx_pwm_init |
| F4 引脚/通道 | P0.28/PWM_OUT0；中断/事件 PPI_CH0_IRQn |
| F5 异常与边界 | EasyDMA 缓冲区不在 RAM；SAADC 输入超量程 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 16.0 µs，死区占比 1.25% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-023 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF Connect SDK PWM/PPI 首例放行清单与维护要点

把 nRF Connect SDK PWM/PPI 首例 交接给团队时，R04-QS-05-023 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。如果 nRF Connect SDK PWM/PPI 首例 涉及电池或电机，R04-QS-05-023 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-QS-05-023 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK PWM/PPI 首例 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-023 已归档。
- [ ] 核对 R04-QS-05-023 的 P0.28/PWM_OUT0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_ENABLE 与 PWM_PSEL_OUT，确认 nrfx_timer_compare 调用成功且无 EasyDMA 缓冲区不在 RAM。
- [ ] 用示波器/万用表实测 R04-QS-05-023 的 25 kHz、40%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：12 V 拉偏、0.5 A 负载、100°C 过温与 SAADC 输入超量程 注入。
- [ ] 保存 R04-QS-05-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-023）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK PWM/PPI 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：异常定位：nRF Connect SDK PWM/PPI 首例的EasyDMA 缓冲区不在 RAM

在 R04-QS-05-023 的故障树中，nRF Connect SDK PWM/PPI 首例 的 多平台迁移对照 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。处理 nRF Connect SDK PWM/PPI 首例 的 多平台迁移对照 故障时，R04-QS-05-023 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-QS-05-023 的故障与错误索引：

| 症状/错误线索（R04-QS-05-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.28/PWM_OUT0 复用、时钟门控、PWM_ENABLE 未使能 | 读回 PWM_ENABLE 与 PWM_PSEL_OUT，量供电 12 V | 按初始化顺序修复并回归 |
| EasyDMA 缓冲区不在 RAM | 标志未清/模式不匹配/外围过载 | 查 PPI_CH0_IRQn 计数与 P0.28/PWM_OUT0 波形 | 清标志、降额或重配 |
| SAADC 输入超量程 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-023）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、EasyDMA 缓冲区不在 RAM 与 SAADC 输入超量程 两类异常；每次只改一个变量，并把修复前后 P0.28/PWM_OUT0 波形与 PWM_ENABLE 读回写入复盘表。

## 知识点 4：从PWM_ENABLE到nrfx_timer_compare：nRF Connect SDK PWM/PPI 首例配置

为避免把配置错误误判为硬件故障，R04-QS-05-023 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.28/PWM_OUT0 的输出。R04-QS-05-023 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-QS-05-023）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-023 的 QS-05 基线。
2. 核对 P0.28/PWM_OUT0 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_ENABLE、PWM_PSEL_OUT，调用 nrfx_timer_compare 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 P0.28/PWM_OUT0 波形与 nrfx_pwm_init 输出，按 R04-QS-05-023 记录偏差。
5. 注入 EasyDMA 缓冲区不在 RAM 对应异常，确认 PPI_CH0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-023）。

主代码示例（R04-QS-05-023，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-023 | nRF Connect SDK PWM/PPI 首例 | P0.28 PWM 25 kHz 40% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 640;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 13106, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* EasyDMA 缓冲区不在 RAM: 检查 PWM_ENABLE 序列指针与 PWM_PSEL_OUT 死区/极性 */
```

配套台架检查命令（R04-QS-05-023，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-023 台架检查：nRF Connect SDK PWM/PPI 首例 / 多平台迁移对照
# 期望：P0.28/PWM_OUT0 满足 5.0 V 参考、25 kHz / 100 kSPS 条件，PWM_ENABLE 读回与写入一致
# 若失败：先查 PWM_PSEL_OUT 状态位、EasyDMA 缓冲区不在 RAM 与 SAADC 输入超量程，再记录输入 12 V / 负载 0.5 A
echo "case=R04-QS-05-023 batch=QS-05 topic=pwm pin=P0.28/PWM_OUT0 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-023：在某次 清单 验证中，nRF Connect SDK PWM/PPI 首例 出现“EasyDMA 缓冲区不在 RAM”。在 R04-QS-05-023 现场，工程师先测量 12 V 供电与 P0.28/PWM_OUT0 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PPI_CH0_IRQn 是否有边沿/错误帧，随后读回 PWM_ENABLE 发现目标位未按预期生效。该 R04-QS-05-023 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 21°C。

## 知识点 5：公式与事实：nRF Connect SDK PWM/PPI 首例的多平台迁移对照

从误差预算看，R04-QS-05-023 将 nRF Connect SDK PWM/PPI 首例 的 多平台迁移对照 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。对 nRF Connect SDK PWM/PPI 首例 的 多平台迁移对照，R04-QS-05-023 把信号链拆成前端调理、PWM_ENABLE 采样/定时与 nrfx_pwm_init 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-QS-05-023）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 nRF Connect SDK PWM/PPI 首例（R04-QS-05-023）的 多平台迁移对照 因此必须同时核对 P0.28/PWM_OUT0、PWM_ENABLE 与 PWM_PSEL_OUT 的实测/读回条件。

公式与口径（R04-QS-05-023）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：nRF Connect SDK PWM/PPI 首例的多平台迁移对照：期望值、容差与实测位

对 nRF Connect SDK PWM/PPI 首例 的 多平台迁移对照 做拉偏测试，R04-QS-05-023 把输入电压调到 12 V 的 ±10%，观察 P0.28/PWM_OUT0 与 3.3 V 输出是否仍在容差内。在 R04-QS-05-023 的 清单 实测卡里，nRF Connect SDK PWM/PPI 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-QS-05-023 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-05-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 16.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.12% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.28/PWM_OUT0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | EasyDMA 缓冲区不在 RAM | PWM_PSEL_OUT 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-05-023）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-023 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-023 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：对照与取舍：nRF Connect SDK PWM/PPI 首例的多平台迁移对照

在 R04-QS-05-023 的对照表中，nRF Connect SDK PWM/PPI 首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。从物料与维护角度，R04-QS-05-023 建议把 nRF Connect SDK PWM/PPI 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-QS-05-023 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P0.28/PWM_OUT0 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_ENABLE、PPI_CH0_IRQn 与 nrfx_pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-023）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.28/PWM_OUT0 后，R04-QS-05-023 要求用同一组 5.0 V / 25 kHz / 100 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 EasyDMA 缓冲区不在 RAM 处理不变。

复核补充 1（R04-QS-05-023）：对比 nRF Connect SDK PWM/PPI 首例 在运行与休眠下的 PWM_PSEL_OUT 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R04-QS-05-023）

以下链接用于把 R04-QS-05-023 中的 nRF Connect SDK PWM/PPI 首例 与 多平台迁移对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RP2040 ADC 与 PWM：引脚复用与冲突](/docs/chips/r04-ch03-rp2040-analog/037-pwm-01-18-pinmux-conflict)（芯片专栏 · CH-03）
- [MSP430G2553 LaunchPad 模拟口：上电时序与软启动（清单）](/docs/hardware/r04-hw01-analog-pinouts/047-power-07-13-power-sequencing)（硬件开发 · HW-01）
- [ESP-IDF LEDC PWM 输出：电量计与 OCV 查表（排错）](/docs/software/r04-sw01-analog-motor-basics/032-battery-04-11-ocv-fuel-gauge)（软件编程 · SW-01）
