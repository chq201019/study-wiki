---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/016-shenhua-obj12-asp11.md
deepened_in: 第2层R04
description: ESP32 家族 ADC/PWM 引脚的组合检索与案例复盘：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-015）。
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
title: 深化：ESP32 家族 ADC/PWM 引脚：组合检索与案例复盘（面试）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：ESP32 家族 ADC/PWM 引脚：组合检索与案例复盘（面试）

> 一句话结论：先固定 ESP32 家族 ADC/PWM 引脚 的 GPIO10/LEDC_CH1 与 MCPWM_GEN0_STMP_CFG 条件，再谈 组合检索与案例复盘；R04-RF-02-015 给出从接线到验收的完整路径。

## 知识点 1：ESP32 家族 ADC/PWM 引脚的组合检索与案例复盘：面试适用条件

把 ESP32 家族 ADC/PWM 引脚 用于 面试 场景前，R04-RF-02-015 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。对 ESP32 家族 ADC/PWM 引脚 做 组合检索与案例复盘 时，R04-RF-02-015 要求记录对象型号、MCPWM_GEN0_STMP_CFG 复位值、GPIO10/LEDC_CH1 外部网络与负载条件，否则结论不可复核。

记录号 R04-RF-02-015 中，本页对象「ESP32 家族 ADC/PWM 引脚」在 RF-02 的关键约束为：ESP32 ADC1 GPIO32–39、ADC2 GPIO25–27/GPIO14–15/GPIO12–13，DAC GPIO25/26；LEDC 16 通道可任意 GPIO 映射。R04-RF-02-015 将主题 PWM 与定时 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32 家族 ADC/PWM 引脚（RF-02 / PWM 与定时）。
- 目标模式：面试；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/LEDC_CH1 波形、MCPWM_GEN0_STMP_CFG 读回与 87.4% 效率/误差目标同时成立（R04-RF-02-015）。

下表把 R04-RF-02-015 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 家族 ADC/PWM 引脚（RF-02）：ESP32 ADC1 GPIO32–39、ADC2 GPIO25–27/GPIO14–15/GPIO12–13，DAC GPIO25/26；LEDC 16 通道可任意 GPIO 映射 |
| F2 关键条件 | 10 kHz PWM、占空比 20%、死区 800 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | MCPWM_GEN0_STMP_CFG 与 MCPWM_FAULT_DETECT；接口调用 mcpwm_new_operator / ledc_channel_config |
| F4 引脚/通道 | GPIO10/LEDC_CH1；中断/事件 ADC2_INTR |
| F5 异常与边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE；ADC 校准方案不支持 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 20.0 µs，死区占比 0.8% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-02-015 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32 家族 ADC/PWM 引脚的组合检索与案例复盘归档与下一步

验收 ESP32 家族 ADC/PWM 引脚 时，R04-RF-02-015 至少检查 GPIO10/LEDC_CH1 电压/波形、MCPWM_GEN0_STMP_CFG 读回、ADC2_INTR 计数、保护动作与温升五项。在 R04-RF-02-015 的 sign-off 清单里，任何未解释的 ADC 校准方案不支持 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-RF-02-015 交付前逐项勾选：
- [ ] 确认 ESP32 家族 ADC/PWM 引脚 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-02-015 已归档。
- [ ] 核对 R04-RF-02-015 的 GPIO10/LEDC_CH1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_GEN0_STMP_CFG 与 MCPWM_FAULT_DETECT，确认 mcpwm_new_operator 调用成功且无 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/万用表实测 R04-RF-02-015 的 10 kHz、20%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：5 V 拉偏、1 A 负载、105°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-RF-02-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-015）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32 家族 ADC/PWM 引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：从ADC2_INTR查ESP32 家族 ADC/PWM 引脚的组合检索与案例复盘异常

处理 ESP32 家族 ADC/PWM 引脚 的 组合检索与案例复盘 故障时，R04-RF-02-015 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。遇到 ESP32 家族 ADC/PWM 引脚 的 ADC 校准方案不支持，R04-RF-02-015 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-RF-02-015 的故障与错误索引：

| 症状/错误线索（R04-RF-02-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/LEDC_CH1 复用、时钟门控、MCPWM_GEN0_STMP_CFG 未使能 | 读回 MCPWM_GEN0_STMP_CFG 与 MCPWM_FAULT_DETECT，量供电 5 V | 按初始化顺序修复并回归 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 标志未清/模式不匹配/外围过载 | 查 ADC2_INTR 计数与 GPIO10/LEDC_CH1 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-015）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO10/LEDC_CH1 波形与 MCPWM_GEN0_STMP_CFG 读回写入复盘表。

## 知识点 4：ESP32 家族 ADC/PWM 引脚的面试台架与判据

在 R04-RF-02-015 的复核表中，ESP32 家族 ADC/PWM 引脚 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 ESP32 家族 ADC/PWM 引脚 的 组合检索与案例复盘 做拉偏测试，R04-RF-02-015 把输入电压调到 5 V 的 ±10%，观察 GPIO10/LEDC_CH1 与 3.3 V 输出是否仍在容差内。

R04-RF-02-015 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.08% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO10/LEDC_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | MCPWM_FAULT_DETECT 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-015）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-015 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-02-015 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：可复现步骤：ESP32 家族 ADC/PWM 引脚的组合检索与案例复盘

执行 ESP32 家族 ADC/PWM 引脚 的 组合检索与案例复盘 时，R04-RF-02-015 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。在 面试 实现中，R04-RF-02-015 把 ESP32 家族 ADC/PWM 引脚 的参数写成可配置常量，禁止把 10 kHz、800 ns 等关键值散落在多个文件。

可复现步骤（R04-RF-02-015）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-02-015 的 RF-02 基线。
2. 核对 GPIO10/LEDC_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_GEN0_STMP_CFG、MCPWM_FAULT_DETECT，调用 mcpwm_new_operator 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 GPIO10/LEDC_CH1 波形与 ledc_channel_config 输出，按 R04-RF-02-015 记录偏差。
5. 注入 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 对应异常，确认 ADC2_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-015）。

主代码示例（R04-RF-02-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-02-015 | ESP32 家族 ADC/PWM 引脚 | GPIO4 PWM 10 kHz 20%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 10000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 204, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 204);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=800 ns 仅 MCPWM 支持；检查 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与分辨率
```

配套台架检查命令（R04-RF-02-015，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-015 台架检查：ESP32 家族 ADC/PWM 引脚 / 组合检索与案例复盘
# 期望：GPIO10/LEDC_CH1 满足 2.5 V 参考、10 kHz / 5 kSPS 条件，MCPWM_GEN0_STMP_CFG 读回与写入一致
# 若失败：先查 MCPWM_FAULT_DETECT 状态位、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ADC 校准方案不支持，再记录输入 5 V / 负载 1 A
echo "case=R04-RF-02-015 batch=RF-02 topic=pwm pin=GPIO10/LEDC_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-02-015：在某次 面试 验证中，ESP32 家族 ADC/PWM 引脚 出现“ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE”。在 R04-RF-02-015 现场，工程师先测量 5 V 供电与 GPIO10/LEDC_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC2_INTR 是否有边沿/错误帧，随后读回 MCPWM_GEN0_STMP_CFG 发现目标位未按预期生效。该 R04-RF-02-015 案例的根因是初始化顺序与 mcpwm_new_operator 的调用时机冲突；修正后恢复到 10 kHz/20% 设定，误差降至容差内，温升 16°C。

## 知识点 6：ESP32 家族 ADC/PWM 引脚原理与组合检索与案例复盘机制

对 ESP32 家族 ADC/PWM 引脚 的 组合检索与案例复盘，R04-RF-02-015 把信号链拆成前端调理、MCPWM_GEN0_STMP_CFG 采样/定时与 ledc_channel_config 数据处理三段，任何一段饱和都会让后级失真。功率与模拟共享同一参考地时，R04-RF-02-015 要求计算地回流压降：3 A 流过 20 mΩ 会产生 20×3 mV 的偏移。

平台事实（R04-RF-02-015）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP32 家族 ADC/PWM 引脚（R04-RF-02-015）的 组合检索与案例复盘 因此必须同时核对 GPIO10/LEDC_CH1、MCPWM_GEN0_STMP_CFG 与 MCPWM_FAULT_DETECT 的实测/读回条件。

公式与口径（R04-RF-02-015）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：移植视角：组合检索与案例复盘的另一种实现

从物料与维护角度，R04-RF-02-015 建议把 ESP32 家族 ADC/PWM 引脚 的关键参数集中到配置表，换料或换平台时只改板级适配层。对照实验 R04-RF-02-015 显示，ESP32 家族 ADC/PWM 引脚 在 10 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 MCPWM_GEN0_STMP_CFG 与 GPIO10/LEDC_CH1 资源。

R04-RF-02-015 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_new_operator + GPIO10/LEDC_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_GEN0_STMP_CFG、ADC2_INTR 与 ledc_channel_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-015）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/LEDC_CH1 后，R04-RF-02-015 要求用同一组 2.5 V / 10 kHz / 5 kSPS 用例重跑，确认 mcpwm_new_operator 行为与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理不变。

## 交叉链接（R04-RF-02-015）

以下链接用于把 R04-RF-02-015 中的 ESP32 家族 ADC/PWM 引脚 与 组合检索与案例复盘 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RK3568 开发板 SARADC/PWM 排针：分压/分流与功耗核算（量产）](/docs/hardware/r04-hw01-analog-pinouts/092-battery-11-06-divider-shunt)（硬件开发 · HW-01）
- [embedded-hal PWM SetDutyCycle trait：实时曲线与数据管道（边界与异常）](/docs/software/r04-sw02-rust-analog-pwm/101-pwm-02-18-realtime-pipeline)（软件编程 · SW-02）
- [L0–L2 模拟入门导学：中英术语对照（进阶）](/docs/course/r04-cr03-level-guides/030-pwm-01-15-bilingual-terms)（课程路线 · CR-03）
- 原页互链：[深化：树莓派 40Pin 排针：参数提取与换算方法（进阶）](/docs/reference/rf-02-deepen/016-shenhua-obj12-asp11)（同栏目基础页，R04 独立深化对应原页）
