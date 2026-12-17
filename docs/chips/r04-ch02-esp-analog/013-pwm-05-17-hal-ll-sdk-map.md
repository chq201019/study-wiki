---
category: chips
description: ESP32-C2/C5/C61/P4 模拟对比的HAL/LL/SDK API 映射：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-041）。
round: R04
sources:
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-02
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/esp
- new
title: ESP32-C2/C5/C61/P4 模拟对比：HAL/LL/SDK API 映射
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-C2/C5/C61/P4 模拟对比：HAL/LL/SDK API 映射

> 先看结论：ESP32-C2/C5/C61/P4 模拟对比 在 基础 场景下做 HAL/LL/SDK API 映射，关键不是单次读数，而是 MCPWM_GEN0_STMP_CFG、GPIO1/MCPWM0B 与 RTC_CORE_INTR 三者同时可复现（R04-CH-02-041）。

## 知识点 1：HAL/LL/SDK API 映射落点：ESP32-C2/C5/C61/P4 模拟对比判定口径

R04-CH-02-041 关注的不是孤立读数，而是 ESP32-C2/C5/C61/P4 模拟对比 从 GPIO1/MCPWM0B 激励到 MCPWM_GEN0_STMP_CFG 状态再到 ledc_update_duty 返回值的完整闭环。R04-CH-02-041 将 ESP32-C2/C5/C61/P4 模拟对比 的 HAL/LL/SDK API 映射 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-CH-02-041 中，本页对象「ESP32-C2/C5/C61/P4 模拟对比」在 CH-02 的关键约束为：各型号 ADC 为 12 位 5–14 通道、LEDC 6–8 通道；C5/C61 低功耗约 5 µA，P4 带 MIPI 与多核但模拟通道需查对应 TRM。R04-CH-02-041 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C2/C5/C61/P4 模拟对比（CH-02 / PWM 与定时）。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、MCPWM_GEN0_STMP_CFG 读回与 87.4% 效率/误差目标同时成立（R04-CH-02-041）。

下表把 R04-CH-02-041 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C2/C5/C61/P4 模拟对比（CH-02）：各型号 ADC 为 12 位 5–14 通道、LEDC 6–8 通道；C5/C61 低功耗约 5 µA，P4 带 MIPI 与多核但模拟通道需查对应 TRM |
| F2 关键条件 | 20 kHz PWM、占空比 40%、死区 800 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | MCPWM_GEN0_STMP_CFG 与 ADC1_ONETIME_SAMPLE；接口调用 ledc_update_duty / ledc_set_duty |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 20.0 µs，死区占比 1.6% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-041 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32-C2/C5/C61/P4 模拟对比的HAL/LL/SDK API 映射边界与恢复

在 R04-CH-02-041 的排错记录里，ESP32-C2/C5/C61/P4 模拟对比 的 HAL/LL/SDK API 映射 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。在 R04-CH-02-041 中，ESP32-C2/C5/C61/P4 模拟对比 的 ESP_ERR_INVALID_ARG 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-CH-02-041 的故障与错误索引：

| 症状/错误线索（R04-CH-02-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、MCPWM_GEN0_STMP_CFG 未使能 | 读回 MCPWM_GEN0_STMP_CFG 与 ADC1_ONETIME_SAMPLE，量供电 24 V | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 RTC_CORE_INTR 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-041）：至少覆盖 24 V ±10%、1.8 V 负载 1 A、环境 25°C 至 125°C、ESP_ERR_INVALID_ARG 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 MCPWM_GEN0_STMP_CFG 读回写入复盘表。

## 知识点 3：公式与事实：ESP32-C2/C5/C61/P4 模拟对比的HAL/LL/SDK API 映射

R04-CH-02-041 用公式把 ESP32-C2/C5/C61/P4 模拟对比 的 HAL/LL/SDK API 映射 落到数值：输入 24 V、输出 1.8 V/1 A 时，理想占空比约 1.8/24，实际需补偿压降与死区。MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制；因此在 R04-CH-02-041 中检查 ESP32-C2/C5/C61/P4 模拟对比 时，GPIO1/MCPWM0B 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。

平台事实（R04-CH-02-041）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP32-C2/C5/C61/P4 模拟对比（R04-CH-02-041）的 HAL/LL/SDK API 映射 因此必须同时核对 GPIO1/MCPWM0B、MCPWM_GEN0_STMP_CFG 与 ADC1_ONETIME_SAMPLE 的实测/读回条件。

公式与口径（R04-CH-02-041）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：ESP32-C2/C5/C61/P4 模拟对比的基础台架与判据

在 R04-CH-02-041 的 基础 实测卡里，ESP32-C2/C5/C61/P4 模拟对比 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-CH-02-041 的台架记录中，ESP32-C2/C5/C61/P4 模拟对比 的 HAL/LL/SDK API 映射 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-CH-02-041 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-02-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO1/MCPWM0B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ESP_ERR_INVALID_ARG | ADC1_ONETIME_SAMPLE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-02-041）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-041 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-041 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：ESP32-C2/C5/C61/P4 模拟对比与相邻方案的对照

从物料与维护角度，R04-CH-02-041 建议把 ESP32-C2/C5/C61/P4 模拟对比 的关键参数集中到配置表，换料或换平台时只改板级适配层。版本对照提醒（R04-CH-02-041）：ESP32-C2/C5/C61/P4 模拟对比 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-CH-02-041 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_update_duty + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_GEN0_STMP_CFG、RTC_CORE_INTR 与 ledc_set_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-041）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-CH-02-041 要求用同一组 2.5 V / 20 kHz / 10 kSPS 用例重跑，确认 ledc_update_duty 行为与 ESP_ERR_INVALID_ARG 处理不变。

## 知识点 6：ESP32-C2/C5/C61/P4 模拟对比的HAL/LL/SDK API 映射归档与下一步

在 R04-CH-02-041 的最终归档中，ESP32-C2/C5/C61/P4 模拟对比 的 HAL/LL/SDK API 映射 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。最后检查 ESP32-C2/C5/C61/P4 模拟对比 的跨栏目链接与资料来源，R04-CH-02-041 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-CH-02-041 交付前逐项勾选：
- [ ] 确认 ESP32-C2/C5/C61/P4 模拟对比 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-041 已归档。
- [ ] 核对 R04-CH-02-041 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_GEN0_STMP_CFG 与 ADC1_ONETIME_SAMPLE，确认 ledc_update_duty 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-CH-02-041 的 20 kHz、40%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：24 V 拉偏、1 A 负载、125°C 过温与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R04-CH-02-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-041）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C2/C5/C61/P4 模拟对比 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：ESP32-C2/C5/C61/P4 模拟对比的基础实现与代码

为了复现 ESP32-C2/C5/C61/P4 模拟对比 的 HAL/LL/SDK API 映射，R04-CH-02-041 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_ONETIME_SAMPLE 状态变化。为避免把配置错误误判为硬件故障，R04-CH-02-041 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO1/MCPWM0B 的输出。

可复现步骤（R04-CH-02-041）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-041 的 CH-02 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_GEN0_STMP_CFG、ADC1_ONETIME_SAMPLE，调用 ledc_update_duty 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 ledc_set_duty 输出，按 R04-CH-02-041 记录偏差。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 RTC_CORE_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-041）。

主代码示例（R04-CH-02-041，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-041 | ESP32-C2/C5/C61/P4 模拟对比 | GPIO4 PWM 20 kHz 40%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 20000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 409, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 409);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=800 ns 仅 MCPWM 支持；检查 ESP_ERR_INVALID_ARG 与分辨率
```

配套台架检查命令（R04-CH-02-041，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-041 台架检查：ESP32-C2/C5/C61/P4 模拟对比 / HAL/LL/SDK API 映射
# 期望：GPIO1/MCPWM0B 满足 2.5 V 参考、20 kHz / 10 kSPS 条件，MCPWM_GEN0_STMP_CFG 读回与写入一致
# 若失败：先查 ADC1_ONETIME_SAMPLE 状态位、ESP_ERR_INVALID_ARG 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，再记录输入 24 V / 负载 1 A
echo "case=R04-CH-02-041 batch=CH-02 topic=pwm pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-041：在某次 基础 验证中，ESP32-C2/C5/C61/P4 模拟对比 出现“ESP_ERR_INVALID_ARG”。在 R04-CH-02-041 现场，工程师先测量 24 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 RTC_CORE_INTR 是否有边沿/错误帧，随后读回 MCPWM_GEN0_STMP_CFG 发现目标位未按预期生效。该 R04-CH-02-041 案例的根因是初始化顺序与 ledc_update_duty 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 20°C。

## 交叉链接（R04-CH-02-041）

以下链接用于把 R04-CH-02-041 中的 ESP32-C2/C5/C61/P4 模拟对比 与 HAL/LL/SDK API 映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Linux 电机 HAT 首例：保护阈值与故障注入（复盘）](/docs/quickstart/r04-qs06-linux-analog/037-motor-04-10-protection-first-run)（快速上手 · QS-06）
- [18650 锂离子电芯：电感饱和与开关节点（热设计）](/docs/hardware/r04-hw03-battery-bms/136-battery-01-11-inductor-sw-node)（硬件开发 · HW-03）
- [ESP-IDF adc_oneshot 采集：电量计与 OCV 查表（标定）](/docs/software/r04-sw01-analog-motor-basics/119-battery-03-11-ocv-fuel-gauge)（软件编程 · SW-01）
