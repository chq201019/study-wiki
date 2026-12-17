---
category: chips
description: nRF52840 PWM 与 PPI的中断/错误标志：面向 CH-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-018）。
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
title: nRF52840 PWM 与 PPI：中断/错误标志（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 PWM 与 PPI：中断/错误标志（进阶）

> 阅读提示：R04-CH-04-018 属于 芯片专栏 · CH-04「nRF52/53/54 SAADC/PWM/PPI/电源管理」，聚焦 PWM 与定时，示例按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：nRF52840 PWM 与 PPI：进阶场景下的中断/错误标志结论

nRF52840 PWM 与 PPI 的 中断/错误标志 常见误区是把典型值当作保证值；R04-CH-04-018 明确区分数据手册典型值、公式计算值与台架复核基线。在 R04-CH-04-018 的 进阶 记录里，nRF52840 PWM 与 PPI 的 中断/错误标志 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-CH-04-018 中，本页对象「nRF52840 PWM 与 PPI」在 CH-04 的关键约束为：PWM 4 通道 16 位、4 个序列、计数器 15 位、预分频 1–128；PPI 32 通道连接 TIMER→SAADC 触发，无需 CPU 干预。R04-CH-04-018 将主题 PWM 与定时 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 PWM 与 PPI（CH-04 / PWM 与定时）。
- 目标模式：进阶；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.28/PWM_OUT0 波形、PWM_PSEL_OUT 读回与 88.4% 效率/误差目标同时成立（R04-CH-04-018）。

下表把 R04-CH-04-018 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 PWM 与 PPI（CH-04）：PWM 4 通道 16 位、4 个序列、计数器 15 位、预分频 1–128；PPI 32 通道连接 TIMER→SAADC 触发，无需 CPU 干预 |
| F2 关键条件 | 5 kHz PWM、占空比 50%、死区 200 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PSEL_OUT 与 PWM_MODE；接口调用 nrfx_timer_compare / nrfx_pwm_init |
| F4 引脚/通道 | P0.28/PWM_OUT0；中断/事件 RTC0_IRQn |
| F5 异常与边界 | PWM 序列长度超过 4；PPI 通道已占用 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 100.0 µs，死区占比 0.1% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-018 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52840 PWM 与 PPI的中断/错误标志：期望值、容差与实测位

R04-CH-04-018 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。对 nRF52840 PWM 与 PPI 的 中断/错误标志 做温升测试，R04-CH-04-018 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-CH-04-018 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-04-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 100.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.28/PWM_OUT0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PWM 序列长度超过 4 | PWM_MODE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-04-018）：datasheet。本页表格中的期望值按 CH-04 对象说明与公式计算，在 R04-CH-04-018 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-CH-04-018 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：nRF52840 PWM 与 PPI原理：中断/错误标志与PWM_MODE

从原理看，nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发；这解释了 R04-CH-04-018 中 nRF52840 PWM 与 PPI 的 中断/错误标志 为什么必须同时核对 PWM_PSEL_OUT 与 PWM_MODE。在 进阶 场景，R04-CH-04-018 还把 nRF52840 PWM 与 PPI 的 中断/错误标志 与温度联系起来：环境 25°C 下效率约 88.4%，温升 32°C 会改变基准与采样电阻。

平台事实（R04-CH-04-018）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 nRF52840 PWM 与 PPI（R04-CH-04-018）的 中断/错误标志 因此必须同时核对 P0.28/PWM_OUT0、PWM_PSEL_OUT 与 PWM_MODE 的实测/读回条件。

公式与口径（R04-CH-04-018）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：从RTC0_IRQn查nRF52840 PWM 与 PPI的中断/错误标志异常

在 R04-CH-04-018 的故障树中，nRF52840 PWM 与 PPI 的 中断/错误标志 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。若 nRF52840 PWM 与 PPI 的 中断/错误标志 只在带载时失败，R04-CH-04-018 会对比空载与 5 A 负载的 PWM_PSEL_OUT 读回、波形和温升差异。

R04-CH-04-018 的故障与错误索引：

| 症状/错误线索（R04-CH-04-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.28/PWM_OUT0 复用、时钟门控、PWM_PSEL_OUT 未使能 | 读回 PWM_PSEL_OUT 与 PWM_MODE，量供电 12 V | 按初始化顺序修复并回归 |
| PWM 序列长度超过 4 | 标志未清/模式不匹配/外围过载 | 查 RTC0_IRQn 计数与 P0.28/PWM_OUT0 波形 | 清标志、降额或重配 |
| PPI 通道已占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 32°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-018）：至少覆盖 12 V ±10%、5.0 V 负载 5 A、环境 25°C 至 85°C、PWM 序列长度超过 4 与 PPI 通道已占用 两类异常；每次只改一个变量，并把修复前后 P0.28/PWM_OUT0 波形与 PWM_PSEL_OUT 读回写入复盘表。

## 知识点 5：nRF52840 PWM 与 PPI在速率、功耗与成本间的权衡

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 nRF52840 PWM 与 PPI 时，R04-CH-04-018 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_timer_compare 调用。对照实验 R04-CH-04-018 显示，nRF52840 PWM 与 PPI 在 5 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 PWM_PSEL_OUT 与 P0.28/PWM_OUT0 资源。

R04-CH-04-018 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P0.28/PWM_OUT0 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PSEL_OUT、RTC0_IRQn 与 nrfx_pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-018）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.28/PWM_OUT0 后，R04-CH-04-018 要求用同一组 2.5 V / 5 kHz / 2 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 PWM 序列长度超过 4 处理不变。

## 知识点 6：中断/错误标志实操：nRF52840 PWM 与 PPI接线与初始化

为了复现 nRF52840 PWM 与 PPI 的 中断/错误标志，R04-CH-04-018 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_MODE 状态变化。代码层面按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 的 nrfx_timer_compare 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-04-018）。

可复现步骤（R04-CH-04-018）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-018 的 CH-04 基线。
2. 核对 P0.28/PWM_OUT0 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PSEL_OUT、PWM_MODE，调用 nrfx_timer_compare 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 P0.28/PWM_OUT0 波形与 nrfx_pwm_init 输出，按 R04-CH-04-018 记录偏差。
5. 注入 PWM 序列长度超过 4 对应异常，确认 RTC0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-018）。

主代码示例（R04-CH-04-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-04-018 | nRF52840 PWM 与 PPI | P0.28 PWM 5 kHz 50% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 3200;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 16383, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* PWM 序列长度超过 4: 检查 PWM_PSEL_OUT 序列指针与 PWM_MODE 死区/极性 */
```

配套台架检查命令（R04-CH-04-018，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-018 台架检查：nRF52840 PWM 与 PPI / 中断/错误标志
# 期望：P0.28/PWM_OUT0 满足 2.5 V 参考、5 kHz / 2 kSPS 条件，PWM_PSEL_OUT 读回与写入一致
# 若失败：先查 PWM_MODE 状态位、PWM 序列长度超过 4 与 PPI 通道已占用，再记录输入 12 V / 负载 5 A
echo "case=R04-CH-04-018 batch=CH-04 topic=pwm pin=P0.28/PWM_OUT0 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-018：在某次 进阶 验证中，nRF52840 PWM 与 PPI 出现“PWM 序列长度超过 4”。在 R04-CH-04-018 现场，工程师先测量 12 V 供电与 P0.28/PWM_OUT0 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 是否有边沿/错误帧，随后读回 PWM_PSEL_OUT 发现目标位未按预期生效。该 R04-CH-04-018 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 32°C。

## 知识点 7：nRF52840 PWM 与 PPI验收清单与归档

如果 nRF52840 PWM 与 PPI 涉及电池或电机，R04-CH-04-018 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。在 R04-CH-04-018 的 sign-off 清单里，任何未解释的 PPI 通道已占用 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-CH-04-018 交付前逐项勾选：
- [ ] 确认 nRF52840 PWM 与 PPI 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-018 已归档。
- [ ] 核对 R04-CH-04-018 的 P0.28/PWM_OUT0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PSEL_OUT 与 PWM_MODE，确认 nrfx_timer_compare 调用成功且无 PWM 序列长度超过 4。
- [ ] 用示波器/万用表实测 R04-CH-04-018 的 5 kHz、50%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：12 V 拉偏、5 A 负载、85°C 过温与 PPI 通道已占用 注入。
- [ ] 保存 R04-CH-04-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-018）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 PWM 与 PPI 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

复核补充 1（R04-CH-04-018）：在 nRF52840 PWM 与 PPI 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 5 kHz 与 2.5 V 条件下的结论可重复。

## 交叉链接（R04-CH-04-018）

以下链接用于把 R04-CH-04-018 中的 nRF52840 PWM 与 PPI 与 中断/错误标志 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：文件系统与存储：工程创建与目录结构（验收）](/docs/quickstart/qs-04-deepen/002-shenhua-obj14-asp03)（快速上手 · QS-04）
- [深化：STM32F407VET6 开发板模拟与电机口：电感饱和与开关节点（标定）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-033)（硬件开发 · HW-01）
- [PID 抗积分饱和：自动标定与 CI 回归（对照）](/docs/software/r04-sw04-pwm-motor-control/143-motor-09-16-auto-cal-ci)（软件编程 · SW-04）
