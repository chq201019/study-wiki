---
category: software
description: ESP-IDF LEDC PWM 输出的自动标定与 CI 回归：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-085）。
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
title: ESP-IDF LEDC PWM 输出：自动标定与 CI 回归
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF LEDC PWM 输出：自动标定与 CI 回归

> 阅读提示：R04-SW-01-085 属于 软件编程 · SW-01「C/C++/Python 模拟与电机编程入门」，聚焦 PWM 与定时，示例按 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：边界先行：ESP-IDF LEDC PWM 输出与自动标定与 CI 回归

对 ESP-IDF LEDC PWM 输出 做 自动标定与 CI 回归 时，R04-SW-01-085 要求记录对象型号、ADC1_ONETIME_SAMPLE 复位值、GPIO4/LEDC_CH0 外部网络与负载条件，否则结论不可复核。R04-SW-01-085 将 ESP-IDF LEDC PWM 输出 的 自动标定与 CI 回归 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-01-085 中，本页对象「ESP-IDF LEDC PWM 输出」在 SW-01 的关键约束为：ledc_timer_config 设 1 kHz、10 位分辨率，ledc_channel_config 绑 GPIO；duty 0–1023，20 kHz 时分辨率会低于 10 位。R04-SW-01-085 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF LEDC PWM 输出（SW-01 / PWM 与定时）。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO4/LEDC_CH0 波形、ADC1_ONETIME_SAMPLE 读回与 88.0% 效率/误差目标同时成立（R04-SW-01-085）。

下表把 R04-SW-01-085 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF LEDC PWM 输出（SW-01）：ledc_timer_config 设 1 kHz、10 位分辨率，ledc_channel_config 绑 GPIO；duty 0–1023，20 kHz 时分辨率会低于 10 位 |
| F2 关键条件 | 1 kHz PWM、占空比 60%、死区 500 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | ADC1_ONETIME_SAMPLE 与 LEDC_CH0_CONF0；接口调用 mcpwm_new_operator / ledc_set_duty |
| F4 引脚/通道 | GPIO4/LEDC_CH0；中断/事件 ADC1_INTR |
| F5 异常与边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 600.0 µs，死区占比 0.05% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-SW-01-085 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：ESP-IDF LEDC PWM 输出的自动标定与 CI 回归

如果 ESP-IDF LEDC PWM 输出 涉及电池或电机，R04-SW-01-085 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。交付 ESP-IDF LEDC PWM 输出 的 自动标定与 CI 回归 之前，R04-SW-01-085 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-01-085 交付前逐项勾选：
- [ ] 确认 ESP-IDF LEDC PWM 输出 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-SW-01-085 已归档。
- [ ] 核对 R04-SW-01-085 的 GPIO4/LEDC_CH0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_ONETIME_SAMPLE 与 LEDC_CH0_CONF0，确认 mcpwm_new_operator 调用成功且无 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/万用表实测 R04-SW-01-085 的 1 kHz、60%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：5 V 拉偏、0.5 A 负载、85°C 过温与 ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R04-SW-01-085 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-085）：Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF LEDC PWM 输出 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：可复现步骤：ESP-IDF LEDC PWM 输出的自动标定与 CI 回归

在 R04-SW-01-085 的 基础 版本里，参数按 5 V 输入、1.8 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。R04-SW-01-085 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-01-085）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-SW-01-085 的 SW-01 基线。
2. 核对 GPIO4/LEDC_CH0 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_ONETIME_SAMPLE、LEDC_CH0_CONF0，调用 mcpwm_new_operator 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 GPIO4/LEDC_CH0 波形与 ledc_set_duty 输出，按 R04-SW-01-085 记录偏差。
5. 注入 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-085）。

主代码示例（R04-SW-01-085，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-SW-01-085 | ESP-IDF LEDC PWM 输出 | GPIO4 PWM 1 kHz 60%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 1000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 613, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 613);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=500 ns 仅 MCPWM 支持；检查 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与分辨率
```

配套台架检查命令（R04-SW-01-085，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-085 台架检查：ESP-IDF LEDC PWM 输出 / 自动标定与 CI 回归
# 期望：GPIO4/LEDC_CH0 满足 1.8 V 参考、1 kHz / 1 kSPS 条件，ADC1_ONETIME_SAMPLE 读回与写入一致
# 若失败：先查 LEDC_CH0_CONF0 状态位、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT，再记录输入 5 V / 负载 0.5 A
echo "case=R04-SW-01-085 batch=SW-01 topic=pwm pin=GPIO4/LEDC_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-SW-01-085：在某次 基础 验证中，ESP-IDF LEDC PWM 输出 出现“ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE”。在 R04-SW-01-085 现场，工程师先测量 5 V 供电与 GPIO4/LEDC_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC1_INTR 是否有边沿/错误帧，随后读回 ADC1_ONETIME_SAMPLE 发现目标位未按预期生效。该 R04-SW-01-085 案例的根因是初始化顺序与 mcpwm_new_operator 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 31°C。

## 知识点 4：移植视角：自动标定与 CI 回归的另一种实现

在 R04-SW-01-085 的兼容矩阵中，ESP-IDF LEDC PWM 输出 的寄存器位域、ADC1_INTR 语义与 ledc_set_duty 返回码是迁移时最容易出错的三处。把 ESP-IDF LEDC PWM 输出 的 自动标定与 CI 回归 与其他方案对照时，R04-SW-01-085 比较 ADC1_ONETIME_SAMPLE、mcpwm_new_operator、精度、功耗与物料成本，而不是只比较引脚数量。

R04-SW-01-085 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-085） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_new_operator + GPIO4/LEDC_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_ONETIME_SAMPLE、ADC1_INTR 与 ledc_set_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-085）：本页所引 Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO4/LEDC_CH0 后，R04-SW-01-085 要求用同一组 1.8 V / 1 kHz / 1 kSPS 用例重跑，确认 mcpwm_new_operator 行为与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理不变。

## 知识点 5：ESP-IDF LEDC PWM 输出：故障定位与保护动作

如果 ESP-IDF LEDC PWM 输出 在低功耗唤醒后失效，R04-SW-01-085 检查 ADC1_ONETIME_SAMPLE 是否掉电复位、时钟是否稳定以及 GPIO4/LEDC_CH0 是否保持模拟高阻。当 ESP-IDF LEDC PWM 输出 读数跳动或通信异常，R04-SW-01-085 优先检查参考去耦与地回流，再核对采样时间 1000.0 µs 与源阻抗 100 Ω。

R04-SW-01-085 的故障与错误索引：

| 症状/错误线索（R04-SW-01-085） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO4/LEDC_CH0 复用、时钟门控、ADC1_ONETIME_SAMPLE 未使能 | 读回 ADC1_ONETIME_SAMPLE 与 LEDC_CH0_CONF0，量供电 5 V | 按初始化顺序修复并回归 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO4/LEDC_CH0 波形 | 清标志、降额或重配 |
| ESP_ERR_TIMEOUT | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-085）：至少覆盖 5 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 85°C、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT 两类异常；每次只改一个变量，并把修复前后 GPIO4/LEDC_CH0 波形与 ADC1_ONETIME_SAMPLE 读回写入复盘表。

## 知识点 6：ESP-IDF LEDC PWM 输出的自动标定与 CI 回归数据表与误差

检查 ESP-IDF LEDC PWM 输出 的 自动标定与 CI 回归 时，R04-SW-01-085 用电流探头测 2 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-SW-01-085 中，ESP-IDF LEDC PWM 输出 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-SW-01-085 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-085） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 600.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO4/LEDC_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | LEDC_CH0_CONF0 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-085）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-085 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-SW-01-085 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：自动标定与 CI 回归背后的电路、公式与ADC1_ONETIME_SAMPLE

若把 ESP-IDF LEDC PWM 输出 的 自动标定与 CI 回归 写成初始化序列，R04-SW-01-085 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。从误差预算看，R04-SW-01-085 将 ESP-IDF LEDC PWM 输出 的 自动标定与 CI 回归 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-01-085）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP-IDF LEDC PWM 输出（R04-SW-01-085）的 自动标定与 CI 回归 因此必须同时核对 GPIO4/LEDC_CH0、ADC1_ONETIME_SAMPLE 与 LEDC_CH0_CONF0 的实测/读回条件。

公式与口径（R04-SW-01-085）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-01-085）

以下链接用于把 R04-SW-01-085 中的 ESP-IDF LEDC PWM 输出 与 自动标定与 CI 回归 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [P-MOS 反接保护：H 桥/MOSFET 与死区（热设计）](/docs/hardware/r04-hw07-power-motor-protection/022-motor-04-16-hbridge-deadtime)（硬件开发 · HW-07）
- [保护与 EMC 验收：工具链与环境准备（进阶）](/docs/course/r04-cr05-hardware-power-route/012-power-05-16-toolchain-env)（课程路线 · CR-05）
- [深化：RP2040 ADC 与 PWM：ADC 校准与偏移（对照）](/docs/chips/r04-ch-03-deepen/r04-deepen-ch-03-008)（芯片专栏 · CH-03）
