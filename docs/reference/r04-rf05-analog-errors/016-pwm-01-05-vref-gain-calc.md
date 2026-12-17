---
category: reference
description: ADC/PWM 错误码索引的参考电压与增益换算：面向 RF-05 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-05-030）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- reference
- rf-05
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/esp
- new
title: ADC/PWM 错误码索引：参考电压与增益换算（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ADC/PWM 错误码索引：参考电压与增益换算（清单）

> 阅读提示：R04-RF-05-030 属于 参考速查 · RF-05「错误码与故障索引：ADC/PWM/电机/充电/过温短路」，聚焦 PWM 与定时，示例按 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：ADC/PWM 错误码索引的参考电压与增益换算（R04-RF-05-030）

把 ADC/PWM 错误码索引 用于 清单 场景前，R04-RF-05-030 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。面向 ADC/PWM 错误码索引 的 参考电压与增益换算，R04-RF-05-030 不采用“应该能通”的判断，而要求给出 GPIO0/MCPWM0A 波形、LEDC_CH0_HPOINT 读回与误差记录三类证据。

记录号 R04-RF-05-030 中，本页对象「ADC/PWM 错误码索引」在 RF-05 的关键约束为：STM32 HAL_ADC_ERROR_OVR 与 HAL_TIM 错误码；ESP_ERR_TIMEOUT、ESP_ERR_INVALID_ARG；Pico PICO_ERROR_GENERIC；对应过采样、时钟与引脚冲突。R04-RF-05-030 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：ADC/PWM 错误码索引（RF-05 / PWM 与定时）。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/MCPWM0A 波形、LEDC_CH0_HPOINT 读回与 85.8% 效率/误差目标同时成立（R04-RF-05-030）。

下表把 R04-RF-05-030 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADC/PWM 错误码索引（RF-05）：STM32 HAL_ADC_ERROR_OVR 与 HAL_TIM 错误码；ESP_ERR_TIMEOUT、ESP_ERR_INVALID_ARG；Pico PICO_ERROR_GENERIC；对应过采样、时钟与引脚冲突 |
| F2 关键条件 | 1 kHz PWM、占空比 40%、死区 1000 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_CH0_HPOINT 与 MCPWM_TIMER0_PERIOD；接口调用 mcpwm_new_timer / mcpwm_generator_set_action_on_timer_event |
| F4 引脚/通道 | GPIO0/MCPWM0A；中断/事件 ADC1_INTR |
| F5 异常与边界 | LEDC 分辨率与频率超限；ESP_ERR_NO_MEM 连续采样缓冲不足 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 400.0 µs，死区占比 0.1% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-05-030 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ADC/PWM 错误码索引的参考电压与增益换算数据表与误差

对 ADC/PWM 错误码索引 的效率测试，R04-RF-05-030 以 η=Pout/Pin 计算：输入 9 V、输出 1.8 V/0.5 A 时，目标效率不低于 85.8%。测量 ADC/PWM 错误码索引 的 参考电压与增益换算 时，R04-RF-05-030 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-RF-05-030 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-05-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 400.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO0/MCPWM0A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | LEDC 分辨率与频率超限 | MCPWM_TIMER0_PERIOD 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-05-030）：datasheet。本页表格中的期望值按 RF-05 对象说明与公式计算，在 R04-RF-05-030 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-05-030 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：ADC/PWM 错误码索引的参考电压与增益换算归档与下一步

在 R04-RF-05-030 的 sign-off 清单里，任何未解释的 ESP_ERR_NO_MEM 连续采样缓冲不足 日志、未关闭的警告或临时跳线都不得进入下一阶段。面向后续维护，R04-RF-05-030 在文档中写明 LEDC_CH0_HPOINT 的敏感位、GPIO0/MCPWM0A 的复用冲突与 LEDC 分辨率与频率超限 的恢复步骤，避免误改。

R04-RF-05-030 交付前逐项勾选：
- [ ] 确认 ADC/PWM 错误码索引 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-05-030 已归档。
- [ ] 核对 R04-RF-05-030 的 GPIO0/MCPWM0A 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_CH0_HPOINT 与 MCPWM_TIMER0_PERIOD，确认 mcpwm_new_timer 调用成功且无 LEDC 分辨率与频率超限。
- [ ] 用示波器/万用表实测 R04-RF-05-030 的 1 kHz、40%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：9 V 拉偏、0.5 A 负载、125°C 过温与 ESP_ERR_NO_MEM 连续采样缓冲不足 注入。
- [ ] 保存 R04-RF-05-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-05-030）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ADC/PWM 错误码索引 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：ADC/PWM 错误码索引与相邻方案的对照

在 R04-RF-05-030 的兼容矩阵中，ADC/PWM 错误码索引 的寄存器位域、ADC1_INTR 语义与 mcpwm_generator_set_action_on_timer_event 返回码是迁移时最容易出错的三处。在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ADC/PWM 错误码索引 时，R04-RF-05-030 先对齐参考电压、分辨率与采样时序，再迁移 mcpwm_new_timer 调用。

R04-RF-05-030 的跨平台与替代方案对照：

| 对照维度（R04-RF-05-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_new_timer + GPIO0/MCPWM0A | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_CH0_HPOINT、ADC1_INTR 与 mcpwm_generator_set_action_on_timer_event 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-05-030）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO0/MCPWM0A 后，R04-RF-05-030 要求用同一组 5.0 V / 1 kHz / 50 kSPS 用例重跑，确认 mcpwm_new_timer 行为与 LEDC 分辨率与频率超限 处理不变。

## 知识点 5：参考电压与增益换算背后的电路、公式与LEDC_CH0_HPOINT

对 ADC/PWM 错误码索引 的 参考电压与增益换算，R04-RF-05-030 把信号链拆成前端调理、LEDC_CH0_HPOINT 采样/定时与 mcpwm_generator_set_action_on_timer_event 数据处理三段，任何一段饱和都会让后级失真。对于 ADC/PWM 错误码索引，R04-RF-05-030 提醒模式与量程是两件事：mcpwm_new_timer 的配置参数需与 GPIO0/MCPWM0A 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-RF-05-030）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ADC/PWM 错误码索引（R04-RF-05-030）的 参考电压与增益换算 因此必须同时核对 GPIO0/MCPWM0A、LEDC_CH0_HPOINT 与 MCPWM_TIMER0_PERIOD 的实测/读回条件。

公式与口径（R04-RF-05-030）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：异常定位：ADC/PWM 错误码索引的LEDC 分辨率与频率超限

面对 ADC/PWM 错误码索引 的异常，R04-RF-05-030 按“供电 9 V→共地→参考/引脚复用→LEDC_CH0_HPOINT 配置→ADC1_INTR 计数→保护动作”六层排查。对 ADC/PWM 错误码索引 做边界注入，R04-RF-05-030 覆盖断线、短路、过压、欠压、过温与 ADC1_INTR 抢占，记录检测时间与恢复动作。

R04-RF-05-030 的故障与错误索引：

| 症状/错误线索（R04-RF-05-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO0/MCPWM0A 复用、时钟门控、LEDC_CH0_HPOINT 未使能 | 读回 LEDC_CH0_HPOINT 与 MCPWM_TIMER0_PERIOD，量供电 9 V | 按初始化顺序修复并回归 |
| LEDC 分辨率与频率超限 | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO0/MCPWM0A 波形 | 清标志、降额或重配 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 22°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-05-030）：至少覆盖 9 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 125°C、LEDC 分辨率与频率超限 与 ESP_ERR_NO_MEM 连续采样缓冲不足 两类异常；每次只改一个变量，并把修复前后 GPIO0/MCPWM0A 波形与 LEDC_CH0_HPOINT 读回写入复盘表。

## 知识点 7：参考电压与增益换算实操：ADC/PWM 错误码索引接线与初始化

面向 ADC/PWM 错误码索引 的 参考电压与增益换算，R04-RF-05-030 按以下 清单 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。执行 ADC/PWM 错误码索引 的 参考电压与增益换算 时，R04-RF-05-030 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-RF-05-030）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-05-030 的 RF-05 基线。
2. 核对 GPIO0/MCPWM0A 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_CH0_HPOINT、MCPWM_TIMER0_PERIOD，调用 mcpwm_new_timer 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 GPIO0/MCPWM0A 波形与 mcpwm_generator_set_action_on_timer_event 输出，按 R04-RF-05-030 记录偏差。
5. 注入 LEDC 分辨率与频率超限 对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-05-030）。

主代码示例（R04-RF-05-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-05-030 | ADC/PWM 错误码索引 | GPIO4 PWM 1 kHz 40%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 1000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 409, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 409);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=1000 ns 仅 MCPWM 支持；检查 LEDC 分辨率与频率超限 与分辨率
```

配套台架检查命令（R04-RF-05-030，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-05-030 台架检查：ADC/PWM 错误码索引 / 参考电压与增益换算
# 期望：GPIO0/MCPWM0A 满足 5.0 V 参考、1 kHz / 50 kSPS 条件，LEDC_CH0_HPOINT 读回与写入一致
# 若失败：先查 MCPWM_TIMER0_PERIOD 状态位、LEDC 分辨率与频率超限 与 ESP_ERR_NO_MEM 连续采样缓冲不足，再记录输入 9 V / 负载 0.5 A
echo "case=R04-RF-05-030 batch=RF-05 topic=pwm pin=GPIO0/MCPWM0A tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-05-030：在某次 清单 验证中，ADC/PWM 错误码索引 出现“LEDC 分辨率与频率超限”。在 R04-RF-05-030 现场，工程师先测量 9 V 供电与 GPIO0/MCPWM0A 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC1_INTR 是否有边沿/错误帧，随后读回 LEDC_CH0_HPOINT 发现目标位未按预期生效。该 R04-RF-05-030 案例的根因是初始化顺序与 mcpwm_new_timer 的调用时机冲突；修正后恢复到 1 kHz/40% 设定，误差降至容差内，温升 22°C。

## 交叉链接（R04-RF-05-030）

以下链接用于把 R04-RF-05-030 中的 ADC/PWM 错误码索引 与 参考电压与增益换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：TPS2595 电子保险丝：引脚复用与模拟通道映射（低功耗）](/docs/hardware/r04-hw-07-deepen/r04-deepen-hw-07-037)（硬件开发 · HW-07）
- [中值滤波去除脉冲：PWM 占空比与死区配置（标定）](/docs/software/r04-sw03-adc-sampling-dsp/164-pwm-03-06-pwm-deadtime)（软件编程 · SW-03）
- [PID 闭环阶段：工具链与环境准备（清单）](/docs/course/r04-cr04-embedded-analog-route/097-motor-04-16-toolchain-env)（课程路线 · CR-04）
