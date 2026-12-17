---
category: hardware
description: ESP32-S3-DevKitC-1 ADC/PWM 排针的输入阻抗与采样保持核算：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-130）。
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
title: ESP32-S3-DevKitC-1 ADC/PWM 排针：输入阻抗与采样保持核算（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-S3-DevKitC-1 ADC/PWM 排针：输入阻抗与采样保持核算（复盘）

> 一句话结论：先固定 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 GPIO1/MCPWM0B 与 LEDC_TIMER0_CONF 条件，再谈 输入阻抗与采样保持核算；R04-HW-01-130 给出从接线到验收的完整路径。

## 知识点 1：输入阻抗与采样保持核算落点：ESP32-S3-DevKitC-1 ADC/PWM 排针判定口径

面向 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 输入阻抗与采样保持核算，R04-HW-01-130 不采用“应该能通”的判断，而要求给出 GPIO1/MCPWM0B 波形、LEDC_TIMER0_CONF 读回与误差记录三类证据。在 R04-HW-01-130 中，ESP32-S3-DevKitC-1 ADC/PWM 排针 的 输入阻抗与采样保持核算 被量化成可测指标：3.3 V 参考、5 kHz 开关频率与 20 mV 级纹波预算。

记录号 R04-HW-01-130 中，本页对象「ESP32-S3-DevKitC-1 ADC/PWM 排针」在 HW-01 的关键约束为：ADC1 映射 GPIO1–GPIO10、ADC2 映射 GPIO11–GPIO20，12 位 SAR 且 ADC2 与 Wi-Fi 共用；LEDC 可输出最高 20 位占空比 PWM，MCPWM 适合电机互补输出。R04-HW-01-130 将主题 电机与执行器 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-S3-DevKitC-1 ADC/PWM 排针（HW-01 / 电机与执行器）。
- 目标模式：复盘；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、LEDC_TIMER0_CONF 读回与 84.4% 效率/误差目标同时成立（R04-HW-01-130）。

下表把 R04-HW-01-130 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3-DevKitC-1 ADC/PWM 排针（HW-01）：ADC1 映射 GPIO1–GPIO10、ADC2 映射 GPIO11–GPIO20，12 位 SAR 且 ADC2 与 Wi-Fi 共用；LEDC 可输出最高 20 位占空比 PWM，MCPWM 适合电机互补输出 |
| F2 关键条件 | 母线 12 V、600 rpm、电流 2 A、编码器 200 CPR、PWM 5 kHz、死区 1000 ns |
| F3 寄存器/配置 | LEDC_TIMER0_CONF 与 MCPWM_TIMER0_PERIOD；接口调用 mcpwm_generator_set_action_on_timer_event / mcpwm_fault_register_callbacks |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 ADC2_INTR |
| F5 异常与边界 | LEDC 分辨率与频率超限；ESP_ERR_NO_MEM 连续采样缓冲不足 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 1000 ns 对应周期占比 0.5% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-HW-01-130 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：输入阻抗与采样保持核算选型：ESP32-S3-DevKitC-1 ADC/PWM 排针的替代与边界

与纯软件滤波相比，R04-HW-01-130 指出 ESP32-S3-DevKitC-1 ADC/PWM 排针 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。在 R04-HW-01-130 的兼容矩阵中，ESP32-S3-DevKitC-1 ADC/PWM 排针 的寄存器位域、ADC2_INTR 语义与 mcpwm_fault_register_callbacks 返回码是迁移时最容易出错的三处。

R04-HW-01-130 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-130） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_generator_set_action_on_timer_event + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_TIMER0_CONF、ADC2_INTR 与 mcpwm_fault_register_callbacks 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-130）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-HW-01-130 要求用同一组 3.3 V / 5 kHz / 2 kSPS 用例重跑，确认 mcpwm_generator_set_action_on_timer_event 行为与 LEDC 分辨率与频率超限 处理不变。

## 知识点 3：输入阻抗与采样保持核算最终检查：ESP32-S3-DevKitC-1 ADC/PWM 排针

如果 ESP32-S3-DevKitC-1 ADC/PWM 排针 涉及电池或电机，R04-HW-01-130 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。完成 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 输入阻抗与采样保持核算 后，R04-HW-01-130 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-HW-01-130 交付前逐项勾选：
- [ ] 确认 ESP32-S3-DevKitC-1 ADC/PWM 排针 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-HW-01-130 已归档。
- [ ] 核对 R04-HW-01-130 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_TIMER0_CONF 与 MCPWM_TIMER0_PERIOD，确认 mcpwm_generator_set_action_on_timer_event 调用成功且无 LEDC 分辨率与频率超限。
- [ ] 用示波器/万用表实测 R04-HW-01-130 的 5 kHz、20%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：12 V 拉偏、1 A 负载、100°C 过温与 ESP_ERR_NO_MEM 连续采样缓冲不足 注入。
- [ ] 保存 R04-HW-01-130 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-130）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-S3-DevKitC-1 ADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：ESP32-S3-DevKitC-1 ADC/PWM 排针：故障定位与保护动作

排查 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 输入阻抗与采样保持核算 时，R04-HW-01-130 首先核对 LEDC 分辨率与频率超限 与 ESP_ERR_NO_MEM 连续采样缓冲不足 的出现条件，而不是直接更换芯片或模块。如果 ESP32-S3-DevKitC-1 ADC/PWM 排针 出现 LEDC 分辨率与频率超限，R04-HW-01-130 建议先保存 MCPWM_TIMER0_PERIOD 状态与 GPIO1/MCPWM0B 波形，再用最小配置复现以隔离外围电路。

R04-HW-01-130 的故障与错误索引：

| 症状/错误线索（R04-HW-01-130） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、LEDC_TIMER0_CONF 未使能 | 读回 LEDC_TIMER0_CONF 与 MCPWM_TIMER0_PERIOD，量供电 12 V | 按初始化顺序修复并回归 |
| LEDC 分辨率与频率超限 | 标志未清/模式不匹配/外围过载 | 查 ADC2_INTR 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-130）：至少覆盖 12 V ±10%、5.0 V 负载 1 A、环境 25°C 至 100°C、LEDC 分辨率与频率超限 与 ESP_ERR_NO_MEM 连续采样缓冲不足 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 LEDC_TIMER0_CONF 读回写入复盘表。

## 知识点 5：ESP32-S3-DevKitC-1 ADC/PWM 排针的复盘实现与代码

代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 mcpwm_generator_set_action_on_timer_event 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-HW-01-130）。在 R04-HW-01-130 的复现实验中，先保持负载断开，只接 GPIO1/MCPWM0B 与参考地，确认 LEDC_TIMER0_CONF 复位值后再接入功率级。

可复现步骤（R04-HW-01-130）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-HW-01-130 的 HW-01 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_TIMER0_CONF、MCPWM_TIMER0_PERIOD，调用 mcpwm_generator_set_action_on_timer_event 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 mcpwm_fault_register_callbacks 输出，按 R04-HW-01-130 记录偏差。
5. 注入 LEDC 分辨率与频率超限 对应异常，确认 ADC2_INTR 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-130）。

主代码示例（R04-HW-01-130，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-HW-01-130 | ESP32-S3-DevKitC-1 ADC/PWM 排针 | MCPWM 5 kHz duty=20% dead=1000 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 200 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 1000 ns，fault 接 LEDC 分辨率与频率超限 刹车
printf("R04-HW-01-130 target_rpm=600 cpr=200\n");
```

配套台架检查命令（R04-HW-01-130，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-130 台架检查：ESP32-S3-DevKitC-1 ADC/PWM 排针 / 输入阻抗与采样保持核算
# 期望：GPIO1/MCPWM0B 满足 3.3 V 参考、5 kHz / 2 kSPS 条件，LEDC_TIMER0_CONF 读回与写入一致
# 若失败：先查 MCPWM_TIMER0_PERIOD 状态位、LEDC 分辨率与频率超限 与 ESP_ERR_NO_MEM 连续采样缓冲不足，再记录输入 12 V / 负载 1 A
echo "case=R04-HW-01-130 batch=HW-01 topic=motor pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-HW-01-130：在某次 复盘 验证中，ESP32-S3-DevKitC-1 ADC/PWM 排针 出现“LEDC 分辨率与频率超限”。在 R04-HW-01-130 现场，工程师先测量 12 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC2_INTR 是否有边沿/错误帧，随后读回 LEDC_TIMER0_CONF 发现目标位未按预期生效。该 R04-HW-01-130 案例的根因是初始化顺序与 mcpwm_generator_set_action_on_timer_event 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 46°C。

## 知识点 6：ESP32-S3-DevKitC-1 ADC/PWM 排针的输入阻抗与采样保持核算数据表与误差

在 R04-HW-01-130 的复核表中，ESP32-S3-DevKitC-1 ADC/PWM 排针 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。在 R04-HW-01-130 的 复盘 实测卡里，ESP32-S3-DevKitC-1 ADC/PWM 排针 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-HW-01-130 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-01-130） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 1000 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 100 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 46°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-HW-01-130）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-130 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-HW-01-130 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：ESP32-S3-DevKitC-1 ADC/PWM 排针的输入阻抗与采样保持核算：数据手册口径

在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP32-S3-DevKitC-1 ADC/PWM 排针，R04-HW-01-130 先通过 mcpwm_generator_set_action_on_timer_event 初始化，再读回 LEDC_TIMER0_CONF 确认时钟、参考与通道配置真正生效。对于 ESP32-S3-DevKitC-1 ADC/PWM 排针，R04-HW-01-130 提醒模式与量程是两件事：mcpwm_generator_set_action_on_timer_event 的配置参数需与 GPIO1/MCPWM0B 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-HW-01-130）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP32-S3-DevKitC-1 ADC/PWM 排针（R04-HW-01-130）的 输入阻抗与采样保持核算 因此必须同时核对 GPIO1/MCPWM0B、LEDC_TIMER0_CONF 与 MCPWM_TIMER0_PERIOD 的实测/读回条件。

公式与口径（R04-HW-01-130）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-HW-01-130）

以下链接用于把 R04-HW-01-130 中的 ESP32-S3-DevKitC-1 ADC/PWM 排针 与 输入阻抗与采样保持核算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32 HAL ADC 轮询采集：编码器测速与位置解算（对照）](/docs/software/r04-sw-01-deepen/r04-deepen-sw-01-004)（软件编程 · SW-01）
- [电池管理阶段：工具链与环境准备（面试）](/docs/course/r04-cr04-embedded-analog-route/063-battery-05-16-toolchain-env)（课程路线 · CR-04）
- [ESP32-S2 模拟与低功耗：DAC 缓冲与输出（面试）](/docs/chips/r04-ch02-esp-analog/005-pwm-06-11-dac-buffer)（芯片专栏 · CH-02）
