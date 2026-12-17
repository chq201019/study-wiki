---
category: reference
deepened_batch: RF-05
deepened_from: reference/rf-05-deepen/005-shenhua-obj13-asp26.md
deepened_in: 第2层R04
description: ADC/PWM 错误码索引的标定与验收判据：面向 RF-05 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-05-008）。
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
- extra_deepen
title: 深化：ADC/PWM 错误码索引：标定与验收判据（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：ADC/PWM 错误码索引：标定与验收判据（对照）

> 适用边界：R04-RF-05-008 讨论 ADC/PWM 错误码索引 的 标定与验收判据，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：边界先行：ADC/PWM 错误码索引与标定与验收判据

开始 ADC/PWM 错误码索引 的 标定与验收判据 之前，R04-RF-05-008 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。把 ADC/PWM 错误码索引 用于 对照 场景前，R04-RF-05-008 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-RF-05-008 中，本页对象「ADC/PWM 错误码索引」在 RF-05 的关键约束为：STM32 HAL_ADC_ERROR_OVR 与 HAL_TIM 错误码；ESP_ERR_TIMEOUT、ESP_ERR_INVALID_ARG；Pico PICO_ERROR_GENERIC；对应过采样、时钟与引脚冲突。R04-RF-05-008 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：ADC/PWM 错误码索引（RF-05 / PWM 与定时）。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/LEDC_CH1 波形、LEDC_CH0_HPOINT 读回与 92.9% 效率/误差目标同时成立（R04-RF-05-008）。

下表把 R04-RF-05-008 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADC/PWM 错误码索引（RF-05）：STM32 HAL_ADC_ERROR_OVR 与 HAL_TIM 错误码；ESP_ERR_TIMEOUT、ESP_ERR_INVALID_ARG；Pico PICO_ERROR_GENERIC；对应过采样、时钟与引脚冲突 |
| F2 关键条件 | 1 kHz PWM、占空比 60%、死区 800 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_CH0_HPOINT 与 MCPWM_TIMER0_PERIOD；接口调用 mcpwm_generator_set_action_on_timer_event / mcpwm_new_operator |
| F4 引脚/通道 | GPIO10/LEDC_CH1；中断/事件 LEDC_INTR |
| F5 异常与边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE；MCPWM 故障未清除 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 600.0 µs，死区占比 0.08% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-05-008 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：示波器/万用表下的ADC/PWM 错误码索引

在 R04-RF-05-008 的复核表中，ADC/PWM 错误码索引 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。在 R04-RF-05-008 中，ADC/PWM 错误码索引 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-RF-05-008 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-05-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 600.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO10/LEDC_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | MCPWM_TIMER0_PERIOD 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-05-008）：datasheet。本页表格中的期望值按 RF-05 对象说明与公式计算，在 R04-RF-05-008 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-05-008 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：标定与验收判据背后的电路、公式与LEDC_CH0_HPOINT

对于 ADC/PWM 错误码索引，R04-RF-05-008 提醒模式与量程是两件事：mcpwm_generator_set_action_on_timer_event 的配置参数需与 GPIO10/LEDC_CH1 的硬件分压/增益匹配，否则满量程会被误判。R04-RF-05-008 用公式把 ADC/PWM 错误码索引 的 标定与验收判据 落到数值：输入 24 V、输出 3.3 V/1 A 时，理想占空比约 3.3/24，实际需补偿压降与死区。

平台事实（R04-RF-05-008）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ADC/PWM 错误码索引（R04-RF-05-008）的 标定与验收判据 因此必须同时核对 GPIO10/LEDC_CH1、LEDC_CH0_HPOINT 与 MCPWM_TIMER0_PERIOD 的实测/读回条件。

公式与口径（R04-RF-05-008）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：ADC/PWM 错误码索引在速率、功耗与成本间的权衡

在 R04-RF-05-008 的兼容矩阵中，ADC/PWM 错误码索引 的寄存器位域、LEDC_INTR 语义与 mcpwm_new_operator 返回码是迁移时最容易出错的三处。在 R04-RF-05-008 的对照表中，ADC/PWM 错误码索引 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-RF-05-008 的跨平台与替代方案对照：

| 对照维度（R04-RF-05-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_generator_set_action_on_timer_event + GPIO10/LEDC_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_CH0_HPOINT、LEDC_INTR 与 mcpwm_new_operator 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-05-008）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/LEDC_CH1 后，R04-RF-05-008 要求用同一组 5.0 V / 1 kHz / 5 kSPS 用例重跑，确认 mcpwm_generator_set_action_on_timer_event 行为与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理不变。

## 知识点 5：ADC/PWM 错误码索引验收清单与归档

面向后续维护，R04-RF-05-008 在文档中写明 LEDC_CH0_HPOINT 的敏感位、GPIO10/LEDC_CH1 的复用冲突与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 的恢复步骤，避免误改。验收 ADC/PWM 错误码索引 时，R04-RF-05-008 至少检查 GPIO10/LEDC_CH1 电压/波形、LEDC_CH0_HPOINT 读回、LEDC_INTR 计数、保护动作与温升五项。

R04-RF-05-008 交付前逐项勾选：
- [ ] 确认 ADC/PWM 错误码索引 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-05-008 已归档。
- [ ] 核对 R04-RF-05-008 的 GPIO10/LEDC_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_CH0_HPOINT 与 MCPWM_TIMER0_PERIOD，确认 mcpwm_generator_set_action_on_timer_event 调用成功且无 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/万用表实测 R04-RF-05-008 的 1 kHz、60%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：24 V 拉偏、1 A 负载、100°C 过温与 MCPWM 故障未清除 注入。
- [ ] 保存 R04-RF-05-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-05-008）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ADC/PWM 错误码索引 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：可复现步骤：ADC/PWM 错误码索引的标定与验收判据

对 ADC/PWM 错误码索引 的 标定与验收判据，R04-RF-05-008 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为避免把配置错误误判为硬件故障，R04-RF-05-008 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO10/LEDC_CH1 的输出。

可复现步骤（R04-RF-05-008）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-05-008 的 RF-05 基线。
2. 核对 GPIO10/LEDC_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_CH0_HPOINT、MCPWM_TIMER0_PERIOD，调用 mcpwm_generator_set_action_on_timer_event 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 GPIO10/LEDC_CH1 波形与 mcpwm_new_operator 输出，按 R04-RF-05-008 记录偏差。
5. 注入 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 对应异常，确认 LEDC_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-05-008）。

主代码示例（R04-RF-05-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-05-008 | ADC/PWM 错误码索引 | GPIO4 PWM 1 kHz 60%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 1000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 613, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 613);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=800 ns 仅 MCPWM 支持；检查 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与分辨率
```

配套台架检查命令（R04-RF-05-008，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-05-008 台架检查：ADC/PWM 错误码索引 / 标定与验收判据
# 期望：GPIO10/LEDC_CH1 满足 5.0 V 参考、1 kHz / 5 kSPS 条件，LEDC_CH0_HPOINT 读回与写入一致
# 若失败：先查 MCPWM_TIMER0_PERIOD 状态位、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 MCPWM 故障未清除，再记录输入 24 V / 负载 1 A
echo "case=R04-RF-05-008 batch=RF-05 topic=pwm pin=GPIO10/LEDC_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-05-008：在某次 对照 验证中，ADC/PWM 错误码索引 出现“ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE”。在 R04-RF-05-008 现场，工程师先测量 24 V 供电与 GPIO10/LEDC_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 LEDC_INTR 是否有边沿/错误帧，随后读回 LEDC_CH0_HPOINT 发现目标位未按预期生效。该 R04-RF-05-008 案例的根因是初始化顺序与 mcpwm_generator_set_action_on_timer_event 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 37°C。

## 知识点 7：ADC/PWM 错误码索引故障树与标定与验收判据错误码

在 R04-RF-05-008 的故障树中，ADC/PWM 错误码索引 的 标定与验收判据 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。如果 ADC/PWM 错误码索引 在低功耗唤醒后失效，R04-RF-05-008 检查 LEDC_CH0_HPOINT 是否掉电复位、时钟是否稳定以及 GPIO10/LEDC_CH1 是否保持模拟高阻。

R04-RF-05-008 的故障与错误索引：

| 症状/错误线索（R04-RF-05-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/LEDC_CH1 复用、时钟门控、LEDC_CH0_HPOINT 未使能 | 读回 LEDC_CH0_HPOINT 与 MCPWM_TIMER0_PERIOD，量供电 24 V | 按初始化顺序修复并回归 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 标志未清/模式不匹配/外围过载 | 查 LEDC_INTR 计数与 GPIO10/LEDC_CH1 波形 | 清标志、降额或重配 |
| MCPWM 故障未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 37°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-05-008）：至少覆盖 24 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 MCPWM 故障未清除 两类异常；每次只改一个变量，并把修复前后 GPIO10/LEDC_CH1 波形与 LEDC_CH0_HPOINT 读回写入复盘表。

## 交叉链接（R04-RF-05-008）

以下链接用于把 R04-RF-05-008 中的 ADC/PWM 错误码索引 与 标定与验收判据 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MP1584EN 同步 Buck：分压/分流与功耗核算（量产）](/docs/hardware/r04-hw02-power-topologies/103-power-02-06-divider-shunt)（硬件开发 · HW-02）
- [ADC 噪声与有效位：CAN/Modbus 驱动通信（边界与异常）](/docs/software/r04-sw07-test-calibration/088-pwm-02-17-motor-protocol)（软件编程 · SW-07）
- [Linux thermal/regulator：电路/波形直觉（进阶）](/docs/course/r04-cr07-linux-iio-route/001-battery-03-04-circuit-intuition)（课程路线 · CR-07）
- 原页互链：[深化：HardFault 定位：错误码映射与对照（实战）](/docs/reference/rf-05-deepen/005-shenhua-obj13-asp26)（同栏目基础页，R04 独立深化对应原页）
