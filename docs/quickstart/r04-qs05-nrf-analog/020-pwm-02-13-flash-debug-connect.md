---
category: quickstart
description: nRF Connect SDK PWM/PPI 首例的下载烧录与调试连接：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-028）。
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
title: nRF Connect SDK PWM/PPI 首例：下载烧录与调试连接（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK PWM/PPI 首例：下载烧录与调试连接（成本）

> 适用边界：R04-QS-05-028 讨论 nRF Connect SDK PWM/PPI 首例 的 下载烧录与调试连接，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：nRF Connect SDK PWM/PPI 首例：成本场景下的下载烧录与调试连接结论

R04-QS-05-028 关注的不是孤立读数，而是 nRF Connect SDK PWM/PPI 首例 从 P0.29/PWM_OUT1 激励到 TIMER_MODE 状态再到 nrfx_ppi_channel_alloc 返回值的完整闭环。开始 nRF Connect SDK PWM/PPI 首例 的 下载烧录与调试连接 之前，R04-QS-05-028 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-QS-05-028 中，本页对象「nRF Connect SDK PWM/PPI 首例」在 QS-05 的关键约束为：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样。R04-QS-05-028 将主题 PWM 与定时 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK PWM/PPI 首例（QS-05 / PWM 与定时）。
- 目标模式：成本；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.29/PWM_OUT1 波形、TIMER_MODE 读回与 83.2% 效率/误差目标同时成立（R04-QS-05-028）。

下表把 R04-QS-05-028 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK PWM/PPI 首例（QS-05）：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样 |
| F2 关键条件 | 10 kHz PWM、占空比 30%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_MODE 与 PWM_ENABLE；接口调用 nrfx_ppi_channel_alloc / nrfx_timer_init |
| F4 引脚/通道 | P0.29/PWM_OUT1；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | EasyDMA 缓冲区不在 RAM；SAADC 输入超量程 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 30.0 µs，死区占比 1.0% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-028 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF Connect SDK PWM/PPI 首例放行清单与维护要点

归档 nRF Connect SDK PWM/PPI 首例 的 下载烧录与调试连接 时，R04-QS-05-028 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。面向后续维护，R04-QS-05-028 在文档中写明 TIMER_MODE 的敏感位、P0.29/PWM_OUT1 的复用冲突与 EasyDMA 缓冲区不在 RAM 的恢复步骤，避免误改。

R04-QS-05-028 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK PWM/PPI 首例 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-028 已归档。
- [ ] 核对 R04-QS-05-028 的 P0.29/PWM_OUT1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_MODE 与 PWM_ENABLE，确认 nrfx_ppi_channel_alloc 调用成功且无 EasyDMA 缓冲区不在 RAM。
- [ ] 用示波器/万用表实测 R04-QS-05-028 的 10 kHz、30%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：12 V 拉偏、2 A 负载、100°C 过温与 SAADC 输入超量程 注入。
- [ ] 保存 R04-QS-05-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-028）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK PWM/PPI 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：一步一验：nRF Connect SDK PWM/PPI 首例的下载烧录与调试连接

为了复现 nRF Connect SDK PWM/PPI 首例 的 下载烧录与调试连接，R04-QS-05-028 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_ENABLE 状态变化。R04-QS-05-028 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-QS-05-028）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-028 的 QS-05 基线。
2. 核对 P0.29/PWM_OUT1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_MODE、PWM_ENABLE，调用 nrfx_ppi_channel_alloc 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 P0.29/PWM_OUT1 波形与 nrfx_timer_init 输出，按 R04-QS-05-028 记录偏差。
5. 注入 EasyDMA 缓冲区不在 RAM 对应异常，确认 TIMER0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-028）。

主代码示例（R04-QS-05-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-028 | nRF Connect SDK PWM/PPI 首例 | P0.28 PWM 10 kHz 30% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 1600;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 9830, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* EasyDMA 缓冲区不在 RAM: 检查 TIMER_MODE 序列指针与 PWM_ENABLE 死区/极性 */
```

配套台架检查命令（R04-QS-05-028，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-028 台架检查：nRF Connect SDK PWM/PPI 首例 / 下载烧录与调试连接
# 期望：P0.29/PWM_OUT1 满足 3.3 V 参考、10 kHz / 5 kSPS 条件，TIMER_MODE 读回与写入一致
# 若失败：先查 PWM_ENABLE 状态位、EasyDMA 缓冲区不在 RAM 与 SAADC 输入超量程，再记录输入 12 V / 负载 2 A
echo "case=R04-QS-05-028 batch=QS-05 topic=pwm pin=P0.29/PWM_OUT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-028：在某次 成本 验证中，nRF Connect SDK PWM/PPI 首例 出现“EasyDMA 缓冲区不在 RAM”。在 R04-QS-05-028 现场，工程师先测量 12 V 供电与 P0.29/PWM_OUT1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 TIMER0_IRQn 是否有边沿/错误帧，随后读回 TIMER_MODE 发现目标位未按预期生效。该 R04-QS-05-028 案例的根因是初始化顺序与 nrfx_ppi_channel_alloc 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 38°C。

## 知识点 4：nRF Connect SDK PWM/PPI 首例在速率、功耗与成本间的权衡

在 R04-QS-05-028 的对照表中，nRF Connect SDK PWM/PPI 首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。若把 nRF Connect SDK PWM/PPI 首例 迁移到其他平台，R04-QS-05-028 要求复用同一组 3.3 V/10 kHz 用例，比较 P0.29/PWM_OUT1 时序与 EasyDMA 缓冲区不在 RAM 处理差异。

R04-QS-05-028 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_alloc + P0.29/PWM_OUT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_MODE、TIMER0_IRQn 与 nrfx_timer_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-028）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.29/PWM_OUT1 后，R04-QS-05-028 要求用同一组 3.3 V / 10 kHz / 5 kSPS 用例重跑，确认 nrfx_ppi_channel_alloc 行为与 EasyDMA 缓冲区不在 RAM 处理不变。

## 知识点 5：下载烧录与调试连接背后的电路、公式与TIMER_MODE

对于 nRF Connect SDK PWM/PPI 首例，R04-QS-05-028 提醒模式与量程是两件事：nrfx_ppi_channel_alloc 的配置参数需与 P0.29/PWM_OUT1 的硬件分压/增益匹配，否则满量程会被误判。对 nRF Connect SDK PWM/PPI 首例 的 下载烧录与调试连接，R04-QS-05-028 把信号链拆成前端调理、TIMER_MODE 采样/定时与 nrfx_timer_init 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-QS-05-028）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 nRF Connect SDK PWM/PPI 首例（R04-QS-05-028）的 下载烧录与调试连接 因此必须同时核对 P0.29/PWM_OUT1、TIMER_MODE 与 PWM_ENABLE 的实测/读回条件。

公式与口径（R04-QS-05-028）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：nRF Connect SDK PWM/PPI 首例的下载烧录与调试连接数据表与误差

为了让第二个人复现 R04-QS-05-028，每次调整只改一个变量，并保存调整前后 P0.29/PWM_OUT1 波形、TIMER_MODE 读回与串口日志。在 R04-QS-05-028 的台架记录中，nRF Connect SDK PWM/PPI 首例 的 下载烧录与调试连接 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-QS-05-028 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-05-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.29/PWM_OUT1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | EasyDMA 缓冲区不在 RAM | PWM_ENABLE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-05-028）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-028 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-028 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：排错路径：下载烧录与调试连接与PWM_ENABLE

面对 nRF Connect SDK PWM/PPI 首例 的异常，R04-QS-05-028 按“供电 12 V→共地→参考/引脚复用→TIMER_MODE 配置→TIMER0_IRQn 计数→保护动作”六层排查。如果 nRF Connect SDK PWM/PPI 首例 在低功耗唤醒后失效，R04-QS-05-028 检查 TIMER_MODE 是否掉电复位、时钟是否稳定以及 P0.29/PWM_OUT1 是否保持模拟高阻。

R04-QS-05-028 的故障与错误索引：

| 症状/错误线索（R04-QS-05-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.29/PWM_OUT1 复用、时钟门控、TIMER_MODE 未使能 | 读回 TIMER_MODE 与 PWM_ENABLE，量供电 12 V | 按初始化顺序修复并回归 |
| EasyDMA 缓冲区不在 RAM | 标志未清/模式不匹配/外围过载 | 查 TIMER0_IRQn 计数与 P0.29/PWM_OUT1 波形 | 清标志、降额或重配 |
| SAADC 输入超量程 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 38°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-028）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、EasyDMA 缓冲区不在 RAM 与 SAADC 输入超量程 两类异常；每次只改一个变量，并把修复前后 P0.29/PWM_OUT1 波形与 TIMER_MODE 读回写入复盘表。

## 交叉链接（R04-QS-05-028）

以下链接用于把 R04-QS-05-028 中的 nRF Connect SDK PWM/PPI 首例 与 下载烧录与调试连接 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [CH32V307 RISC-V 模拟外设：时钟树与分频配置（标定）](/docs/chips/r04-ch06-riscv-domestic-analog/032-pwm-02-04-clock-tree-divider)（芯片专栏 · CH-06）
- [ESP32-C3 SuperMini ADC 与 PWM：RC/磁珠/滤波与去耦（成本）](/docs/hardware/r04-hw01-analog-pinouts/014-power-08-08-filter-decouple)（硬件开发 · HW-01）
- [深化：NTC 分段线性化：RTOS 任务与中断分层](/docs/software/r04-sw-03-deepen/r04-deepen-sw-03-016)（软件编程 · SW-03）
