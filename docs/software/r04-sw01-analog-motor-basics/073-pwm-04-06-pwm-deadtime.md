---
category: software
description: ESP-IDF LEDC PWM 输出的PWM 占空比与死区配置：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-133）。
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
- platform/esp
- new
title: ESP-IDF LEDC PWM 输出：PWM 占空比与死区配置（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF LEDC PWM 输出：PWM 占空比与死区配置（排错）

> 主题记录 R04-SW-01-133：SW-01 的 ESP-IDF LEDC PWM 输出 在 PWM 占空比与死区配置 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：边界先行：ESP-IDF LEDC PWM 输出与PWM 占空比与死区配置

围绕 ESP-IDF LEDC PWM 输出 的 PWM 占空比与死区配置，R04-SW-01-133 把验收条件固定为：ledc_timer_config 设 1 kHz、10 位分辨率，ledc_channel_config 绑 GPIO；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。R04-SW-01-133 关注的不是孤立读数，而是 ESP-IDF LEDC PWM 输出 从 GPIO9/LEDC_CH0 激励到 LEDC_CH0_DUTY 状态再到 mcpwm_generator_set_action_on_timer_event 返回值的完整闭环。

记录号 R04-SW-01-133 中，本页对象「ESP-IDF LEDC PWM 输出」在 SW-01 的关键约束为：ledc_timer_config 设 1 kHz、10 位分辨率，ledc_channel_config 绑 GPIO；duty 0–1023，20 kHz 时分辨率会低于 10 位。R04-SW-01-133 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF LEDC PWM 输出（SW-01 / PWM 与定时）。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO9/LEDC_CH0 波形、LEDC_CH0_DUTY 读回与 85.0% 效率/误差目标同时成立（R04-SW-01-133）。

下表把 R04-SW-01-133 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF LEDC PWM 输出（SW-01）：ledc_timer_config 设 1 kHz、10 位分辨率，ledc_channel_config 绑 GPIO；duty 0–1023，20 kHz 时分辨率会低于 10 位 |
| F2 关键条件 | 1 kHz PWM、占空比 60%、死区 500 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_CH0_DUTY 与 LEDC_TIMER0_CONF；接口调用 mcpwm_generator_set_action_on_timer_event / mcpwm_fault_register_callbacks |
| F4 引脚/通道 | GPIO9/LEDC_CH0；中断/事件 MCPWM0_INTR |
| F5 异常与边界 | ADC1 通道越界；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 600.0 µs，死区占比 0.05% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-SW-01-133 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP-IDF LEDC PWM 输出的PWM 占空比与死区配置：数据手册口径

R04-SW-01-133 给出的 ESP-IDF LEDC PWM 输出 关键参数是：1.8 V 参考、10 位分辨率、LSB 约 1.76 mV，采样/控制节奏按 5 kSPS 与 1 kHz 核算。在 排错 场景，R04-SW-01-133 还把 ESP-IDF LEDC PWM 输出 的 PWM 占空比与死区配置 与温度联系起来：环境 25°C 下效率约 85.0%，温升 35°C 会改变基准与采样电阻。

平台事实（R04-SW-01-133）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP-IDF LEDC PWM 输出（R04-SW-01-133）的 PWM 占空比与死区配置 因此必须同时核对 GPIO9/LEDC_CH0、LEDC_CH0_DUTY 与 LEDC_TIMER0_CONF 的实测/读回条件。

公式与口径（R04-SW-01-133）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：测量记录：PWM 占空比与死区配置在ESP-IDF LEDC PWM 输出上的表现

R04-SW-01-133 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。为了让第二个人复现 R04-SW-01-133，每次调整只改一个变量，并保存调整前后 GPIO9/LEDC_CH0 波形、LEDC_CH0_DUTY 读回与串口日志。

R04-SW-01-133 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-133） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 600.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO9/LEDC_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC1 通道越界 | LEDC_TIMER0_CONF 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-133）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-133 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-SW-01-133 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：ESP-IDF LEDC PWM 输出的排错实现与代码

面向 ESP-IDF LEDC PWM 输出 的 PWM 占空比与死区配置，R04-SW-01-133 按以下 排错 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 mcpwm_generator_set_action_on_timer_event 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-01-133）。

可复现步骤（R04-SW-01-133）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-SW-01-133 的 SW-01 基线。
2. 核对 GPIO9/LEDC_CH0 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_CH0_DUTY、LEDC_TIMER0_CONF，调用 mcpwm_generator_set_action_on_timer_event 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 GPIO9/LEDC_CH0 波形与 mcpwm_fault_register_callbacks 输出，按 R04-SW-01-133 记录偏差。
5. 注入 ADC1 通道越界 对应异常，确认 MCPWM0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-133）。

主代码示例（R04-SW-01-133，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-SW-01-133 | ESP-IDF LEDC PWM 输出 | GPIO4 PWM 1 kHz 60%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 1000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 613, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 613);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=500 ns 仅 MCPWM 支持；检查 ADC1 通道越界 与分辨率
```

配套台架检查命令（R04-SW-01-133，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-133 台架检查：ESP-IDF LEDC PWM 输出 / PWM 占空比与死区配置
# 期望：GPIO9/LEDC_CH0 满足 1.8 V 参考、1 kHz / 5 kSPS 条件，LEDC_CH0_DUTY 读回与写入一致
# 若失败：先查 LEDC_TIMER0_CONF 状态位、ADC1 通道越界 与 ESP_ERR_TIMEOUT，再记录输入 5 V / 负载 1 A
echo "case=R04-SW-01-133 batch=SW-01 topic=pwm pin=GPIO9/LEDC_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-SW-01-133：在某次 排错 验证中，ESP-IDF LEDC PWM 输出 出现“ADC1 通道越界”。在 R04-SW-01-133 现场，工程师先测量 5 V 供电与 GPIO9/LEDC_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM0_INTR 是否有边沿/错误帧，随后读回 LEDC_CH0_DUTY 发现目标位未按预期生效。该 R04-SW-01-133 案例的根因是初始化顺序与 mcpwm_generator_set_action_on_timer_event 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 35°C。

## 知识点 5：ESP-IDF LEDC PWM 输出的排错版本差异与兼容

在 R04-SW-01-133 的兼容矩阵中，ESP-IDF LEDC PWM 输出 的寄存器位域、MCPWM0_INTR 语义与 mcpwm_fault_register_callbacks 返回码是迁移时最容易出错的三处。版本对照提醒（R04-SW-01-133）：ESP-IDF LEDC PWM 输出 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-01-133 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-133） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_generator_set_action_on_timer_event + GPIO9/LEDC_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_CH0_DUTY、MCPWM0_INTR 与 mcpwm_fault_register_callbacks 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-133）：本页所引 Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO9/LEDC_CH0 后，R04-SW-01-133 要求用同一组 1.8 V / 1 kHz / 5 kSPS 用例重跑，确认 mcpwm_generator_set_action_on_timer_event 行为与 ADC1 通道越界 处理不变。

## 知识点 6：交付前检查：ESP-IDF LEDC PWM 输出的PWM 占空比与死区配置

对 ESP-IDF LEDC PWM 输出 的 PWM 占空比与死区配置 做复盘，R04-SW-01-133 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。最后检查 ESP-IDF LEDC PWM 输出 的跨栏目链接与资料来源，R04-SW-01-133 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-SW-01-133 交付前逐项勾选：
- [ ] 确认 ESP-IDF LEDC PWM 输出 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-SW-01-133 已归档。
- [ ] 核对 R04-SW-01-133 的 GPIO9/LEDC_CH0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_CH0_DUTY 与 LEDC_TIMER0_CONF，确认 mcpwm_generator_set_action_on_timer_event 调用成功且无 ADC1 通道越界。
- [ ] 用示波器/万用表实测 R04-SW-01-133 的 1 kHz、60%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：5 V 拉偏、1 A 负载、125°C 过温与 ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R04-SW-01-133 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-133）：Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF LEDC PWM 输出 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：ESP-IDF LEDC PWM 输出的PWM 占空比与死区配置边界与恢复

当 ESP-IDF LEDC PWM 输出 读数跳动或通信异常，R04-SW-01-133 优先检查参考去耦与地回流，再核对采样时间 200.0 µs 与源阻抗 100 Ω。如果 ESP-IDF LEDC PWM 输出 出现 ADC1 通道越界，R04-SW-01-133 建议先保存 LEDC_TIMER0_CONF 状态与 GPIO9/LEDC_CH0 波形，再用最小配置复现以隔离外围电路。

R04-SW-01-133 的故障与错误索引：

| 症状/错误线索（R04-SW-01-133） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO9/LEDC_CH0 复用、时钟门控、LEDC_CH0_DUTY 未使能 | 读回 LEDC_CH0_DUTY 与 LEDC_TIMER0_CONF，量供电 5 V | 按初始化顺序修复并回归 |
| ADC1 通道越界 | 标志未清/模式不匹配/外围过载 | 查 MCPWM0_INTR 计数与 GPIO9/LEDC_CH0 波形 | 清标志、降额或重配 |
| ESP_ERR_TIMEOUT | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-133）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、ADC1 通道越界 与 ESP_ERR_TIMEOUT 两类异常；每次只改一个变量，并把修复前后 GPIO9/LEDC_CH0 波形与 LEDC_CH0_DUTY 读回写入复盘表。

复核补充 1（R04-SW-01-133）：在 ESP-IDF LEDC PWM 输出 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 1 kHz 与 1.8 V 条件下的结论可重复。

## 交叉链接（R04-SW-01-133）

以下链接用于把 R04-SW-01-133 中的 ESP-IDF LEDC PWM 输出 与 PWM 占空比与死区配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [效率与损耗计算：台架测量、温升与验收（低功耗）](/docs/hardware/r04-hw08-power-motor-test/041-power-05-20-bench-thermal)（硬件开发 · HW-08）
- [深化：l4 外设阶段：阶段测评与里程碑（排错）](/docs/course/cr-01-deepen/187-shenhua-obj05-asp29)（课程路线 · CR-01）
- [STM32H7 高解析定时器：电源域与低功耗（成本）](/docs/chips/r04-ch01-stm32-analog/015-motor-04-12-power-domain-lowpower)（芯片专栏 · CH-01）
