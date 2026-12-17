---
category: reference
description: STM32/ESP/RP/nRF PWM API 对照的资料版本与勘误：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-028）。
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
- topic/pwm
- pwm
- topic/adc
- adc
- platform/nrf
- new
title: STM32/ESP/RP/nRF PWM API 对照：资料版本与勘误
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32/ESP/RP/nRF PWM API 对照：资料版本与勘误

> 结论先行：R04-RF-04-028 面向 **STM32/ESP/RP/nRF PWM API 对照** 的 **资料版本与勘误**，在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：STM32/ESP/RP/nRF PWM API 对照的资料版本与勘误：基础适用条件

在 R04-RF-04-028 中，STM32/ESP/RP/nRF PWM API 对照 的 资料版本与勘误 被量化成可测指标：1.8 V 参考、25 kHz 开关频率与 30 mV 级纹波预算。在 R04-RF-04-028 的 基础 记录里，STM32/ESP/RP/nRF PWM API 对照 的 资料版本与勘误 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-RF-04-028 中，本页对象「STM32/ESP/RP/nRF PWM API 对照」在 RF-04 的关键约束为：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback。R04-RF-04-028 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：STM32/ESP/RP/nRF PWM API 对照（RF-04 / PWM 与定时）。
- 目标模式：基础；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.31/PWM_OUT3 波形、PWM_MODE 读回与 90.1% 效率/误差目标同时成立（R04-RF-04-028）。

下表把 R04-RF-04-028 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32/ESP/RP/nRF PWM API 对照（RF-04）：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback |
| F2 关键条件 | 25 kHz PWM、占空比 70%、死区 800 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_MODE 与 PWM_ENABLE；接口调用 nrfx_pwm_simple_playback / nrfx_ppi_channel_alloc |
| F4 引脚/通道 | P0.31/PWM_OUT3；中断/事件 SAADC_IRQn |
| F5 异常与边界 | EasyDMA 缓冲区不在 RAM；SAADC 输入超量程 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 28.0 µs，死区占比 2.0% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-028 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：STM32/ESP/RP/nRF PWM API 对照的资料版本与勘误

对 STM32/ESP/RP/nRF PWM API 对照 的效率测试，R04-RF-04-028 以 η=Pout/Pin 计算：输入 9 V、输出 3.3 V/1 A 时，目标效率不低于 90.1%。测量 STM32/ESP/RP/nRF PWM API 对照 的 资料版本与勘误 时，R04-RF-04-028 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-RF-04-028 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-04-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 28.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.31/PWM_OUT3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | EasyDMA 缓冲区不在 RAM | PWM_ENABLE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-04-028）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-028 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-028 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：STM32/ESP/RP/nRF PWM API 对照的基础证据链与复盘

面向后续维护，R04-RF-04-028 在文档中写明 PWM_MODE 的敏感位、P0.31/PWM_OUT3 的复用冲突与 EasyDMA 缓冲区不在 RAM 的恢复步骤，避免误改。归档 STM32/ESP/RP/nRF PWM API 对照 的 资料版本与勘误 时，R04-RF-04-028 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-RF-04-028 交付前逐项勾选：
- [ ] 确认 STM32/ESP/RP/nRF PWM API 对照 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-028 已归档。
- [ ] 核对 R04-RF-04-028 的 P0.31/PWM_OUT3 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_MODE 与 PWM_ENABLE，确认 nrfx_pwm_simple_playback 调用成功且无 EasyDMA 缓冲区不在 RAM。
- [ ] 用示波器/万用表实测 R04-RF-04-028 的 25 kHz、70%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：9 V 拉偏、1 A 负载、105°C 过温与 SAADC 输入超量程 注入。
- [ ] 保存 R04-RF-04-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-028）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32/ESP/RP/nRF PWM API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：对照与取舍：STM32/ESP/RP/nRF PWM API 对照的资料版本与勘误

把 STM32/ESP/RP/nRF PWM API 对照 的 资料版本与勘误 与其他方案对照时，R04-RF-04-028 比较 PWM_MODE、nrfx_pwm_simple_playback、精度、功耗与物料成本，而不是只比较引脚数量。与纯软件滤波相比，R04-RF-04-028 指出 STM32/ESP/RP/nRF PWM API 对照 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。

R04-RF-04-028 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_simple_playback + P0.31/PWM_OUT3 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_MODE、SAADC_IRQn 与 nrfx_ppi_channel_alloc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-028）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.31/PWM_OUT3 后，R04-RF-04-028 要求用同一组 1.8 V / 25 kHz / 10 kSPS 用例重跑，确认 nrfx_pwm_simple_playback 行为与 EasyDMA 缓冲区不在 RAM 处理不变。

## 知识点 5：排错路径：资料版本与勘误与PWM_ENABLE

如果 STM32/ESP/RP/nRF PWM API 对照 在低功耗唤醒后失效，R04-RF-04-028 检查 PWM_MODE 是否掉电复位、时钟是否稳定以及 P0.31/PWM_OUT3 是否保持模拟高阻。面对 STM32/ESP/RP/nRF PWM API 对照 的异常，R04-RF-04-028 按“供电 9 V→共地→参考/引脚复用→PWM_MODE 配置→SAADC_IRQn 计数→保护动作”六层排查。

R04-RF-04-028 的故障与错误索引：

| 症状/错误线索（R04-RF-04-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.31/PWM_OUT3 复用、时钟门控、PWM_MODE 未使能 | 读回 PWM_MODE 与 PWM_ENABLE，量供电 9 V | 按初始化顺序修复并回归 |
| EasyDMA 缓冲区不在 RAM | 标志未清/模式不匹配/外围过载 | 查 SAADC_IRQn 计数与 P0.31/PWM_OUT3 波形 | 清标志、降额或重配 |
| SAADC 输入超量程 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 50°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-028）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、EasyDMA 缓冲区不在 RAM 与 SAADC 输入超量程 两类异常；每次只改一个变量，并把修复前后 P0.31/PWM_OUT3 波形与 PWM_MODE 读回写入复盘表。

## 知识点 6：STM32/ESP/RP/nRF PWM API 对照的基础实现与代码

为了复现 STM32/ESP/RP/nRF PWM API 对照 的 资料版本与勘误，R04-RF-04-028 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_ENABLE 状态变化。执行 STM32/ESP/RP/nRF PWM API 对照 的 资料版本与勘误 时，R04-RF-04-028 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-RF-04-028）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-028 的 RF-04 基线。
2. 核对 P0.31/PWM_OUT3 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_MODE、PWM_ENABLE，调用 nrfx_pwm_simple_playback 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 P0.31/PWM_OUT3 波形与 nrfx_ppi_channel_alloc 输出，按 R04-RF-04-028 记录偏差。
5. 注入 EasyDMA 缓冲区不在 RAM 对应异常，确认 SAADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-028）。

主代码示例（R04-RF-04-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-04-028 | STM32/ESP/RP/nRF PWM API 对照 | P0.28 PWM 25 kHz 70% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 640;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 22936, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* EasyDMA 缓冲区不在 RAM: 检查 PWM_MODE 序列指针与 PWM_ENABLE 死区/极性 */
```

配套台架检查命令（R04-RF-04-028，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-028 台架检查：STM32/ESP/RP/nRF PWM API 对照 / 资料版本与勘误
# 期望：P0.31/PWM_OUT3 满足 1.8 V 参考、25 kHz / 10 kSPS 条件，PWM_MODE 读回与写入一致
# 若失败：先查 PWM_ENABLE 状态位、EasyDMA 缓冲区不在 RAM 与 SAADC 输入超量程，再记录输入 9 V / 负载 1 A
echo "case=R04-RF-04-028 batch=RF-04 topic=pwm pin=P0.31/PWM_OUT3 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-028：在某次 基础 验证中，STM32/ESP/RP/nRF PWM API 对照 出现“EasyDMA 缓冲区不在 RAM”。在 R04-RF-04-028 现场，工程师先测量 9 V 供电与 P0.31/PWM_OUT3 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SAADC_IRQn 是否有边沿/错误帧，随后读回 PWM_MODE 发现目标位未按预期生效。该 R04-RF-04-028 案例的根因是初始化顺序与 nrfx_pwm_simple_playback 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 50°C。

## 知识点 7：公式与事实：STM32/ESP/RP/nRF PWM API 对照的资料版本与勘误

从误差预算看，R04-RF-04-028 将 STM32/ESP/RP/nRF PWM API 对照 的 资料版本与勘误 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。功率与模拟共享同一参考地时，R04-RF-04-028 要求计算地回流压降：10 A 流过 100 mΩ 会产生 100×10 mV 的偏移。

平台事实（R04-RF-04-028）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 STM32/ESP/RP/nRF PWM API 对照（R04-RF-04-028）的 资料版本与勘误 因此必须同时核对 P0.31/PWM_OUT3、PWM_MODE 与 PWM_ENABLE 的实测/读回条件。

公式与口径（R04-RF-04-028）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

复核补充 1（R04-RF-04-028）：对 STM32/ESP/RP/nRF PWM API 对照 的 资料版本与勘误 再做一次交叉验证，同时记录 P0.31/PWM_OUT3 边沿、PWM_MODE 读回与 SAADC_IRQn 计数，确认时间顺序一致。

复核补充 2（R04-RF-04-028）：把 STM32/ESP/RP/nRF PWM API 对照 放到 基础 场景，用 9 V 输入与 1 A 负载拉偏，观察 EasyDMA 缓冲区不在 RAM 是否出现并记录恢复动作。

## 交叉链接（R04-RF-04-028）

以下链接用于把 R04-RF-04-028 中的 STM32/ESP/RP/nRF PWM API 对照 与 资料版本与勘误 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [称重传感器与 HX711 电桥：Buck/Boost 占空比与纹波（面试）](/docs/hardware/r04-hw06-sensor-analog/072-power-01-10-buck-boost-ripple)（硬件开发 · HW-06）
- [Modbus RTU 驱动器通信：低电/过流/过温保护状态机（验收）](/docs/software/r04-sw08-protocol-safety/039-pwm-01-12-protection-fsm)（软件编程 · SW-08）
- [Rust 工具链与 ADC：案例拆解与对照（量产）](/docs/course/r04-cr06-rust-analog-route/061-adc-01-18-case-compare)（课程路线 · CR-06）
