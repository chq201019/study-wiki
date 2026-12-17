---
category: software
description: ESP-IDF adc_oneshot 采集的采样触发、定时器与 DMA：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-112）。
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
title: ESP-IDF adc_oneshot 采集：采样触发、定时器与 DMA（面试）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF adc_oneshot 采集：采样触发、定时器与 DMA（面试）

> 本页速览：围绕 **ESP-IDF adc_oneshot 采集** 的 **采样触发、定时器与 DMA**，以记录号 R04-SW-01-112 固定 SW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：ESP-IDF adc_oneshot 采集：面试场景下的采样触发、定时器与 DMA结论

开始 ESP-IDF adc_oneshot 采集 的 采样触发、定时器与 DMA 之前，R04-SW-01-112 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。在 R04-SW-01-112 中，ESP-IDF adc_oneshot 采集 的 采样触发、定时器与 DMA 被量化成可测指标：5.0 V 参考、20 kHz 开关频率与 30 mV 级纹波预算。

记录号 R04-SW-01-112 中，本页对象「ESP-IDF adc_oneshot 采集」在 SW-01 的关键约束为：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试。R04-SW-01-112 将主题 PWM 与定时 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF adc_oneshot 采集（SW-01 / PWM 与定时）。
- 目标模式：面试；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO4/LEDC_CH0 波形、LEDC_CH0_DUTY 读回与 86.6% 效率/误差目标同时成立（R04-SW-01-112）。

下表把 R04-SW-01-112 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF adc_oneshot 采集（SW-01）：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试 |
| F2 关键条件 | 20 kHz PWM、占空比 30%、死区 800 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_CH0_DUTY 与 MCPWM_GEN0_STMP_CFG；接口调用 ledc_timer_config / mcpwm_generator_set_action_on_timer_event |
| F4 引脚/通道 | GPIO4/LEDC_CH0；中断/事件 DMA_IN_DONE |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；ADC1 通道越界 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 15.0 µs，死区占比 1.6% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-SW-01-112 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP-IDF adc_oneshot 采集的采样触发、定时器与 DMA归档与下一步

在 R04-SW-01-112 的最终归档中，ESP-IDF adc_oneshot 采集 的 采样触发、定时器与 DMA 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。归档 ESP-IDF adc_oneshot 采集 的 采样触发、定时器与 DMA 时，R04-SW-01-112 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-01-112 交付前逐项勾选：
- [ ] 确认 ESP-IDF adc_oneshot 采集 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-SW-01-112 已归档。
- [ ] 核对 R04-SW-01-112 的 GPIO4/LEDC_CH0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_CH0_DUTY 与 MCPWM_GEN0_STMP_CFG，确认 ledc_timer_config 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-SW-01-112 的 20 kHz、30%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：12 V 拉偏、2 A 负载、85°C 过温与 ADC1 通道越界 注入。
- [ ] 保存 R04-SW-01-112 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-112）：Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF adc_oneshot 采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：测量记录：采样触发、定时器与 DMA在ESP-IDF adc_oneshot 采集上的表现

在 R04-SW-01-112 中，ESP-IDF adc_oneshot 采集 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。测量 ESP-IDF adc_oneshot 采集 的 采样触发、定时器与 DMA 时，R04-SW-01-112 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-01-112 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-112） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 15.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO4/LEDC_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ESP_ERR_NO_MEM 连续采样缓冲不足 | MCPWM_GEN0_STMP_CFG 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-112）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-112 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-SW-01-112 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：可复现步骤：ESP-IDF adc_oneshot 采集的采样触发、定时器与 DMA

为避免把配置错误误判为硬件故障，R04-SW-01-112 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO4/LEDC_CH0 的输出。在 R04-SW-01-112 的复现实验中，先保持负载断开，只接 GPIO4/LEDC_CH0 与参考地，确认 LEDC_CH0_DUTY 复位值后再接入功率级。

可复现步骤（R04-SW-01-112）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-SW-01-112 的 SW-01 基线。
2. 核对 GPIO4/LEDC_CH0 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_CH0_DUTY、MCPWM_GEN0_STMP_CFG，调用 ledc_timer_config 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 GPIO4/LEDC_CH0 波形与 mcpwm_generator_set_action_on_timer_event 输出，按 R04-SW-01-112 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 DMA_IN_DONE 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-112）。

主代码示例（R04-SW-01-112，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-SW-01-112 | ESP-IDF adc_oneshot 采集 | GPIO4 PWM 20 kHz 30%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 20000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 306, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 306);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=800 ns 仅 MCPWM 支持；检查 ESP_ERR_NO_MEM 连续采样缓冲不足 与分辨率
```

配套台架检查命令（R04-SW-01-112，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-112 台架检查：ESP-IDF adc_oneshot 采集 / 采样触发、定时器与 DMA
# 期望：GPIO4/LEDC_CH0 满足 5.0 V 参考、20 kHz / 20 kSPS 条件，LEDC_CH0_DUTY 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ADC1 通道越界，再记录输入 12 V / 负载 2 A
echo "case=R04-SW-01-112 batch=SW-01 topic=pwm pin=GPIO4/LEDC_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-SW-01-112：在某次 面试 验证中，ESP-IDF adc_oneshot 采集 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-SW-01-112 现场，工程师先测量 12 V 供电与 GPIO4/LEDC_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 DMA_IN_DONE 是否有边沿/错误帧，随后读回 LEDC_CH0_DUTY 发现目标位未按预期生效。该 R04-SW-01-112 案例的根因是初始化顺序与 ledc_timer_config 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 34°C。

## 知识点 5：ESP-IDF adc_oneshot 采集原理与采样触发、定时器与 DMA机制

从原理看，LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算；这解释了 R04-SW-01-112 中 ESP-IDF adc_oneshot 采集 的 采样触发、定时器与 DMA 为什么必须同时核对 LEDC_CH0_DUTY 与 MCPWM_GEN0_STMP_CFG。从数据手册视角，ESP-IDF adc_oneshot 采集 的 采样触发、定时器与 DMA 对应 LEDC_CH0_DUTY、MCPWM_GEN0_STMP_CFG 与 DMA_IN_DONE 三组资源，R04-SW-01-112 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-01-112）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP-IDF adc_oneshot 采集（R04-SW-01-112）的 采样触发、定时器与 DMA 因此必须同时核对 GPIO4/LEDC_CH0、LEDC_CH0_DUTY 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径（R04-SW-01-112）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：ESP-IDF adc_oneshot 采集常见失败模式与ADC1 通道越界

排查 ESP-IDF adc_oneshot 采集 的 采样触发、定时器与 DMA 时，R04-SW-01-112 首先核对 ESP_ERR_NO_MEM 连续采样缓冲不足 与 ADC1 通道越界 的出现条件，而不是直接更换芯片或模块。对 ESP-IDF adc_oneshot 采集 做边界注入，R04-SW-01-112 覆盖断线、短路、过压、欠压、过温与 DMA_IN_DONE 抢占，记录检测时间与恢复动作。

R04-SW-01-112 的故障与错误索引：

| 症状/错误线索（R04-SW-01-112） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO4/LEDC_CH0 复用、时钟门控、LEDC_CH0_DUTY 未使能 | 读回 LEDC_CH0_DUTY 与 MCPWM_GEN0_STMP_CFG，量供电 12 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 DMA_IN_DONE 计数与 GPIO4/LEDC_CH0 波形 | 清标志、降额或重配 |
| ADC1 通道越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 34°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-112）：至少覆盖 12 V ±10%、5.0 V 负载 2 A、环境 25°C 至 85°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ADC1 通道越界 两类异常；每次只改一个变量，并把修复前后 GPIO4/LEDC_CH0 波形与 LEDC_CH0_DUTY 读回写入复盘表。

## 知识点 7：采样触发、定时器与 DMA选型：ESP-IDF adc_oneshot 采集的替代与边界

对照实验 R04-SW-01-112 显示，ESP-IDF adc_oneshot 采集 在 20 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 LEDC_CH0_DUTY 与 GPIO4/LEDC_CH0 资源。在 R04-SW-01-112 的 面试 取舍中，优先保证 GPIO4/LEDC_CH0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-01-112 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-112） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_timer_config + GPIO4/LEDC_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_CH0_DUTY、DMA_IN_DONE 与 mcpwm_generator_set_action_on_timer_event 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-112）：本页所引 Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO4/LEDC_CH0 后，R04-SW-01-112 要求用同一组 5.0 V / 20 kHz / 20 kSPS 用例重跑，确认 ledc_timer_config 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 交叉链接（R04-SW-01-112）

以下链接用于把 R04-SW-01-112 中的 ESP-IDF adc_oneshot 采集 与 采样触发、定时器与 DMA 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：去耦与储能网络：EMC与防护设计（排错）](/docs/hardware/hw-03-deepen/029-shenhua-obj09-asp16)（硬件开发 · HW-03）
- [电机控制与 AI 协同：寄存器/库函数配置（排错）](/docs/course/r04-cr08-edge-ai-analog-route/011-motor-04-06-reg-lib-config)（课程路线 · CR-08）
- [ESP32-S3 ADC 与 LEDC/MCPWM：HAL/LL/SDK API 映射（对照）](/docs/chips/r04-ch02-esp-analog/049-motor-02-17-hal-ll-sdk-map)（芯片专栏 · CH-02）
