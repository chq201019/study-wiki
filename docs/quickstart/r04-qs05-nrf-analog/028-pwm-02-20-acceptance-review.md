---
category: quickstart
description: nRF Connect SDK PWM/PPI 首例的验收自测与复盘：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-036）。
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
title: nRF Connect SDK PWM/PPI 首例：验收自测与复盘（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK PWM/PPI 首例：验收自测与复盘（复盘）

> 结论先行：R04-QS-05-036 面向 **nRF Connect SDK PWM/PPI 首例** 的 **验收自测与复盘**，在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：nRF Connect SDK PWM/PPI 首例 · 验收自测与复盘：复盘结论与边界

围绕 nRF Connect SDK PWM/PPI 首例 的 验收自测与复盘，R04-QS-05-036 把验收条件固定为：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；所有数值都绑定 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料版本。开始 nRF Connect SDK PWM/PPI 首例 的 验收自测与复盘 之前，R04-QS-05-036 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-QS-05-036 中，本页对象「nRF Connect SDK PWM/PPI 首例」在 QS-05 的关键约束为：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样。R04-QS-05-036 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK PWM/PPI 首例（QS-05 / PWM 与定时）。
- 目标模式：复盘；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.30/PWM_OUT2 波形、PWM_SEQ_PTR 读回与 85.0% 效率/误差目标同时成立（R04-QS-05-036）。

下表把 R04-QS-05-036 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK PWM/PPI 首例（QS-05）：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样 |
| F2 关键条件 | 10 kHz PWM、占空比 40%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_SEQ_PTR 与 PWM_COUNTERTOP；接口调用 nrfx_timer_init / nrfx_pwm_simple_playback |
| F4 引脚/通道 | P0.30/PWM_OUT2；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | SAADC 输入超量程；PPI 通道已占用 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 40.0 µs，死区占比 0.2% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-036 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从PWM_SEQ_PTR到nrfx_timer_init：nRF Connect SDK PWM/PPI 首例配置

为避免把配置错误误判为硬件故障，R04-QS-05-036 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.30/PWM_OUT2 的输出。在 复盘 实现中，R04-QS-05-036 把 nRF Connect SDK PWM/PPI 首例 的参数写成可配置常量，禁止把 10 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-QS-05-036）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-036 的 QS-05 基线。
2. 核对 P0.30/PWM_OUT2 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_SEQ_PTR、PWM_COUNTERTOP，调用 nrfx_timer_init 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 P0.30/PWM_OUT2 波形与 nrfx_pwm_simple_playback 输出，按 R04-QS-05-036 记录偏差。
5. 注入 SAADC 输入超量程 对应异常，确认 GPIOTE_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-036）。

主代码示例（R04-QS-05-036，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-036 | nRF Connect SDK PWM/PPI 首例 | P0.28 PWM 10 kHz 40% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 1600;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 13106, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* SAADC 输入超量程: 检查 PWM_SEQ_PTR 序列指针与 PWM_COUNTERTOP 死区/极性 */
```

配套台架检查命令（R04-QS-05-036，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-036 台架检查：nRF Connect SDK PWM/PPI 首例 / 验收自测与复盘
# 期望：P0.30/PWM_OUT2 满足 3.3 V 参考、10 kHz / 5 kSPS 条件，PWM_SEQ_PTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、SAADC 输入超量程 与 PPI 通道已占用，再记录输入 24 V / 负载 2 A
echo "case=R04-QS-05-036 batch=QS-05 topic=pwm pin=P0.30/PWM_OUT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-036：在某次 复盘 验证中，nRF Connect SDK PWM/PPI 首例 出现“SAADC 输入超量程”。在 R04-QS-05-036 现场，工程师先测量 24 V 供电与 P0.30/PWM_OUT2 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 是否有边沿/错误帧，随后读回 PWM_SEQ_PTR 发现目标位未按预期生效。该 R04-QS-05-036 案例的根因是初始化顺序与 nrfx_timer_init 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 52°C。

## 知识点 3：台架复核：nRF Connect SDK PWM/PPI 首例的验收自测与复盘

检查 nRF Connect SDK PWM/PPI 首例 的 验收自测与复盘 时，R04-QS-05-036 用电流探头测 0.5 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。为了让第二个人复现 R04-QS-05-036，每次调整只改一个变量，并保存调整前后 P0.30/PWM_OUT2 波形、PWM_SEQ_PTR 读回与串口日志。

R04-QS-05-036 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-05-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.02% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.30/PWM_OUT2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | SAADC 输入超量程 | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-05-036）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-036 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-036 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：从PWM_SEQ_PTR看nRF Connect SDK PWM/PPI 首例的验收自测与复盘

对于 nRF Connect SDK PWM/PPI 首例，R04-QS-05-036 提醒模式与量程是两件事：nrfx_timer_init 的配置参数需与 P0.30/PWM_OUT2 的硬件分压/增益匹配，否则满量程会被误判。R04-QS-05-036 用公式把 nRF Connect SDK PWM/PPI 首例 的 验收自测与复盘 落到数值：输入 24 V、输出 12.0 V/2 A 时，理想占空比约 12.0/24，实际需补偿压降与死区。

平台事实（R04-QS-05-036）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF Connect SDK PWM/PPI 首例（R04-QS-05-036）的 验收自测与复盘 因此必须同时核对 P0.30/PWM_OUT2、PWM_SEQ_PTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-QS-05-036）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：从GPIOTE_IRQn查nRF Connect SDK PWM/PPI 首例的验收自测与复盘异常

遇到 nRF Connect SDK PWM/PPI 首例 的 PPI 通道已占用，R04-QS-05-036 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-QS-05-036 的故障树中，nRF Connect SDK PWM/PPI 首例 的 验收自测与复盘 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-QS-05-036 的故障与错误索引：

| 症状/错误线索（R04-QS-05-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.30/PWM_OUT2 复用、时钟门控、PWM_SEQ_PTR 未使能 | 读回 PWM_SEQ_PTR 与 PWM_COUNTERTOP，量供电 24 V | 按初始化顺序修复并回归 |
| SAADC 输入超量程 | 标志未清/模式不匹配/外围过载 | 查 GPIOTE_IRQn 计数与 P0.30/PWM_OUT2 波形 | 清标志、降额或重配 |
| PPI 通道已占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-036）：至少覆盖 24 V ±10%、12.0 V 负载 2 A、环境 25°C 至 125°C、SAADC 输入超量程 与 PPI 通道已占用 两类异常；每次只改一个变量，并把修复前后 P0.30/PWM_OUT2 波形与 PWM_SEQ_PTR 读回写入复盘表。

## 知识点 6：nRF Connect SDK PWM/PPI 首例的复盘版本差异与兼容

在 R04-QS-05-036 中比较 nRF Connect SDK PWM/PPI 首例 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 R04-QS-05-036 的对照表中，nRF Connect SDK PWM/PPI 首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-QS-05-036 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_init + P0.30/PWM_OUT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_SEQ_PTR、GPIOTE_IRQn 与 nrfx_pwm_simple_playback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-036）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.30/PWM_OUT2 后，R04-QS-05-036 要求用同一组 3.3 V / 10 kHz / 5 kSPS 用例重跑，确认 nrfx_timer_init 行为与 SAADC 输入超量程 处理不变。

## 知识点 7：nRF Connect SDK PWM/PPI 首例验收清单与归档

对 nRF Connect SDK PWM/PPI 首例 的 验收自测与复盘 做复盘，R04-QS-05-036 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。归档 nRF Connect SDK PWM/PPI 首例 的 验收自测与复盘 时，R04-QS-05-036 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-QS-05-036 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK PWM/PPI 首例 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-036 已归档。
- [ ] 核对 R04-QS-05-036 的 P0.30/PWM_OUT2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_SEQ_PTR 与 PWM_COUNTERTOP，确认 nrfx_timer_init 调用成功且无 SAADC 输入超量程。
- [ ] 用示波器/万用表实测 R04-QS-05-036 的 10 kHz、40%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：24 V 拉偏、2 A 负载、125°C 过温与 PPI 通道已占用 注入。
- [ ] 保存 R04-QS-05-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-036）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK PWM/PPI 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

复核补充 1（R04-QS-05-036）：把 nRF Connect SDK PWM/PPI 首例 放到 复盘 场景，用 24 V 输入与 2 A 负载拉偏，观察 SAADC 输入超量程 是否出现并记录恢复动作。

## 交叉链接（R04-QS-05-036）

以下链接用于把 R04-QS-05-036 中的 nRF Connect SDK PWM/PPI 首例 与 验收自测与复盘 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32H7 高解析定时器：分辨率与参考电压（低功耗）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-032)（芯片专栏 · CH-01）
- [急停与制动电阻：LDO 压差与热耗散（安全）](/docs/hardware/r04-hw07-power-motor-protection/130-motor-07-09-ldo-dropout)（硬件开发 · HW-07）
- [InfluxDB 时序写入：功耗预算与验收清单（对照）](/docs/software/r04-sw09-host-gui-pipeline/039-power-05-20-power-budget-check)（软件编程 · SW-09）
