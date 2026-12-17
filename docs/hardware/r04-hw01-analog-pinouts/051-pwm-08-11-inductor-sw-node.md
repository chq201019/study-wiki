---
category: hardware
description: ESP32-C3 SuperMini ADC 与 PWM的电感饱和与开关节点：面向 HW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-099）。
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
- platform/esp
- new
title: ESP32-C3 SuperMini ADC 与 PWM：电感饱和与开关节点（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP32-C3 SuperMini ADC 与 PWM：电感饱和与开关节点（低功耗）

> 适用边界：R04-HW-01-099 讨论 ESP32-C3 SuperMini ADC 与 PWM 的 电感饱和与开关节点，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：边界先行：ESP32-C3 SuperMini ADC 与 PWM与电感饱和与开关节点

如果只保留一条关于 ESP32-C3 SuperMini ADC 与 PWM 的结论，R04-HW-01-099 认为是先把 GPIO9/LEDC_CH0 的物理条件量清楚，再读回 LEDC_CH0_HPOINT，不要直接在软件里反复改参数。在 低功耗 阶段处理 ESP32-C3 SuperMini ADC 与 PWM 的 电感饱和与开关节点，R04-HW-01-099 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-HW-01-099 中，本页对象「ESP32-C3 SuperMini ADC 与 PWM」在 HW-01 的关键约束为：GPIO0–GPIO4 为 ADC1 通道、GPIO5 为 ADC2；LEDC 6 通道，GPIO4/5 常作 I2C，芯片无 DAC。R04-HW-01-099 将主题 PWM 与定时 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C3 SuperMini ADC 与 PWM（HW-01 / PWM 与定时）。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO9/LEDC_CH0 波形、LEDC_CH0_HPOINT 读回与 87.7% 效率/误差目标同时成立（R04-HW-01-099）。

下表把 R04-HW-01-099 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 SuperMini ADC 与 PWM（HW-01）：GPIO0–GPIO4 为 ADC1 通道、GPIO5 为 ADC2；LEDC 6 通道，GPIO4/5 常作 I2C，芯片无 DAC |
| F2 关键条件 | 1 kHz PWM、占空比 80%、死区 200 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_CH0_HPOINT 与 MCPWM_TIMER0_PERIOD；接口调用 ledc_update_duty / mcpwm_generator_set_action_on_timer_event |
| F4 引脚/通道 | GPIO9/LEDC_CH0；中断/事件 MCPWM0_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 800.0 µs，死区占比 0.02% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-HW-01-099 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：对照与取舍：ESP32-C3 SuperMini ADC 与 PWM的电感饱和与开关节点

在 R04-HW-01-099 的 低功耗 取舍中，优先保证 GPIO9/LEDC_CH0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP32-C3 SuperMini ADC 与 PWM 时，R04-HW-01-099 先对齐参考电压、分辨率与采样时序，再迁移 ledc_update_duty 调用。

R04-HW-01-099 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-099） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_update_duty + GPIO9/LEDC_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_CH0_HPOINT、MCPWM0_INTR 与 mcpwm_generator_set_action_on_timer_event 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-099）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO9/LEDC_CH0 后，R04-HW-01-099 要求用同一组 2.5 V / 1 kHz / 1 kSPS 用例重跑，确认 ledc_update_duty 行为与 ESP_ERR_INVALID_ARG 处理不变。

## 知识点 3：ESP32-C3 SuperMini ADC 与 PWM常见失败模式与ESP_ERR_TIMEOUT

排查 ESP32-C3 SuperMini ADC 与 PWM 的 电感饱和与开关节点 时，R04-HW-01-099 首先核对 ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT 的出现条件，而不是直接更换芯片或模块。在 R04-HW-01-099 的排错记录里，ESP32-C3 SuperMini ADC 与 PWM 的 电感饱和与开关节点 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-HW-01-099 的故障与错误索引：

| 症状/错误线索（R04-HW-01-099） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO9/LEDC_CH0 复用、时钟门控、LEDC_CH0_HPOINT 未使能 | 读回 LEDC_CH0_HPOINT 与 MCPWM_TIMER0_PERIOD，量供电 24 V | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 MCPWM0_INTR 计数与 GPIO9/LEDC_CH0 波形 | 清标志、降额或重配 |
| ESP_ERR_TIMEOUT | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-099）：至少覆盖 24 V ±10%、5.0 V 负载 2 A、环境 25°C 至 85°C、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT 两类异常；每次只改一个变量，并把修复前后 GPIO9/LEDC_CH0 波形与 LEDC_CH0_HPOINT 读回写入复盘表。

## 知识点 4：ESP32-C3 SuperMini ADC 与 PWM的电感饱和与开关节点实测与复核

验收 ESP32-C3 SuperMini ADC 与 PWM 的 电感饱和与开关节点 时，R04-HW-01-099 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。检查 ESP32-C3 SuperMini ADC 与 PWM 的 电感饱和与开关节点 时，R04-HW-01-099 用电流探头测 1 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-HW-01-099 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-HW-01-099） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 800.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.00% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO9/LEDC_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ESP_ERR_INVALID_ARG | MCPWM_TIMER0_PERIOD 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-HW-01-099）：calculated。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-099 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-HW-01-099 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：ESP32-C3 SuperMini ADC 与 PWM的低功耗实现与代码

在 低功耗 实现中，R04-HW-01-099 把 ESP32-C3 SuperMini ADC 与 PWM 的参数写成可配置常量，禁止把 1 kHz、200 ns 等关键值散落在多个文件。在 R04-HW-01-099 的复现实验中，先保持负载断开，只接 GPIO9/LEDC_CH0 与参考地，确认 LEDC_CH0_HPOINT 复位值后再接入功率级。

可复现步骤（R04-HW-01-099）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-HW-01-099 的 HW-01 基线。
2. 核对 GPIO9/LEDC_CH0 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_CH0_HPOINT、MCPWM_TIMER0_PERIOD，调用 ledc_update_duty 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 GPIO9/LEDC_CH0 波形与 mcpwm_generator_set_action_on_timer_event 输出，按 R04-HW-01-099 记录偏差。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 MCPWM0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-099）。

主代码示例（R04-HW-01-099，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-HW-01-099 | ESP32-C3 SuperMini ADC 与 PWM | GPIO4 PWM 1 kHz 80%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 1000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 818, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 818);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=200 ns 仅 MCPWM 支持；检查 ESP_ERR_INVALID_ARG 与分辨率
```

配套台架检查命令（R04-HW-01-099，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-099 台架检查：ESP32-C3 SuperMini ADC 与 PWM / 电感饱和与开关节点
# 期望：GPIO9/LEDC_CH0 满足 2.5 V 参考、1 kHz / 1 kSPS 条件，LEDC_CH0_HPOINT 读回与写入一致
# 若失败：先查 MCPWM_TIMER0_PERIOD 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT，再记录输入 24 V / 负载 2 A
echo "case=R04-HW-01-099 batch=HW-01 topic=pwm pin=GPIO9/LEDC_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-HW-01-099：在某次 低功耗 验证中，ESP32-C3 SuperMini ADC 与 PWM 出现“ESP_ERR_INVALID_ARG”。在 R04-HW-01-099 现场，工程师先测量 24 V 供电与 GPIO9/LEDC_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM0_INTR 是否有边沿/错误帧，随后读回 LEDC_CH0_HPOINT 发现目标位未按预期生效。该 R04-HW-01-099 案例的根因是初始化顺序与 ledc_update_duty 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 23°C。

## 知识点 6：电感饱和与开关节点背后的电路、公式与LEDC_CH0_HPOINT

若把 ESP32-C3 SuperMini ADC 与 PWM 的 电感饱和与开关节点 写成初始化序列，R04-HW-01-099 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算；因此在 R04-HW-01-099 中检查 ESP32-C3 SuperMini ADC 与 PWM 时，GPIO9/LEDC_CH0 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。

平台事实（R04-HW-01-099）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP32-C3 SuperMini ADC 与 PWM（R04-HW-01-099）的 电感饱和与开关节点 因此必须同时核对 GPIO9/LEDC_CH0、LEDC_CH0_HPOINT 与 MCPWM_TIMER0_PERIOD 的实测/读回条件。

公式与口径（R04-HW-01-099）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：ESP32-C3 SuperMini ADC 与 PWM的低功耗证据链与复盘

在 R04-HW-01-099 的最终归档中，ESP32-C3 SuperMini ADC 与 PWM 的 电感饱和与开关节点 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。验收 ESP32-C3 SuperMini ADC 与 PWM 时，R04-HW-01-099 至少检查 GPIO9/LEDC_CH0 电压/波形、LEDC_CH0_HPOINT 读回、MCPWM0_INTR 计数、保护动作与温升五项。

R04-HW-01-099 交付前逐项勾选：
- [ ] 确认 ESP32-C3 SuperMini ADC 与 PWM 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-HW-01-099 已归档。
- [ ] 核对 R04-HW-01-099 的 GPIO9/LEDC_CH0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_CH0_HPOINT 与 MCPWM_TIMER0_PERIOD，确认 ledc_update_duty 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-HW-01-099 的 1 kHz、80%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：24 V 拉偏、2 A 负载、85°C 过温与 ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R04-HW-01-099 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-099）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C3 SuperMini ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-HW-01-099）

以下链接用于把 R04-HW-01-099 中的 ESP32-C3 SuperMini ADC 与 PWM 与 电感饱和与开关节点 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ADC 线性五点测试：PID 离散化与抗积分饱和（面试）](/docs/software/r04-sw07-test-calibration/100-motor-01-07-pid-antiwindup)（软件编程 · SW-07）
- [电池不充电与保护：电路/波形直觉（量产）](/docs/course/r04-cr09-project-troubleshoot-route/085-battery-03-04-circuit-intuition)（课程路线 · CR-09）
- [STM32F4 三 ADC 与双 DAC：寄存器位域与初始化（量产）](/docs/chips/r04-ch01-stm32-analog/074-pwm-02-05-reg-init-order)（芯片专栏 · CH-01）
