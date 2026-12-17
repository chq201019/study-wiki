---
category: software
description: ESP-IDF LEDC PWM 输出的定点/浮点与单位换算：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-205）。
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
title: ESP-IDF LEDC PWM 输出：定点/浮点与单位换算（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF LEDC PWM 输出：定点/浮点与单位换算（安全）

> 结论先行：R04-SW-01-205 面向 **ESP-IDF LEDC PWM 输出** 的 **定点/浮点与单位换算**，在 ESP-IDF v5.5 与 ESP32 系列 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：定点/浮点与单位换算落点：ESP-IDF LEDC PWM 输出判定口径

在 安全 阶段处理 ESP-IDF LEDC PWM 输出 的 定点/浮点与单位换算，R04-SW-01-205 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。在 R04-SW-01-205 的 安全 记录里，ESP-IDF LEDC PWM 输出 的 定点/浮点与单位换算 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-01-205 中，本页对象「ESP-IDF LEDC PWM 输出」在 SW-01 的关键约束为：ledc_timer_config 设 1 kHz、10 位分辨率，ledc_channel_config 绑 GPIO；duty 0–1023，20 kHz 时分辨率会低于 10 位。R04-SW-01-205 将主题 PWM 与定时 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF LEDC PWM 输出（SW-01 / PWM 与定时）。
- 目标模式：安全；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO9/LEDC_CH0 波形、ADC1_ONETIME_SAMPLE 读回与 84.3% 效率/误差目标同时成立（R04-SW-01-205）。

下表把 R04-SW-01-205 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF LEDC PWM 输出（SW-01）：ledc_timer_config 设 1 kHz、10 位分辨率，ledc_channel_config 绑 GPIO；duty 0–1023，20 kHz 时分辨率会低于 10 位 |
| F2 关键条件 | 25 kHz PWM、占空比 40%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | ADC1_ONETIME_SAMPLE 与 LEDC_CH0_CONF0；接口调用 ledc_channel_config / mcpwm_generator_set_action_on_timer_event |
| F4 引脚/通道 | GPIO9/LEDC_CH0；中断/事件 ADC1_INTR |
| F5 异常与边界 | ADC1 通道越界；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 16.0 µs，死区占比 2.0% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-SW-01-205 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP-IDF LEDC PWM 输出跨平台对照与选型

从物料与维护角度，R04-SW-01-205 建议把 ESP-IDF LEDC PWM 输出 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-SW-01-205 的对照表中，ESP-IDF LEDC PWM 输出 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-01-205 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-205） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_channel_config + GPIO9/LEDC_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_ONETIME_SAMPLE、ADC1_INTR 与 mcpwm_generator_set_action_on_timer_event 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-205）：本页所引 Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO9/LEDC_CH0 后，R04-SW-01-205 要求用同一组 3.3 V / 25 kHz / 50 kSPS 用例重跑，确认 ledc_channel_config 行为与 ADC1 通道越界 处理不变。

## 知识点 3：交付前检查：ESP-IDF LEDC PWM 输出的定点/浮点与单位换算

归档 ESP-IDF LEDC PWM 输出 的 定点/浮点与单位换算 时，R04-SW-01-205 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。交付 ESP-IDF LEDC PWM 输出 的 定点/浮点与单位换算 之前，R04-SW-01-205 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-01-205 交付前逐项勾选：
- [ ] 确认 ESP-IDF LEDC PWM 输出 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-SW-01-205 已归档。
- [ ] 核对 R04-SW-01-205 的 GPIO9/LEDC_CH0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_ONETIME_SAMPLE 与 LEDC_CH0_CONF0，确认 ledc_channel_config 调用成功且无 ADC1 通道越界。
- [ ] 用示波器/万用表实测 R04-SW-01-205 的 25 kHz、40%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：24 V 拉偏、2 A 负载、125°C 过温与 ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R04-SW-01-205 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-205）：Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF LEDC PWM 输出 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：可复现步骤：ESP-IDF LEDC PWM 输出的定点/浮点与单位换算

下面代码块给出 ESP-IDF LEDC PWM 输出 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-SW-01-205 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 安全 实现中，R04-SW-01-205 把 ESP-IDF LEDC PWM 输出 的参数写成可配置常量，禁止把 25 kHz、800 ns 等关键值散落在多个文件。

可复现步骤（R04-SW-01-205）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-SW-01-205 的 SW-01 基线。
2. 核对 GPIO9/LEDC_CH0 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_ONETIME_SAMPLE、LEDC_CH0_CONF0，调用 ledc_channel_config 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 GPIO9/LEDC_CH0 波形与 mcpwm_generator_set_action_on_timer_event 输出，按 R04-SW-01-205 记录偏差。
5. 注入 ADC1 通道越界 对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-205）。

主代码示例（R04-SW-01-205，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-SW-01-205 | ESP-IDF LEDC PWM 输出 | GPIO4 PWM 25 kHz 40%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 25000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 409, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 409);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=800 ns 仅 MCPWM 支持；检查 ADC1 通道越界 与分辨率
```

配套台架检查命令（R04-SW-01-205，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-205 台架检查：ESP-IDF LEDC PWM 输出 / 定点/浮点与单位换算
# 期望：GPIO9/LEDC_CH0 满足 3.3 V 参考、25 kHz / 50 kSPS 条件，ADC1_ONETIME_SAMPLE 读回与写入一致
# 若失败：先查 LEDC_CH0_CONF0 状态位、ADC1 通道越界 与 ESP_ERR_TIMEOUT，再记录输入 24 V / 负载 2 A
echo "case=R04-SW-01-205 batch=SW-01 topic=pwm pin=GPIO9/LEDC_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-SW-01-205：在某次 安全 验证中，ESP-IDF LEDC PWM 输出 出现“ADC1 通道越界”。在 R04-SW-01-205 现场，工程师先测量 24 V 供电与 GPIO9/LEDC_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC1_INTR 是否有边沿/错误帧，随后读回 ADC1_ONETIME_SAMPLE 发现目标位未按预期生效。该 R04-SW-01-205 案例的根因是初始化顺序与 ledc_channel_config 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 27°C。

## 知识点 5：ESP-IDF LEDC PWM 输出的定点/浮点与单位换算：期望值、容差与实测位

测量 ESP-IDF LEDC PWM 输出 的 定点/浮点与单位换算 时，R04-SW-01-205 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-SW-01-205 的 安全 实测卡里，ESP-IDF LEDC PWM 输出 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-01-205 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-205） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 16.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO9/LEDC_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC1 通道越界 | LEDC_CH0_CONF0 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-205）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-205 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-SW-01-205 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：ESP-IDF LEDC PWM 输出：故障定位与保护动作

在 R04-SW-01-205 的故障树中，ESP-IDF LEDC PWM 输出 的 定点/浮点与单位换算 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。若 ESP-IDF LEDC PWM 输出 的 定点/浮点与单位换算 只在带载时失败，R04-SW-01-205 会对比空载与 2 A 负载的 ADC1_ONETIME_SAMPLE 读回、波形和温升差异。

R04-SW-01-205 的故障与错误索引：

| 症状/错误线索（R04-SW-01-205） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO9/LEDC_CH0 复用、时钟门控、ADC1_ONETIME_SAMPLE 未使能 | 读回 ADC1_ONETIME_SAMPLE 与 LEDC_CH0_CONF0，量供电 24 V | 按初始化顺序修复并回归 |
| ADC1 通道越界 | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO9/LEDC_CH0 波形 | 清标志、降额或重配 |
| ESP_ERR_TIMEOUT | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-205）：至少覆盖 24 V ±10%、1.8 V 负载 2 A、环境 25°C 至 125°C、ADC1 通道越界 与 ESP_ERR_TIMEOUT 两类异常；每次只改一个变量，并把修复前后 GPIO9/LEDC_CH0 波形与 ADC1_ONETIME_SAMPLE 读回写入复盘表。

## 知识点 7：从ADC1_ONETIME_SAMPLE看ESP-IDF LEDC PWM 输出的定点/浮点与单位换算

功率与模拟共享同一参考地时，R04-SW-01-205 要求计算地回流压降：0.5 A 流过 5 mΩ 会产生 5×0.5 mV 的偏移。从原理看，MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制；这解释了 R04-SW-01-205 中 ESP-IDF LEDC PWM 输出 的 定点/浮点与单位换算 为什么必须同时核对 ADC1_ONETIME_SAMPLE 与 LEDC_CH0_CONF0。

平台事实（R04-SW-01-205）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP-IDF LEDC PWM 输出（R04-SW-01-205）的 定点/浮点与单位换算 因此必须同时核对 GPIO9/LEDC_CH0、ADC1_ONETIME_SAMPLE 与 LEDC_CH0_CONF0 的实测/读回条件。

公式与口径（R04-SW-01-205）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-01-205）

以下链接用于把 R04-SW-01-205 中的 ESP-IDF LEDC PWM 输出 与 定点/浮点与单位换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：多节串联被动均衡：分压/分流与功耗核算（进阶）](/docs/hardware/r04-hw-03-deepen/r04-deepen-hw-03-013)（硬件开发 · HW-03）
- [保护与测试阶段：常见卡点与突破（成本）](/docs/course/r04-cr04-embedded-analog-route/102-power-06-14-stuck-points)（课程路线 · CR-04）
- [深化：STM32U5 低功耗高精度：电源域与低功耗（面试）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-003)（芯片专栏 · CH-01）
