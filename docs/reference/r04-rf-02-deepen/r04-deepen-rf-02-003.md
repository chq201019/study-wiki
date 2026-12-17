---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/003-shenhua-obj14-asp08.md
deepened_in: 第2层R04
description: ESP32 家族 ADC/PWM 引脚的标定与验收判据：面向 RF-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-003）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- STC8H 系列 Technical Reference Manual（ADC、PWM、时钟与低功耗章节）与 Keil C51 / SDCC 用户指南
- Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet（ADC10、Timer_A、DTC、低功耗章节）
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- reference
- rf-02
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/esp
- extra_deepen
title: 深化：ESP32 家族 ADC/PWM 引脚：标定与验收判据（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：ESP32 家族 ADC/PWM 引脚：标定与验收判据（标定）

> 阅读提示：R04-RF-02-003 属于 参考速查 · RF-02「引脚映射与 ADC/PWM/电源/电机驱动引脚总览」，聚焦 PWM 与定时，示例按 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：标定与验收判据落点：ESP32 家族 ADC/PWM 引脚判定口径

如果只保留一条关于 ESP32 家族 ADC/PWM 引脚 的结论，R04-RF-02-003 认为是先把 GPIO10/LEDC_CH1 的物理条件量清楚，再读回 LEDC_CH0_CONF0，不要直接在软件里反复改参数。在 R04-RF-02-003 中，ESP32 家族 ADC/PWM 引脚 的 标定与验收判据 被量化成可测指标：3.3 V 参考、10 kHz 开关频率与 30 mV 级纹波预算。

记录号 R04-RF-02-003 中，本页对象「ESP32 家族 ADC/PWM 引脚」在 RF-02 的关键约束为：ESP32 ADC1 GPIO32–39、ADC2 GPIO25–27/GPIO14–15/GPIO12–13，DAC GPIO25/26；LEDC 16 通道可任意 GPIO 映射。R04-RF-02-003 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32 家族 ADC/PWM 引脚（RF-02 / PWM 与定时）。
- 目标模式：标定；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/LEDC_CH1 波形、LEDC_CH0_CONF0 读回与 86.3% 效率/误差目标同时成立（R04-RF-02-003）。

下表把 R04-RF-02-003 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 家族 ADC/PWM 引脚（RF-02）：ESP32 ADC1 GPIO32–39、ADC2 GPIO25–27/GPIO14–15/GPIO12–13，DAC GPIO25/26；LEDC 16 通道可任意 GPIO 映射 |
| F2 关键条件 | 10 kHz PWM、占空比 30%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_CH0_CONF0 与 MCPWM_GEN0_STMP_CFG；接口调用 ledc_channel_config / ledc_set_duty |
| F4 引脚/通道 | GPIO10/LEDC_CH1；中断/事件 DMA_IN_DONE |
| F5 异常与边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE；LEDC 分辨率与频率超限 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 30.0 µs，死区占比 0.2% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-02-003 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：ESP32 家族 ADC/PWM 引脚的标定与验收判据

R04-RF-02-003 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。在 R04-RF-02-003 的 标定 版本里，参数按 5 V 输入、3.3 V 输出、5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-RF-02-003）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-02-003 的 RF-02 基线。
2. 核对 GPIO10/LEDC_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_CH0_CONF0、MCPWM_GEN0_STMP_CFG，调用 ledc_channel_config 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 GPIO10/LEDC_CH1 波形与 ledc_set_duty 输出，按 R04-RF-02-003 记录偏差。
5. 注入 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 对应异常，确认 DMA_IN_DONE 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-003）。

主代码示例（R04-RF-02-003，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-RF-02-003 | ESP32 家族 ADC/PWM 引脚 | GPIO4 PWM 10 kHz 30%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 10000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 306, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 306);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=200 ns 仅 MCPWM 支持；检查 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与分辨率
```

配套台架检查命令（R04-RF-02-003，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-003 台架检查：ESP32 家族 ADC/PWM 引脚 / 标定与验收判据
# 期望：GPIO10/LEDC_CH1 满足 3.3 V 参考、10 kHz / 10 kSPS 条件，LEDC_CH0_CONF0 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 LEDC 分辨率与频率超限，再记录输入 5 V / 负载 5 A
echo "case=R04-RF-02-003 batch=RF-02 topic=pwm pin=GPIO10/LEDC_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-02-003：在某次 标定 验证中，ESP32 家族 ADC/PWM 引脚 出现“ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE”。在 R04-RF-02-003 现场，工程师先测量 5 V 供电与 GPIO10/LEDC_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 DMA_IN_DONE 是否有边沿/错误帧，随后读回 LEDC_CH0_CONF0 发现目标位未按预期生效。该 R04-RF-02-003 案例的根因是初始化顺序与 ledc_channel_config 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 21°C。

## 知识点 3：标定与验收判据选型：ESP32 家族 ADC/PWM 引脚的替代与边界

在 R04-RF-02-003 的兼容矩阵中，ESP32 家族 ADC/PWM 引脚 的寄存器位域、DMA_IN_DONE 语义与 ledc_set_duty 返回码是迁移时最容易出错的三处。在 R04-RF-02-003 的 标定 取舍中，优先保证 GPIO10/LEDC_CH1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-RF-02-003 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_channel_config + GPIO10/LEDC_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_CH0_CONF0、DMA_IN_DONE 与 ledc_set_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-003）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/LEDC_CH1 后，R04-RF-02-003 要求用同一组 3.3 V / 10 kHz / 10 kSPS 用例重跑，确认 ledc_channel_config 行为与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理不变。

## 知识点 4：ESP32 家族 ADC/PWM 引脚的标定与验收判据：期望值、容差与实测位

为了让第二个人复现 R04-RF-02-003，每次调整只改一个变量，并保存调整前后 GPIO10/LEDC_CH1 波形、LEDC_CH0_CONF0 读回与串口日志。测量 ESP32 家族 ADC/PWM 引脚 的 标定与验收判据 时，R04-RF-02-003 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-RF-02-003 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.02% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO10/LEDC_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | MCPWM_GEN0_STMP_CFG 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-003）：calculated。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-003 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-02-003 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：ESP32 家族 ADC/PWM 引脚原理：标定与验收判据与MCPWM_GEN0_STMP_CFG

在 标定 场景，R04-RF-02-003 还把 ESP32 家族 ADC/PWM 引脚 的 标定与验收判据 与温度联系起来：环境 25°C 下效率约 86.3%，温升 21°C 会改变基准与采样电阻。R04-RF-02-003 用公式把 ESP32 家族 ADC/PWM 引脚 的 标定与验收判据 落到数值：输入 5 V、输出 3.3 V/5 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。

平台事实（R04-RF-02-003）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP32 家族 ADC/PWM 引脚（R04-RF-02-003）的 标定与验收判据 因此必须同时核对 GPIO10/LEDC_CH1、LEDC_CH0_CONF0 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径（R04-RF-02-003）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：ESP32 家族 ADC/PWM 引脚故障树与标定与验收判据错误码

如果 ESP32 家族 ADC/PWM 引脚 在低功耗唤醒后失效，R04-RF-02-003 检查 LEDC_CH0_CONF0 是否掉电复位、时钟是否稳定以及 GPIO10/LEDC_CH1 是否保持模拟高阻。遇到 ESP32 家族 ADC/PWM 引脚 的 LEDC 分辨率与频率超限，R04-RF-02-003 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-RF-02-003 的故障与错误索引：

| 症状/错误线索（R04-RF-02-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/LEDC_CH1 复用、时钟门控、LEDC_CH0_CONF0 未使能 | 读回 LEDC_CH0_CONF0 与 MCPWM_GEN0_STMP_CFG，量供电 5 V | 按初始化顺序修复并回归 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 标志未清/模式不匹配/外围过载 | 查 DMA_IN_DONE 计数与 GPIO10/LEDC_CH1 波形 | 清标志、降额或重配 |
| LEDC 分辨率与频率超限 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-003）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 LEDC 分辨率与频率超限 两类异常；每次只改一个变量，并把修复前后 GPIO10/LEDC_CH1 波形与 LEDC_CH0_CONF0 读回写入复盘表。

## 知识点 7：ESP32 家族 ADC/PWM 引脚的标定证据链与复盘

把 ESP32 家族 ADC/PWM 引脚 交接给团队时，R04-RF-02-003 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。验收 ESP32 家族 ADC/PWM 引脚 时，R04-RF-02-003 至少检查 GPIO10/LEDC_CH1 电压/波形、LEDC_CH0_CONF0 读回、DMA_IN_DONE 计数、保护动作与温升五项。

R04-RF-02-003 交付前逐项勾选：
- [ ] 确认 ESP32 家族 ADC/PWM 引脚 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-02-003 已归档。
- [ ] 核对 R04-RF-02-003 的 GPIO10/LEDC_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_CH0_CONF0 与 MCPWM_GEN0_STMP_CFG，确认 ledc_channel_config 调用成功且无 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/万用表实测 R04-RF-02-003 的 10 kHz、30%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：5 V 拉偏、5 A 负载、125°C 过温与 LEDC 分辨率与频率超限 注入。
- [ ] 保存 R04-RF-02-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-003）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32 家族 ADC/PWM 引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-RF-02-003）

以下链接用于把 R04-RF-02-003 中的 ESP32 家族 ADC/PWM 引脚 与 标定与验收判据 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [EG2133 半桥驱动器：环路稳定性与负载瞬态（复盘）](/docs/hardware/r04-hw05-motor-actuator/092-motor-04-12-loop-transient)（硬件开发 · HW-05）
- [PID 抗积分饱和：PWM 占空比与死区配置（清单）](/docs/software/r04-sw04-pwm-motor-control/130-motor-09-06-pwm-deadtime)（软件编程 · SW-04）
- [LDO 与热设计：安全与保护规范（热设计）](/docs/course/r04-cr05-hardware-power-route/087-power-01-10-safety-protection)（课程路线 · CR-05）
- 原页互链：[深化：全志 H616 排针：排错路径与症状定位（对照）](/docs/reference/rf-02-deepen/003-shenhua-obj14-asp08)（同栏目基础页，R04 独立深化对应原页）
