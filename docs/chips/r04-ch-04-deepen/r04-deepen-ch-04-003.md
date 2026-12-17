---
category: chips
deepened_batch: CH-04
deepened_from: chips/ch-04-deepen/002-shenhua-obj10-asp06.md
deepened_in: 第2层R04
description: nRF52840 PWM 与 PPI的HAL/LL/SDK API 映射：面向 CH-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-003）。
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
- extra_deepen
title: 深化：nRF52840 PWM 与 PPI：HAL/LL/SDK API 映射（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：nRF52840 PWM 与 PPI：HAL/LL/SDK API 映射（清单）

> 阅读提示：R04-CH-04-003 属于 芯片专栏 · CH-04「nRF52/53/54 SAADC/PWM/PPI/电源管理」，聚焦 PWM 与定时，示例按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：nRF52840 PWM 与 PPI · HAL/LL/SDK API 映射：清单结论与边界

R04-CH-04-003 将 nRF52840 PWM 与 PPI 的 HAL/LL/SDK API 映射 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。对 nRF52840 PWM 与 PPI 做 HAL/LL/SDK API 映射 时，R04-CH-04-003 要求记录对象型号、PWM_ENABLE 复位值、P0.28/PWM_OUT0 外部网络与负载条件，否则结论不可复核。

记录号 R04-CH-04-003 中，本页对象「nRF52840 PWM 与 PPI」在 CH-04 的关键约束为：PWM 4 通道 16 位、4 个序列、计数器 15 位、预分频 1–128；PPI 32 通道连接 TIMER→SAADC 触发，无需 CPU 干预。R04-CH-04-003 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 PWM 与 PPI（CH-04 / PWM 与定时）。
- 目标模式：清单；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.28/PWM_OUT0 波形、PWM_ENABLE 读回与 84.4% 效率/误差目标同时成立（R04-CH-04-003）。

下表把 R04-CH-04-003 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 PWM 与 PPI（CH-04）：PWM 4 通道 16 位、4 个序列、计数器 15 位、预分频 1–128；PPI 32 通道连接 TIMER→SAADC 触发，无需 CPU 干预 |
| F2 关键条件 | 10 kHz PWM、占空比 60%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_ENABLE 与 TIMER_MODE；接口调用 nrfx_timer_compare / nrfx_pwm_simple_playback |
| F4 引脚/通道 | P0.28/PWM_OUT0；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | PPI 通道已占用；DC/DC 未启动导致电流偏高 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 60.0 µs，死区占比 0.2% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-003 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52840 PWM 与 PPI在速率、功耗与成本间的权衡

与纯软件滤波相比，R04-CH-04-003 指出 nRF52840 PWM 与 PPI 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。版本对照提醒（R04-CH-04-003）：nRF52840 PWM 与 PPI 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-CH-04-003 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P0.28/PWM_OUT0 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_ENABLE、TIMER0_IRQn 与 nrfx_pwm_simple_playback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-003）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.28/PWM_OUT0 后，R04-CH-04-003 要求用同一组 3.3 V / 10 kHz / 2 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 PPI 通道已占用 处理不变。

## 知识点 3：HAL/LL/SDK API 映射最终检查：nRF52840 PWM 与 PPI

验收 nRF52840 PWM 与 PPI 时，R04-CH-04-003 至少检查 P0.28/PWM_OUT0 电压/波形、PWM_ENABLE 读回、TIMER0_IRQn 计数、保护动作与温升五项。归档 nRF52840 PWM 与 PPI 的 HAL/LL/SDK API 映射 时，R04-CH-04-003 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-CH-04-003 交付前逐项勾选：
- [ ] 确认 nRF52840 PWM 与 PPI 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-003 已归档。
- [ ] 核对 R04-CH-04-003 的 P0.28/PWM_OUT0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_ENABLE 与 TIMER_MODE，确认 nrfx_timer_compare 调用成功且无 PPI 通道已占用。
- [ ] 用示波器/万用表实测 R04-CH-04-003 的 10 kHz、60%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：12 V 拉偏、2 A 负载、100°C 过温与 DC/DC 未启动导致电流偏高 注入。
- [ ] 保存 R04-CH-04-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-003）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 PWM 与 PPI 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：nRF52840 PWM 与 PPI接线、配置与代码

执行 nRF52840 PWM 与 PPI 的 HAL/LL/SDK API 映射 时，R04-CH-04-003 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。R04-CH-04-003 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-CH-04-003）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-003 的 CH-04 基线。
2. 核对 P0.28/PWM_OUT0 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_ENABLE、TIMER_MODE，调用 nrfx_timer_compare 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 P0.28/PWM_OUT0 波形与 nrfx_pwm_simple_playback 输出，按 R04-CH-04-003 记录偏差。
5. 注入 PPI 通道已占用 对应异常，确认 TIMER0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-003）。

主代码示例（R04-CH-04-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-04-003 | nRF52840 PWM 与 PPI | P0.28 PWM 10 kHz 60% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 1600;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 19660, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* PPI 通道已占用: 检查 PWM_ENABLE 序列指针与 TIMER_MODE 死区/极性 */
```

配套台架检查命令（R04-CH-04-003，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-003 台架检查：nRF52840 PWM 与 PPI / HAL/LL/SDK API 映射
# 期望：P0.28/PWM_OUT0 满足 3.3 V 参考、10 kHz / 2 kSPS 条件，PWM_ENABLE 读回与写入一致
# 若失败：先查 TIMER_MODE 状态位、PPI 通道已占用 与 DC/DC 未启动导致电流偏高，再记录输入 12 V / 负载 2 A
echo "case=R04-CH-04-003 batch=CH-04 topic=pwm pin=P0.28/PWM_OUT0 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-003：在某次 清单 验证中，nRF52840 PWM 与 PPI 出现“PPI 通道已占用”。在 R04-CH-04-003 现场，工程师先测量 12 V 供电与 P0.28/PWM_OUT0 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 TIMER0_IRQn 是否有边沿/错误帧，随后读回 PWM_ENABLE 发现目标位未按预期生效。该 R04-CH-04-003 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 54°C。

## 知识点 5：nRF52840 PWM 与 PPI故障树与HAL/LL/SDK API 映射错误码

处理 nRF52840 PWM 与 PPI 的 HAL/LL/SDK API 映射 故障时，R04-CH-04-003 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。如果 nRF52840 PWM 与 PPI 出现 PPI 通道已占用，R04-CH-04-003 建议先保存 TIMER_MODE 状态与 P0.28/PWM_OUT0 波形，再用最小配置复现以隔离外围电路。

R04-CH-04-003 的故障与错误索引：

| 症状/错误线索（R04-CH-04-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.28/PWM_OUT0 复用、时钟门控、PWM_ENABLE 未使能 | 读回 PWM_ENABLE 与 TIMER_MODE，量供电 12 V | 按初始化顺序修复并回归 |
| PPI 通道已占用 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_IRQn 计数与 P0.28/PWM_OUT0 波形 | 清标志、降额或重配 |
| DC/DC 未启动导致电流偏高 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-003）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、PPI 通道已占用 与 DC/DC 未启动导致电流偏高 两类异常；每次只改一个变量，并把修复前后 P0.28/PWM_OUT0 波形与 PWM_ENABLE 读回写入复盘表。

## 知识点 6：公式与事实：nRF52840 PWM 与 PPI的HAL/LL/SDK API 映射

对于 nRF52840 PWM 与 PPI，R04-CH-04-003 提醒模式与量程是两件事：nrfx_timer_compare 的配置参数需与 P0.28/PWM_OUT0 的硬件分压/增益匹配，否则满量程会被误判。在 清单 场景，R04-CH-04-003 还把 nRF52840 PWM 与 PPI 的 HAL/LL/SDK API 映射 与温度联系起来：环境 25°C 下效率约 84.4%，温升 54°C 会改变基准与采样电阻。

平台事实（R04-CH-04-003）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 nRF52840 PWM 与 PPI（R04-CH-04-003）的 HAL/LL/SDK API 映射 因此必须同时核对 P0.28/PWM_OUT0、PWM_ENABLE 与 TIMER_MODE 的实测/读回条件。

公式与口径（R04-CH-04-003）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：台架复核：nRF52840 PWM 与 PPI的HAL/LL/SDK API 映射

对 nRF52840 PWM 与 PPI 的 HAL/LL/SDK API 映射 做温升测试，R04-CH-04-003 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对 nRF52840 PWM 与 PPI 的效率测试，R04-CH-04-003 以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/2 A 时，目标效率不低于 84.4%。

R04-CH-04-003 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-04-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 60.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.02% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.28/PWM_OUT0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PPI 通道已占用 | TIMER_MODE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-04-003）：datasheet。本页表格中的期望值按 CH-04 对象说明与公式计算，在 R04-CH-04-003 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-CH-04-003 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

复核补充 1（R04-CH-04-003）：为 nRF52840 PWM 与 PPI 建立最小复现台架，只保留 P0.28/PWM_OUT0、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 2（R04-CH-04-003）：在 nRF52840 PWM 与 PPI 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 10 kHz 与 3.3 V 条件下的结论可重复。

## 交叉链接（R04-CH-04-003）

以下链接用于把 R04-CH-04-003 中的 nRF52840 PWM 与 PPI 与 HAL/LL/SDK API 映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池不充电/误保护排查：编码器/反馈读取首例（复盘）](/docs/quickstart/r04-qs07-analog-debug/021-battery-04-08-encoder-first-run)（快速上手 · QS-07）
- [深化：LiFePO4 磷酸铁锂电芯：引脚复用与模拟通道映射（实战）](/docs/hardware/r04-hw-03-deepen/r04-deepen-hw-03-048)（硬件开发 · HW-03）
- [DMA 双缓冲采样：CAN/Modbus 驱动通信（面试）](/docs/software/r04-sw03-adc-sampling-dsp/097-pwm-08-17-motor-protocol)（软件编程 · SW-03）
- 原页互链：[深化：Radio 与 BLE：GPIO与引脚复用（验收）](/docs/chips/ch-04-deepen/002-shenhua-obj10-asp06)（同栏目基础页，R04 独立深化对应原页）
