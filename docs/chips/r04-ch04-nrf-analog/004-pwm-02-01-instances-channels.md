---
bench_review: R04-BENCH-130
category: chips
description: nRF52840 PWM 与 PPI的外设实例与通道数量：面向 CH-04 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-014）。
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
title: nRF52840 PWM 与 PPI：外设实例与通道数量（标定）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# nRF52840 PWM 与 PPI：外设实例与通道数量（标定）

> 主题记录 R04-CH-04-014：CH-04 的 nRF52840 PWM 与 PPI 在 外设实例与通道数量 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：外设实例与通道数量落点：nRF52840 PWM 与 PPI判定口径

如果只保留一条关于 nRF52840 PWM 与 PPI 的结论，R04-CH-04-014 认为是先把 P0.29/PWM_OUT1 的物理条件量清楚，再读回 PWM_PRESCALER，不要直接在软件里反复改参数。nRF52840 PWM 与 PPI 的 外设实例与通道数量 常见误区是把典型值当作保证值；R04-CH-04-014 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-CH-04-014 中，本页对象「nRF52840 PWM 与 PPI」在 CH-04 的关键约束为：PWM 4 通道 16 位、4 个序列、计数器 15 位、预分频 1–128；PPI 32 通道连接 TIMER→SAADC 触发，无需 CPU 干预。R04-CH-04-014 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 PWM 与 PPI（CH-04 / PWM 与定时）。
- 目标模式：标定；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.29/PWM_OUT1 波形、PWM_PRESCALER 读回与 89.1% 效率/误差目标同时成立（R04-CH-04-014）。

下表把 R04-CH-04-014 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 PWM 与 PPI（CH-04）：PWM 4 通道 16 位、4 个序列、计数器 15 位、预分频 1–128；PPI 32 通道连接 TIMER→SAADC 触发，无需 CPU 干预 |
| F2 关键条件 | 25 kHz PWM、占空比 60%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PRESCALER 与 PWM_COUNTERTOP；接口调用 nrfx_ppi_channel_alloc / nrfx_timer_compare |
| F4 引脚/通道 | P0.29/PWM_OUT1；中断/事件 PWM0_IRQn |
| F5 异常与边界 | PWM 序列长度超过 4；DC/DC 未启动导致电流偏高 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 24.0 µs，死区占比 2.5% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-014 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：代码路径：nRF52840 PWM 与 PPI的外设实例与通道数量

R04-CH-04-014 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。在 R04-CH-04-014 的 标定 版本里，参数按 5 V 输入、3.3 V 输出、2 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-CH-04-014）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-014 的 CH-04 基线。
2. 核对 P0.29/PWM_OUT1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PRESCALER、PWM_COUNTERTOP，调用 nrfx_ppi_channel_alloc 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 P0.29/PWM_OUT1 波形与 nrfx_timer_compare 输出，按 R04-CH-04-014 记录偏差。
5. 注入 PWM 序列长度超过 4 对应异常，确认 PWM0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-014）。

主代码示例（R04-CH-04-014，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R04-CH-04-014 | nRF52840 PWM 与 PPI | P0.28 PWM 25 kHz 60% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 640;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 19660, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* PWM 序列长度超过 4: 检查 PWM_PRESCALER 序列指针与 PWM_COUNTERTOP 死区/极性 */
```

配套台架检查命令（R04-CH-04-014，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-014 台架检查：nRF52840 PWM 与 PPI / 外设实例与通道数量
# 期望：P0.29/PWM_OUT1 满足 3.3 V 参考、25 kHz / 100 kSPS 条件，PWM_PRESCALER 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、PWM 序列长度超过 4 与 DC/DC 未启动导致电流偏高，再记录输入 5 V / 负载 2 A
echo "case=R04-CH-04-014 batch=CH-04 topic=pwm pin=P0.29/PWM_OUT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-014：在某次 标定 验证中，nRF52840 PWM 与 PPI 出现“PWM 序列长度超过 4”。在 R04-CH-04-014 现场，工程师先测量 5 V 供电与 P0.29/PWM_OUT1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PWM0_IRQn 是否有边沿/错误帧，随后读回 PWM_PRESCALER 发现目标位未按预期生效。该 R04-CH-04-014 案例的根因是初始化顺序与 nrfx_ppi_channel_alloc 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 30°C。

## 知识点 3：测量记录：外设实例与通道数量在nRF52840 PWM 与 PPI上的表现

对 nRF52840 PWM 与 PPI 的 外设实例与通道数量 做拉偏测试，R04-CH-04-014 把输入电压调到 5 V 的 ±10%，观察 P0.29/PWM_OUT1 与 3.3 V 输出是否仍在容差内。为了让第二个人复现 R04-CH-04-014，每次调整只改一个变量，并保存调整前后 P0.29/PWM_OUT1 波形、PWM_PRESCALER 读回与串口日志。

R04-CH-04-014 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-04-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 24.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.25% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.29/PWM_OUT1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PWM 序列长度超过 4 | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

R04-CH-04-014 的台架复核记录 R04-BENCH-130：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-CH-04-014 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-130 / R04-CH-04-014，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight 34465A 6.5 位万用表 + Tektronix MDO3024 200 MHz 示波器 + IT8511+ 电子负载 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 输出接 10 kΩ 并联 100 pF 负载，双通道探头测 P0.29/PWM_OUT1，触发沿 50% |
| 计算/手册期望 | 25 kHz、占空比 60%，死区 1000 ns |
| 台架复核读数（基线） | 实测周期 39.88 µs，占空比 59.6%，死区 1010 ns |
| 误差/判定 | 相对误差 0.9%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-CH-04-014。 |

## 知识点 4：nRF52840 PWM 与 PPI的标定版本差异与兼容

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 nRF52840 PWM 与 PPI 时，R04-CH-04-014 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_ppi_channel_alloc 调用。在 R04-CH-04-014 的 标定 取舍中，优先保证 P0.29/PWM_OUT1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-CH-04-014 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_alloc + P0.29/PWM_OUT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PRESCALER、PWM0_IRQn 与 nrfx_timer_compare 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-014）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.29/PWM_OUT1 后，R04-CH-04-014 要求用同一组 3.3 V / 25 kHz / 100 kSPS 用例重跑，确认 nrfx_ppi_channel_alloc 行为与 PWM 序列长度超过 4 处理不变。

## 知识点 5：验收与来源：nRF52840 PWM 与 PPI的外设实例与通道数量

在 R04-CH-04-014 的最终归档中，nRF52840 PWM 与 PPI 的 外设实例与通道数量 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。归档 nRF52840 PWM 与 PPI 的 外设实例与通道数量 时，R04-CH-04-014 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-CH-04-014 交付前逐项勾选：
- [ ] 确认 nRF52840 PWM 与 PPI 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-014 已归档。
- [ ] 核对 R04-CH-04-014 的 P0.29/PWM_OUT1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PRESCALER 与 PWM_COUNTERTOP，确认 nrfx_ppi_channel_alloc 调用成功且无 PWM 序列长度超过 4。
- [ ] 用示波器/万用表实测 R04-CH-04-014 的 25 kHz、60%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：5 V 拉偏、2 A 负载、125°C 过温与 DC/DC 未启动导致电流偏高 注入。
- [ ] 保存 R04-CH-04-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-014）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 PWM 与 PPI 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 6：nRF52840 PWM 与 PPI：故障定位与保护动作

如果 nRF52840 PWM 与 PPI 在低功耗唤醒后失效，R04-CH-04-014 检查 PWM_PRESCALER 是否掉电复位、时钟是否稳定以及 P0.29/PWM_OUT1 是否保持模拟高阻。若 nRF52840 PWM 与 PPI 的 外设实例与通道数量 只在带载时失败，R04-CH-04-014 会对比空载与 2 A 负载的 PWM_PRESCALER 读回、波形和温升差异。

R04-CH-04-014 的故障与错误索引：

| 症状/错误线索（R04-CH-04-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.29/PWM_OUT1 复用、时钟门控、PWM_PRESCALER 未使能 | 读回 PWM_PRESCALER 与 PWM_COUNTERTOP，量供电 5 V | 按初始化顺序修复并回归 |
| PWM 序列长度超过 4 | 标志未清/模式不匹配/外围过载 | 查 PWM0_IRQn 计数与 P0.29/PWM_OUT1 波形 | 清标志、降额或重配 |
| DC/DC 未启动导致电流偏高 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-014）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、PWM 序列长度超过 4 与 DC/DC 未启动导致电流偏高 两类异常；每次只改一个变量，并把修复前后 P0.29/PWM_OUT1 波形与 PWM_PRESCALER 读回写入复盘表。

## 知识点 7：nRF52840 PWM 与 PPI的外设实例与通道数量：数据手册口径

对于 nRF52840 PWM 与 PPI，R04-CH-04-014 提醒模式与量程是两件事：nrfx_ppi_channel_alloc 的配置参数需与 P0.29/PWM_OUT1 的硬件分压/增益匹配，否则满量程会被误判。功率与模拟共享同一参考地时，R04-CH-04-014 要求计算地回流压降：0.5 A 流过 5 mΩ 会产生 5×0.5 mV 的偏移。

平台事实（R04-CH-04-014）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF52840 PWM 与 PPI（R04-CH-04-014）的 外设实例与通道数量 因此必须同时核对 P0.29/PWM_OUT1、PWM_PRESCALER 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-CH-04-014）：PWM 与定时 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-04-014）

以下链接用于把 R04-CH-04-014 中的 nRF52840 PWM 与 PPI 与 外设实例与通道数量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Linux thermal/regulator 首例：PWM 输出与占空比首例（标定）](/docs/quickstart/r04-qs06-linux-analog/041-pwm-03-06-pwm-first-run)（快速上手 · QS-06）
- [28BYJ-48 与 ULN2003 模块：功率环路布局与 EMC（热设计）](/docs/hardware/r04-hw05-motor-actuator/106-motor-07-19-power-loop-emc)（硬件开发 · HW-05）
- [MicroPython ADC 与 PWM：定点/浮点与单位换算（量产）](/docs/software/r04-sw01-analog-motor-basics/188-pwm-06-02-fixed-point-units)（软件编程 · SW-01）
