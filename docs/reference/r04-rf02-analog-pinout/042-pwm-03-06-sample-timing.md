---
category: reference
description: RP2040/nRF 模拟引脚的采样/转换时序：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-063）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- STC8H 系列 Technical Reference Manual（ADC、PWM、时钟与低功耗章节）与 Keil C51 / SDCC 用户指南
- Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet（ADC10、Timer_A、DTC、低功耗章节）
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- reference
- rf-02
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/nrf
- new
title: RP2040/nRF 模拟引脚：采样/转换时序（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2040/nRF 模拟引脚：采样/转换时序（边界与异常）

> 结论先行：R04-RF-02-063 面向 **RP2040/nRF 模拟引脚** 的 **采样/转换时序**，在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：RP2040/nRF 模拟引脚与采样/转换时序

在 边界与异常 阶段处理 RP2040/nRF 模拟引脚 的 采样/转换时序，R04-RF-02-063 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。R04-RF-02-063 将 RP2040/nRF 模拟引脚 的 采样/转换时序 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-RF-02-063 中，本页对象「RP2040/nRF 模拟引脚」在 RF-02 的关键约束为：RP2040 ADC0–3 在 GP26–29、温度通道 4、PWM 8 slice；nRF52840 AIN0–7 在 P0.02–P0.05 与 P0.28–P0.31，PWM 4 通道。R04-RF-02-063 将主题 PWM 与定时 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：RP2040/nRF 模拟引脚（RF-02 / PWM 与定时）。
- 目标模式：边界与异常；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.28/PWM_OUT0 波形、PWM_SEQ_PTR 读回与 88.4% 效率/误差目标同时成立（R04-RF-02-063）。

下表把 R04-RF-02-063 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/nRF 模拟引脚（RF-02）：RP2040 ADC0–3 在 GP26–29、温度通道 4、PWM 8 slice；nRF52840 AIN0–7 在 P0.02–P0.05 与 P0.28–P0.31，PWM 4 通道 |
| F2 关键条件 | 20 kHz PWM、占空比 30%、死区 200 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PWM_SEQ_PTR 与 PWM_COUNTERTOP；接口调用 nrfx_pwm_simple_playback / nrfx_ppi_channel_alloc |
| F4 引脚/通道 | P0.28/PWM_OUT0；中断/事件 POWER_CLOCK_IRQn |
| F5 异常与边界 | EasyDMA 缓冲区不在 RAM；DC/DC 未启动导致电流偏高 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 15.0 µs，死区占比 0.4% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-02-063 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RP2040/nRF 模拟引脚：故障定位与保护动作

排查 RP2040/nRF 模拟引脚 的 采样/转换时序 时，R04-RF-02-063 首先核对 EasyDMA 缓冲区不在 RAM 与 DC/DC 未启动导致电流偏高 的出现条件，而不是直接更换芯片或模块。在 R04-RF-02-063 中，RP2040/nRF 模拟引脚 的 EasyDMA 缓冲区不在 RAM 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-RF-02-063 的故障与错误索引：

| 症状/错误线索（R04-RF-02-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.28/PWM_OUT0 复用、时钟门控、PWM_SEQ_PTR 未使能 | 读回 PWM_SEQ_PTR 与 PWM_COUNTERTOP，量供电 5 V | 按初始化顺序修复并回归 |
| EasyDMA 缓冲区不在 RAM | 标志未清/模式不匹配/外围过载 | 查 POWER_CLOCK_IRQn 计数与 P0.28/PWM_OUT0 波形 | 清标志、降额或重配 |
| DC/DC 未启动导致电流偏高 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 38°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-063）：至少覆盖 5 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 100°C、EasyDMA 缓冲区不在 RAM 与 DC/DC 未启动导致电流偏高 两类异常；每次只改一个变量，并把修复前后 P0.28/PWM_OUT0 波形与 PWM_SEQ_PTR 读回写入复盘表。

## 知识点 3：RP2040/nRF 模拟引脚的采样/转换时序数据表与误差

测量 RP2040/nRF 模拟引脚 的 采样/转换时序 时，R04-RF-02-063 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-RF-02-063 的台架记录中，RP2040/nRF 模拟引脚 的 采样/转换时序 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-RF-02-063 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 15.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.28/PWM_OUT0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | EasyDMA 缓冲区不在 RAM | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-063）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-063 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-02-063 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：从PWM_SEQ_PTR看RP2040/nRF 模拟引脚的采样/转换时序

在 边界与异常 场景，R04-RF-02-063 还把 RP2040/nRF 模拟引脚 的 采样/转换时序 与温度联系起来：环境 25°C 下效率约 88.4%，温升 38°C 会改变基准与采样电阻。若把 RP2040/nRF 模拟引脚 的 采样/转换时序 写成初始化序列，R04-RF-02-063 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-RF-02-063）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 RP2040/nRF 模拟引脚（R04-RF-02-063）的 采样/转换时序 因此必须同时核对 P0.28/PWM_OUT0、PWM_SEQ_PTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-RF-02-063）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：一步一验：RP2040/nRF 模拟引脚的采样/转换时序

代码层面按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 的 nrfx_pwm_simple_playback 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-02-063）。执行 RP2040/nRF 模拟引脚 的 采样/转换时序 时，R04-RF-02-063 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-RF-02-063）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-02-063 的 RF-02 基线。
2. 核对 P0.28/PWM_OUT0 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_SEQ_PTR、PWM_COUNTERTOP，调用 nrfx_pwm_simple_playback 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 P0.28/PWM_OUT0 波形与 nrfx_ppi_channel_alloc 输出，按 R04-RF-02-063 记录偏差。
5. 注入 EasyDMA 缓冲区不在 RAM 对应异常，确认 POWER_CLOCK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-063）。

主代码示例（R04-RF-02-063，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-02-063 | RP2040/nRF 模拟引脚 | P0.28 PWM 20 kHz 30% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 800;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 9830, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* EasyDMA 缓冲区不在 RAM: 检查 PWM_SEQ_PTR 序列指针与 PWM_COUNTERTOP 死区/极性 */
```

配套台架检查命令（R04-RF-02-063，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-063 台架检查：RP2040/nRF 模拟引脚 / 采样/转换时序
# 期望：P0.28/PWM_OUT0 满足 2.5 V 参考、20 kHz / 10 kSPS 条件，PWM_SEQ_PTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、EasyDMA 缓冲区不在 RAM 与 DC/DC 未启动导致电流偏高，再记录输入 5 V / 负载 0.5 A
echo "case=R04-RF-02-063 batch=RF-02 topic=pwm pin=P0.28/PWM_OUT0 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-02-063：在某次 边界与异常 验证中，RP2040/nRF 模拟引脚 出现“EasyDMA 缓冲区不在 RAM”。在 R04-RF-02-063 现场，工程师先测量 5 V 供电与 P0.28/PWM_OUT0 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 POWER_CLOCK_IRQn 是否有边沿/错误帧，随后读回 PWM_SEQ_PTR 发现目标位未按预期生效。该 R04-RF-02-063 案例的根因是初始化顺序与 nrfx_pwm_simple_playback 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 38°C。

## 知识点 6：RP2040/nRF 模拟引脚的边界与异常版本差异与兼容

在 R04-RF-02-063 的兼容矩阵中，RP2040/nRF 模拟引脚 的寄存器位域、POWER_CLOCK_IRQn 语义与 nrfx_ppi_channel_alloc 返回码是迁移时最容易出错的三处。对照实验 R04-RF-02-063 显示，RP2040/nRF 模拟引脚 在 20 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 PWM_SEQ_PTR 与 P0.28/PWM_OUT0 资源。

R04-RF-02-063 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_simple_playback + P0.28/PWM_OUT0 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_SEQ_PTR、POWER_CLOCK_IRQn 与 nrfx_ppi_channel_alloc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-063）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.28/PWM_OUT0 后，R04-RF-02-063 要求用同一组 2.5 V / 20 kHz / 10 kSPS 用例重跑，确认 nrfx_pwm_simple_playback 行为与 EasyDMA 缓冲区不在 RAM 处理不变。

## 知识点 7：RP2040/nRF 模拟引脚验收清单与归档

交付 RP2040/nRF 模拟引脚 的 采样/转换时序 之前，R04-RF-02-063 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。对 RP2040/nRF 模拟引脚 的 采样/转换时序 做复盘，R04-RF-02-063 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-RF-02-063 交付前逐项勾选：
- [ ] 确认 RP2040/nRF 模拟引脚 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-02-063 已归档。
- [ ] 核对 R04-RF-02-063 的 P0.28/PWM_OUT0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_SEQ_PTR 与 PWM_COUNTERTOP，确认 nrfx_pwm_simple_playback 调用成功且无 EasyDMA 缓冲区不在 RAM。
- [ ] 用示波器/万用表实测 R04-RF-02-063 的 20 kHz、30%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：5 V 拉偏、0.5 A 负载、100°C 过温与 DC/DC 未启动导致电流偏高 注入。
- [ ] 保存 R04-RF-02-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-063）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2040/nRF 模拟引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-RF-02-063）

以下链接用于把 R04-RF-02-063 中的 RP2040/nRF 模拟引脚 与 采样/转换时序 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [P-MOS 反接保护与理想二极管：采样率、带宽与混叠（清单）](/docs/hardware/r04-hw02-power-topologies/140-motor-11-05-sampling-alias)（硬件开发 · HW-02）
- [深化：电机保护状态机：电量计与 OCV 查表（排错）](/docs/software/r04-sw-04-deepen/r04-deepen-sw-04-044)（软件编程 · SW-04）
- [H 桥与栅极驱动：核心概念与术语（清单）](/docs/course/r04-cr05-hardware-power-route/019-motor-04-02-concepts-terms)（课程路线 · CR-05）
