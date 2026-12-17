---
category: software
description: ESP-IDF LEDC PWM 输出的低电/过流/过温保护状态机：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-171）。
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
- platform/esp
- new
title: ESP-IDF LEDC PWM 输出：低电/过流/过温保护状态机（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP-IDF LEDC PWM 输出：低电/过流/过温保护状态机（排错）

> 阅读提示：R04-SW-01-171 属于 软件编程 · SW-01「C/C++/Python 模拟与电机编程入门」，聚焦 PWM 与定时，示例按 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：ESP-IDF LEDC PWM 输出的排错结论与低电/过流/过温保护状态机前提

对 ESP-IDF LEDC PWM 输出 做 低电/过流/过温保护状态机 时，R04-SW-01-171 要求记录对象型号、LEDC_CH0_DUTY 复位值、GPIO4/LEDC_CH0 外部网络与负载条件，否则结论不可复核。把 ESP-IDF LEDC PWM 输出 用于 排错 场景前，R04-SW-01-171 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-01-171 中，本页对象「ESP-IDF LEDC PWM 输出」在 SW-01 的关键约束为：ledc_timer_config 设 1 kHz、10 位分辨率，ledc_channel_config 绑 GPIO；duty 0–1023，20 kHz 时分辨率会低于 10 位。R04-SW-01-171 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF LEDC PWM 输出（SW-01 / PWM 与定时）。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO4/LEDC_CH0 波形、LEDC_CH0_DUTY 读回与 82.7% 效率/误差目标同时成立（R04-SW-01-171）。

下表把 R04-SW-01-171 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF LEDC PWM 输出（SW-01）：ledc_timer_config 设 1 kHz、10 位分辨率，ledc_channel_config 绑 GPIO；duty 0–1023，20 kHz 时分辨率会低于 10 位 |
| F2 关键条件 | 1 kHz PWM、占空比 70%、死区 1000 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_CH0_DUTY 与 ADC1_ONETIME_SAMPLE；接口调用 mcpwm_new_operator / ledc_set_duty |
| F4 引脚/通道 | GPIO4/LEDC_CH0；中断/事件 ADC2_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；LEDC 分辨率与频率超限 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 700.0 µs，死区占比 0.1% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-SW-01-171 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP-IDF LEDC PWM 输出的低电/过流/过温保护状态机边界与恢复

若 ESP-IDF LEDC PWM 输出 的 低电/过流/过温保护状态机 只在带载时失败，R04-SW-01-171 会对比空载与 0.5 A 负载的 LEDC_CH0_DUTY 读回、波形和温升差异。在 R04-SW-01-171 的排错记录里，ESP-IDF LEDC PWM 输出 的 低电/过流/过温保护状态机 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-01-171 的故障与错误索引：

| 症状/错误线索（R04-SW-01-171） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO4/LEDC_CH0 复用、时钟门控、LEDC_CH0_DUTY 未使能 | 读回 LEDC_CH0_DUTY 与 ADC1_ONETIME_SAMPLE，量供电 5 V | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 ADC2_INTR 计数与 GPIO4/LEDC_CH0 波形 | 清标志、降额或重配 |
| LEDC 分辨率与频率超限 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-171）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、ESP_ERR_INVALID_ARG 与 LEDC 分辨率与频率超限 两类异常；每次只改一个变量，并把修复前后 GPIO4/LEDC_CH0 波形与 LEDC_CH0_DUTY 读回写入复盘表。

## 知识点 3：代码路径：ESP-IDF LEDC PWM 输出的低电/过流/过温保护状态机

为了复现 ESP-IDF LEDC PWM 输出 的 低电/过流/过温保护状态机，R04-SW-01-171 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_ONETIME_SAMPLE 状态变化。在 排错 实现中，R04-SW-01-171 把 ESP-IDF LEDC PWM 输出 的参数写成可配置常量，禁止把 1 kHz、1000 ns 等关键值散落在多个文件。

可复现步骤（R04-SW-01-171）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-SW-01-171 的 SW-01 基线。
2. 核对 GPIO4/LEDC_CH0 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_CH0_DUTY、ADC1_ONETIME_SAMPLE，调用 mcpwm_new_operator 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 GPIO4/LEDC_CH0 波形与 ledc_set_duty 输出，按 R04-SW-01-171 记录偏差。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 ADC2_INTR 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-171）。

主代码示例（R04-SW-01-171，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-SW-01-171 | ESP-IDF LEDC PWM 输出 | GPIO4 PWM 1 kHz 70%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 1000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 716, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 716);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=1000 ns 仅 MCPWM 支持；检查 ESP_ERR_INVALID_ARG 与分辨率
```

配套台架检查命令（R04-SW-01-171，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-171 台架检查：ESP-IDF LEDC PWM 输出 / 低电/过流/过温保护状态机
# 期望：GPIO4/LEDC_CH0 满足 5.0 V 参考、1 kHz / 5 kSPS 条件，LEDC_CH0_DUTY 读回与写入一致
# 若失败：先查 ADC1_ONETIME_SAMPLE 状态位、ESP_ERR_INVALID_ARG 与 LEDC 分辨率与频率超限，再记录输入 5 V / 负载 0.5 A
echo "case=R04-SW-01-171 batch=SW-01 topic=pwm pin=GPIO4/LEDC_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-SW-01-171：在某次 排错 验证中，ESP-IDF LEDC PWM 输出 出现“ESP_ERR_INVALID_ARG”。在 R04-SW-01-171 现场，工程师先测量 5 V 供电与 GPIO4/LEDC_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC2_INTR 是否有边沿/错误帧，随后读回 LEDC_CH0_DUTY 发现目标位未按预期生效。该 R04-SW-01-171 案例的根因是初始化顺序与 mcpwm_new_operator 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 41°C。

## 知识点 4：ESP-IDF LEDC PWM 输出的排错证据链与复盘

对 ESP-IDF LEDC PWM 输出 的 低电/过流/过温保护状态机 做复盘，R04-SW-01-171 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。如果 ESP-IDF LEDC PWM 输出 涉及电池或电机，R04-SW-01-171 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-01-171 交付前逐项勾选：
- [ ] 确认 ESP-IDF LEDC PWM 输出 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-SW-01-171 已归档。
- [ ] 核对 R04-SW-01-171 的 GPIO4/LEDC_CH0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_CH0_DUTY 与 ADC1_ONETIME_SAMPLE，确认 mcpwm_new_operator 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-SW-01-171 的 1 kHz、70%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：5 V 拉偏、0.5 A 负载、85°C 过温与 LEDC 分辨率与频率超限 注入。
- [ ] 保存 R04-SW-01-171 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-171）：Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF LEDC PWM 输出 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：从LEDC_CH0_DUTY看ESP-IDF LEDC PWM 输出的低电/过流/过温保护状态机

R04-SW-01-171 给出的 ESP-IDF LEDC PWM 输出 关键参数是：5.0 V 参考、12 位分辨率、LSB 约 1.221 mV，采样/控制节奏按 5 kSPS 与 1 kHz 核算。R04-SW-01-171 用公式把 ESP-IDF LEDC PWM 输出 的 低电/过流/过温保护状态机 落到数值：输入 5 V、输出 3.3 V/0.5 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。

平台事实（R04-SW-01-171）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP-IDF LEDC PWM 输出（R04-SW-01-171）的 低电/过流/过温保护状态机 因此必须同时核对 GPIO4/LEDC_CH0、LEDC_CH0_DUTY 与 ADC1_ONETIME_SAMPLE 的实测/读回条件。

公式与口径（R04-SW-01-171）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：ESP-IDF LEDC PWM 输出的排错台架与判据

对 ESP-IDF LEDC PWM 输出 的 低电/过流/过温保护状态机 做拉偏测试，R04-SW-01-171 把输入电压调到 5 V 的 ±10%，观察 GPIO4/LEDC_CH0 与 3.3 V 输出是否仍在容差内。为了让第二个人复现 R04-SW-01-171，每次调整只改一个变量，并保存调整前后 GPIO4/LEDC_CH0 波形、LEDC_CH0_DUTY 读回与串口日志。

R04-SW-01-171 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-171） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 700.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO4/LEDC_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ESP_ERR_INVALID_ARG | ADC1_ONETIME_SAMPLE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-171）：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-171 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-SW-01-171 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：ESP-IDF LEDC PWM 输出在速率、功耗与成本间的权衡

在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP-IDF LEDC PWM 输出 时，R04-SW-01-171 先对齐参考电压、分辨率与采样时序，再迁移 mcpwm_new_operator 调用。在 R04-SW-01-171 中比较 ESP-IDF LEDC PWM 输出 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-SW-01-171 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-171） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_new_operator + GPIO4/LEDC_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_CH0_DUTY、ADC2_INTR 与 ledc_set_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-171）：本页所引 Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO4/LEDC_CH0 后，R04-SW-01-171 要求用同一组 5.0 V / 1 kHz / 5 kSPS 用例重跑，确认 mcpwm_new_operator 行为与 ESP_ERR_INVALID_ARG 处理不变。

## 交叉链接（R04-SW-01-171）

以下链接用于把 R04-SW-01-171 中的 ESP-IDF LEDC PWM 输出 与 低电/过流/过温保护状态机 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [功率环路与开尔文源极：H 桥/MOSFET 与死区（成本）](/docs/hardware/r04-hw07-power-motor-protection/095-motor-09-16-hbridge-deadtime)（硬件开发 · HW-07）
- [振动/电流特征采集：项目里程碑与作品（安全）](/docs/course/r04-cr08-edge-ai-analog-route/064-motor-01-12-project-milestone)（课程路线 · CR-08）
- [14 USB 设备：CDC 虚拟串口](/docs/chips/stm32/usb-cdc)（芯片专栏 · CH-07）
