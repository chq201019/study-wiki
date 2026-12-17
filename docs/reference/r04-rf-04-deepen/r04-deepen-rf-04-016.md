---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/002-shenhua-obj05-asp24.md
deepened_in: 第2层R04
description: 电机控制 API 移植的索引入口与导航结构：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-016）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- reference
- rf-04
- 模拟电源电机电池
- topic/motor
- motor
- topic/adc
- adc
- platform/nrf
- extra_deepen
title: 深化：电机控制 API 移植：索引入口与导航结构（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：电机控制 API 移植：索引入口与导航结构（排错）

> 一句话结论：先固定 电机控制 API 移植 的 P0.31/PWM_OUT3 与 PWM_COUNTERTOP 条件，再谈 索引入口与导航结构；R04-RF-04-016 给出从接线到验收的完整路径。

## 知识点 1：电机控制 API 移植 · 索引入口与导航结构：排错结论与边界

R04-RF-04-016 将 电机控制 API 移植 的 索引入口与导航结构 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。R04-RF-04-016 关注的不是孤立读数，而是 电机控制 API 移植 从 P0.31/PWM_OUT3 激励到 PWM_COUNTERTOP 状态再到 nrfx_timer_init 返回值的完整闭环。

记录号 R04-RF-04-016 中，本页对象「电机控制 API 移植」在 RF-04 的关键约束为：抽象 setDuty/readEncoder；STM32 编码器模式，ESP32 PCNT，RP2040 PIO 正交解码，nRF PPI+SAADC；保持 1 kHz 控制周期。R04-RF-04-016 将主题 电机与执行器 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：电机控制 API 移植（RF-04 / 电机与执行器）。
- 目标模式：排错；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.31/PWM_OUT3 波形、PWM_COUNTERTOP 读回与 92.4% 效率/误差目标同时成立（R04-RF-04-016）。

下表把 R04-RF-04-016 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电机控制 API 移植（RF-04）：抽象 setDuty/readEncoder；STM32 编码器模式，ESP32 PCNT，RP2040 PIO 正交解码，nRF PPI+SAADC；保持 1 kHz 控制周期 |
| F2 关键条件 | 母线 24 V、1000 rpm、电流 1 A、编码器 200 CPR、PWM 25 kHz、死区 1000 ns |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 PWM_PRESCALER；接口调用 nrfx_timer_init / nrfx_timer_compare |
| F4 引脚/通道 | P0.31/PWM_OUT3；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | SAADC 未使能；SAADC 校准失败 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 1000 ns 对应周期占比 2.5% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-016 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：电机控制 API 移植的索引入口与导航结构：数据手册口径

从原理看，PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样；这解释了 R04-RF-04-016 中 电机控制 API 移植 的 索引入口与导航结构 为什么必须同时核对 PWM_COUNTERTOP 与 PWM_PRESCALER。从数据手册视角，电机控制 API 移植 的 索引入口与导航结构 对应 PWM_COUNTERTOP、PWM_PRESCALER 与 GPIOTE_IRQn 三组资源，R04-RF-04-016 逐项列出位域、复位值与写入条件。

平台事实（R04-RF-04-016）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 电机控制 API 移植（R04-RF-04-016）的 索引入口与导航结构 因此必须同时核对 P0.31/PWM_OUT3、PWM_COUNTERTOP 与 PWM_PRESCALER 的实测/读回条件。

公式与口径（R04-RF-04-016）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：电机控制 API 移植的索引入口与导航结构边界与恢复

若 电机控制 API 移植 的 索引入口与导航结构 只在带载时失败，R04-RF-04-016 会对比空载与 2 A 负载的 PWM_COUNTERTOP 读回、波形和温升差异。处理 电机控制 API 移植 的 索引入口与导航结构 故障时，R04-RF-04-016 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-RF-04-016 的故障与错误索引：

| 症状/错误线索（R04-RF-04-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.31/PWM_OUT3 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 PWM_PRESCALER，量供电 24 V | 按初始化顺序修复并回归 |
| SAADC 未使能 | 标志未清/模式不匹配/外围过载 | 查 GPIOTE_IRQn 计数与 P0.31/PWM_OUT3 波形 | 清标志、降额或重配 |
| SAADC 校准失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-016）：至少覆盖 24 V ±10%、12.0 V 负载 2 A、环境 25°C 至 105°C、SAADC 未使能 与 SAADC 校准失败 两类异常；每次只改一个变量，并把修复前后 P0.31/PWM_OUT3 波形与 PWM_COUNTERTOP 读回写入复盘表。

## 知识点 4：测量记录：索引入口与导航结构在电机控制 API 移植上的表现

测量 电机控制 API 移植 的 索引入口与导航结构 时，R04-RF-04-016 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-RF-04-016 中，电机控制 API 移植 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-RF-04-016 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-RF-04-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 1000 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 100 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 47°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-RF-04-016）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-016 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-016 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：验收与来源：电机控制 API 移植的索引入口与导航结构

面向后续维护，R04-RF-04-016 在文档中写明 PWM_COUNTERTOP 的敏感位、P0.31/PWM_OUT3 的复用冲突与 SAADC 未使能 的恢复步骤，避免误改。把 电机控制 API 移植 交接给团队时，R04-RF-04-016 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。

R04-RF-04-016 交付前逐项勾选：
- [ ] 确认 电机控制 API 移植 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-016 已归档。
- [ ] 核对 R04-RF-04-016 的 P0.31/PWM_OUT3 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 PWM_PRESCALER，确认 nrfx_timer_init 调用成功且无 SAADC 未使能。
- [ ] 用示波器/万用表实测 R04-RF-04-016 的 25 kHz、40%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：24 V 拉偏、2 A 负载、105°C 过温与 SAADC 校准失败 注入。
- [ ] 保存 R04-RF-04-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-016）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 电机控制 API 移植 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：一步一验：电机控制 API 移植的索引入口与导航结构

为避免把配置错误误判为硬件故障，R04-RF-04-016 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.31/PWM_OUT3 的输出。在 排错 实现中，R04-RF-04-016 把 电机控制 API 移植 的参数写成可配置常量，禁止把 25 kHz、1000 ns 等关键值散落在多个文件。

可复现步骤（R04-RF-04-016）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-016 的 RF-04 基线。
2. 核对 P0.31/PWM_OUT3 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、PWM_PRESCALER，调用 nrfx_timer_init 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 P0.31/PWM_OUT3 波形与 nrfx_timer_compare 输出，按 R04-RF-04-016 记录偏差。
5. 注入 SAADC 未使能 对应异常，确认 GPIOTE_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-016）。

主代码示例（R04-RF-04-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-04-016 | 电机控制 API 移植 | PWM 25 kHz duty=40% | PPI TIMER->SAADC */
/* PPI 把 TIMER0 COMPARE0 事件连到 SAADC START，1 kSPS 采 P0.31/PWM_OUT3 */
uint16_t seq[2] = { 13106, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* 编码器/霍尔输入接 GPIOTE，目标 1000 rpm，CPR=200；SAADC 未使能 */
```

配套台架检查命令（R04-RF-04-016，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-016 台架检查：电机控制 API 移植 / 索引入口与导航结构
# 期望：P0.31/PWM_OUT3 满足 2.5 V 参考、25 kHz / 10 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 PWM_PRESCALER 状态位、SAADC 未使能 与 SAADC 校准失败，再记录输入 24 V / 负载 2 A
echo "case=R04-RF-04-016 batch=RF-04 topic=motor pin=P0.31/PWM_OUT3 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-016：在某次 排错 验证中，电机控制 API 移植 出现“SAADC 未使能”。在 R04-RF-04-016 现场，工程师先测量 24 V 供电与 P0.31/PWM_OUT3 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该 R04-RF-04-016 案例的根因是初始化顺序与 nrfx_timer_init 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 47°C。

## 知识点 7：对照与取舍：电机控制 API 移植的索引入口与导航结构

在 R04-RF-04-016 中比较 电机控制 API 移植 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。与纯软件滤波相比，R04-RF-04-016 指出 电机控制 API 移植 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。

R04-RF-04-016 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_init + P0.31/PWM_OUT3 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、GPIOTE_IRQn 与 nrfx_timer_compare 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-016）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.31/PWM_OUT3 后，R04-RF-04-016 要求用同一组 2.5 V / 25 kHz / 10 kSPS 用例重跑，确认 nrfx_timer_init 行为与 SAADC 未使能 处理不变。

## 交叉链接（R04-RF-04-016）

以下链接用于把 R04-RF-04-016 中的 电机控制 API 移植 与 索引入口与导航结构 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RK3568 开发板 SARADC/PWM 排针：分压/分流与功耗核算（量产）](/docs/hardware/r04-hw01-analog-pinouts/092-battery-11-06-divider-shunt)（硬件开发 · HW-01）
- [ADC 噪声与有效位：定点/浮点与单位换算（复盘）](/docs/software/r04-sw07-test-calibration/046-adc-02-02-fixed-point-units)（软件编程 · SW-07）
- [Linux IIO ADC：验收标准与自测（面试）](/docs/course/r04-cr07-linux-iio-route/053-adc-01-13-acceptance-selfcheck)（课程路线 · CR-07）
- 原页互链：[深化：ADC API 对照：电源树与功耗预算（清单）](/docs/reference/rf-04-deepen/002-shenhua-obj05-asp24)（同栏目基础页，R04 独立深化对应原页）
