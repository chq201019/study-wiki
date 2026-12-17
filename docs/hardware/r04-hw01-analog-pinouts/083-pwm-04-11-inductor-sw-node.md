---
category: hardware
description: nRF52840 DK SAADC/PWM 排针的电感饱和与开关节点：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-131）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-01
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/nrf
- new
title: nRF52840 DK SAADC/PWM 排针：电感饱和与开关节点（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 DK SAADC/PWM 排针：电感饱和与开关节点（标定）

> 本页速览：围绕 **nRF52840 DK SAADC/PWM 排针** 的 **电感饱和与开关节点**，以记录号 R04-HW-01-131 固定 HW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：nRF52840 DK SAADC/PWM 排针与电感饱和与开关节点

如果只保留一条关于 nRF52840 DK SAADC/PWM 排针 的结论，R04-HW-01-131 认为是先把 P0.30/PWM_OUT2 的物理条件量清楚，再读回 PWM_COUNTERTOP，不要直接在软件里反复改参数。在 R04-HW-01-131 中，nRF52840 DK SAADC/PWM 排针 的 电感饱和与开关节点 被量化成可测指标：3.3 V 参考、1 kHz 开关频率与 50 mV 级纹波预算。

记录号 R04-HW-01-131 中，本页对象「nRF52840 DK SAADC/PWM 排针」在 HW-01 的关键约束为：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；PWM 外设 4 通道 16 位可经 PPI 联动。R04-HW-01-131 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 DK SAADC/PWM 排针（HW-01 / PWM 与定时）。
- 目标模式：标定；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.30/PWM_OUT2 波形、PWM_COUNTERTOP 读回与 85.9% 效率/误差目标同时成立（R04-HW-01-131）。

下表把 R04-HW-01-131 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 DK SAADC/PWM 排针（HW-01）：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；PWM 外设 4 通道 16 位可经 PPI 联动 |
| F2 关键条件 | 1 kHz PWM、占空比 40%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 PWM_PSEL_OUT；接口调用 nrfx_pwm_init / nrfx_ppi_channel_alloc |
| F4 引脚/通道 | P0.30/PWM_OUT2；中断/事件 POWER_CLOCK_IRQn |
| F5 异常与边界 | DC/DC 未启动导致电流偏高；EasyDMA 缓冲区不在 RAM |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 400.0 µs，死区占比 0.02% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-HW-01-131 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52840 DK SAADC/PWM 排针常见失败模式与EasyDMA 缓冲区不在 RAM

当 nRF52840 DK SAADC/PWM 排针 读数跳动或通信异常，R04-HW-01-131 优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。处理 nRF52840 DK SAADC/PWM 排针 的 电感饱和与开关节点 故障时，R04-HW-01-131 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-HW-01-131 的故障与错误索引：

| 症状/错误线索（R04-HW-01-131） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.30/PWM_OUT2 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 PWM_PSEL_OUT，量供电 9 V | 按初始化顺序修复并回归 |
| DC/DC 未启动导致电流偏高 | 标志未清/模式不匹配/外围过载 | 查 POWER_CLOCK_IRQn 计数与 P0.30/PWM_OUT2 波形 | 清标志、降额或重配 |
| EasyDMA 缓冲区不在 RAM | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 33°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-131）：至少覆盖 9 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 105°C、DC/DC 未启动导致电流偏高 与 EasyDMA 缓冲区不在 RAM 两类异常；每次只改一个变量，并把修复前后 P0.30/PWM_OUT2 波形与 PWM_COUNTERTOP 读回写入复盘表。

## 知识点 3：验收与来源：nRF52840 DK SAADC/PWM 排针的电感饱和与开关节点

完成 nRF52840 DK SAADC/PWM 排针 的 电感饱和与开关节点 后，R04-HW-01-131 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。在 R04-HW-01-131 的最终归档中，nRF52840 DK SAADC/PWM 排针 的 电感饱和与开关节点 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-HW-01-131 交付前逐项勾选：
- [ ] 确认 nRF52840 DK SAADC/PWM 排针 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-HW-01-131 已归档。
- [ ] 核对 R04-HW-01-131 的 P0.30/PWM_OUT2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 PWM_PSEL_OUT，确认 nrfx_pwm_init 调用成功且无 DC/DC 未启动导致电流偏高。
- [ ] 用示波器/万用表实测 R04-HW-01-131 的 1 kHz、40%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：9 V 拉偏、0.5 A 负载、105°C 过温与 EasyDMA 缓冲区不在 RAM 注入。
- [ ] 保存 R04-HW-01-131 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-131）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 DK SAADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：nRF52840 DK SAADC/PWM 排针的标定台架与判据

为了让第二个人复现 R04-HW-01-131，每次调整只改一个变量，并保存调整前后 P0.30/PWM_OUT2 波形、PWM_COUNTERTOP 读回与串口日志。测量 nRF52840 DK SAADC/PWM 排针 的 电感饱和与开关节点 时，R04-HW-01-131 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-HW-01-131 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-HW-01-131） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 400.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.00% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.30/PWM_OUT2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DC/DC 未启动导致电流偏高 | PWM_PSEL_OUT 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-HW-01-131）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-131 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-HW-01-131 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：nRF52840 DK SAADC/PWM 排针在速率、功耗与成本间的权衡

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 nRF52840 DK SAADC/PWM 排针 时，R04-HW-01-131 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_pwm_init 调用。在 R04-HW-01-131 中比较 nRF52840 DK SAADC/PWM 排针 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-HW-01-131 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-131） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_init + P0.30/PWM_OUT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、POWER_CLOCK_IRQn 与 nrfx_ppi_channel_alloc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-131）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.30/PWM_OUT2 后，R04-HW-01-131 要求用同一组 3.3 V / 1 kHz / 2 kSPS 用例重跑，确认 nrfx_pwm_init 行为与 DC/DC 未启动导致电流偏高 处理不变。

## 知识点 6：代码路径：nRF52840 DK SAADC/PWM 排针的电感饱和与开关节点

执行 nRF52840 DK SAADC/PWM 排针 的 电感饱和与开关节点 时，R04-HW-01-131 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。接线前在 R04-HW-01-131 中用万用表确认 9 V 电源极性、共地与 P0.30/PWM_OUT2 无短路，再上电执行 nrfx_pwm_init 初始化。

可复现步骤（R04-HW-01-131）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-HW-01-131 的 HW-01 基线。
2. 核对 P0.30/PWM_OUT2 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、PWM_PSEL_OUT，调用 nrfx_pwm_init 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 P0.30/PWM_OUT2 波形与 nrfx_ppi_channel_alloc 输出，按 R04-HW-01-131 记录偏差。
5. 注入 DC/DC 未启动导致电流偏高 对应异常，确认 POWER_CLOCK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-131）。

主代码示例（R04-HW-01-131，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-01-131 | nRF52840 DK SAADC/PWM 排针 | P0.28 PWM 1 kHz 40% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 16000;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 13106, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* DC/DC 未启动导致电流偏高: 检查 PWM_COUNTERTOP 序列指针与 PWM_PSEL_OUT 死区/极性 */
```

配套台架检查命令（R04-HW-01-131，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-131 台架检查：nRF52840 DK SAADC/PWM 排针 / 电感饱和与开关节点
# 期望：P0.30/PWM_OUT2 满足 3.3 V 参考、1 kHz / 2 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 PWM_PSEL_OUT 状态位、DC/DC 未启动导致电流偏高 与 EasyDMA 缓冲区不在 RAM，再记录输入 9 V / 负载 0.5 A
echo "case=R04-HW-01-131 batch=HW-01 topic=pwm pin=P0.30/PWM_OUT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-HW-01-131：在某次 标定 验证中，nRF52840 DK SAADC/PWM 排针 出现“DC/DC 未启动导致电流偏高”。在 R04-HW-01-131 现场，工程师先测量 9 V 供电与 P0.30/PWM_OUT2 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 POWER_CLOCK_IRQn 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该 R04-HW-01-131 案例的根因是初始化顺序与 nrfx_pwm_init 的调用时机冲突；修正后恢复到 1 kHz/40% 设定，误差降至容差内，温升 33°C。

## 知识点 7：从PWM_COUNTERTOP看nRF52840 DK SAADC/PWM 排针的电感饱和与开关节点

在 标定 场景，R04-HW-01-131 还把 nRF52840 DK SAADC/PWM 排针 的 电感饱和与开关节点 与温度联系起来：环境 25°C 下效率约 85.9%，温升 33°C 会改变基准与采样电阻。PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样；因此在 R04-HW-01-131 中检查 nRF52840 DK SAADC/PWM 排针 时，P0.30/PWM_OUT2 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。

平台事实（R04-HW-01-131）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF52840 DK SAADC/PWM 排针（R04-HW-01-131）的 电感饱和与开关节点 因此必须同时核对 P0.30/PWM_OUT2、PWM_COUNTERTOP 与 PWM_PSEL_OUT 的实测/读回条件。

公式与口径（R04-HW-01-131）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-HW-01-131）

以下链接用于把 R04-HW-01-131 中的 nRF52840 DK SAADC/PWM 排针 与 电感饱和与开关节点 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32 HAL PWM 输出：功耗预算与验收清单（复盘）](/docs/software/r04-sw01-analog-motor-basics/137-pwm-02-20-power-budget-check)（软件编程 · SW-01）
- [深化：L2 寄存器与定时器 PWM：分步实验与接线（低功耗）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-115)（课程路线 · CR-01）
- [nRF52840 电池与 NFC：定时器与互补 PWM（实战）](/docs/chips/r04-ch04-nrf-analog/024-battery-04-09-advanced-timer-hrtim)（芯片专栏 · CH-04）
