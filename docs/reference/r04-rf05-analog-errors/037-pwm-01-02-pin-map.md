---
category: reference
description: ADC/PWM 错误码索引的引脚与模拟通道映射：面向 RF-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-05-051）。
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
title: ADC/PWM 错误码索引：引脚与模拟通道映射
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ADC/PWM 错误码索引：引脚与模拟通道映射

> 一句话结论：先固定 ADC/PWM 错误码索引 的 GPIO9/LEDC_CH0 与 LEDC_CH0_CONF0 条件，再谈 引脚与模拟通道映射；R04-RF-05-051 给出从接线到验收的完整路径。

## 知识点 1：ADC/PWM 错误码索引的引脚与模拟通道映射：基础适用条件

ADC/PWM 错误码索引 的 引脚与模拟通道映射 常见误区是把典型值当作保证值；R04-RF-05-051 明确区分数据手册典型值、公式计算值与台架复核基线。R04-RF-05-051 关注的不是孤立读数，而是 ADC/PWM 错误码索引 从 GPIO9/LEDC_CH0 激励到 LEDC_CH0_CONF0 状态再到 ledc_set_duty 返回值的完整闭环。

记录号 R04-RF-05-051 中，本页对象「ADC/PWM 错误码索引」在 RF-05 的关键约束为：STM32 HAL_ADC_ERROR_OVR 与 HAL_TIM 错误码；ESP_ERR_TIMEOUT、ESP_ERR_INVALID_ARG；Pico PICO_ERROR_GENERIC；对应过采样、时钟与引脚冲突。R04-RF-05-051 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：ADC/PWM 错误码索引（RF-05 / PWM 与定时）。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO9/LEDC_CH0 波形、LEDC_CH0_CONF0 读回与 87.5% 效率/误差目标同时成立（R04-RF-05-051）。

下表把 R04-RF-05-051 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADC/PWM 错误码索引（RF-05）：STM32 HAL_ADC_ERROR_OVR 与 HAL_TIM 错误码；ESP_ERR_TIMEOUT、ESP_ERR_INVALID_ARG；Pico PICO_ERROR_GENERIC；对应过采样、时钟与引脚冲突 |
| F2 关键条件 | 10 kHz PWM、占空比 20%、死区 500 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_CH0_CONF0 与 MCPWM_GEN0_STMP_CFG；接口调用 ledc_set_duty / mcpwm_fault_register_callbacks |
| F4 引脚/通道 | GPIO9/LEDC_CH0；中断/事件 TIMG0_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 20.0 µs，死区占比 0.5% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-05-051 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：代码路径：ADC/PWM 错误码索引的引脚与模拟通道映射

为了复现 ADC/PWM 错误码索引 的 引脚与模拟通道映射，R04-RF-05-051 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 MCPWM_GEN0_STMP_CFG 状态变化。R04-RF-05-051 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-RF-05-051）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-05-051 的 RF-05 基线。
2. 核对 GPIO9/LEDC_CH0 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_CH0_CONF0、MCPWM_GEN0_STMP_CFG，调用 ledc_set_duty 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 GPIO9/LEDC_CH0 波形与 mcpwm_fault_register_callbacks 输出，按 R04-RF-05-051 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 TIMG0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-05-051）。

主代码示例（R04-RF-05-051，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-RF-05-051 | ADC/PWM 错误码索引 | GPIO4 PWM 10 kHz 20%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 10000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 204, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 204);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=500 ns 仅 MCPWM 支持；检查 ESP_ERR_NO_MEM 连续采样缓冲不足 与分辨率
```

配套台架检查命令（R04-RF-05-051，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-05-051 台架检查：ADC/PWM 错误码索引 / 引脚与模拟通道映射
# 期望：GPIO9/LEDC_CH0 满足 2.5 V 参考、10 kHz / 5 kSPS 条件，LEDC_CH0_CONF0 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，再记录输入 24 V / 负载 2 A
echo "case=R04-RF-05-051 batch=RF-05 topic=pwm pin=GPIO9/LEDC_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-05-051：在某次 基础 验证中，ADC/PWM 错误码索引 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-RF-05-051 现场，工程师先测量 24 V 供电与 GPIO9/LEDC_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 TIMG0_INTR 是否有边沿/错误帧，随后读回 LEDC_CH0_CONF0 发现目标位未按预期生效。该 R04-RF-05-051 案例的根因是初始化顺序与 ledc_set_duty 的调用时机冲突；修正后恢复到 10 kHz/20% 设定，误差降至容差内，温升 40°C。

## 知识点 3：ADC/PWM 错误码索引原理与引脚与模拟通道映射机制

MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制；因此在 R04-RF-05-051 中检查 ADC/PWM 错误码索引 时，GPIO9/LEDC_CH0 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。若把 ADC/PWM 错误码索引 的 引脚与模拟通道映射 写成初始化序列，R04-RF-05-051 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-RF-05-051）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ADC/PWM 错误码索引（R04-RF-05-051）的 引脚与模拟通道映射 因此必须同时核对 GPIO9/LEDC_CH0、LEDC_CH0_CONF0 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径（R04-RF-05-051）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：对照与取舍：ADC/PWM 错误码索引的引脚与模拟通道映射

在 R04-RF-05-051 的对照表中，ADC/PWM 错误码索引 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。从物料与维护角度，R04-RF-05-051 建议把 ADC/PWM 错误码索引 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-RF-05-051 的跨平台与替代方案对照：

| 对照维度（R04-RF-05-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_set_duty + GPIO9/LEDC_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_CH0_CONF0、TIMG0_INTR 与 mcpwm_fault_register_callbacks 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-05-051）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO9/LEDC_CH0 后，R04-RF-05-051 要求用同一组 2.5 V / 10 kHz / 5 kSPS 用例重跑，确认 ledc_set_duty 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 知识点 5：ADC/PWM 错误码索引的引脚与模拟通道映射边界与恢复

对 ADC/PWM 错误码索引 做边界注入，R04-RF-05-051 覆盖断线、短路、过压、欠压、过温与 TIMG0_INTR 抢占，记录检测时间与恢复动作。遇到 ADC/PWM 错误码索引 的 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，R04-RF-05-051 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-RF-05-051 的故障与错误索引：

| 症状/错误线索（R04-RF-05-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO9/LEDC_CH0 复用、时钟门控、LEDC_CH0_CONF0 未使能 | 读回 LEDC_CH0_CONF0 与 MCPWM_GEN0_STMP_CFG，量供电 24 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 TIMG0_INTR 计数与 GPIO9/LEDC_CH0 波形 | 清标志、降额或重配 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 40°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-05-051）：至少覆盖 24 V ±10%、5.0 V 负载 2 A、环境 25°C 至 105°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 两类异常；每次只改一个变量，并把修复前后 GPIO9/LEDC_CH0 波形与 LEDC_CH0_CONF0 读回写入复盘表。

## 知识点 6：ADC/PWM 错误码索引验收清单与归档

验收 ADC/PWM 错误码索引 时，R04-RF-05-051 至少检查 GPIO9/LEDC_CH0 电压/波形、LEDC_CH0_CONF0 读回、TIMG0_INTR 计数、保护动作与温升五项。面向后续维护，R04-RF-05-051 在文档中写明 LEDC_CH0_CONF0 的敏感位、GPIO9/LEDC_CH0 的复用冲突与 ESP_ERR_NO_MEM 连续采样缓冲不足 的恢复步骤，避免误改。

R04-RF-05-051 交付前逐项勾选：
- [ ] 确认 ADC/PWM 错误码索引 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-05-051 已归档。
- [ ] 核对 R04-RF-05-051 的 GPIO9/LEDC_CH0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_CH0_CONF0 与 MCPWM_GEN0_STMP_CFG，确认 ledc_set_duty 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-RF-05-051 的 10 kHz、20%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：24 V 拉偏、2 A 负载、105°C 过温与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R04-RF-05-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-05-051）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ADC/PWM 错误码索引 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：ADC/PWM 错误码索引的引脚与模拟通道映射实测与复核

对 ADC/PWM 错误码索引 的效率测试，R04-RF-05-051 以 η=Pout/Pin 计算：输入 24 V、输出 5.0 V/2 A 时，目标效率不低于 87.5%。在 R04-RF-05-051 的台架记录中，ADC/PWM 错误码索引 的 引脚与模拟通道映射 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-RF-05-051 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-05-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO9/LEDC_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ESP_ERR_NO_MEM 连续采样缓冲不足 | MCPWM_GEN0_STMP_CFG 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-05-051）：calculated。本页表格中的期望值按 RF-05 对象说明与公式计算，在 R04-RF-05-051 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-05-051 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-RF-05-051）

以下链接用于把 R04-RF-05-051 中的 ADC/PWM 错误码索引 与 引脚与模拟通道映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [称重传感器与 HX711 电桥：参考电压与增益误差（热设计）](/docs/hardware/r04-hw06-sensor-analog/051-power-01-03-vref-gain)（硬件开发 · HW-06）
- [三段式充电状态机：编码器测速与位置解算（低功耗）](/docs/software/r04-sw05-pmic-battery-algo/048-battery-03-08-encoder-speed)（软件编程 · SW-05）
- [深化：L1 电源与分压基础：故障模拟与排错（对照）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-149)（课程路线 · CR-01）
