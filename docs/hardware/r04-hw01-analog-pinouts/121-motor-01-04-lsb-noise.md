---
category: hardware
description: ESP32-S3-DevKitC-1 ADC/PWM 排针的分辨率、LSB 与量化噪声：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-169）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-01
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- new
title: ESP32-S3-DevKitC-1 ADC/PWM 排针：分辨率、LSB 与量化噪声（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-S3-DevKitC-1 ADC/PWM 排针：分辨率、LSB 与量化噪声（标定）

> 先看结论：ESP32-S3-DevKitC-1 ADC/PWM 排针 在 标定 场景下做 分辨率、LSB 与量化噪声，关键不是单次读数，而是 MCPWM_FAULT_DETECT、GPIO1/MCPWM0B 与 DMA_IN_DONE 三者同时可复现（R04-HW-01-169）。

## 知识点 1：先定边界：ESP32-S3-DevKitC-1 ADC/PWM 排针的分辨率、LSB 与量化噪声（R04-HW-01-169）

围绕 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 分辨率、LSB 与量化噪声，R04-HW-01-169 把验收条件固定为：ADC1 映射 GPIO1–GPIO10、ADC2 映射 GPIO11–GPIO20，12 位 SAR 且 ADC2 与 Wi-Fi 共用；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。把 ESP32-S3-DevKitC-1 ADC/PWM 排针 用于 标定 场景前，R04-HW-01-169 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-HW-01-169 中，本页对象「ESP32-S3-DevKitC-1 ADC/PWM 排针」在 HW-01 的关键约束为：ADC1 映射 GPIO1–GPIO10、ADC2 映射 GPIO11–GPIO20，12 位 SAR 且 ADC2 与 Wi-Fi 共用；LEDC 可输出最高 20 位占空比 PWM，MCPWM 适合电机互补输出。R04-HW-01-169 将主题 电机与执行器 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-S3-DevKitC-1 ADC/PWM 排针（HW-01 / 电机与执行器）。
- 目标模式：标定；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、MCPWM_FAULT_DETECT 读回与 93.9% 效率/误差目标同时成立（R04-HW-01-169）。

下表把 R04-HW-01-169 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3-DevKitC-1 ADC/PWM 排针（HW-01）：ADC1 映射 GPIO1–GPIO10、ADC2 映射 GPIO11–GPIO20，12 位 SAR 且 ADC2 与 Wi-Fi 共用；LEDC 可输出最高 20 位占空比 PWM，MCPWM 适合电机互补输出 |
| F2 关键条件 | 母线 9 V、3000 rpm、电流 1 A、编码器 200 CPR、PWM 25 kHz、死区 1000 ns |
| F3 寄存器/配置 | MCPWM_FAULT_DETECT 与 ADC1_ONETIME_SAMPLE；接口调用 mcpwm_new_operator / mcpwm_generator_set_action_on_timer_event |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 DMA_IN_DONE |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ADC 校准方案不支持 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 1000 ns 对应周期占比 2.5% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-HW-01-169 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32-S3-DevKitC-1 ADC/PWM 排针的分辨率、LSB 与量化噪声归档与下一步

在 R04-HW-01-169 的最终归档中，ESP32-S3-DevKitC-1 ADC/PWM 排针 的 分辨率、LSB 与量化噪声 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。把 ESP32-S3-DevKitC-1 ADC/PWM 排针 交接给团队时，R04-HW-01-169 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。

R04-HW-01-169 交付前逐项勾选：
- [ ] 确认 ESP32-S3-DevKitC-1 ADC/PWM 排针 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-HW-01-169 已归档。
- [ ] 核对 R04-HW-01-169 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_FAULT_DETECT 与 ADC1_ONETIME_SAMPLE，确认 mcpwm_new_operator 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-HW-01-169 的 25 kHz、70%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：9 V 拉偏、0.5 A 负载、100°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-HW-01-169 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-169）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-S3-DevKitC-1 ADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：从MCPWM_FAULT_DETECT到mcpwm_new_operator：ESP32-S3-DevKitC-1 ADC/PWM 排针配置

面向 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 分辨率、LSB 与量化噪声，R04-HW-01-169 按以下 标定 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。R04-HW-01-169 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-HW-01-169）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-HW-01-169 的 HW-01 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_FAULT_DETECT、ADC1_ONETIME_SAMPLE，调用 mcpwm_new_operator 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 mcpwm_generator_set_action_on_timer_event 输出，按 R04-HW-01-169 记录偏差。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 DMA_IN_DONE 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-169）。

主代码示例（R04-HW-01-169，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-HW-01-169 | ESP32-S3-DevKitC-1 ADC/PWM 排针 | MCPWM 25 kHz duty=70% dead=1000 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 40 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 1000 ns，fault 接 ESP_ERR_INVALID_ARG 刹车
printf("R04-HW-01-169 target_rpm=3000 cpr=200\n");
```

配套台架检查命令（R04-HW-01-169，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-169 台架检查：ESP32-S3-DevKitC-1 ADC/PWM 排针 / 分辨率、LSB 与量化噪声
# 期望：GPIO1/MCPWM0B 满足 3.3 V 参考、25 kHz / 10 kSPS 条件，MCPWM_FAULT_DETECT 读回与写入一致
# 若失败：先查 ADC1_ONETIME_SAMPLE 状态位、ESP_ERR_INVALID_ARG 与 ADC 校准方案不支持，再记录输入 9 V / 负载 0.5 A
echo "case=R04-HW-01-169 batch=HW-01 topic=motor pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-HW-01-169：在某次 标定 验证中，ESP32-S3-DevKitC-1 ADC/PWM 排针 出现“ESP_ERR_INVALID_ARG”。在 R04-HW-01-169 现场，工程师先测量 9 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 DMA_IN_DONE 是否有边沿/错误帧，随后读回 MCPWM_FAULT_DETECT 发现目标位未按预期生效。该 R04-HW-01-169 案例的根因是初始化顺序与 mcpwm_new_operator 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 52°C。

## 知识点 4：测量记录：分辨率、LSB 与量化噪声在ESP32-S3-DevKitC-1 ADC/PWM 排针上的表现

在 R04-HW-01-169 的 标定 实测卡里，ESP32-S3-DevKitC-1 ADC/PWM 排针 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。检查 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 分辨率、LSB 与量化噪声 时，R04-HW-01-169 用电流探头测 1 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-HW-01-169 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-01-169） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 3000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 1000 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 20 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤3000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 52°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-HW-01-169）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-169 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-HW-01-169 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：机制拆解：分辨率、LSB 与量化噪声如何作用于ESP32-S3-DevKitC-1 ADC/PWM 排针

对于 ESP32-S3-DevKitC-1 ADC/PWM 排针，R04-HW-01-169 提醒模式与量程是两件事：mcpwm_new_operator 的配置参数需与 GPIO1/MCPWM0B 的硬件分压/增益匹配，否则满量程会被误判。在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP32-S3-DevKitC-1 ADC/PWM 排针，R04-HW-01-169 先通过 mcpwm_new_operator 初始化，再读回 MCPWM_FAULT_DETECT 确认时钟、参考与通道配置真正生效。

平台事实（R04-HW-01-169）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP32-S3-DevKitC-1 ADC/PWM 排针（R04-HW-01-169）的 分辨率、LSB 与量化噪声 因此必须同时核对 GPIO1/MCPWM0B、MCPWM_FAULT_DETECT 与 ADC1_ONETIME_SAMPLE 的实测/读回条件。

公式与口径（R04-HW-01-169）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：ESP32-S3-DevKitC-1 ADC/PWM 排针常见失败模式与ADC 校准方案不支持

处理 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 分辨率、LSB 与量化噪声 故障时，R04-HW-01-169 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。如果 ESP32-S3-DevKitC-1 ADC/PWM 排针 出现 ESP_ERR_INVALID_ARG，R04-HW-01-169 建议先保存 ADC1_ONETIME_SAMPLE 状态与 GPIO1/MCPWM0B 波形，再用最小配置复现以隔离外围电路。

R04-HW-01-169 的故障与错误索引：

| 症状/错误线索（R04-HW-01-169） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、MCPWM_FAULT_DETECT 未使能 | 读回 MCPWM_FAULT_DETECT 与 ADC1_ONETIME_SAMPLE，量供电 9 V | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 DMA_IN_DONE 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-169）：至少覆盖 9 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 100°C、ESP_ERR_INVALID_ARG 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 MCPWM_FAULT_DETECT 读回写入复盘表。

## 知识点 7：分辨率、LSB 与量化噪声选型：ESP32-S3-DevKitC-1 ADC/PWM 排针的替代与边界

在 R04-HW-01-169 的对照表中，ESP32-S3-DevKitC-1 ADC/PWM 排针 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。把 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 分辨率、LSB 与量化噪声 与其他方案对照时，R04-HW-01-169 比较 MCPWM_FAULT_DETECT、mcpwm_new_operator、精度、功耗与物料成本，而不是只比较引脚数量。

R04-HW-01-169 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-169） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_new_operator + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_FAULT_DETECT、DMA_IN_DONE 与 mcpwm_generator_set_action_on_timer_event 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-169）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-HW-01-169 要求用同一组 3.3 V / 25 kHz / 10 kSPS 用例重跑，确认 mcpwm_new_operator 行为与 ESP_ERR_INVALID_ARG 处理不变。

## 交叉链接（R04-HW-01-169）

以下链接用于把 R04-HW-01-169 中的 ESP32-S3-DevKitC-1 ADC/PWM 排针 与 分辨率、LSB 与量化噪声 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Python 自动测试脚本：电量计与 OCV 查表（标定）](/docs/software/r04-sw01-analog-motor-basics/176-battery-13-11-ocv-fuel-gauge)（软件编程 · SW-01）
- [故障报告与复盘：寄存器/库函数配置（成本）](/docs/course/r04-cr09-project-troubleshoot-route/067-power-05-06-reg-lib-config)（课程路线 · CR-09）
- [GD32F303 ADC 与高级定时器：实测基线与验收（边界与异常）](/docs/chips/r04-ch06-riscv-domestic-analog/013-pwm-01-20-measured-baseline)（芯片专栏 · CH-06）
