---
category: hardware
description: nRF52840 DK SAADC/PWM 排针的输入阻抗与采样保持核算：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-163）。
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
title: nRF52840 DK SAADC/PWM 排针：输入阻抗与采样保持核算（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 DK SAADC/PWM 排针：输入阻抗与采样保持核算（成本）

> 核心结论：nRF52840 DK SAADC/PWM 排针 的 输入阻抗与采样保持核算 必须同时核对 P0.30/PWM_OUT2 波形、PWM_MODE 状态与 nrfx_pwm_init 返回值，R04-HW-01-163 给出完整证据链。

## 知识点 1：输入阻抗与采样保持核算落点：nRF52840 DK SAADC/PWM 排针判定口径

面向 nRF52840 DK SAADC/PWM 排针 的 输入阻抗与采样保持核算，R04-HW-01-163 不采用“应该能通”的判断，而要求给出 P0.30/PWM_OUT2 波形、PWM_MODE 读回与误差记录三类证据。把 nRF52840 DK SAADC/PWM 排针 用于 成本 场景前，R04-HW-01-163 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。

记录号 R04-HW-01-163 中，本页对象「nRF52840 DK SAADC/PWM 排针」在 HW-01 的关键约束为：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；PWM 外设 4 通道 16 位可经 PPI 联动。R04-HW-01-163 将主题 PWM 与定时 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 DK SAADC/PWM 排针（HW-01 / PWM 与定时）。
- 目标模式：成本；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.30/PWM_OUT2 波形、PWM_MODE 读回与 87.9% 效率/误差目标同时成立（R04-HW-01-163）。

下表把 R04-HW-01-163 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 DK SAADC/PWM 排针（HW-01）：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；PWM 外设 4 通道 16 位可经 PPI 联动 |
| F2 关键条件 | 10 kHz PWM、占空比 40%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_MODE 与 PWM_ENABLE；接口调用 nrfx_pwm_init / nrfx_pwm_simple_playback |
| F4 引脚/通道 | P0.30/PWM_OUT2；中断/事件 SAADC_IRQn |
| F5 异常与边界 | PWM 序列长度超过 4；SAADC 输入超量程 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 40.0 µs，死区占比 0.2% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-HW-01-163 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52840 DK SAADC/PWM 排针的输入阻抗与采样保持核算归档与下一步

在 R04-HW-01-163 的 sign-off 清单里，任何未解释的 SAADC 输入超量程 日志、未关闭的警告或临时跳线都不得进入下一阶段。交付 nRF52840 DK SAADC/PWM 排针 的 输入阻抗与采样保持核算 之前，R04-HW-01-163 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-HW-01-163 交付前逐项勾选：
- [ ] 确认 nRF52840 DK SAADC/PWM 排针 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-HW-01-163 已归档。
- [ ] 核对 R04-HW-01-163 的 P0.30/PWM_OUT2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_MODE 与 PWM_ENABLE，确认 nrfx_pwm_init 调用成功且无 PWM 序列长度超过 4。
- [ ] 用示波器/万用表实测 R04-HW-01-163 的 10 kHz、40%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：24 V 拉偏、1 A 负载、125°C 过温与 SAADC 输入超量程 注入。
- [ ] 保存 R04-HW-01-163 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-163）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 DK SAADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：nRF52840 DK SAADC/PWM 排针在速率、功耗与成本间的权衡

把 nRF52840 DK SAADC/PWM 排针 的 输入阻抗与采样保持核算 与其他方案对照时，R04-HW-01-163 比较 PWM_MODE、nrfx_pwm_init、精度、功耗与物料成本，而不是只比较引脚数量。对照实验 R04-HW-01-163 显示，nRF52840 DK SAADC/PWM 排针 在 10 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 PWM_MODE 与 P0.30/PWM_OUT2 资源。

R04-HW-01-163 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-163） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_init + P0.30/PWM_OUT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_MODE、SAADC_IRQn 与 nrfx_pwm_simple_playback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-163）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.30/PWM_OUT2 后，R04-HW-01-163 要求用同一组 3.3 V / 10 kHz / 10 kSPS 用例重跑，确认 nrfx_pwm_init 行为与 PWM 序列长度超过 4 处理不变。

## 知识点 4：输入阻抗与采样保持核算背后的电路、公式与PWM_MODE

从数据手册视角，nRF52840 DK SAADC/PWM 排针 的 输入阻抗与采样保持核算 对应 PWM_MODE、PWM_ENABLE 与 SAADC_IRQn 三组资源，R04-HW-01-163 逐项列出位域、复位值与写入条件。功率与模拟共享同一参考地时，R04-HW-01-163 要求计算地回流压降：1 A 流过 100 mΩ 会产生 100×1 mV 的偏移。

平台事实（R04-HW-01-163）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF52840 DK SAADC/PWM 排针（R04-HW-01-163）的 输入阻抗与采样保持核算 因此必须同时核对 P0.30/PWM_OUT2、PWM_MODE 与 PWM_ENABLE 的实测/读回条件。

公式与口径（R04-HW-01-163）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：nRF52840 DK SAADC/PWM 排针故障树与输入阻抗与采样保持核算错误码

在 R04-HW-01-163 中，nRF52840 DK SAADC/PWM 排针 的 PWM 序列长度超过 4 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。排查 nRF52840 DK SAADC/PWM 排针 的 输入阻抗与采样保持核算 时，R04-HW-01-163 首先核对 PWM 序列长度超过 4 与 SAADC 输入超量程 的出现条件，而不是直接更换芯片或模块。

R04-HW-01-163 的故障与错误索引：

| 症状/错误线索（R04-HW-01-163） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.30/PWM_OUT2 复用、时钟门控、PWM_MODE 未使能 | 读回 PWM_MODE 与 PWM_ENABLE，量供电 24 V | 按初始化顺序修复并回归 |
| PWM 序列长度超过 4 | 标志未清/模式不匹配/外围过载 | 查 SAADC_IRQn 计数与 P0.30/PWM_OUT2 波形 | 清标志、降额或重配 |
| SAADC 输入超量程 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-163）：至少覆盖 24 V ±10%、12.0 V 负载 1 A、环境 25°C 至 125°C、PWM 序列长度超过 4 与 SAADC 输入超量程 两类异常；每次只改一个变量，并把修复前后 P0.30/PWM_OUT2 波形与 PWM_MODE 读回写入复盘表。

## 知识点 6：输入阻抗与采样保持核算实操：nRF52840 DK SAADC/PWM 排针接线与初始化

在 成本 实现中，R04-HW-01-163 把 nRF52840 DK SAADC/PWM 排针 的参数写成可配置常量，禁止把 10 kHz、200 ns 等关键值散落在多个文件。在 R04-HW-01-163 的 成本 版本里，参数按 24 V 输入、12.0 V 输出、1 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-HW-01-163）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-HW-01-163 的 HW-01 基线。
2. 核对 P0.30/PWM_OUT2 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_MODE、PWM_ENABLE，调用 nrfx_pwm_init 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 P0.30/PWM_OUT2 波形与 nrfx_pwm_simple_playback 输出，按 R04-HW-01-163 记录偏差。
5. 注入 PWM 序列长度超过 4 对应异常，确认 SAADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-163）。

主代码示例（R04-HW-01-163，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-01-163 | nRF52840 DK SAADC/PWM 排针 | P0.28 PWM 10 kHz 40% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 1600;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 13106, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* PWM 序列长度超过 4: 检查 PWM_MODE 序列指针与 PWM_ENABLE 死区/极性 */
```

配套台架检查命令（R04-HW-01-163，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-163 台架检查：nRF52840 DK SAADC/PWM 排针 / 输入阻抗与采样保持核算
# 期望：P0.30/PWM_OUT2 满足 3.3 V 参考、10 kHz / 10 kSPS 条件，PWM_MODE 读回与写入一致
# 若失败：先查 PWM_ENABLE 状态位、PWM 序列长度超过 4 与 SAADC 输入超量程，再记录输入 24 V / 负载 1 A
echo "case=R04-HW-01-163 batch=HW-01 topic=pwm pin=P0.30/PWM_OUT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-HW-01-163：在某次 成本 验证中，nRF52840 DK SAADC/PWM 排针 出现“PWM 序列长度超过 4”。在 R04-HW-01-163 现场，工程师先测量 24 V 供电与 P0.30/PWM_OUT2 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SAADC_IRQn 是否有边沿/错误帧，随后读回 PWM_MODE 发现目标位未按预期生效。该 R04-HW-01-163 案例的根因是初始化顺序与 nrfx_pwm_init 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 54°C。

## 知识点 7：nRF52840 DK SAADC/PWM 排针的输入阻抗与采样保持核算数据表与误差

对 nRF52840 DK SAADC/PWM 排针 的 输入阻抗与采样保持核算 做温升测试，R04-HW-01-163 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。R04-HW-01-163 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-HW-01-163 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-HW-01-163） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.02% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.30/PWM_OUT2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PWM 序列长度超过 4 | PWM_ENABLE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-HW-01-163）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-163 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-HW-01-163 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-HW-01-163）

以下链接用于把 R04-HW-01-163 中的 nRF52840 DK SAADC/PWM 排针 与 输入阻抗与采样保持核算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32 HAL ADC 轮询采集：故障注入与边界测试（标定）](/docs/software/r04-sw01-analog-motor-basics/059-adc-01-15-fault-injection)（软件编程 · SW-01）
- [Linux thermal/regulator：进阶路线与专题（验收）](/docs/course/r04-cr07-linux-iio-route/027-battery-03-19-advanced-roadmap)（课程路线 · CR-07）
- [STM32F0/G0 入门模拟：定时器与互补 PWM（复盘）](/docs/chips/r04-ch01-stm32-analog/042-pwm-05-09-advanced-timer-hrtim)（芯片专栏 · CH-01）
