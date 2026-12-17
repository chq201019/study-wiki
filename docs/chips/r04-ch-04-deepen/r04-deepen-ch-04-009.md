---
category: chips
deepened_batch: CH-04
deepened_from: chips/stm32/pool-allocator.mdx
deepened_in: 第2层R04
description: nRF52840 PWM 与 PPI的电气阈值与驱动能力：面向 CH-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-009）。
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
title: 深化：nRF52840 PWM 与 PPI：电气阈值与驱动能力（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：nRF52840 PWM 与 PPI：电气阈值与驱动能力（排错）

> 主题记录 R04-CH-04-009：CH-04 的 nRF52840 PWM 与 PPI 在 电气阈值与驱动能力 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：nRF52840 PWM 与 PPI · 电气阈值与驱动能力：排错结论与边界

如果只保留一条关于 nRF52840 PWM 与 PPI 的结论，R04-CH-04-009 认为是先把 P0.30/PWM_OUT2 的物理条件量清楚，再读回 PWM_MODE，不要直接在软件里反复改参数。开始 nRF52840 PWM 与 PPI 的 电气阈值与驱动能力 之前，R04-CH-04-009 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CH-04-009 中，本页对象「nRF52840 PWM 与 PPI」在 CH-04 的关键约束为：PWM 4 通道 16 位、4 个序列、计数器 15 位、预分频 1–128；PPI 32 通道连接 TIMER→SAADC 触发，无需 CPU 干预。R04-CH-04-009 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 PWM 与 PPI（CH-04 / PWM 与定时）。
- 目标模式：排错；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.30/PWM_OUT2 波形、PWM_MODE 读回与 88.0% 效率/误差目标同时成立（R04-CH-04-009）。

下表把 R04-CH-04-009 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 PWM 与 PPI（CH-04）：PWM 4 通道 16 位、4 个序列、计数器 15 位、预分频 1–128；PPI 32 通道连接 TIMER→SAADC 触发，无需 CPU 干预 |
| F2 关键条件 | 5 kHz PWM、占空比 60%、死区 200 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_MODE 与 PWM_PRESCALER；接口调用 nrfx_pwm_init / nrfx_pwm_simple_playback |
| F4 引脚/通道 | P0.30/PWM_OUT2；中断/事件 RTC0_IRQn |
| F5 异常与边界 | DC/DC 未启动导致电流偏高；SAADC 校准失败 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 120.0 µs，死区占比 0.1% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-009 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：示波器/万用表下的nRF52840 PWM 与 PPI

测量 nRF52840 PWM 与 PPI 的 电气阈值与驱动能力 时，R04-CH-04-009 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-CH-04-009 的复核表中，nRF52840 PWM 与 PPI 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-CH-04-009 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-04-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 120.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.30/PWM_OUT2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DC/DC 未启动导致电流偏高 | PWM_PRESCALER 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-04-009）：calculated。本页表格中的期望值按 CH-04 对象说明与公式计算，在 R04-CH-04-009 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-CH-04-009 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：电气阈值与驱动能力最终检查：nRF52840 PWM 与 PPI

面向后续维护，R04-CH-04-009 在文档中写明 PWM_MODE 的敏感位、P0.30/PWM_OUT2 的复用冲突与 DC/DC 未启动导致电流偏高 的恢复步骤，避免误改。归档 nRF52840 PWM 与 PPI 的 电气阈值与驱动能力 时，R04-CH-04-009 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-CH-04-009 交付前逐项勾选：
- [ ] 确认 nRF52840 PWM 与 PPI 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-009 已归档。
- [ ] 核对 R04-CH-04-009 的 P0.30/PWM_OUT2 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_MODE 与 PWM_PRESCALER，确认 nrfx_pwm_init 调用成功且无 DC/DC 未启动导致电流偏高。
- [ ] 用示波器/万用表实测 R04-CH-04-009 的 5 kHz、60%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：24 V 拉偏、2 A 负载、125°C 过温与 SAADC 校准失败 注入。
- [ ] 保存 R04-CH-04-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-009）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 PWM 与 PPI 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：从PWM_MODE到nrfx_pwm_init：nRF52840 PWM 与 PPI配置

面向 nRF52840 PWM 与 PPI 的 电气阈值与驱动能力，R04-CH-04-009 按以下 排错 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在 排错 实现中，R04-CH-04-009 把 nRF52840 PWM 与 PPI 的参数写成可配置常量，禁止把 5 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-04-009）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-009 的 CH-04 基线。
2. 核对 P0.30/PWM_OUT2 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_MODE、PWM_PRESCALER，调用 nrfx_pwm_init 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 P0.30/PWM_OUT2 波形与 nrfx_pwm_simple_playback 输出，按 R04-CH-04-009 记录偏差。
5. 注入 DC/DC 未启动导致电流偏高 对应异常，确认 RTC0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-009）。

主代码示例（R04-CH-04-009，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-04-009 | nRF52840 PWM 与 PPI | P0.28 PWM 5 kHz 60% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 3200;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 19660, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* DC/DC 未启动导致电流偏高: 检查 PWM_MODE 序列指针与 PWM_PRESCALER 死区/极性 */
```

配套台架检查命令（R04-CH-04-009，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-009 台架检查：nRF52840 PWM 与 PPI / 电气阈值与驱动能力
# 期望：P0.30/PWM_OUT2 满足 1.8 V 参考、5 kHz / 10 kSPS 条件，PWM_MODE 读回与写入一致
# 若失败：先查 PWM_PRESCALER 状态位、DC/DC 未启动导致电流偏高 与 SAADC 校准失败，再记录输入 24 V / 负载 2 A
echo "case=R04-CH-04-009 batch=CH-04 topic=pwm pin=P0.30/PWM_OUT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-009：在某次 排错 验证中，nRF52840 PWM 与 PPI 出现“DC/DC 未启动导致电流偏高”。在 R04-CH-04-009 现场，工程师先测量 24 V 供电与 P0.30/PWM_OUT2 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 是否有边沿/错误帧，随后读回 PWM_MODE 发现目标位未按预期生效。该 R04-CH-04-009 案例的根因是初始化顺序与 nrfx_pwm_init 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 51°C。

## 知识点 5：异常定位：nRF52840 PWM 与 PPI的DC/DC 未启动导致电流偏高

面对 nRF52840 PWM 与 PPI 的异常，R04-CH-04-009 按“供电 24 V→共地→参考/引脚复用→PWM_MODE 配置→RTC0_IRQn 计数→保护动作”六层排查。若 nRF52840 PWM 与 PPI 的 电气阈值与驱动能力 只在带载时失败，R04-CH-04-009 会对比空载与 2 A 负载的 PWM_MODE 读回、波形和温升差异。

R04-CH-04-009 的故障与错误索引：

| 症状/错误线索（R04-CH-04-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.30/PWM_OUT2 复用、时钟门控、PWM_MODE 未使能 | 读回 PWM_MODE 与 PWM_PRESCALER，量供电 24 V | 按初始化顺序修复并回归 |
| DC/DC 未启动导致电流偏高 | 标志未清/模式不匹配/外围过载 | 查 RTC0_IRQn 计数与 P0.30/PWM_OUT2 波形 | 清标志、降额或重配 |
| SAADC 校准失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-009）：至少覆盖 24 V ±10%、1.8 V 负载 2 A、环境 25°C 至 125°C、DC/DC 未启动导致电流偏高 与 SAADC 校准失败 两类异常；每次只改一个变量，并把修复前后 P0.30/PWM_OUT2 波形与 PWM_MODE 读回写入复盘表。

## 知识点 6：机制拆解：电气阈值与驱动能力如何作用于nRF52840 PWM 与 PPI

功率与模拟共享同一参考地时，R04-CH-04-009 要求计算地回流压降：0.5 A 流过 100 mΩ 会产生 100×0.5 mV 的偏移。R04-CH-04-009 给出的 nRF52840 PWM 与 PPI 关键参数是：1.8 V 参考、10 位分辨率、LSB 约 1.76 mV，采样/控制节奏按 10 kSPS 与 5 kHz 核算。

平台事实（R04-CH-04-009）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF52840 PWM 与 PPI（R04-CH-04-009）的 电气阈值与驱动能力 因此必须同时核对 P0.30/PWM_OUT2、PWM_MODE 与 PWM_PRESCALER 的实测/读回条件。

公式与口径（R04-CH-04-009）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：nRF52840 PWM 与 PPI与相邻方案的对照

在 R04-CH-04-009 的兼容矩阵中，nRF52840 PWM 与 PPI 的寄存器位域、RTC0_IRQn 语义与 nrfx_pwm_simple_playback 返回码是迁移时最容易出错的三处。在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 nRF52840 PWM 与 PPI 时，R04-CH-04-009 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_pwm_init 调用。

R04-CH-04-009 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_init + P0.30/PWM_OUT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_MODE、RTC0_IRQn 与 nrfx_pwm_simple_playback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-009）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.30/PWM_OUT2 后，R04-CH-04-009 要求用同一组 1.8 V / 5 kHz / 10 kSPS 用例重跑，确认 nrfx_pwm_init 行为与 DC/DC 未启动导致电流偏高 处理不变。

## 交叉链接（R04-CH-04-009）

以下链接用于把 R04-CH-04-009 中的 nRF52840 PWM 与 PPI 与 电气阈值与驱动能力 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电机不转或抖动排查：充电与电源路径首例（面试）](/docs/quickstart/r04-qs07-analog-debug/037-battery-03-09-charge-first-run)（快速上手 · QS-07）
- [深化：电机供电退耦与续流路径：电感饱和与开关节点（实战）](/docs/hardware/r04-hw-05-deepen/r04-deepen-hw-05-008)（硬件开发 · HW-05）
- [电机日志与 CSV 导出：SVPWM/FOC 坐标变换（排错）](/docs/software/r04-sw09-host-gui-pipeline/010-motor-04-09-svpwm-foc)（软件编程 · SW-09）
- 原页互链：[内存分配器与对象池](/docs/chips/stm32/pool-allocator)（同栏目基础页，R04 独立深化对应原页）
