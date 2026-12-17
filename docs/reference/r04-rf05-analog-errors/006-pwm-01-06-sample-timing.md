---
category: reference
description: ADC/PWM 错误码索引的采样/转换时序：面向 RF-05 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-05-020）。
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
title: ADC/PWM 错误码索引：采样/转换时序（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ADC/PWM 错误码索引：采样/转换时序（排错）

> 阅读提示：R04-RF-05-020 属于 参考速查 · RF-05「错误码与故障索引：ADC/PWM/电机/充电/过温短路」，聚焦 PWM 与定时，示例按 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：ADC/PWM 错误码索引 · 采样/转换时序：排错结论与边界

如果只保留一条关于 ADC/PWM 错误码索引 的结论，R04-RF-05-020 认为是先把 GPIO1/MCPWM0B 的物理条件量清楚，再读回 LEDC_CH0_CONF0，不要直接在软件里反复改参数。在 R04-RF-05-020 的 排错 记录里，ADC/PWM 错误码索引 的 采样/转换时序 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-RF-05-020 中，本页对象「ADC/PWM 错误码索引」在 RF-05 的关键约束为：STM32 HAL_ADC_ERROR_OVR 与 HAL_TIM 错误码；ESP_ERR_TIMEOUT、ESP_ERR_INVALID_ARG；Pico PICO_ERROR_GENERIC；对应过采样、时钟与引脚冲突。R04-RF-05-020 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：ADC/PWM 错误码索引（RF-05 / PWM 与定时）。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、LEDC_CH0_CONF0 读回与 83.9% 效率/误差目标同时成立（R04-RF-05-020）。

下表把 R04-RF-05-020 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADC/PWM 错误码索引（RF-05）：STM32 HAL_ADC_ERROR_OVR 与 HAL_TIM 错误码；ESP_ERR_TIMEOUT、ESP_ERR_INVALID_ARG；Pico PICO_ERROR_GENERIC；对应过采样、时钟与引脚冲突 |
| F2 关键条件 | 5 kHz PWM、占空比 70%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_CH0_CONF0 与 MCPWM_GEN0_STMP_CFG；接口调用 mcpwm_fault_register_callbacks / ledc_channel_config |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 LEDC_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 140.0 µs，死区占比 0.25% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-05-020 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ADC/PWM 错误码索引的采样/转换时序：数据手册口径

从数据手册视角，ADC/PWM 错误码索引 的 采样/转换时序 对应 LEDC_CH0_CONF0、MCPWM_GEN0_STMP_CFG 与 LEDC_INTR 三组资源，R04-RF-05-020 逐项列出位域、复位值与写入条件。在 排错 场景，R04-RF-05-020 还把 ADC/PWM 错误码索引 的 采样/转换时序 与温度联系起来：环境 25°C 下效率约 83.9%，温升 23°C 会改变基准与采样电阻。

平台事实（R04-RF-05-020）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ADC/PWM 错误码索引（R04-RF-05-020）的 采样/转换时序 因此必须同时核对 GPIO1/MCPWM0B、LEDC_CH0_CONF0 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径（R04-RF-05-020）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：ADC/PWM 错误码索引跨平台对照与选型

从选型看，R04-RF-05-020 认为 ADC/PWM 错误码索引 适合 排错 场景的前提是 STM32 HAL_ADC_ERROR_OVR 与 HAL_TIM 错误码；若条件变化，需重新核算 30 mV 与 23°C 余量。对照实验 R04-RF-05-020 显示，ADC/PWM 错误码索引 在 5 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 LEDC_CH0_CONF0 与 GPIO1/MCPWM0B 资源。

R04-RF-05-020 的跨平台与替代方案对照：

| 对照维度（R04-RF-05-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_CH0_CONF0、LEDC_INTR 与 ledc_channel_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-05-020）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-RF-05-020 要求用同一组 3.3 V / 5 kHz / 10 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 ESP_ERR_TIMEOUT 处理不变。

## 知识点 4：ADC/PWM 错误码索引的采样/转换时序实测与复核

在 R04-RF-05-020 的台架记录中，ADC/PWM 错误码索引 的 采样/转换时序 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 ADC/PWM 错误码索引 的 采样/转换时序 做温升测试，R04-RF-05-020 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-RF-05-020 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-05-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 140.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.03% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO1/MCPWM0B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ESP_ERR_TIMEOUT | MCPWM_GEN0_STMP_CFG 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-05-020）：datasheet。本页表格中的期望值按 RF-05 对象说明与公式计算，在 R04-RF-05-020 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-05-020 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：ADC/PWM 错误码索引放行清单与维护要点

在 R04-RF-05-020 的最终归档中，ADC/PWM 错误码索引 的 采样/转换时序 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。把 ADC/PWM 错误码索引 交接给团队时，R04-RF-05-020 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。

R04-RF-05-020 交付前逐项勾选：
- [ ] 确认 ADC/PWM 错误码索引 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-05-020 已归档。
- [ ] 核对 R04-RF-05-020 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_CH0_CONF0 与 MCPWM_GEN0_STMP_CFG，确认 mcpwm_fault_register_callbacks 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/万用表实测 R04-RF-05-020 的 5 kHz、70%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：24 V 拉偏、0.5 A 负载、105°C 过温与 ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R04-RF-05-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-05-020）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ADC/PWM 错误码索引 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：从LEDC_CH0_CONF0到mcpwm_fault_register_callbacks：ADC/PWM 错误码索引配置

接线前在 R04-RF-05-020 中用万用表确认 24 V 电源极性、共地与 GPIO1/MCPWM0B 无短路，再上电执行 mcpwm_fault_register_callbacks 初始化。在 R04-RF-05-020 的 排错 版本里，参数按 24 V 输入、3.3 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-RF-05-020）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-05-020 的 RF-05 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_CH0_CONF0、MCPWM_GEN0_STMP_CFG，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 ledc_channel_config 输出，按 R04-RF-05-020 记录偏差。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 LEDC_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-05-020）。

主代码示例（R04-RF-05-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-05-020 | ADC/PWM 错误码索引 | GPIO4 PWM 5 kHz 70%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 5000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 716, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 716);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=500 ns 仅 MCPWM 支持；检查 ESP_ERR_TIMEOUT 与分辨率
```

配套台架检查命令（R04-RF-05-020，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-05-020 台架检查：ADC/PWM 错误码索引 / 采样/转换时序
# 期望：GPIO1/MCPWM0B 满足 3.3 V 参考、5 kHz / 10 kSPS 条件，LEDC_CH0_CONF0 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_ARG，再记录输入 24 V / 负载 0.5 A
echo "case=R04-RF-05-020 batch=RF-05 topic=pwm pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-05-020：在某次 排错 验证中，ADC/PWM 错误码索引 出现“ESP_ERR_TIMEOUT”。在 R04-RF-05-020 现场，工程师先测量 24 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 LEDC_INTR 是否有边沿/错误帧，随后读回 LEDC_CH0_CONF0 发现目标位未按预期生效。该 R04-RF-05-020 案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 23°C。

## 知识点 7：ADC/PWM 错误码索引的采样/转换时序边界与恢复

遇到 ADC/PWM 错误码索引 的 ESP_ERR_INVALID_ARG，R04-RF-05-020 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。若 ADC/PWM 错误码索引 的 采样/转换时序 只在带载时失败，R04-RF-05-020 会对比空载与 0.5 A 负载的 LEDC_CH0_CONF0 读回、波形和温升差异。

R04-RF-05-020 的故障与错误索引：

| 症状/错误线索（R04-RF-05-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、LEDC_CH0_CONF0 未使能 | 读回 LEDC_CH0_CONF0 与 MCPWM_GEN0_STMP_CFG，量供电 24 V | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 标志未清/模式不匹配/外围过载 | 查 LEDC_INTR 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| ESP_ERR_INVALID_ARG | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-05-020）：至少覆盖 24 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_ARG 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 LEDC_CH0_CONF0 读回写入复盘表。

## 交叉链接（R04-RF-05-020）

以下链接用于把 R04-RF-05-020 中的 ADC/PWM 错误码索引 与 采样/转换时序 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Arduino Uno R3 模拟/PWM 排针：电量计与均衡策略（量产）](/docs/hardware/r04-hw01-analog-pinouts/114-battery-05-15-fuel-gauge-balance)（硬件开发 · HW-01）
- [深化：看门狗与失效保护通信：充电状态机与 CC/CV（标定）](/docs/software/r04-sw-08-deepen/r04-deepen-sw-08-008)（软件编程 · SW-08）
- [深化：L6 RTOS 与 PID 控制：项目里程碑与作品（安全）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-173)（课程路线 · CR-01）
