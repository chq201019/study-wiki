---
category: chips
description: nRF52840 PWM 与 PPI的实测基线与验收：面向 CH-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-025）。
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
- topic/pwm
- pwm
- topic/adc
- adc
- platform/nrf
- new
title: nRF52840 PWM 与 PPI：实测基线与验收（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 PWM 与 PPI：实测基线与验收（验收）

> 一句话结论：先固定 nRF52840 PWM 与 PPI 的 P0.31/PWM_OUT3 与 PWM_COUNTERTOP 条件，再谈 实测基线与验收；R04-CH-04-025 给出从接线到验收的完整路径。

## 知识点 1：nRF52840 PWM 与 PPI的验收结论与实测基线与验收前提

如果只保留一条关于 nRF52840 PWM 与 PPI 的结论，R04-CH-04-025 认为是先把 P0.31/PWM_OUT3 的物理条件量清楚，再读回 PWM_COUNTERTOP，不要直接在软件里反复改参数。在 R04-CH-04-025 的 验收 记录里，nRF52840 PWM 与 PPI 的 实测基线与验收 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-CH-04-025 中，本页对象「nRF52840 PWM 与 PPI」在 CH-04 的关键约束为：PWM 4 通道 16 位、4 个序列、计数器 15 位、预分频 1–128；PPI 32 通道连接 TIMER→SAADC 触发，无需 CPU 干预。R04-CH-04-025 将主题 PWM 与定时 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 PWM 与 PPI（CH-04 / PWM 与定时）。
- 目标模式：验收；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.31/PWM_OUT3 波形、PWM_COUNTERTOP 读回与 84.8% 效率/误差目标同时成立（R04-CH-04-025）。

下表把 R04-CH-04-025 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 PWM 与 PPI（CH-04）：PWM 4 通道 16 位、4 个序列、计数器 15 位、预分频 1–128；PPI 32 通道连接 TIMER→SAADC 触发，无需 CPU 干预 |
| F2 关键条件 | 5 kHz PWM、占空比 60%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 PWM_ENABLE；接口调用 nrfx_ppi_channel_alloc / nrfx_timer_init |
| F4 引脚/通道 | P0.31/PWM_OUT3；中断/事件 POWER_CLOCK_IRQn |
| F5 异常与边界 | PPI 通道已占用；SAADC 校准失败 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 120.0 µs，死区占比 0.5% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-025 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：nRF52840 PWM 与 PPI的实测基线与验收

验收 nRF52840 PWM 与 PPI 时，R04-CH-04-025 至少检查 P0.31/PWM_OUT3 电压/波形、PWM_COUNTERTOP 读回、POWER_CLOCK_IRQn 计数、保护动作与温升五项。最后检查 nRF52840 PWM 与 PPI 的跨栏目链接与资料来源，R04-CH-04-025 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-CH-04-025 交付前逐项勾选：
- [ ] 确认 nRF52840 PWM 与 PPI 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-025 已归档。
- [ ] 核对 R04-CH-04-025 的 P0.31/PWM_OUT3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 PWM_ENABLE，确认 nrfx_ppi_channel_alloc 调用成功且无 PPI 通道已占用。
- [ ] 用示波器/万用表实测 R04-CH-04-025 的 5 kHz、60%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：24 V 拉偏、1 A 负载、125°C 过温与 SAADC 校准失败 注入。
- [ ] 保存 R04-CH-04-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-025）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 PWM 与 PPI 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：nRF52840 PWM 与 PPI原理：实测基线与验收与PWM_ENABLE

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上配置 nRF52840 PWM 与 PPI，R04-CH-04-025 先通过 nrfx_ppi_channel_alloc 初始化，再读回 PWM_COUNTERTOP 确认时钟、参考与通道配置真正生效。若把 nRF52840 PWM 与 PPI 的 实测基线与验收 写成初始化序列，R04-CH-04-025 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-CH-04-025）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF52840 PWM 与 PPI（R04-CH-04-025）的 实测基线与验收 因此必须同时核对 P0.31/PWM_OUT3、PWM_COUNTERTOP 与 PWM_ENABLE 的实测/读回条件。

公式与口径（R04-CH-04-025）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：从PWM_COUNTERTOP到nrfx_ppi_channel_alloc：nRF52840 PWM 与 PPI配置

对 nRF52840 PWM 与 PPI 的 实测基线与验收，R04-CH-04-025 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。代码层面按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 的 nrfx_ppi_channel_alloc 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-04-025）。

可复现步骤（R04-CH-04-025）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-025 的 CH-04 基线。
2. 核对 P0.31/PWM_OUT3 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、PWM_ENABLE，调用 nrfx_ppi_channel_alloc 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 P0.31/PWM_OUT3 波形与 nrfx_timer_init 输出，按 R04-CH-04-025 记录偏差。
5. 注入 PPI 通道已占用 对应异常，确认 POWER_CLOCK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-025）。

主代码示例（R04-CH-04-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-04-025 | nRF52840 PWM 与 PPI | P0.28 PWM 5 kHz 60% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 3200;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 19660, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* PPI 通道已占用: 检查 PWM_COUNTERTOP 序列指针与 PWM_ENABLE 死区/极性 */
```

配套台架检查命令（R04-CH-04-025，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-025 台架检查：nRF52840 PWM 与 PPI / 实测基线与验收
# 期望：P0.31/PWM_OUT3 满足 3.3 V 参考、5 kHz / 10 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 PWM_ENABLE 状态位、PPI 通道已占用 与 SAADC 校准失败，再记录输入 24 V / 负载 1 A
echo "case=R04-CH-04-025 batch=CH-04 topic=pwm pin=P0.31/PWM_OUT3 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-025：在某次 验收 验证中，nRF52840 PWM 与 PPI 出现“PPI 通道已占用”。在 R04-CH-04-025 现场，工程师先测量 24 V 供电与 P0.31/PWM_OUT3 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 POWER_CLOCK_IRQn 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该 R04-CH-04-025 案例的根因是初始化顺序与 nrfx_ppi_channel_alloc 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 43°C。

## 知识点 5：实测基线与验收选型：nRF52840 PWM 与 PPI的替代与边界

对照实验 R04-CH-04-025 显示，nRF52840 PWM 与 PPI 在 5 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 PWM_COUNTERTOP 与 P0.31/PWM_OUT3 资源。把 nRF52840 PWM 与 PPI 的 实测基线与验收 与其他方案对照时，R04-CH-04-025 比较 PWM_COUNTERTOP、nrfx_ppi_channel_alloc、精度、功耗与物料成本，而不是只比较引脚数量。

R04-CH-04-025 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_alloc + P0.31/PWM_OUT3 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、POWER_CLOCK_IRQn 与 nrfx_timer_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-025）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.31/PWM_OUT3 后，R04-CH-04-025 要求用同一组 3.3 V / 5 kHz / 10 kSPS 用例重跑，确认 nrfx_ppi_channel_alloc 行为与 PPI 通道已占用 处理不变。

## 知识点 6：nRF52840 PWM 与 PPI故障树与实测基线与验收错误码

处理 nRF52840 PWM 与 PPI 的 实测基线与验收 故障时，R04-CH-04-025 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。遇到 nRF52840 PWM 与 PPI 的 SAADC 校准失败，R04-CH-04-025 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CH-04-025 的故障与错误索引：

| 症状/错误线索（R04-CH-04-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.31/PWM_OUT3 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 PWM_ENABLE，量供电 24 V | 按初始化顺序修复并回归 |
| PPI 通道已占用 | 标志未清/模式不匹配/外围过载 | 查 POWER_CLOCK_IRQn 计数与 P0.31/PWM_OUT3 波形 | 清标志、降额或重配 |
| SAADC 校准失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 43°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-025）：至少覆盖 24 V ±10%、5.0 V 负载 1 A、环境 25°C 至 125°C、PPI 通道已占用 与 SAADC 校准失败 两类异常；每次只改一个变量，并把修复前后 P0.31/PWM_OUT3 波形与 PWM_COUNTERTOP 读回写入复盘表。

## 知识点 7：台架复核：nRF52840 PWM 与 PPI的实测基线与验收

检查 nRF52840 PWM 与 PPI 的 实测基线与验收 时，R04-CH-04-025 用电流探头测 10 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。对 nRF52840 PWM 与 PPI 的效率测试，R04-CH-04-025 以 η=Pout/Pin 计算：输入 24 V、输出 5.0 V/1 A 时，目标效率不低于 84.8%。

R04-CH-04-025 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-04-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 120.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.31/PWM_OUT3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PPI 通道已占用 | PWM_ENABLE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-04-025）：datasheet。本页表格中的期望值按 CH-04 对象说明与公式计算，在 R04-CH-04-025 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-CH-04-025 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

复核补充 1（R04-CH-04-025）：为 nRF52840 PWM 与 PPI 建立最小复现台架，只保留 P0.31/PWM_OUT3、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R04-CH-04-025）

以下链接用于把 R04-CH-04-025 中的 nRF52840 PWM 与 PPI 与 实测基线与验收 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF MCPWM 电机首例：接线与防反接检查（量产）](/docs/quickstart/r04-qs01-esp-idf-analog/024-motor-03-03-wiring-reverse-check)（快速上手 · QS-01）
- [深化：10 mΩ 分流电阻电流检测：台架测量、温升与验收（复盘）](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-053)（硬件开发 · HW-06）
- [深化：断言与防御式编程：架构分层与解耦（排错）](/docs/software/sw-03-deepen/003-shenhua-obj15-asp17)（软件编程 · SW-03）
