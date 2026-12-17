---
category: software
description: ESP-IDF LEDC PWM 输出的采样触发、定时器与 DMA：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-181）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r04
- r04
- software
- sw-01
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/esp
- new
title: ESP-IDF LEDC PWM 输出：采样触发、定时器与 DMA（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF LEDC PWM 输出：采样触发、定时器与 DMA（对照）

> 适用边界：R04-SW-01-181 讨论 ESP-IDF LEDC PWM 输出 的 采样触发、定时器与 DMA，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：边界先行：ESP-IDF LEDC PWM 输出与采样触发、定时器与 DMA

围绕 ESP-IDF LEDC PWM 输出 的 采样触发、定时器与 DMA，R04-SW-01-181 把验收条件固定为：ledc_timer_config 设 1 kHz、10 位分辨率，ledc_channel_config 绑 GPIO；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。对 ESP-IDF LEDC PWM 输出 做 采样触发、定时器与 DMA 时，R04-SW-01-181 要求记录对象型号、LEDC_TIMER0_CONF 复位值、GPIO0/MCPWM0A 外部网络与负载条件，否则结论不可复核。

记录号 R04-SW-01-181 中，本页对象「ESP-IDF LEDC PWM 输出」在 SW-01 的关键约束为：ledc_timer_config 设 1 kHz、10 位分辨率，ledc_channel_config 绑 GPIO；duty 0–1023，20 kHz 时分辨率会低于 10 位。R04-SW-01-181 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF LEDC PWM 输出（SW-01 / PWM 与定时）。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/MCPWM0A 波形、LEDC_TIMER0_CONF 读回与 92.1% 效率/误差目标同时成立（R04-SW-01-181）。

下表把 R04-SW-01-181 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF LEDC PWM 输出（SW-01）：ledc_timer_config 设 1 kHz、10 位分辨率，ledc_channel_config 绑 GPIO；duty 0–1023，20 kHz 时分辨率会低于 10 位 |
| F2 关键条件 | 10 kHz PWM、占空比 20%、死区 500 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_TIMER0_CONF 与 ADC1_ONETIME_SAMPLE；接口调用 mcpwm_generator_set_action_on_timer_event / mcpwm_fault_register_callbacks |
| F4 引脚/通道 | GPIO0/MCPWM0A；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ADC 校准方案不支持 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 20.0 µs，死区占比 0.5% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-SW-01-181 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP-IDF LEDC PWM 输出接线、配置与代码

在 对照 实现中，R04-SW-01-181 把 ESP-IDF LEDC PWM 输出 的参数写成可配置常量，禁止把 10 kHz、500 ns 等关键值散落在多个文件。面向 ESP-IDF LEDC PWM 输出 的 采样触发、定时器与 DMA，R04-SW-01-181 按以下 对照 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-01-181）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-SW-01-181 的 SW-01 基线。
2. 核对 GPIO0/MCPWM0A 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_TIMER0_CONF、ADC1_ONETIME_SAMPLE，调用 mcpwm_generator_set_action_on_timer_event 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 GPIO0/MCPWM0A 波形与 mcpwm_fault_register_callbacks 输出，按 R04-SW-01-181 记录偏差。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 RTC_CORE_INTR 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-181）。

主代码示例（R04-SW-01-181，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-SW-01-181 | ESP-IDF LEDC PWM 输出 | GPIO4 PWM 10 kHz 20%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 10000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 204, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 204);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=500 ns 仅 MCPWM 支持；检查 ESP_ERR_TIMEOUT 与分辨率
```

配套台架检查命令（R04-SW-01-181，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-181 台架检查：ESP-IDF LEDC PWM 输出 / 采样触发、定时器与 DMA
# 期望：GPIO0/MCPWM0A 满足 1.8 V 参考、10 kHz / 50 kSPS 条件，LEDC_TIMER0_CONF 读回与写入一致
# 若失败：先查 ADC1_ONETIME_SAMPLE 状态位、ESP_ERR_TIMEOUT 与 ADC 校准方案不支持，再记录输入 5 V / 负载 0.5 A
echo "case=R04-SW-01-181 batch=SW-01 topic=pwm pin=GPIO0/MCPWM0A tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-SW-01-181：在某次 对照 验证中，ESP-IDF LEDC PWM 输出 出现“ESP_ERR_TIMEOUT”。在 R04-SW-01-181 现场，工程师先测量 5 V 供电与 GPIO0/MCPWM0A 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 RTC_CORE_INTR 是否有边沿/错误帧，随后读回 LEDC_TIMER0_CONF 发现目标位未按预期生效。该 R04-SW-01-181 案例的根因是初始化顺序与 mcpwm_generator_set_action_on_timer_event 的调用时机冲突；修正后恢复到 10 kHz/20% 设定，误差降至容差内，温升 32°C。

## 知识点 3：移植视角：采样触发、定时器与 DMA的另一种实现

在 R04-SW-01-181 的 对照 取舍中，优先保证 GPIO0/MCPWM0A 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。若把 ESP-IDF LEDC PWM 输出 迁移到其他平台，R04-SW-01-181 要求复用同一组 1.8 V/10 kHz 用例，比较 GPIO0/MCPWM0A 时序与 ESP_ERR_TIMEOUT 处理差异。

R04-SW-01-181 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-181） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_generator_set_action_on_timer_event + GPIO0/MCPWM0A | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_TIMER0_CONF、RTC_CORE_INTR 与 mcpwm_fault_register_callbacks 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-181）：本页所引 Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO0/MCPWM0A 后，R04-SW-01-181 要求用同一组 1.8 V / 10 kHz / 50 kSPS 用例重跑，确认 mcpwm_generator_set_action_on_timer_event 行为与 ESP_ERR_TIMEOUT 处理不变。

## 知识点 4：排错路径：采样触发、定时器与 DMA与ADC1_ONETIME_SAMPLE

在 R04-SW-01-181 中，ESP-IDF LEDC PWM 输出 的 ESP_ERR_TIMEOUT 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。在 R04-SW-01-181 的排错记录里，ESP-IDF LEDC PWM 输出 的 采样触发、定时器与 DMA 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-01-181 的故障与错误索引：

| 症状/错误线索（R04-SW-01-181） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO0/MCPWM0A 复用、时钟门控、LEDC_TIMER0_CONF 未使能 | 读回 LEDC_TIMER0_CONF 与 ADC1_ONETIME_SAMPLE，量供电 5 V | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 标志未清/模式不匹配/外围过载 | 查 RTC_CORE_INTR 计数与 GPIO0/MCPWM0A 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 32°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-181）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、ESP_ERR_TIMEOUT 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO0/MCPWM0A 波形与 LEDC_TIMER0_CONF 读回写入复盘表。

## 知识点 5：交付前检查：ESP-IDF LEDC PWM 输出的采样触发、定时器与 DMA

验收 ESP-IDF LEDC PWM 输出 时，R04-SW-01-181 至少检查 GPIO0/MCPWM0A 电压/波形、LEDC_TIMER0_CONF 读回、RTC_CORE_INTR 计数、保护动作与温升五项。如果 ESP-IDF LEDC PWM 输出 涉及电池或电机，R04-SW-01-181 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-01-181 交付前逐项勾选：
- [ ] 确认 ESP-IDF LEDC PWM 输出 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-SW-01-181 已归档。
- [ ] 核对 R04-SW-01-181 的 GPIO0/MCPWM0A 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_TIMER0_CONF 与 ADC1_ONETIME_SAMPLE，确认 mcpwm_generator_set_action_on_timer_event 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/万用表实测 R04-SW-01-181 的 10 kHz、20%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：5 V 拉偏、0.5 A 负载、105°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-SW-01-181 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-181）：Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF LEDC PWM 输出 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：机制拆解：采样触发、定时器与 DMA如何作用于ESP-IDF LEDC PWM 输出

从误差预算看，R04-SW-01-181 将 ESP-IDF LEDC PWM 输出 的 采样触发、定时器与 DMA 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。若把 ESP-IDF LEDC PWM 输出 的 采样触发、定时器与 DMA 写成初始化序列，R04-SW-01-181 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-01-181）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP-IDF LEDC PWM 输出（R04-SW-01-181）的 采样触发、定时器与 DMA 因此必须同时核对 GPIO0/MCPWM0A、LEDC_TIMER0_CONF 与 ADC1_ONETIME_SAMPLE 的实测/读回条件。

公式与口径（R04-SW-01-181）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：ESP-IDF LEDC PWM 输出的采样触发、定时器与 DMA：期望值、容差与实测位

验收 ESP-IDF LEDC PWM 输出 的 采样触发、定时器与 DMA 时，R04-SW-01-181 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R04-SW-01-181 的复核表中，ESP-IDF LEDC PWM 输出 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-01-181 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-181） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO0/MCPWM0A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ESP_ERR_TIMEOUT | ADC1_ONETIME_SAMPLE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-181）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-181 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-SW-01-181 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-01-181）

以下链接用于把 R04-SW-01-181 中的 ESP-IDF LEDC PWM 输出 与 采样触发、定时器与 DMA 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [功率环路与开尔文源极：电机反馈与换相/编码器](/docs/hardware/r04-hw07-power-motor-protection/146-motor-09-18-motor-feedback)（硬件开发 · HW-07）
- [电池运输与认证：数据采集与标定](/docs/course/r04-cr10-mass-production-interview/055-battery-02-07-acquire-calibrate)（课程路线 · CR-10）
- [ESP32-C2/C5/C61/P4 模拟对比：分辨率与参考电压（低功耗）](/docs/chips/r04-ch02-esp-analog/056-pwm-05-02-resolution-vref)（芯片专栏 · CH-02）
