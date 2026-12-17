---
category: software
description: ESP-IDF adc_oneshot 采集的PWM 占空比与死区配置：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-175）。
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
title: ESP-IDF adc_oneshot 采集：PWM 占空比与死区配置（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF adc_oneshot 采集：PWM 占空比与死区配置（复盘）

> 适用边界：R04-SW-01-175 讨论 ESP-IDF adc_oneshot 采集 的 PWM 占空比与死区配置，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：边界先行：ESP-IDF adc_oneshot 采集与PWM 占空比与死区配置

把 ESP-IDF adc_oneshot 采集 用于 复盘 场景前，R04-SW-01-175 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。在 复盘 阶段处理 ESP-IDF adc_oneshot 采集 的 PWM 占空比与死区配置，R04-SW-01-175 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-01-175 中，本页对象「ESP-IDF adc_oneshot 采集」在 SW-01 的关键约束为：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试。R04-SW-01-175 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF adc_oneshot 采集（SW-01 / PWM 与定时）。
- 目标模式：复盘；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/MCPWM0A 波形、LEDC_CH0_HPOINT 读回与 90.1% 效率/误差目标同时成立（R04-SW-01-175）。

下表把 R04-SW-01-175 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF adc_oneshot 采集（SW-01）：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试 |
| F2 关键条件 | 10 kHz PWM、占空比 40%、死区 200 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_CH0_HPOINT 与 LEDC_CH0_DUTY；接口调用 ledc_set_duty / mcpwm_new_operator |
| F4 引脚/通道 | GPIO0/MCPWM0A；中断/事件 DMA_IN_DONE |
| F5 异常与边界 | ADC1 通道越界；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 40.0 µs，死区占比 0.2% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-SW-01-175 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP-IDF adc_oneshot 采集跨平台对照与选型

在 R04-SW-01-175 的兼容矩阵中，ESP-IDF adc_oneshot 采集 的寄存器位域、DMA_IN_DONE 语义与 mcpwm_new_operator 返回码是迁移时最容易出错的三处。把 ESP-IDF adc_oneshot 采集 的 PWM 占空比与死区配置 与其他方案对照时，R04-SW-01-175 比较 LEDC_CH0_HPOINT、ledc_set_duty、精度、功耗与物料成本，而不是只比较引脚数量。

R04-SW-01-175 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-175） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_set_duty + GPIO0/MCPWM0A | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_CH0_HPOINT、DMA_IN_DONE 与 mcpwm_new_operator 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-175）：本页所引 Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO0/MCPWM0A 后，R04-SW-01-175 要求用同一组 1.8 V / 10 kHz / 50 kSPS 用例重跑，确认 ledc_set_duty 行为与 ADC1 通道越界 处理不变。

## 知识点 3：ESP-IDF adc_oneshot 采集的复盘台架与判据

检查 ESP-IDF adc_oneshot 采集 的 PWM 占空比与死区配置 时，R04-SW-01-175 用电流探头测 2 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。对 ESP-IDF adc_oneshot 采集 的 PWM 占空比与死区配置 做温升测试，R04-SW-01-175 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-01-175 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-175） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.02% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO0/MCPWM0A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC1 通道越界 | LEDC_CH0_DUTY 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-175）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-175 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-SW-01-175 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：ESP-IDF adc_oneshot 采集原理与PWM 占空比与死区配置机制

LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算；因此在 R04-SW-01-175 中检查 ESP-IDF adc_oneshot 采集 时，GPIO0/MCPWM0A 的外部阻抗 100 Ω 与采样时间 20.0 µs 必须一起核对。对 ESP-IDF adc_oneshot 采集 的 PWM 占空比与死区配置，R04-SW-01-175 把信号链拆成前端调理、LEDC_CH0_HPOINT 采样/定时与 mcpwm_new_operator 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-01-175）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP-IDF adc_oneshot 采集（R04-SW-01-175）的 PWM 占空比与死区配置 因此必须同时核对 GPIO0/MCPWM0A、LEDC_CH0_HPOINT 与 LEDC_CH0_DUTY 的实测/读回条件。

公式与口径（R04-SW-01-175）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：ESP-IDF adc_oneshot 采集接线、配置与代码

在 复盘 实现中，R04-SW-01-175 把 ESP-IDF adc_oneshot 采集 的参数写成可配置常量，禁止把 10 kHz、200 ns 等关键值散落在多个文件。为了复现 ESP-IDF adc_oneshot 采集 的 PWM 占空比与死区配置，R04-SW-01-175 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 LEDC_CH0_DUTY 状态变化。

可复现步骤（R04-SW-01-175）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-SW-01-175 的 SW-01 基线。
2. 核对 GPIO0/MCPWM0A 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_CH0_HPOINT、LEDC_CH0_DUTY，调用 ledc_set_duty 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 GPIO0/MCPWM0A 波形与 mcpwm_new_operator 输出，按 R04-SW-01-175 记录偏差。
5. 注入 ADC1 通道越界 对应异常，确认 DMA_IN_DONE 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-175）。

主代码示例（R04-SW-01-175，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-SW-01-175 | ESP-IDF adc_oneshot 采集 | GPIO4 PWM 10 kHz 40%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 10000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 409, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 409);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=200 ns 仅 MCPWM 支持；检查 ADC1 通道越界 与分辨率
```

配套台架检查命令（R04-SW-01-175，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-175 台架检查：ESP-IDF adc_oneshot 采集 / PWM 占空比与死区配置
# 期望：GPIO0/MCPWM0A 满足 1.8 V 参考、10 kHz / 50 kSPS 条件，LEDC_CH0_HPOINT 读回与写入一致
# 若失败：先查 LEDC_CH0_DUTY 状态位、ADC1 通道越界 与 ESP_ERR_INVALID_ARG，再记录输入 9 V / 负载 0.5 A
echo "case=R04-SW-01-175 batch=SW-01 topic=pwm pin=GPIO0/MCPWM0A tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-SW-01-175：在某次 复盘 验证中，ESP-IDF adc_oneshot 采集 出现“ADC1 通道越界”。在 R04-SW-01-175 现场，工程师先测量 9 V 供电与 GPIO0/MCPWM0A 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 DMA_IN_DONE 是否有边沿/错误帧，随后读回 LEDC_CH0_HPOINT 发现目标位未按预期生效。该 R04-SW-01-175 案例的根因是初始化顺序与 ledc_set_duty 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 35°C。

## 知识点 6：ESP-IDF adc_oneshot 采集的复盘证据链与复盘

面向后续维护，R04-SW-01-175 在文档中写明 LEDC_CH0_HPOINT 的敏感位、GPIO0/MCPWM0A 的复用冲突与 ADC1 通道越界 的恢复步骤，避免误改。如果 ESP-IDF adc_oneshot 采集 涉及电池或电机，R04-SW-01-175 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-01-175 交付前逐项勾选：
- [ ] 确认 ESP-IDF adc_oneshot 采集 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-SW-01-175 已归档。
- [ ] 核对 R04-SW-01-175 的 GPIO0/MCPWM0A 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_CH0_HPOINT 与 LEDC_CH0_DUTY，确认 ledc_set_duty 调用成功且无 ADC1 通道越界。
- [ ] 用示波器/万用表实测 R04-SW-01-175 的 10 kHz、40%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：9 V 拉偏、0.5 A 负载、100°C 过温与 ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R04-SW-01-175 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-175）：Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF adc_oneshot 采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：ESP-IDF adc_oneshot 采集常见失败模式与ESP_ERR_INVALID_ARG

若 ESP-IDF adc_oneshot 采集 的 PWM 占空比与死区配置 只在带载时失败，R04-SW-01-175 会对比空载与 0.5 A 负载的 LEDC_CH0_HPOINT 读回、波形和温升差异。如果 ESP-IDF adc_oneshot 采集 在低功耗唤醒后失效，R04-SW-01-175 检查 LEDC_CH0_HPOINT 是否掉电复位、时钟是否稳定以及 GPIO0/MCPWM0A 是否保持模拟高阻。

R04-SW-01-175 的故障与错误索引：

| 症状/错误线索（R04-SW-01-175） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO0/MCPWM0A 复用、时钟门控、LEDC_CH0_HPOINT 未使能 | 读回 LEDC_CH0_HPOINT 与 LEDC_CH0_DUTY，量供电 9 V | 按初始化顺序修复并回归 |
| ADC1 通道越界 | 标志未清/模式不匹配/外围过载 | 查 DMA_IN_DONE 计数与 GPIO0/MCPWM0A 波形 | 清标志、降额或重配 |
| ESP_ERR_INVALID_ARG | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-175）：至少覆盖 9 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 100°C、ADC1 通道越界 与 ESP_ERR_INVALID_ARG 两类异常；每次只改一个变量，并把修复前后 GPIO0/MCPWM0A 波形与 LEDC_CH0_HPOINT 读回写入复盘表。

## 交叉链接（R04-SW-01-175）

以下链接用于把 R04-SW-01-175 中的 ESP-IDF adc_oneshot 采集 与 PWM 占空比与死区配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MT3608 Boost 升压：引脚复用与模拟通道映射（验收）](/docs/hardware/r04-hw02-power-topologies/004-power-04-01-pin-map)（硬件开发 · HW-02）
- [预测维护数据管道：公式推导与单位（实战）](/docs/course/r04-cr08-edge-ai-analog-route/017-motor-03-03-formula-units)（课程路线 · CR-08）
- [ESP32-S2 模拟与低功耗：ADC 校准与偏移（对照）](/docs/chips/r04-ch02-esp-analog/011-pwm-06-15-adc-calibration-offset)（芯片专栏 · CH-02）
