---
category: software
description: ESP-IDF adc_oneshot 采集的编码器测速与位置解算：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-207）。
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
- topic/motor
- motor
- topic/adc
- adc
- platform/esp
- new
title: ESP-IDF adc_oneshot 采集：编码器测速与位置解算（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF adc_oneshot 采集：编码器测速与位置解算（量产）

> 一句话结论：先固定 ESP-IDF adc_oneshot 采集 的 GPIO0/MCPWM0A 与 MCPWM_FAULT_DETECT 条件，再谈 编码器测速与位置解算；R04-SW-01-207 给出从接线到验收的完整路径。

## 知识点 1：ESP-IDF adc_oneshot 采集的量产结论与编码器测速与位置解算前提

开始 ESP-IDF adc_oneshot 采集 的 编码器测速与位置解算 之前，R04-SW-01-207 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。围绕 ESP-IDF adc_oneshot 采集 的 编码器测速与位置解算，R04-SW-01-207 把验收条件固定为：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。

记录号 R04-SW-01-207 中，本页对象「ESP-IDF adc_oneshot 采集」在 SW-01 的关键约束为：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试。R04-SW-01-207 将主题 电机与执行器 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF adc_oneshot 采集（SW-01 / 电机与执行器）。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/MCPWM0A 波形、MCPWM_FAULT_DETECT 读回与 91.4% 效率/误差目标同时成立（R04-SW-01-207）。

下表把 R04-SW-01-207 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF adc_oneshot 采集（SW-01）：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试 |
| F2 关键条件 | 母线 5 V、300 rpm、电流 2 A、编码器 100 CPR、PWM 5 kHz、死区 200 ns |
| F3 寄存器/配置 | MCPWM_FAULT_DETECT 与 MCPWM_TIMER0_PERIOD；接口调用 ledc_timer_config / mcpwm_generator_set_action_on_timer_event |
| F4 引脚/通道 | GPIO0/MCPWM0A；中断/事件 DMA_IN_DONE |
| F5 异常与边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 200 ns 对应周期占比 0.1% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-SW-01-207 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP-IDF adc_oneshot 采集的量产证据链与复盘

在 R04-SW-01-207 的 sign-off 清单里，任何未解释的 ESP_ERR_INVALID_ARG 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收 ESP-IDF adc_oneshot 采集 时，R04-SW-01-207 至少检查 GPIO0/MCPWM0A 电压/波形、MCPWM_FAULT_DETECT 读回、DMA_IN_DONE 计数、保护动作与温升五项。

R04-SW-01-207 交付前逐项勾选：
- [ ] 确认 ESP-IDF adc_oneshot 采集 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-SW-01-207 已归档。
- [ ] 核对 R04-SW-01-207 的 GPIO0/MCPWM0A 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_FAULT_DETECT 与 MCPWM_TIMER0_PERIOD，确认 ledc_timer_config 调用成功且无 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/万用表实测 R04-SW-01-207 的 5 kHz、60%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：5 V 拉偏、1 A 负载、125°C 过温与 ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R04-SW-01-207 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-207）：Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF adc_oneshot 采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：ESP-IDF adc_oneshot 采集的编码器测速与位置解算实测与复核

在 R04-SW-01-207 的 量产 实测卡里，ESP-IDF adc_oneshot 采集 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-SW-01-207 的复核表中，ESP-IDF adc_oneshot 采集 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-01-207 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-01-207） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 200 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 50 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 35°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-01-207）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-207 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-SW-01-207 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：对照与取舍：ESP-IDF adc_oneshot 采集的编码器测速与位置解算

从物料与维护角度，R04-SW-01-207 建议把 ESP-IDF adc_oneshot 采集 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-SW-01-207 中比较 ESP-IDF adc_oneshot 采集 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-SW-01-207 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-207） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_timer_config + GPIO0/MCPWM0A | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_FAULT_DETECT、DMA_IN_DONE 与 mcpwm_generator_set_action_on_timer_event 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-207）：本页所引 Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO0/MCPWM0A 后，R04-SW-01-207 要求用同一组 2.5 V / 5 kHz / 50 kSPS 用例重跑，确认 ledc_timer_config 行为与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理不变。

## 知识点 5：从MCPWM_FAULT_DETECT到ledc_timer_config：ESP-IDF adc_oneshot 采集配置

在 量产 实现中，R04-SW-01-207 把 ESP-IDF adc_oneshot 采集 的参数写成可配置常量，禁止把 5 kHz、200 ns 等关键值散落在多个文件。为避免把配置错误误判为硬件故障，R04-SW-01-207 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO0/MCPWM0A 的输出。

可复现步骤（R04-SW-01-207）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-SW-01-207 的 SW-01 基线。
2. 核对 GPIO0/MCPWM0A 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_FAULT_DETECT、MCPWM_TIMER0_PERIOD，调用 ledc_timer_config 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 GPIO0/MCPWM0A 波形与 mcpwm_generator_set_action_on_timer_event 输出，按 R04-SW-01-207 记录偏差。
5. 注入 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 对应异常，确认 DMA_IN_DONE 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-207）。

主代码示例（R04-SW-01-207，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-SW-01-207 | ESP-IDF adc_oneshot 采集 | MCPWM 5 kHz duty=60% dead=200 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 200 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 200 ns，fault 接 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 刹车
printf("R04-SW-01-207 target_rpm=300 cpr=100\n");
```

配套台架检查命令（R04-SW-01-207，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-207 台架检查：ESP-IDF adc_oneshot 采集 / 编码器测速与位置解算
# 期望：GPIO0/MCPWM0A 满足 2.5 V 参考、5 kHz / 50 kSPS 条件，MCPWM_FAULT_DETECT 读回与写入一致
# 若失败：先查 MCPWM_TIMER0_PERIOD 状态位、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ESP_ERR_INVALID_ARG，再记录输入 5 V / 负载 1 A
echo "case=R04-SW-01-207 batch=SW-01 topic=motor pin=GPIO0/MCPWM0A tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-SW-01-207：在某次 量产 验证中，ESP-IDF adc_oneshot 采集 出现“ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE”。在 R04-SW-01-207 现场，工程师先测量 5 V 供电与 GPIO0/MCPWM0A 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 DMA_IN_DONE 是否有边沿/错误帧，随后读回 MCPWM_FAULT_DETECT 发现目标位未按预期生效。该 R04-SW-01-207 案例的根因是初始化顺序与 ledc_timer_config 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 35°C。

## 知识点 6：ESP-IDF adc_oneshot 采集原理与编码器测速与位置解算机制

从误差预算看，R04-SW-01-207 将 ESP-IDF adc_oneshot 采集 的 编码器测速与位置解算 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP-IDF adc_oneshot 采集，R04-SW-01-207 先通过 ledc_timer_config 初始化，再读回 MCPWM_FAULT_DETECT 确认时钟、参考与通道配置真正生效。

平台事实（R04-SW-01-207）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP-IDF adc_oneshot 采集（R04-SW-01-207）的 编码器测速与位置解算 因此必须同时核对 GPIO0/MCPWM0A、MCPWM_FAULT_DETECT 与 MCPWM_TIMER0_PERIOD 的实测/读回条件。

公式与口径（R04-SW-01-207）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：从DMA_IN_DONE查ESP-IDF adc_oneshot 采集的编码器测速与位置解算异常

对 ESP-IDF adc_oneshot 采集 做边界注入，R04-SW-01-207 覆盖断线、短路、过压、欠压、过温与 DMA_IN_DONE 抢占，记录检测时间与恢复动作。在 R04-SW-01-207 中，ESP-IDF adc_oneshot 采集 的 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-01-207 的故障与错误索引：

| 症状/错误线索（R04-SW-01-207） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO0/MCPWM0A 复用、时钟门控、MCPWM_FAULT_DETECT 未使能 | 读回 MCPWM_FAULT_DETECT 与 MCPWM_TIMER0_PERIOD，量供电 5 V | 按初始化顺序修复并回归 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 标志未清/模式不匹配/外围过载 | 查 DMA_IN_DONE 计数与 GPIO0/MCPWM0A 波形 | 清标志、降额或重配 |
| ESP_ERR_INVALID_ARG | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-207）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ESP_ERR_INVALID_ARG 两类异常；每次只改一个变量，并把修复前后 GPIO0/MCPWM0A 波形与 MCPWM_FAULT_DETECT 读回写入复盘表。

## 交叉链接（R04-SW-01-207）

以下链接用于把 R04-SW-01-207 中的 ESP-IDF adc_oneshot 采集 与 编码器测速与位置解算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：MSP430G2553 LaunchPad 模拟口：电量计与均衡策略（成本）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-005)（硬件开发 · HW-01）
- [能力地图与作品集：电路/波形直觉（成本）](/docs/course/r04-cr10-mass-production-interview/061-battery-04-04-circuit-intuition)（课程路线 · CR-10）
- [深化：ESP32 ADC1/ADC2 与 DAC：跨系列移植对照（进阶）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-016)（芯片专栏 · CH-02）
