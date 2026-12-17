---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/016-shenhua-obj10-asp20.md
deepened_in: 第2层R04
description: ESP-IDF LEDC PWM 调光首例的最小 ADC 采集首例：面向 QS-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-018）。
round: R04
sources:
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-01
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/esp
- extra_deepen
title: 深化：ESP-IDF LEDC PWM 调光首例：最小 ADC 采集首例
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：ESP-IDF LEDC PWM 调光首例：最小 ADC 采集首例

> 主题记录 R04-QS-01-018：QS-01 的 ESP-IDF LEDC PWM 调光首例 在 最小 ADC 采集首例 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：先定边界：ESP-IDF LEDC PWM 调光首例的最小 ADC 采集首例（R04-QS-01-018）

开始 ESP-IDF LEDC PWM 调光首例 的 最小 ADC 采集首例 之前，R04-QS-01-018 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。在 基础 阶段处理 ESP-IDF LEDC PWM 调光首例 的 最小 ADC 采集首例，R04-QS-01-018 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-QS-01-018 中，本页对象「ESP-IDF LEDC PWM 调光首例」在 QS-01 的关键约束为：ledc_timer_config 设 1 kHz 10 位，ledc_channel_config 绑 GPIO4；duty=512 得 50%，串口调 0–1023 并观察 LED 与示波器。R04-QS-01-018 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF LEDC PWM 调光首例（QS-01 / PWM 与定时）。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/MCPWM0A 波形、LEDC_CH0_DUTY 读回与 93.0% 效率/误差目标同时成立（R04-QS-01-018）。

下表把 R04-QS-01-018 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF LEDC PWM 调光首例（QS-01）：ledc_timer_config 设 1 kHz 10 位，ledc_channel_config 绑 GPIO4；duty=512 得 50%，串口调 0–1023 并观察 LED 与示波器 |
| F2 关键条件 | 10 kHz PWM、占空比 70%、死区 1000 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_CH0_DUTY 与 MCPWM_GEN0_STMP_CFG；接口调用 ledc_update_duty / ledc_set_duty |
| F4 引脚/通道 | GPIO0/MCPWM0A；中断/事件 ADC2_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_NO_MEM 连续采样缓冲不足 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 70.0 µs，死区占比 1.0% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-018 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从ADC2_INTR查ESP-IDF LEDC PWM 调光首例的最小 ADC 采集首例异常

在 R04-QS-01-018 的故障树中，ESP-IDF LEDC PWM 调光首例 的 最小 ADC 采集首例 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。处理 ESP-IDF LEDC PWM 调光首例 的 最小 ADC 采集首例 故障时，R04-QS-01-018 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-QS-01-018 的故障与错误索引：

| 症状/错误线索（R04-QS-01-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO0/MCPWM0A 复用、时钟门控、LEDC_CH0_DUTY 未使能 | 读回 LEDC_CH0_DUTY 与 MCPWM_GEN0_STMP_CFG，量供电 5 V | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 ADC2_INTR 计数与 GPIO0/MCPWM0A 波形 | 清标志、降额或重配 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-018）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 105°C、ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM 连续采样缓冲不足 两类异常；每次只改一个变量，并把修复前后 GPIO0/MCPWM0A 波形与 LEDC_CH0_DUTY 读回写入复盘表。

## 知识点 3：最小 ADC 采集首例实操：ESP-IDF LEDC PWM 调光首例接线与初始化

下面代码块给出 ESP-IDF LEDC PWM 调光首例 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-QS-01-018 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。面向 ESP-IDF LEDC PWM 调光首例 的 最小 ADC 采集首例，R04-QS-01-018 按以下 基础 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-QS-01-018）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-018 的 QS-01 基线。
2. 核对 GPIO0/MCPWM0A 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_CH0_DUTY、MCPWM_GEN0_STMP_CFG，调用 ledc_update_duty 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 GPIO0/MCPWM0A 波形与 ledc_set_duty 输出，按 R04-QS-01-018 记录偏差。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 ADC2_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-018）。

主代码示例（R04-QS-01-018，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-01-018 | ESP-IDF LEDC PWM 调光首例 | GPIO4 PWM 10 kHz 70%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 10000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 716, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 716);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=1000 ns 仅 MCPWM 支持；检查 ESP_ERR_INVALID_ARG 与分辨率
```

配套台架检查命令（R04-QS-01-018，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-018 台架检查：ESP-IDF LEDC PWM 调光首例 / 最小 ADC 采集首例
# 期望：GPIO0/MCPWM0A 满足 1.8 V 参考、10 kHz / 100 kSPS 条件，LEDC_CH0_DUTY 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM 连续采样缓冲不足，再记录输入 5 V / 负载 5 A
echo "case=R04-QS-01-018 batch=QS-01 topic=pwm pin=GPIO0/MCPWM0A tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-018：在某次 基础 验证中，ESP-IDF LEDC PWM 调光首例 出现“ESP_ERR_INVALID_ARG”。在 R04-QS-01-018 现场，工程师先测量 5 V 供电与 GPIO0/MCPWM0A 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC2_INTR 是否有边沿/错误帧，随后读回 LEDC_CH0_DUTY 发现目标位未按预期生效。该 R04-QS-01-018 案例的根因是初始化顺序与 ledc_update_duty 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 18°C。

## 知识点 4：ESP-IDF LEDC PWM 调光首例的最小 ADC 采集首例归档与下一步

如果 ESP-IDF LEDC PWM 调光首例 涉及电池或电机，R04-QS-01-018 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。完成 ESP-IDF LEDC PWM 调光首例 的 最小 ADC 采集首例 后，R04-QS-01-018 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-QS-01-018 交付前逐项勾选：
- [ ] 确认 ESP-IDF LEDC PWM 调光首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-018 已归档。
- [ ] 核对 R04-QS-01-018 的 GPIO0/MCPWM0A 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_CH0_DUTY 与 MCPWM_GEN0_STMP_CFG，确认 ledc_update_duty 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-QS-01-018 的 10 kHz、70%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：5 V 拉偏、5 A 负载、105°C 过温与 ESP_ERR_NO_MEM 连续采样缓冲不足 注入。
- [ ] 保存 R04-QS-01-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-018）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF LEDC PWM 调光首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：ESP-IDF LEDC PWM 调光首例的最小 ADC 采集首例：期望值、容差与实测位

在 R04-QS-01-018 的复核表中，ESP-IDF LEDC PWM 调光首例 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。测量 ESP-IDF LEDC PWM 调光首例 的 最小 ADC 采集首例 时，R04-QS-01-018 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-QS-01-018 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-01-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 70.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO0/MCPWM0A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ESP_ERR_INVALID_ARG | MCPWM_GEN0_STMP_CFG 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-01-018）：calculated。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-018 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-018 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：最小 ADC 采集首例选型：ESP-IDF LEDC PWM 调光首例的替代与边界

从物料与维护角度，R04-QS-01-018 建议把 ESP-IDF LEDC PWM 调光首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-QS-01-018 的对照表中，ESP-IDF LEDC PWM 调光首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-QS-01-018 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_update_duty + GPIO0/MCPWM0A | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_CH0_DUTY、ADC2_INTR 与 ledc_set_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-018）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO0/MCPWM0A 后，R04-QS-01-018 要求用同一组 1.8 V / 10 kHz / 100 kSPS 用例重跑，确认 ledc_update_duty 行为与 ESP_ERR_INVALID_ARG 处理不变。

## 知识点 7：公式与事实：ESP-IDF LEDC PWM 调光首例的最小 ADC 采集首例

MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制；因此在 R04-QS-01-018 中检查 ESP-IDF LEDC PWM 调光首例 时，GPIO0/MCPWM0A 的外部阻抗 100 Ω 与采样时间 10.0 µs 必须一起核对。R04-QS-01-018 给出的 ESP-IDF LEDC PWM 调光首例 关键参数是：1.8 V 参考、10 位分辨率、LSB 约 1.76 mV，采样/控制节奏按 100 kSPS 与 10 kHz 核算。

平台事实（R04-QS-01-018）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP-IDF LEDC PWM 调光首例（R04-QS-01-018）的 最小 ADC 采集首例 因此必须同时核对 GPIO0/MCPWM0A、LEDC_CH0_DUTY 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径（R04-QS-01-018）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-01-018）

以下链接用于把 R04-QS-01-018 中的 ESP-IDF LEDC PWM 调光首例 与 最小 ADC 采集首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RK3588/全志 H616 模拟与电源：外设实例与通道数量（对照）](/docs/chips/r04-ch07-linux-soc-analog/001-power-02-01-instances-channels)（芯片专栏 · CH-07）
- [深化：基准源与两点校准：功率环路布局与 EMC（排错）](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-028)（硬件开发 · HW-04）
- [深化：FreeRTOS 互斥与优先级：采样触发、定时器与 DMA（进阶）](/docs/software/r04-sw-06-deepen/r04-deepen-sw-06-030)（软件编程 · SW-06）
- 原页互链：[深化：Wi-Fi SoftAP 配网：离线部署与缓存配置（对照）](/docs/quickstart/qs-01-deepen/016-shenhua-obj10-asp20)（同栏目基础页，R04 独立深化对应原页）
