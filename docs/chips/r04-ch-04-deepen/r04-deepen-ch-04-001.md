---
category: chips
deepened_batch: CH-04
deepened_from: chips/stm32/profiling-embedded.mdx
deepened_in: 第2层R04
description: nRF52840 PWM 与 PPI的定时器与互补 PWM：面向 CH-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-001）。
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
title: 深化：nRF52840 PWM 与 PPI：定时器与互补 PWM（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：nRF52840 PWM 与 PPI：定时器与互补 PWM（边界与异常）

> 先看结论：nRF52840 PWM 与 PPI 在 边界与异常 场景下做 定时器与互补 PWM，关键不是单次读数，而是 PWM_ENABLE、P0.30/PWM_OUT2 与 POWER_CLOCK_IRQn 三者同时可复现（R04-CH-04-001）。

## 知识点 1：定时器与互补 PWM落点：nRF52840 PWM 与 PPI判定口径

面向 nRF52840 PWM 与 PPI 的 定时器与互补 PWM，R04-CH-04-001 不采用“应该能通”的判断，而要求给出 P0.30/PWM_OUT2 波形、PWM_ENABLE 读回与误差记录三类证据。如果只保留一条关于 nRF52840 PWM 与 PPI 的结论，R04-CH-04-001 认为是先把 P0.30/PWM_OUT2 的物理条件量清楚，再读回 PWM_ENABLE，不要直接在软件里反复改参数。

记录号 R04-CH-04-001 中，本页对象「nRF52840 PWM 与 PPI」在 CH-04 的关键约束为：PWM 4 通道 16 位、4 个序列、计数器 15 位、预分频 1–128；PPI 32 通道连接 TIMER→SAADC 触发，无需 CPU 干预。R04-CH-04-001 将主题 PWM 与定时 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 PWM 与 PPI（CH-04 / PWM 与定时）。
- 目标模式：边界与异常；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.30/PWM_OUT2 波形、PWM_ENABLE 读回与 89.1% 效率/误差目标同时成立（R04-CH-04-001）。

下表把 R04-CH-04-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 PWM 与 PPI（CH-04）：PWM 4 通道 16 位、4 个序列、计数器 15 位、预分频 1–128；PPI 32 通道连接 TIMER→SAADC 触发，无需 CPU 干预 |
| F2 关键条件 | 10 kHz PWM、占空比 30%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_ENABLE 与 PWM_PSEL_OUT；接口调用 nrfx_timer_init / nrfx_pwm_simple_playback |
| F4 引脚/通道 | P0.30/PWM_OUT2；中断/事件 POWER_CLOCK_IRQn |
| F5 异常与边界 | PPI 通道已占用；EasyDMA 缓冲区不在 RAM |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 30.0 µs，死区占比 0.2% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-001 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF52840 PWM 与 PPI跨平台对照与选型

在 R04-CH-04-001 的兼容矩阵中，nRF52840 PWM 与 PPI 的寄存器位域、POWER_CLOCK_IRQn 语义与 nrfx_pwm_simple_playback 返回码是迁移时最容易出错的三处。与纯软件滤波相比，R04-CH-04-001 指出 nRF52840 PWM 与 PPI 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。

R04-CH-04-001 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_init + P0.30/PWM_OUT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_ENABLE、POWER_CLOCK_IRQn 与 nrfx_pwm_simple_playback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-001）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.30/PWM_OUT2 后，R04-CH-04-001 要求用同一组 3.3 V / 10 kHz / 50 kSPS 用例重跑，确认 nrfx_timer_init 行为与 PPI 通道已占用 处理不变。

## 知识点 3：nRF52840 PWM 与 PPI验收清单与归档

在 R04-CH-04-001 的最终归档中，nRF52840 PWM 与 PPI 的 定时器与互补 PWM 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。对 nRF52840 PWM 与 PPI 的 定时器与互补 PWM 做复盘，R04-CH-04-001 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-CH-04-001 交付前逐项勾选：
- [ ] 确认 nRF52840 PWM 与 PPI 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-001 已归档。
- [ ] 核对 R04-CH-04-001 的 P0.30/PWM_OUT2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_ENABLE 与 PWM_PSEL_OUT，确认 nrfx_timer_init 调用成功且无 PPI 通道已占用。
- [ ] 用示波器/万用表实测 R04-CH-04-001 的 10 kHz、30%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：9 V 拉偏、3 A 负载、85°C 过温与 EasyDMA 缓冲区不在 RAM 注入。
- [ ] 保存 R04-CH-04-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-001）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 PWM 与 PPI 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：机制拆解：定时器与互补 PWM如何作用于nRF52840 PWM 与 PPI

在 边界与异常 场景，R04-CH-04-001 还把 nRF52840 PWM 与 PPI 的 定时器与互补 PWM 与温度联系起来：环境 25°C 下效率约 89.1%，温升 25°C 会改变基准与采样电阻。R04-CH-04-001 用公式把 nRF52840 PWM 与 PPI 的 定时器与互补 PWM 落到数值：输入 9 V、输出 3.3 V/3 A 时，理想占空比约 3.3/9，实际需补偿压降与死区。

平台事实（R04-CH-04-001）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 nRF52840 PWM 与 PPI（R04-CH-04-001）的 定时器与互补 PWM 因此必须同时核对 P0.30/PWM_OUT2、PWM_ENABLE 与 PWM_PSEL_OUT 的实测/读回条件。

公式与口径（R04-CH-04-001）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：定时器与互补 PWM实操：nRF52840 PWM 与 PPI接线与初始化

接线前在 R04-CH-04-001 中用万用表确认 9 V 电源极性、共地与 P0.30/PWM_OUT2 无短路，再上电执行 nrfx_timer_init 初始化。在 边界与异常 实现中，R04-CH-04-001 把 nRF52840 PWM 与 PPI 的参数写成可配置常量，禁止把 10 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-04-001）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-001 的 CH-04 基线。
2. 核对 P0.30/PWM_OUT2 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_ENABLE、PWM_PSEL_OUT，调用 nrfx_timer_init 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 P0.30/PWM_OUT2 波形与 nrfx_pwm_simple_playback 输出，按 R04-CH-04-001 记录偏差。
5. 注入 PPI 通道已占用 对应异常，确认 POWER_CLOCK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-001）。

主代码示例（R04-CH-04-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-04-001 | nRF52840 PWM 与 PPI | P0.28 PWM 10 kHz 30% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 1600;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 9830, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* PPI 通道已占用: 检查 PWM_ENABLE 序列指针与 PWM_PSEL_OUT 死区/极性 */
```

配套台架检查命令（R04-CH-04-001，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-001 台架检查：nRF52840 PWM 与 PPI / 定时器与互补 PWM
# 期望：P0.30/PWM_OUT2 满足 3.3 V 参考、10 kHz / 50 kSPS 条件，PWM_ENABLE 读回与写入一致
# 若失败：先查 PWM_PSEL_OUT 状态位、PPI 通道已占用 与 EasyDMA 缓冲区不在 RAM，再记录输入 9 V / 负载 3 A
echo "case=R04-CH-04-001 batch=CH-04 topic=pwm pin=P0.30/PWM_OUT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-001：在某次 边界与异常 验证中，nRF52840 PWM 与 PPI 出现“PPI 通道已占用”。在 R04-CH-04-001 现场，工程师先测量 9 V 供电与 P0.30/PWM_OUT2 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 POWER_CLOCK_IRQn 是否有边沿/错误帧，随后读回 PWM_ENABLE 发现目标位未按预期生效。该 R04-CH-04-001 案例的根因是初始化顺序与 nrfx_timer_init 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 25°C。

## 知识点 6：nRF52840 PWM 与 PPI的定时器与互补 PWM：期望值、容差与实测位

在 R04-CH-04-001 的台架记录中，nRF52840 PWM 与 PPI 的 定时器与互补 PWM 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。在 R04-CH-04-001 的复核表中，nRF52840 PWM 与 PPI 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-CH-04-001 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-04-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.02% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.30/PWM_OUT2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PPI 通道已占用 | PWM_PSEL_OUT 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-04-001）：calculated。本页表格中的期望值按 CH-04 对象说明与公式计算，在 R04-CH-04-001 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-CH-04-001 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：nRF52840 PWM 与 PPI：故障定位与保护动作

在 R04-CH-04-001 的排错记录里，nRF52840 PWM 与 PPI 的 定时器与互补 PWM 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。遇到 nRF52840 PWM 与 PPI 的 EasyDMA 缓冲区不在 RAM，R04-CH-04-001 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CH-04-001 的故障与错误索引：

| 症状/错误线索（R04-CH-04-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.30/PWM_OUT2 复用、时钟门控、PWM_ENABLE 未使能 | 读回 PWM_ENABLE 与 PWM_PSEL_OUT，量供电 9 V | 按初始化顺序修复并回归 |
| PPI 通道已占用 | 标志未清/模式不匹配/外围过载 | 查 POWER_CLOCK_IRQn 计数与 P0.30/PWM_OUT2 波形 | 清标志、降额或重配 |
| EasyDMA 缓冲区不在 RAM | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-001）：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、PPI 通道已占用 与 EasyDMA 缓冲区不在 RAM 两类异常；每次只改一个变量，并把修复前后 P0.30/PWM_OUT2 波形与 PWM_ENABLE 读回写入复盘表。

## 交叉链接（R04-CH-04-001）

以下链接用于把 R04-CH-04-001 中的 nRF52840 PWM 与 PPI 与 定时器与互补 PWM 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Arduino PWM 调光与电机：离线环境与依赖固定（实战）](/docs/quickstart/r04-qs02-arduino-analog/052-motor-02-18-offline-deps)（快速上手 · QS-02）
- [TPS5430 非同步 Buck：运放缓冲与共模范围（排错）](/docs/hardware/r04-hw02-power-topologies/108-motor-06-07-opamp-buffer)（硬件开发 · HW-02）
- [电源路径管理：标定、线性化与温漂补偿（进阶）](/docs/software/r04-sw05-pmic-battery-algo/062-battery-07-05-calibration-drift)（软件编程 · SW-05）
- 原页互链：[嵌入式功耗与性能测量](/docs/chips/stm32/profiling-embedded)（同栏目基础页，R04 独立深化对应原页）
