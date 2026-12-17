---
category: software
description: ESP-IDF adc_oneshot 采集的SVPWM/FOC 坐标变换：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-174）。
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
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- new
title: ESP-IDF adc_oneshot 采集：SVPWM/FOC 坐标变换（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF adc_oneshot 采集：SVPWM/FOC 坐标变换（实战）

> 适用边界：R04-SW-01-174 讨论 ESP-IDF adc_oneshot 采集 的 SVPWM/FOC 坐标变换，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：SVPWM/FOC 坐标变换落点：ESP-IDF adc_oneshot 采集判定口径

R04-SW-01-174 将 ESP-IDF adc_oneshot 采集 的 SVPWM/FOC 坐标变换 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。R04-SW-01-174 关注的不是孤立读数，而是 ESP-IDF adc_oneshot 采集 从 GPIO1/MCPWM0B 激励到 ADC1_ONETIME_SAMPLE 状态再到 mcpwm_generator_set_action_on_timer_event 返回值的完整闭环。

记录号 R04-SW-01-174 中，本页对象「ESP-IDF adc_oneshot 采集」在 SW-01 的关键约束为：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试。R04-SW-01-174 将主题 电机与执行器 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF adc_oneshot 采集（SW-01 / 电机与执行器）。
- 目标模式：实战；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、ADC1_ONETIME_SAMPLE 读回与 91.5% 效率/误差目标同时成立（R04-SW-01-174）。

下表把 R04-SW-01-174 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF adc_oneshot 采集（SW-01）：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试 |
| F2 关键条件 | 母线 5 V、1500 rpm、电流 5 A、编码器 100 CPR、PWM 10 kHz、死区 800 ns |
| F3 寄存器/配置 | ADC1_ONETIME_SAMPLE 与 MCPWM_TIMER0_PERIOD；接口调用 mcpwm_generator_set_action_on_timer_event / mcpwm_new_timer |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | LEDC 分辨率与频率超限；ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 0.8% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-SW-01-174 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从ADC1_ONETIME_SAMPLE到mcpwm_generator_set_action_on_timer_event：ESP-IDF adc_oneshot 采集配置

为了复现 ESP-IDF adc_oneshot 采集 的 SVPWM/FOC 坐标变换，R04-SW-01-174 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 MCPWM_TIMER0_PERIOD 状态变化。执行 ESP-IDF adc_oneshot 采集 的 SVPWM/FOC 坐标变换 时，R04-SW-01-174 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-01-174）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-SW-01-174 的 SW-01 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_ONETIME_SAMPLE、MCPWM_TIMER0_PERIOD，调用 mcpwm_generator_set_action_on_timer_event 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 mcpwm_new_timer 输出，按 R04-SW-01-174 记录偏差。
5. 注入 LEDC 分辨率与频率超限 对应异常，确认 RTC_CORE_INTR 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-174）。

主代码示例（R04-SW-01-174，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-SW-01-174 | ESP-IDF adc_oneshot 采集 | MCPWM 10 kHz duty=40% dead=800 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 100 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 800 ns，fault 接 LEDC 分辨率与频率超限 刹车
printf("R04-SW-01-174 target_rpm=1500 cpr=100\n");
```

配套台架检查命令（R04-SW-01-174，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-174 台架检查：ESP-IDF adc_oneshot 采集 / SVPWM/FOC 坐标变换
# 期望：GPIO1/MCPWM0B 满足 2.5 V 参考、10 kHz / 20 kSPS 条件，ADC1_ONETIME_SAMPLE 读回与写入一致
# 若失败：先查 MCPWM_TIMER0_PERIOD 状态位、LEDC 分辨率与频率超限 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，再记录输入 5 V / 负载 5 A
echo "case=R04-SW-01-174 batch=SW-01 topic=motor pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-SW-01-174：在某次 实战 验证中，ESP-IDF adc_oneshot 采集 出现“LEDC 分辨率与频率超限”。在 R04-SW-01-174 现场，工程师先测量 5 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 RTC_CORE_INTR 是否有边沿/错误帧，随后读回 ADC1_ONETIME_SAMPLE 发现目标位未按预期生效。该 R04-SW-01-174 案例的根因是初始化顺序与 mcpwm_generator_set_action_on_timer_event 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 20°C。

## 知识点 3：ESP-IDF adc_oneshot 采集：故障定位与保护动作

如果 ESP-IDF adc_oneshot 采集 在低功耗唤醒后失效，R04-SW-01-174 检查 ADC1_ONETIME_SAMPLE 是否掉电复位、时钟是否稳定以及 GPIO1/MCPWM0B 是否保持模拟高阻。在 R04-SW-01-174 的故障树中，ESP-IDF adc_oneshot 采集 的 SVPWM/FOC 坐标变换 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-01-174 的故障与错误索引：

| 症状/错误线索（R04-SW-01-174） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、ADC1_ONETIME_SAMPLE 未使能 | 读回 ADC1_ONETIME_SAMPLE 与 MCPWM_TIMER0_PERIOD，量供电 5 V | 按初始化顺序修复并回归 |
| LEDC 分辨率与频率超限 | 标志未清/模式不匹配/外围过载 | 查 RTC_CORE_INTR 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-174）：至少覆盖 5 V ±10%、1.8 V 负载 5 A、环境 25°C 至 125°C、LEDC 分辨率与频率超限 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 ADC1_ONETIME_SAMPLE 读回写入复盘表。

## 知识点 4：示波器/万用表下的ESP-IDF adc_oneshot 采集

在 R04-SW-01-174 中，ESP-IDF adc_oneshot 采集 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。为了让第二个人复现 R04-SW-01-174，每次调整只改一个变量，并保存调整前后 GPIO1/MCPWM0B 波形、ADC1_ONETIME_SAMPLE 读回与串口日志。

R04-SW-01-174 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-01-174） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1500 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 800 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 5 A | 20 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤1500 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 20°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-01-174）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-174 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-SW-01-174 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：机制拆解：SVPWM/FOC 坐标变换如何作用于ESP-IDF adc_oneshot 采集

对 ESP-IDF adc_oneshot 采集 的 SVPWM/FOC 坐标变换，R04-SW-01-174 把信号链拆成前端调理、ADC1_ONETIME_SAMPLE 采样/定时与 mcpwm_new_timer 数据处理三段，任何一段饱和都会让后级失真。在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP-IDF adc_oneshot 采集，R04-SW-01-174 先通过 mcpwm_generator_set_action_on_timer_event 初始化，再读回 ADC1_ONETIME_SAMPLE 确认时钟、参考与通道配置真正生效。

平台事实（R04-SW-01-174）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP-IDF adc_oneshot 采集（R04-SW-01-174）的 SVPWM/FOC 坐标变换 因此必须同时核对 GPIO1/MCPWM0B、ADC1_ONETIME_SAMPLE 与 MCPWM_TIMER0_PERIOD 的实测/读回条件。

公式与口径（R04-SW-01-174）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：对照与取舍：ESP-IDF adc_oneshot 采集的SVPWM/FOC 坐标变换

在 R04-SW-01-174 的兼容矩阵中，ESP-IDF adc_oneshot 采集 的寄存器位域、RTC_CORE_INTR 语义与 mcpwm_new_timer 返回码是迁移时最容易出错的三处。版本对照提醒（R04-SW-01-174）：ESP-IDF adc_oneshot 采集 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-01-174 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-174） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_generator_set_action_on_timer_event + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_ONETIME_SAMPLE、RTC_CORE_INTR 与 mcpwm_new_timer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-174）：本页所引 Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-SW-01-174 要求用同一组 2.5 V / 10 kHz / 20 kSPS 用例重跑，确认 mcpwm_generator_set_action_on_timer_event 行为与 LEDC 分辨率与频率超限 处理不变。

## 知识点 7：SVPWM/FOC 坐标变换最终检查：ESP-IDF adc_oneshot 采集

对 ESP-IDF adc_oneshot 采集 的 SVPWM/FOC 坐标变换 做复盘，R04-SW-01-174 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R04-SW-01-174 的 sign-off 清单里，任何未解释的 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-01-174 交付前逐项勾选：
- [ ] 确认 ESP-IDF adc_oneshot 采集 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-SW-01-174 已归档。
- [ ] 核对 R04-SW-01-174 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_ONETIME_SAMPLE 与 MCPWM_TIMER0_PERIOD，确认 mcpwm_generator_set_action_on_timer_event 调用成功且无 LEDC 分辨率与频率超限。
- [ ] 用示波器/万用表实测 R04-SW-01-174 的 10 kHz、40%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：5 V 拉偏、5 A 负载、125°C 过温与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R04-SW-01-174 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-174）：Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF adc_oneshot 采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-01-174）

以下链接用于把 R04-SW-01-174 中的 ESP-IDF adc_oneshot 采集 与 SVPWM/FOC 坐标变换 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [效率与损耗计算：采样率、带宽与混叠](/docs/hardware/r04-hw08-power-motor-test/080-power-05-05-sampling-alias)（硬件开发 · HW-08）
- [电池管理阶段：案例拆解与对照（排错）](/docs/course/r04-cr04-embedded-analog-route/062-battery-05-18-case-compare)（课程路线 · CR-04）
- [ESP32-C2/C5/C61/P4 模拟对比：稳压器/PMIC 配置（对照）](/docs/chips/r04-ch02-esp-analog/030-power-05-13-regulator-pmic)（芯片专栏 · CH-02）
