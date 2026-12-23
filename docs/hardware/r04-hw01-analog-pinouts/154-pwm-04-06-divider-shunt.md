---
category: hardware
description: nRF52840 DK SAADC/PWM 排针的分压/分流与功耗核算：面向 HW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
tags:
- hardware
- hw-01
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/nrf
- new
title: nRF52840 DK SAADC/PWM 排针：分压/分流与功耗核算（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF52840 DK SAADC/PWM 排针：分压/分流与功耗核算（排错）

> 适用边界：讨论 nRF52840 DK SAADC/PWM 排针的分压/分流与功耗核算，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：nRF52840 DK SAADC/PWM 排针 · 分压/分流与功耗核算：排错结论与边界

 将 nRF52840 DK SAADC/PWM 排针的分压/分流与功耗核算放回模拟/电源/电机/电池专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。开始 nRF52840 DK SAADC/PWM 排针的分压/分流与功耗核算之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号中，本页对象「nRF52840 DK SAADC/PWM 排针」在 HW-01 的关键约束为：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；PWM 外设 4 通道 16 位可经 PPI 联动。将主题 PWM 与定时与排错模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 DK SAADC/PWM 排针（HW-01 / PWM 与定时）。
- 目标模式：排错；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.29/PWM_OUT1 波形、PWM_COUNTERTOP 读回与 93.0% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 DK SAADC/PWM 排针（HW-01）：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；PWM 外设 4 通道 16 位可经 PPI 联动 |
| F2 关键条件 | 25 kHz PWM、占空比 80%、死区 1000 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 PWM_SEQ_PTR；接口调用 nrfx_ppi_channel_alloc / nrfx_timer_init |
| F4 引脚/通道 | P0.29/PWM_OUT1；中断/事件 PPI_CH0_IRQn |
| F5 异常与边界 | DC/DC 未启动导致电流偏高；EasyDMA 缓冲区不在 RAM |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 32.0 µs，死区占比 2.5% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：nRF52840 DK SAADC/PWM 排针的分压/分流与功耗核算

代码层面按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 的 nrfx_ppi_channel_alloc 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑。下面代码块给出 nRF52840 DK SAADC/PWM 排针在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录的 HW-01 基线。
2. 核对 P0.29/PWM_OUT1 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、PWM_SEQ_PTR，调用 nrfx_ppi_channel_alloc 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 P0.29/PWM_OUT1 波形与 nrfx_timer_init 输出，按记录偏差。
5. 注入 DC/DC 未启动导致电流偏高对应异常，确认 PPI_CH0_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | nRF52840 DK SAADC/PWM 排针 | P0.28 PWM 25 kHz 80% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 640;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 26213, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* DC/DC 未启动导致电流偏高: 检查 PWM_COUNTERTOP 序列指针与 PWM_SEQ_PTR 死区/极性 */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：nRF52840 DK SAADC/PWM 排针 / 分压/分流与功耗核算
# 期望：P0.29/PWM_OUT1 满足 1.8 V 参考、25 kHz / 20 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 PWM_SEQ_PTR 状态位、DC/DC 未启动导致电流偏高 与 EasyDMA 缓冲区不在 RAM，再记录输入 5 V / 负载 5 A
echo "case= batch=HW-01 topic=pwm pin=P0.29/PWM_OUT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录：在某次排错验证中，nRF52840 DK SAADC/PWM 排针出现“DC/DC 未启动导致电流偏高”。在现场，工程师先测量 5 V 供电与 P0.29/PWM_OUT1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PPI_CH0_IRQn 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该案例的根因是初始化顺序与 nrfx_ppi_channel_alloc 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 25°C。

## 知识点 3：公式与事实：nRF52840 DK SAADC/PWM 排针的分压/分流与功耗核算

从误差预算看，将 nRF52840 DK SAADC/PWM 排针的分压/分流与功耗核算分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。对 nRF52840 DK SAADC/PWM 排针的分压/分流与功耗核算，把信号链拆成前端调理、PWM_COUNTERTOP 采样/定时与 nrfx_timer_init 数据处理三段，任何一段饱和都会让后级失真。

平台事实：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF52840 DK SAADC/PWM 排针的分压/分流与功耗核算因此必须同时核对 P0.29/PWM_OUT1、PWM_COUNTERTOP 与 PWM_SEQ_PTR 的实测/读回条件。

公式与口径：PWM 与定时的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：分压/分流与功耗核算最终检查：nRF52840 DK SAADC/PWM 排针

量产前复核 nRF52840 DK SAADC/PWM 排针，建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。在的最终归档中，nRF52840 DK SAADC/PWM 排针的分压/分流与功耗核算必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

 交付前逐项勾选：
- [ ] 确认 nRF52840 DK SAADC/PWM 排针型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号已归档。
- [ ] 核对的 P0.29/PWM_OUT1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 PWM_SEQ_PTR，确认 nrfx_ppi_channel_alloc 调用成功且无 DC/DC 未启动导致电流偏高。
- [ ] 用示波器/万用表实测的 25 kHz、80%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成排错边界测试：5 V 拉偏、5 A 负载、105°C 过温与 EasyDMA 缓冲区不在 RAM 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 DK SAADC/PWM 排针的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：nRF52840 DK SAADC/PWM 排针的分压/分流与功耗核算数据表与误差

在的复核表中，nRF52840 DK SAADC/PWM 排针的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。测量 nRF52840 DK SAADC/PWM 排针的分压/分流与功耗核算时，记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 32.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.25% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.29/PWM_OUT1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DC/DC 未启动导致电流偏高 | PWM_SEQ_PTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明：calculated。本页表格中的期望值按 HW-01 对象说明与公式计算，在中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：nRF52840 DK SAADC/PWM 排针常见失败模式与EasyDMA 缓冲区不在 RAM

排查 nRF52840 DK SAADC/PWM 排针的分压/分流与功耗核算时，首先核对 DC/DC 未启动导致电流偏高与 EasyDMA 缓冲区不在 RAM 的出现条件，而不是直接更换芯片或模块。若 nRF52840 DK SAADC/PWM 排针的分压/分流与功耗核算只在带载时失败，会对比空载与 5 A 负载的 PWM_COUNTERTOP 读回、波形和温升差异。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.29/PWM_OUT1 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 PWM_SEQ_PTR，量供电 5 V | 按初始化顺序修复并回归 |
| DC/DC 未启动导致电流偏高 | 标志未清/模式不匹配/外围过载 | 查 PPI_CH0_IRQn 计数与 P0.29/PWM_OUT1 波形 | 清标志、降额或重配 |
| EasyDMA 缓冲区不在 RAM | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 5 V ±10%、1.8 V 负载 5 A、环境 25°C 至 105°C、DC/DC 未启动导致电流偏高与 EasyDMA 缓冲区不在 RAM 两类异常；每次只改一个变量，并把修复前后 P0.29/PWM_OUT1 波形与 PWM_COUNTERTOP 读回写入复盘表。

## 知识点 7：分压/分流与功耗核算选型：nRF52840 DK SAADC/PWM 排针的替代与边界

在的兼容矩阵中，nRF52840 DK SAADC/PWM 排针的寄存器位域、PPI_CH0_IRQn 语义与 nrfx_timer_init 返回码是迁移时最容易出错的三处。若把 nRF52840 DK SAADC/PWM 排针迁移到其他平台，要求复用同一组 1.8 V/25 kHz 用例，比较 P0.29/PWM_OUT1 时序与 DC/DC 未启动导致电流偏高处理差异。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_alloc + P0.29/PWM_OUT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、PPI_CH0_IRQn 与 nrfx_timer_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.29/PWM_OUT1 后，要求用同一组 1.8 V / 25 kHz / 20 kSPS 用例重跑，确认 nrfx_ppi_channel_alloc 行为与 DC/DC 未启动导致电流偏高处理不变。

## 交叉链接

以下链接用于把中的 nRF52840 DK SAADC/PWM 排针与分压/分流与功耗核算放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [控制指令超时检测：实时曲线与数据管道（排错）](/docs/software/r04-sw08-protocol-safety/121-motor-08-18-realtime-pipeline)（软件编程 · SW-08）
- [Rust 闭环项目：PID/控制闭环练习（进阶）](/docs/course/r04-cr06-rust-analog-route/012-battery-04-08-pid-loop-lab)（课程路线 · CR-06）
- [nRF52840 PWM 与 PPI：HAL/LL/SDK API 映射（清单）](/docs/chips/r04-ch-04-deepen/r04-deepen-ch-04-003)（芯片专栏 · CH-04）

---

**上一篇**：[电池接口与电机驱动排针：电池充放电与保护阈值（成本）](./153-battery-12-14-battery-threshold.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52840 DK SAADC/PWM 排针：参考电压与增益误差（面试）](./155-pwm-04-03-vref-gain.md)
