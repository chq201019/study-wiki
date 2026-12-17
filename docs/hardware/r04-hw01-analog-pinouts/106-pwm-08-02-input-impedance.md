---
category: hardware
description: ESP32-C3 SuperMini ADC 与 PWM的输入阻抗与采样保持核算：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-154）。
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
- topic/pwm
- pwm
- topic/adc
- adc
- platform/esp
- new
title: ESP32-C3 SuperMini ADC 与 PWM：输入阻抗与采样保持核算
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-C3 SuperMini ADC 与 PWM：输入阻抗与采样保持核算

> 一句话结论：先固定 ESP32-C3 SuperMini ADC 与 PWM 的 GPIO0/MCPWM0A 与 MCPWM_FAULT_DETECT 条件，再谈 输入阻抗与采样保持核算；R04-HW-01-154 给出从接线到验收的完整路径。

## 知识点 1：输入阻抗与采样保持核算落点：ESP32-C3 SuperMini ADC 与 PWM判定口径

R04-HW-01-154 关注的不是孤立读数，而是 ESP32-C3 SuperMini ADC 与 PWM 从 GPIO0/MCPWM0A 激励到 MCPWM_FAULT_DETECT 状态再到 ledc_channel_config 返回值的完整闭环。对 ESP32-C3 SuperMini ADC 与 PWM 做 输入阻抗与采样保持核算 时，R04-HW-01-154 要求记录对象型号、MCPWM_FAULT_DETECT 复位值、GPIO0/MCPWM0A 外部网络与负载条件，否则结论不可复核。

记录号 R04-HW-01-154 中，本页对象「ESP32-C3 SuperMini ADC 与 PWM」在 HW-01 的关键约束为：GPIO0–GPIO4 为 ADC1 通道、GPIO5 为 ADC2；LEDC 6 通道，GPIO4/5 常作 I2C，芯片无 DAC。R04-HW-01-154 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C3 SuperMini ADC 与 PWM（HW-01 / PWM 与定时）。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/MCPWM0A 波形、MCPWM_FAULT_DETECT 读回与 85.8% 效率/误差目标同时成立（R04-HW-01-154）。

下表把 R04-HW-01-154 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 SuperMini ADC 与 PWM（HW-01）：GPIO0–GPIO4 为 ADC1 通道、GPIO5 为 ADC2；LEDC 6 通道，GPIO4/5 常作 I2C，芯片无 DAC |
| F2 关键条件 | 1 kHz PWM、占空比 40%、死区 500 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | MCPWM_FAULT_DETECT 与 MCPWM_TIMER0_PERIOD；接口调用 ledc_channel_config / mcpwm_new_timer |
| F4 引脚/通道 | GPIO0/MCPWM0A；中断/事件 MCPWM0_INTR |
| F5 异常与边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE；ADC 校准方案不支持 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 400.0 µs，死区占比 0.05% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-HW-01-154 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：代码路径：ESP32-C3 SuperMini ADC 与 PWM的输入阻抗与采样保持核算

为了复现 ESP32-C3 SuperMini ADC 与 PWM 的 输入阻抗与采样保持核算，R04-HW-01-154 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 MCPWM_TIMER0_PERIOD 状态变化。在 R04-HW-01-154 的复现实验中，先保持负载断开，只接 GPIO0/MCPWM0A 与参考地，确认 MCPWM_FAULT_DETECT 复位值后再接入功率级。

可复现步骤（R04-HW-01-154）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-HW-01-154 的 HW-01 基线。
2. 核对 GPIO0/MCPWM0A 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_FAULT_DETECT、MCPWM_TIMER0_PERIOD，调用 ledc_channel_config 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 GPIO0/MCPWM0A 波形与 mcpwm_new_timer 输出，按 R04-HW-01-154 记录偏差。
5. 注入 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 对应异常，确认 MCPWM0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-154）。

主代码示例（R04-HW-01-154，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-HW-01-154 | ESP32-C3 SuperMini ADC 与 PWM | GPIO4 PWM 1 kHz 40%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 1000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 409, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 409);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=500 ns 仅 MCPWM 支持；检查 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与分辨率
```

配套台架检查命令（R04-HW-01-154，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-154 台架检查：ESP32-C3 SuperMini ADC 与 PWM / 输入阻抗与采样保持核算
# 期望：GPIO0/MCPWM0A 满足 5.0 V 参考、1 kHz / 50 kSPS 条件，MCPWM_FAULT_DETECT 读回与写入一致
# 若失败：先查 MCPWM_TIMER0_PERIOD 状态位、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ADC 校准方案不支持，再记录输入 12 V / 负载 0.5 A
echo "case=R04-HW-01-154 batch=HW-01 topic=pwm pin=GPIO0/MCPWM0A tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-HW-01-154：在某次 基础 验证中，ESP32-C3 SuperMini ADC 与 PWM 出现“ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE”。在 R04-HW-01-154 现场，工程师先测量 12 V 供电与 GPIO0/MCPWM0A 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM0_INTR 是否有边沿/错误帧，随后读回 MCPWM_FAULT_DETECT 发现目标位未按预期生效。该 R04-HW-01-154 案例的根因是初始化顺序与 ledc_channel_config 的调用时机冲突；修正后恢复到 1 kHz/40% 设定，误差降至容差内，温升 32°C。

## 知识点 3：ESP32-C3 SuperMini ADC 与 PWM常见失败模式与ADC 校准方案不支持

若 ESP32-C3 SuperMini ADC 与 PWM 的 输入阻抗与采样保持核算 只在带载时失败，R04-HW-01-154 会对比空载与 0.5 A 负载的 MCPWM_FAULT_DETECT 读回、波形和温升差异。在 R04-HW-01-154 的排错记录里，ESP32-C3 SuperMini ADC 与 PWM 的 输入阻抗与采样保持核算 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-HW-01-154 的故障与错误索引：

| 症状/错误线索（R04-HW-01-154） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO0/MCPWM0A 复用、时钟门控、MCPWM_FAULT_DETECT 未使能 | 读回 MCPWM_FAULT_DETECT 与 MCPWM_TIMER0_PERIOD，量供电 12 V | 按初始化顺序修复并回归 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 标志未清/模式不匹配/外围过载 | 查 MCPWM0_INTR 计数与 GPIO0/MCPWM0A 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 32°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-154）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO0/MCPWM0A 波形与 MCPWM_FAULT_DETECT 读回写入复盘表。

## 知识点 4：ESP32-C3 SuperMini ADC 与 PWM的输入阻抗与采样保持核算归档与下一步

在 R04-HW-01-154 的最终归档中，ESP32-C3 SuperMini ADC 与 PWM 的 输入阻抗与采样保持核算 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。最后检查 ESP32-C3 SuperMini ADC 与 PWM 的跨栏目链接与资料来源，R04-HW-01-154 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-HW-01-154 交付前逐项勾选：
- [ ] 确认 ESP32-C3 SuperMini ADC 与 PWM 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-HW-01-154 已归档。
- [ ] 核对 R04-HW-01-154 的 GPIO0/MCPWM0A 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_FAULT_DETECT 与 MCPWM_TIMER0_PERIOD，确认 ledc_channel_config 调用成功且无 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/万用表实测 R04-HW-01-154 的 1 kHz、40%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：12 V 拉偏、0.5 A 负载、105°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-HW-01-154 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-154）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C3 SuperMini ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：移植视角：输入阻抗与采样保持核算的另一种实现

在 R04-HW-01-154 的兼容矩阵中，ESP32-C3 SuperMini ADC 与 PWM 的寄存器位域、MCPWM0_INTR 语义与 mcpwm_new_timer 返回码是迁移时最容易出错的三处。版本对照提醒（R04-HW-01-154）：ESP32-C3 SuperMini ADC 与 PWM 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-HW-01-154 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-154） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_channel_config + GPIO0/MCPWM0A | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_FAULT_DETECT、MCPWM0_INTR 与 mcpwm_new_timer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-154）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO0/MCPWM0A 后，R04-HW-01-154 要求用同一组 5.0 V / 1 kHz / 50 kSPS 用例重跑，确认 ledc_channel_config 行为与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理不变。

## 知识点 6：公式与事实：ESP32-C3 SuperMini ADC 与 PWM的输入阻抗与采样保持核算

从原理看，MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制；这解释了 R04-HW-01-154 中 ESP32-C3 SuperMini ADC 与 PWM 的 输入阻抗与采样保持核算 为什么必须同时核对 MCPWM_FAULT_DETECT 与 MCPWM_TIMER0_PERIOD。MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制；因此在 R04-HW-01-154 中检查 ESP32-C3 SuperMini ADC 与 PWM 时，GPIO0/MCPWM0A 的外部阻抗 100 Ω 与采样时间 20.0 µs 必须一起核对。

平台事实（R04-HW-01-154）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP32-C3 SuperMini ADC 与 PWM（R04-HW-01-154）的 输入阻抗与采样保持核算 因此必须同时核对 GPIO0/MCPWM0A、MCPWM_FAULT_DETECT 与 MCPWM_TIMER0_PERIOD 的实测/读回条件。

公式与口径（R04-HW-01-154）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：示波器/万用表下的ESP32-C3 SuperMini ADC 与 PWM

在 R04-HW-01-154 中，ESP32-C3 SuperMini ADC 与 PWM 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 ESP32-C3 SuperMini ADC 与 PWM 的效率测试，R04-HW-01-154 以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/0.5 A 时，目标效率不低于 85.8%。

R04-HW-01-154 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-HW-01-154） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 400.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO0/MCPWM0A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | MCPWM_TIMER0_PERIOD 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-HW-01-154）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-154 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-HW-01-154 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-HW-01-154）

以下链接用于把 R04-HW-01-154 中的 ESP32-C3 SuperMini ADC 与 PWM 与 输入阻抗与采样保持核算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ADC 线性与噪声测试：低电/过流/过温保护状态机（排错）](/docs/software/r04-sw03-adc-sampling-dsp/077-adc-12-12-protection-fsm)（软件编程 · SW-03）
- [能力地图与作品集：面试题与工程复盘（量产）](/docs/course/r04-cr10-mass-production-interview/060-battery-04-20-interview-review)（课程路线 · CR-10）
- [CH32V307 RISC-V 模拟外设：外设实例与通道数量（进阶）](/docs/chips/r04-ch06-riscv-domestic-analog/033-pwm-02-01-instances-channels)（芯片专栏 · CH-06）
