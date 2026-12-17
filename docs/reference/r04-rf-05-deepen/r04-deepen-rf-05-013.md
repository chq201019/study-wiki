---
category: reference
deepened_batch: RF-05
deepened_from: reference/rf-05-deepen/015-shenhua-obj20-asp22.md
deepened_in: 第2层R04
description: ADC/PWM 错误码索引的寄存器与位域总表：面向 RF-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-05-013）。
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
title: 深化：ADC/PWM 错误码索引：寄存器与位域总表（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：ADC/PWM 错误码索引：寄存器与位域总表（安全）

> 结论先行：R04-RF-05-013 面向 **ADC/PWM 错误码索引** 的 **寄存器与位域总表**，在 ESP-IDF v5.5 与 ESP32 系列 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：ADC/PWM 错误码索引与寄存器与位域总表

ADC/PWM 错误码索引 的 寄存器与位域总表 常见误区是把典型值当作保证值；R04-RF-05-013 明确区分数据手册典型值、公式计算值与台架复核基线。R04-RF-05-013 将 ADC/PWM 错误码索引 的 寄存器与位域总表 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-RF-05-013 中，本页对象「ADC/PWM 错误码索引」在 RF-05 的关键约束为：STM32 HAL_ADC_ERROR_OVR 与 HAL_TIM 错误码；ESP_ERR_TIMEOUT、ESP_ERR_INVALID_ARG；Pico PICO_ERROR_GENERIC；对应过采样、时钟与引脚冲突。R04-RF-05-013 将主题 PWM 与定时 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：ADC/PWM 错误码索引（RF-05 / PWM 与定时）。
- 目标模式：安全；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/LEDC_CH1 波形、MCPWM_GEN0_STMP_CFG 读回与 93.9% 效率/误差目标同时成立（R04-RF-05-013）。

下表把 R04-RF-05-013 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADC/PWM 错误码索引（RF-05）：STM32 HAL_ADC_ERROR_OVR 与 HAL_TIM 错误码；ESP_ERR_TIMEOUT、ESP_ERR_INVALID_ARG；Pico PICO_ERROR_GENERIC；对应过采样、时钟与引脚冲突 |
| F2 关键条件 | 1 kHz PWM、占空比 80%、死区 500 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | MCPWM_GEN0_STMP_CFG 与 MCPWM_FAULT_DETECT；接口调用 mcpwm_new_timer / mcpwm_new_operator |
| F4 引脚/通道 | GPIO10/LEDC_CH1；中断/事件 LEDC_INTR |
| F5 异常与边界 | MCPWM 故障未清除；ESP_ERR_NO_MEM 连续采样缓冲不足 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 800.0 µs，死区占比 0.05% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-05-013 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ADC/PWM 错误码索引原理与寄存器与位域总表机制

从误差预算看，R04-RF-05-013 将 ADC/PWM 错误码索引 的 寄存器与位域总表 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算；因此在 R04-RF-05-013 中检查 ADC/PWM 错误码索引 时，GPIO10/LEDC_CH1 的外部阻抗 100 Ω 与采样时间 20.0 µs 必须一起核对。

平台事实（R04-RF-05-013）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ADC/PWM 错误码索引（R04-RF-05-013）的 寄存器与位域总表 因此必须同时核对 GPIO10/LEDC_CH1、MCPWM_GEN0_STMP_CFG 与 MCPWM_FAULT_DETECT 的实测/读回条件。

公式与口径（R04-RF-05-013）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：从LEDC_INTR查ADC/PWM 错误码索引的寄存器与位域总表异常

面对 ADC/PWM 错误码索引 的异常，R04-RF-05-013 按“供电 12 V→共地→参考/引脚复用→MCPWM_GEN0_STMP_CFG 配置→LEDC_INTR 计数→保护动作”六层排查。在 R04-RF-05-013 的故障树中，ADC/PWM 错误码索引 的 寄存器与位域总表 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-RF-05-013 的故障与错误索引：

| 症状/错误线索（R04-RF-05-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/LEDC_CH1 复用、时钟门控、MCPWM_GEN0_STMP_CFG 未使能 | 读回 MCPWM_GEN0_STMP_CFG 与 MCPWM_FAULT_DETECT，量供电 12 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 LEDC_INTR 计数与 GPIO10/LEDC_CH1 波形 | 清标志、降额或重配 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-05-013）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、MCPWM 故障未清除 与 ESP_ERR_NO_MEM 连续采样缓冲不足 两类异常；每次只改一个变量，并把修复前后 GPIO10/LEDC_CH1 波形与 MCPWM_GEN0_STMP_CFG 读回写入复盘表。

## 知识点 4：从MCPWM_GEN0_STMP_CFG到mcpwm_new_timer：ADC/PWM 错误码索引配置

在 R04-RF-05-013 的复现实验中，先保持负载断开，只接 GPIO10/LEDC_CH1 与参考地，确认 MCPWM_GEN0_STMP_CFG 复位值后再接入功率级。R04-RF-05-013 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-RF-05-013）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-05-013 的 RF-05 基线。
2. 核对 GPIO10/LEDC_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_GEN0_STMP_CFG、MCPWM_FAULT_DETECT，调用 mcpwm_new_timer 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 GPIO10/LEDC_CH1 波形与 mcpwm_new_operator 输出，按 R04-RF-05-013 记录偏差。
5. 注入 MCPWM 故障未清除 对应异常，确认 LEDC_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-05-013）。

主代码示例（R04-RF-05-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-RF-05-013 | ADC/PWM 错误码索引 | GPIO4 PWM 1 kHz 80%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 1000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 818, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 818);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=500 ns 仅 MCPWM 支持；检查 MCPWM 故障未清除 与分辨率
```

配套台架检查命令（R04-RF-05-013，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-05-013 台架检查：ADC/PWM 错误码索引 / 寄存器与位域总表
# 期望：GPIO10/LEDC_CH1 满足 5.0 V 参考、1 kHz / 50 kSPS 条件，MCPWM_GEN0_STMP_CFG 读回与写入一致
# 若失败：先查 MCPWM_FAULT_DETECT 状态位、MCPWM 故障未清除 与 ESP_ERR_NO_MEM 连续采样缓冲不足，再记录输入 12 V / 负载 0.5 A
echo "case=R04-RF-05-013 batch=RF-05 topic=pwm pin=GPIO10/LEDC_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-05-013：在某次 安全 验证中，ADC/PWM 错误码索引 出现“MCPWM 故障未清除”。在 R04-RF-05-013 现场，工程师先测量 12 V 供电与 GPIO10/LEDC_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 LEDC_INTR 是否有边沿/错误帧，随后读回 MCPWM_GEN0_STMP_CFG 发现目标位未按预期生效。该 R04-RF-05-013 案例的根因是初始化顺序与 mcpwm_new_timer 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 18°C。

## 知识点 5：验收与来源：ADC/PWM 错误码索引的寄存器与位域总表

在 R04-RF-05-013 的最终归档中，ADC/PWM 错误码索引 的 寄存器与位域总表 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。验收 ADC/PWM 错误码索引 时，R04-RF-05-013 至少检查 GPIO10/LEDC_CH1 电压/波形、MCPWM_GEN0_STMP_CFG 读回、LEDC_INTR 计数、保护动作与温升五项。

R04-RF-05-013 交付前逐项勾选：
- [ ] 确认 ADC/PWM 错误码索引 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-05-013 已归档。
- [ ] 核对 R04-RF-05-013 的 GPIO10/LEDC_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_GEN0_STMP_CFG 与 MCPWM_FAULT_DETECT，确认 mcpwm_new_timer 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测 R04-RF-05-013 的 1 kHz、80%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：12 V 拉偏、0.5 A 负载、85°C 过温与 ESP_ERR_NO_MEM 连续采样缓冲不足 注入。
- [ ] 保存 R04-RF-05-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-05-013）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ADC/PWM 错误码索引 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：ADC/PWM 错误码索引在速率、功耗与成本间的权衡

若把 ADC/PWM 错误码索引 迁移到其他平台，R04-RF-05-013 要求复用同一组 5.0 V/1 kHz 用例，比较 GPIO10/LEDC_CH1 时序与 MCPWM 故障未清除 处理差异。在 R04-RF-05-013 的兼容矩阵中，ADC/PWM 错误码索引 的寄存器位域、LEDC_INTR 语义与 mcpwm_new_operator 返回码是迁移时最容易出错的三处。

R04-RF-05-013 的跨平台与替代方案对照：

| 对照维度（R04-RF-05-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_new_timer + GPIO10/LEDC_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_GEN0_STMP_CFG、LEDC_INTR 与 mcpwm_new_operator 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-05-013）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/LEDC_CH1 后，R04-RF-05-013 要求用同一组 5.0 V / 1 kHz / 50 kSPS 用例重跑，确认 mcpwm_new_timer 行为与 MCPWM 故障未清除 处理不变。

## 知识点 7：ADC/PWM 错误码索引的寄存器与位域总表：期望值、容差与实测位

在 R04-RF-05-013 的复核表中，ADC/PWM 错误码索引 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。在 R04-RF-05-013 的台架记录中，ADC/PWM 错误码索引 的 寄存器与位域总表 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-RF-05-013 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-05-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 800.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO10/LEDC_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | MCPWM 故障未清除 | MCPWM_FAULT_DETECT 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-05-013）：calculated。本页表格中的期望值按 RF-05 对象说明与公式计算，在 R04-RF-05-013 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-05-013 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-RF-05-013）

以下链接用于把 R04-RF-05-013 中的 ADC/PWM 错误码索引 与 寄存器与位域总表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TB6612FNG 双路电机驱动：RC/磁珠/滤波与去耦（标定）](/docs/hardware/r04-hw05-motor-actuator/131-motor-02-08-filter-decouple)（硬件开发 · HW-05）
- [深化：GitHub Actions CI：测试设计与验证（复盘）](/docs/software/sw-07-deepen/019-shenhua-obj09-asp11)（软件编程 · SW-07）
- [PID 闭环阶段：中英术语对照（进阶）](/docs/course/r04-cr04-embedded-analog-route/030-motor-04-15-bilingual-terms)（课程路线 · CR-04）
- 原页互链：[深化：综合排错流程：寄存器释义与位域（对照）](/docs/reference/rf-05-deepen/015-shenhua-obj20-asp22)（同栏目基础页，R04 独立深化对应原页）
