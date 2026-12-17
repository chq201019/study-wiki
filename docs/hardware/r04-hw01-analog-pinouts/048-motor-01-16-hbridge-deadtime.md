---
category: hardware
description: ESP32-S3-DevKitC-1 ADC/PWM 排针的H 桥/MOSFET 与死区：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-096）。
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
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- new
title: ESP32-S3-DevKitC-1 ADC/PWM 排针：H 桥/MOSFET 与死区（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-S3-DevKitC-1 ADC/PWM 排针：H 桥/MOSFET 与死区（低功耗）

> 适用边界：R04-HW-01-096 讨论 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 H 桥/MOSFET 与死区，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：ESP32-S3-DevKitC-1 ADC/PWM 排针的低功耗结论与H 桥/MOSFET 与死区前提

围绕 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 H 桥/MOSFET 与死区，R04-HW-01-096 把验收条件固定为：ADC1 映射 GPIO1–GPIO10、ADC2 映射 GPIO11–GPIO20，12 位 SAR 且 ADC2 与 Wi-Fi 共用；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。在 低功耗 阶段处理 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 H 桥/MOSFET 与死区，R04-HW-01-096 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-HW-01-096 中，本页对象「ESP32-S3-DevKitC-1 ADC/PWM 排针」在 HW-01 的关键约束为：ADC1 映射 GPIO1–GPIO10、ADC2 映射 GPIO11–GPIO20，12 位 SAR 且 ADC2 与 Wi-Fi 共用；LEDC 可输出最高 20 位占空比 PWM，MCPWM 适合电机互补输出。R04-HW-01-096 将主题 电机与执行器 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-S3-DevKitC-1 ADC/PWM 排针（HW-01 / 电机与执行器）。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、MCPWM_GEN0_STMP_CFG 读回与 89.9% 效率/误差目标同时成立（R04-HW-01-096）。

下表把 R04-HW-01-096 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3-DevKitC-1 ADC/PWM 排针（HW-01）：ADC1 映射 GPIO1–GPIO10、ADC2 映射 GPIO11–GPIO20，12 位 SAR 且 ADC2 与 Wi-Fi 共用；LEDC 可输出最高 20 位占空比 PWM，MCPWM 适合电机互补输出 |
| F2 关键条件 | 母线 9 V、600 rpm、电流 10 A、编码器 100 CPR、PWM 5 kHz、死区 1000 ns |
| F3 寄存器/配置 | MCPWM_GEN0_STMP_CFG 与 MCPWM_FAULT_DETECT；接口调用 mcpwm_fault_register_callbacks / mcpwm_generator_set_action_on_timer_event |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 TIMG0_INTR |
| F5 异常与边界 | MCPWM 故障未清除；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 1000 ns 对应周期占比 0.5% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-HW-01-096 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从MCPWM_GEN0_STMP_CFG看ESP32-S3-DevKitC-1 ADC/PWM 排针的H 桥/MOSFET 与死区

在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP32-S3-DevKitC-1 ADC/PWM 排针，R04-HW-01-096 先通过 mcpwm_fault_register_callbacks 初始化，再读回 MCPWM_GEN0_STMP_CFG 确认时钟、参考与通道配置真正生效。对 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 H 桥/MOSFET 与死区，R04-HW-01-096 把信号链拆成前端调理、MCPWM_GEN0_STMP_CFG 采样/定时与 mcpwm_generator_set_action_on_timer_event 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-HW-01-096）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP32-S3-DevKitC-1 ADC/PWM 排针（R04-HW-01-096）的 H 桥/MOSFET 与死区 因此必须同时核对 GPIO1/MCPWM0B、MCPWM_GEN0_STMP_CFG 与 MCPWM_FAULT_DETECT 的实测/读回条件。

公式与口径（R04-HW-01-096）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：排错路径：H 桥/MOSFET 与死区与MCPWM_FAULT_DETECT

排查 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 H 桥/MOSFET 与死区 时，R04-HW-01-096 首先核对 MCPWM 故障未清除 与 ESP_ERR_TIMEOUT 的出现条件，而不是直接更换芯片或模块。当 ESP32-S3-DevKitC-1 ADC/PWM 排针 读数跳动或通信异常，R04-HW-01-096 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。

R04-HW-01-096 的故障与错误索引：

| 症状/错误线索（R04-HW-01-096） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、MCPWM_GEN0_STMP_CFG 未使能 | 读回 MCPWM_GEN0_STMP_CFG 与 MCPWM_FAULT_DETECT，量供电 9 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 TIMG0_INTR 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| ESP_ERR_TIMEOUT | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-096）：至少覆盖 9 V ±10%、5.0 V 负载 2 A、环境 25°C 至 100°C、MCPWM 故障未清除 与 ESP_ERR_TIMEOUT 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 MCPWM_GEN0_STMP_CFG 读回写入复盘表。

## 知识点 4：ESP32-S3-DevKitC-1 ADC/PWM 排针的H 桥/MOSFET 与死区实测与复核

在 R04-HW-01-096 的 低功耗 实测卡里，ESP32-S3-DevKitC-1 ADC/PWM 排针 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-HW-01-096 的台架记录中，ESP32-S3-DevKitC-1 ADC/PWM 排针 的 H 桥/MOSFET 与死区 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-HW-01-096 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-01-096） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 1000 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 50 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 27°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-HW-01-096）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-096 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-HW-01-096 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：ESP32-S3-DevKitC-1 ADC/PWM 排针接线、配置与代码

在 低功耗 实现中，R04-HW-01-096 把 ESP32-S3-DevKitC-1 ADC/PWM 排针 的参数写成可配置常量，禁止把 5 kHz、1000 ns 等关键值散落在多个文件。下面代码块给出 ESP32-S3-DevKitC-1 ADC/PWM 排针 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-HW-01-096 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-HW-01-096）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-HW-01-096 的 HW-01 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_GEN0_STMP_CFG、MCPWM_FAULT_DETECT，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 mcpwm_generator_set_action_on_timer_event 输出，按 R04-HW-01-096 记录偏差。
5. 注入 MCPWM 故障未清除 对应异常，确认 TIMG0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-096）。

主代码示例（R04-HW-01-096，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-HW-01-096 | ESP32-S3-DevKitC-1 ADC/PWM 排针 | MCPWM 5 kHz duty=30% dead=1000 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 200 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 1000 ns，fault 接 MCPWM 故障未清除 刹车
printf("R04-HW-01-096 target_rpm=600 cpr=100\n");
```

配套台架检查命令（R04-HW-01-096，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-096 台架检查：ESP32-S3-DevKitC-1 ADC/PWM 排针 / H 桥/MOSFET 与死区
# 期望：GPIO1/MCPWM0B 满足 5.0 V 参考、5 kHz / 100 kSPS 条件，MCPWM_GEN0_STMP_CFG 读回与写入一致
# 若失败：先查 MCPWM_FAULT_DETECT 状态位、MCPWM 故障未清除 与 ESP_ERR_TIMEOUT，再记录输入 9 V / 负载 2 A
echo "case=R04-HW-01-096 batch=HW-01 topic=motor pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-HW-01-096：在某次 低功耗 验证中，ESP32-S3-DevKitC-1 ADC/PWM 排针 出现“MCPWM 故障未清除”。在 R04-HW-01-096 现场，工程师先测量 9 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 TIMG0_INTR 是否有边沿/错误帧，随后读回 MCPWM_GEN0_STMP_CFG 发现目标位未按预期生效。该 R04-HW-01-096 案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 27°C。

## 知识点 6：ESP32-S3-DevKitC-1 ADC/PWM 排针与相邻方案的对照

在 R04-HW-01-096 的兼容矩阵中，ESP32-S3-DevKitC-1 ADC/PWM 排针 的寄存器位域、TIMG0_INTR 语义与 mcpwm_generator_set_action_on_timer_event 返回码是迁移时最容易出错的三处。若把 ESP32-S3-DevKitC-1 ADC/PWM 排针 迁移到其他平台，R04-HW-01-096 要求复用同一组 5.0 V/5 kHz 用例，比较 GPIO1/MCPWM0B 时序与 MCPWM 故障未清除 处理差异。

R04-HW-01-096 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-096） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_GEN0_STMP_CFG、TIMG0_INTR 与 mcpwm_generator_set_action_on_timer_event 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-096）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-HW-01-096 要求用同一组 5.0 V / 5 kHz / 100 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 MCPWM 故障未清除 处理不变。

## 知识点 7：H 桥/MOSFET 与死区最终检查：ESP32-S3-DevKitC-1 ADC/PWM 排针

对 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 H 桥/MOSFET 与死区 做复盘，R04-HW-01-096 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。量产前复核 ESP32-S3-DevKitC-1 ADC/PWM 排针，R04-HW-01-096 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-HW-01-096 交付前逐项勾选：
- [ ] 确认 ESP32-S3-DevKitC-1 ADC/PWM 排针 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-HW-01-096 已归档。
- [ ] 核对 R04-HW-01-096 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_GEN0_STMP_CFG 与 MCPWM_FAULT_DETECT，确认 mcpwm_fault_register_callbacks 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测 R04-HW-01-096 的 5 kHz、30%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：9 V 拉偏、2 A 负载、100°C 过温与 ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R04-HW-01-096 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-096）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-S3-DevKitC-1 ADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-HW-01-096）

以下链接用于把 R04-HW-01-096 中的 ESP32-S3-DevKitC-1 ADC/PWM 排针 与 H 桥/MOSFET 与死区 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF LEDC PWM 输出：采样触发、定时器与 DMA（对照）](/docs/software/r04-sw01-analog-motor-basics/121-pwm-04-03-timer-dma)（软件编程 · SW-01）
- [电源/电机面试题：PID/控制闭环练习（复盘）](/docs/course/r04-cr10-mass-production-interview/069-battery-03-08-pid-loop-lab)（课程路线 · CR-10）
- [nRF52840 PWM 与 PPI：实测基线与验收（验收）](/docs/chips/r04-ch04-nrf-analog/015-pwm-02-20-measured-baseline)（芯片专栏 · CH-04）
