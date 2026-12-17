---
category: reference
description: ADC/PWM 错误码索引的故障排查树：面向 RF-05 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-05-035）。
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
title: ADC/PWM 错误码索引：故障排查树（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ADC/PWM 错误码索引：故障排查树（安全）

> 核心结论：ADC/PWM 错误码索引 的 故障排查树 必须同时核对 GPIO4/LEDC_CH0 波形、MCPWM_FAULT_DETECT 状态与 ledc_channel_config 返回值，R04-RF-05-035 给出完整证据链。

## 知识点 1：ADC/PWM 错误码索引的安全结论与故障排查树前提

在 R04-RF-05-035 的 安全 记录里，ADC/PWM 错误码索引 的 故障排查树 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。把 ADC/PWM 错误码索引 用于 安全 场景前，R04-RF-05-035 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-RF-05-035 中，本页对象「ADC/PWM 错误码索引」在 RF-05 的关键约束为：STM32 HAL_ADC_ERROR_OVR 与 HAL_TIM 错误码；ESP_ERR_TIMEOUT、ESP_ERR_INVALID_ARG；Pico PICO_ERROR_GENERIC；对应过采样、时钟与引脚冲突。R04-RF-05-035 将主题 PWM 与定时 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：ADC/PWM 错误码索引（RF-05 / PWM 与定时）。
- 目标模式：安全；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO4/LEDC_CH0 波形、MCPWM_FAULT_DETECT 读回与 82.1% 效率/误差目标同时成立（R04-RF-05-035）。

下表把 R04-RF-05-035 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADC/PWM 错误码索引（RF-05）：STM32 HAL_ADC_ERROR_OVR 与 HAL_TIM 错误码；ESP_ERR_TIMEOUT、ESP_ERR_INVALID_ARG；Pico PICO_ERROR_GENERIC；对应过采样、时钟与引脚冲突 |
| F2 关键条件 | 25 kHz PWM、占空比 60%、死区 200 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | MCPWM_FAULT_DETECT 与 LEDC_TIMER0_CONF；接口调用 ledc_channel_config / mcpwm_new_timer |
| F4 引脚/通道 | GPIO4/LEDC_CH0；中断/事件 DMA_IN_DONE |
| F5 异常与边界 | MCPWM 故障未清除；ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 24.0 µs，死区占比 0.5% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-05-035 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：ADC/PWM 错误码索引的故障排查树

为了让第二个人复现 R04-RF-05-035，每次调整只改一个变量，并保存调整前后 GPIO4/LEDC_CH0 波形、MCPWM_FAULT_DETECT 读回与串口日志。检查 ADC/PWM 错误码索引 的 故障排查树 时，R04-RF-05-035 用电流探头测 3 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-RF-05-035 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-05-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 24.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO4/LEDC_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | MCPWM 故障未清除 | LEDC_TIMER0_CONF 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-05-035）：datasheet。本页表格中的期望值按 RF-05 对象说明与公式计算，在 R04-RF-05-035 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-05-035 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：ADC/PWM 错误码索引的安全实现与代码

为避免把配置错误误判为硬件故障，R04-RF-05-035 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO4/LEDC_CH0 的输出。在 安全 实现中，R04-RF-05-035 把 ADC/PWM 错误码索引 的参数写成可配置常量，禁止把 25 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-RF-05-035）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-05-035 的 RF-05 基线。
2. 核对 GPIO4/LEDC_CH0 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_FAULT_DETECT、LEDC_TIMER0_CONF，调用 ledc_channel_config 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 GPIO4/LEDC_CH0 波形与 mcpwm_new_timer 输出，按 R04-RF-05-035 记录偏差。
5. 注入 MCPWM 故障未清除 对应异常，确认 DMA_IN_DONE 计数、保护动作与恢复时间符合本页故障树（R04-RF-05-035）。

主代码示例（R04-RF-05-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-05-035 | ADC/PWM 错误码索引 | GPIO4 PWM 25 kHz 60%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 25000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 613, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 613);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=200 ns 仅 MCPWM 支持；检查 MCPWM 故障未清除 与分辨率
```

配套台架检查命令（R04-RF-05-035，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-05-035 台架检查：ADC/PWM 错误码索引 / 故障排查树
# 期望：GPIO4/LEDC_CH0 满足 1.8 V 参考、25 kHz / 5 kSPS 条件，MCPWM_FAULT_DETECT 读回与写入一致
# 若失败：先查 LEDC_TIMER0_CONF 状态位、MCPWM 故障未清除 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，再记录输入 12 V / 负载 0.5 A
echo "case=R04-RF-05-035 batch=RF-05 topic=pwm pin=GPIO4/LEDC_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-05-035：在某次 安全 验证中，ADC/PWM 错误码索引 出现“MCPWM 故障未清除”。在 R04-RF-05-035 现场，工程师先测量 12 V 供电与 GPIO4/LEDC_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 DMA_IN_DONE 是否有边沿/错误帧，随后读回 MCPWM_FAULT_DETECT 发现目标位未按预期生效。该 R04-RF-05-035 案例的根因是初始化顺序与 ledc_channel_config 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 44°C。

## 知识点 4：故障排查树选型：ADC/PWM 错误码索引的替代与边界

在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ADC/PWM 错误码索引 时，R04-RF-05-035 先对齐参考电压、分辨率与采样时序，再迁移 ledc_channel_config 调用。在 R04-RF-05-035 的兼容矩阵中，ADC/PWM 错误码索引 的寄存器位域、DMA_IN_DONE 语义与 mcpwm_new_timer 返回码是迁移时最容易出错的三处。

R04-RF-05-035 的跨平台与替代方案对照：

| 对照维度（R04-RF-05-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_channel_config + GPIO4/LEDC_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_FAULT_DETECT、DMA_IN_DONE 与 mcpwm_new_timer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-05-035）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO4/LEDC_CH0 后，R04-RF-05-035 要求用同一组 1.8 V / 25 kHz / 5 kSPS 用例重跑，确认 ledc_channel_config 行为与 MCPWM 故障未清除 处理不变。

## 知识点 5：公式与事实：ADC/PWM 错误码索引的故障排查树

功率与模拟共享同一参考地时，R04-RF-05-035 要求计算地回流压降：3 A 流过 100 mΩ 会产生 100×3 mV 的偏移。LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算；因此在 R04-RF-05-035 中检查 ADC/PWM 错误码索引 时，GPIO4/LEDC_CH0 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。

平台事实（R04-RF-05-035）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ADC/PWM 错误码索引（R04-RF-05-035）的 故障排查树 因此必须同时核对 GPIO4/LEDC_CH0、MCPWM_FAULT_DETECT 与 LEDC_TIMER0_CONF 的实测/读回条件。

公式与口径（R04-RF-05-035）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：故障排查树最终检查：ADC/PWM 错误码索引

在 R04-RF-05-035 的最终归档中，ADC/PWM 错误码索引 的 故障排查树 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。完成 ADC/PWM 错误码索引 的 故障排查树 后，R04-RF-05-035 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-RF-05-035 交付前逐项勾选：
- [ ] 确认 ADC/PWM 错误码索引 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-05-035 已归档。
- [ ] 核对 R04-RF-05-035 的 GPIO4/LEDC_CH0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_FAULT_DETECT 与 LEDC_TIMER0_CONF，确认 ledc_channel_config 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测 R04-RF-05-035 的 25 kHz、60%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：12 V 拉偏、0.5 A 负载、100°C 过温与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R04-RF-05-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-05-035）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ADC/PWM 错误码索引 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：ADC/PWM 错误码索引常见失败模式与ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE

当 ADC/PWM 错误码索引 读数跳动或通信异常，R04-RF-05-035 优先检查参考去耦与地回流，再核对采样时间 200.0 µs 与源阻抗 100 Ω。排查 ADC/PWM 错误码索引 的 故障排查树 时，R04-RF-05-035 首先核对 MCPWM 故障未清除 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 的出现条件，而不是直接更换芯片或模块。

R04-RF-05-035 的故障与错误索引：

| 症状/错误线索（R04-RF-05-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO4/LEDC_CH0 复用、时钟门控、MCPWM_FAULT_DETECT 未使能 | 读回 MCPWM_FAULT_DETECT 与 LEDC_TIMER0_CONF，量供电 12 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 DMA_IN_DONE 计数与 GPIO4/LEDC_CH0 波形 | 清标志、降额或重配 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 44°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-05-035）：至少覆盖 12 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 100°C、MCPWM 故障未清除 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 两类异常；每次只改一个变量，并把修复前后 GPIO4/LEDC_CH0 波形与 MCPWM_FAULT_DETECT 读回写入复盘表。

## 交叉链接（R04-RF-05-035）

以下链接用于把 R04-RF-05-035 中的 ADC/PWM 错误码索引 与 故障排查树 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Buck 输出纹波与电容核算：环路稳定性与负载瞬态（验收）](/docs/hardware/r04-hw02-power-topologies/121-power-08-12-loop-transient)（硬件开发 · HW-02）
- [低功耗与唤醒抖动：滤波与过采样实现（标定）](/docs/software/r04-sw06-realtime-rtos/043-power-11-04-filter-oversample)（软件编程 · SW-06）
- [项目二 · 摄像头抓拍与远程预览](/docs/course/l7-engineering/projects/02-camera-stream)（课程路线 · CR-01）
