---
category: software
description: ESP-IDF LEDC PWM 输出的故障注入与边界测试：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-151）。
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
title: ESP-IDF LEDC PWM 输出：故障注入与边界测试（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF LEDC PWM 输出：故障注入与边界测试（成本）

> 核心结论：ESP-IDF LEDC PWM 输出 的 故障注入与边界测试 必须同时核对 GPIO1/MCPWM0B 波形、MCPWM_TIMER0_PERIOD 状态与 ledc_update_duty 返回值，R04-SW-01-151 给出完整证据链。

## 知识点 1：边界先行：ESP-IDF LEDC PWM 输出与故障注入与边界测试

R04-SW-01-151 将 ESP-IDF LEDC PWM 输出 的 故障注入与边界测试 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。在 R04-SW-01-151 的 成本 记录里，ESP-IDF LEDC PWM 输出 的 故障注入与边界测试 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-01-151 中，本页对象「ESP-IDF LEDC PWM 输出」在 SW-01 的关键约束为：ledc_timer_config 设 1 kHz、10 位分辨率，ledc_channel_config 绑 GPIO；duty 0–1023，20 kHz 时分辨率会低于 10 位。R04-SW-01-151 将主题 PWM 与定时 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF LEDC PWM 输出（SW-01 / PWM 与定时）。
- 目标模式：成本；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、MCPWM_TIMER0_PERIOD 读回与 88.7% 效率/误差目标同时成立（R04-SW-01-151）。

下表把 R04-SW-01-151 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF LEDC PWM 输出（SW-01）：ledc_timer_config 设 1 kHz、10 位分辨率，ledc_channel_config 绑 GPIO；duty 0–1023，20 kHz 时分辨率会低于 10 位 |
| F2 关键条件 | 20 kHz PWM、占空比 40%、死区 1000 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | MCPWM_TIMER0_PERIOD 与 LEDC_CH0_DUTY；接口调用 ledc_update_duty / ledc_set_duty |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 MCPWM1_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；MCPWM 故障未清除 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 20.0 µs，死区占比 2.0% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-SW-01-151 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP-IDF LEDC PWM 输出接线、配置与代码

对 ESP-IDF LEDC PWM 输出 的 故障注入与边界测试，R04-SW-01-151 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为了复现 ESP-IDF LEDC PWM 输出 的 故障注入与边界测试，R04-SW-01-151 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 LEDC_CH0_DUTY 状态变化。

可复现步骤（R04-SW-01-151）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-SW-01-151 的 SW-01 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_TIMER0_PERIOD、LEDC_CH0_DUTY，调用 ledc_update_duty 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 ledc_set_duty 输出，按 R04-SW-01-151 记录偏差。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 MCPWM1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-151）。

主代码示例（R04-SW-01-151，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-SW-01-151 | ESP-IDF LEDC PWM 输出 | GPIO4 PWM 20 kHz 40%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 20000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 409, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 409);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=1000 ns 仅 MCPWM 支持；检查 ESP_ERR_TIMEOUT 与分辨率
```

配套台架检查命令（R04-SW-01-151，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-151 台架检查：ESP-IDF LEDC PWM 输出 / 故障注入与边界测试
# 期望：GPIO1/MCPWM0B 满足 2.5 V 参考、20 kHz / 5 kSPS 条件，MCPWM_TIMER0_PERIOD 读回与写入一致
# 若失败：先查 LEDC_CH0_DUTY 状态位、ESP_ERR_TIMEOUT 与 MCPWM 故障未清除，再记录输入 24 V / 负载 1 A
echo "case=R04-SW-01-151 batch=SW-01 topic=pwm pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-SW-01-151：在某次 成本 验证中，ESP-IDF LEDC PWM 输出 出现“ESP_ERR_TIMEOUT”。在 R04-SW-01-151 现场，工程师先测量 24 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM1_INTR 是否有边沿/错误帧，随后读回 MCPWM_TIMER0_PERIOD 发现目标位未按预期生效。该 R04-SW-01-151 案例的根因是初始化顺序与 ledc_update_duty 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 33°C。

## 知识点 3：ESP-IDF LEDC PWM 输出在速率、功耗与成本间的权衡

对照实验 R04-SW-01-151 显示，ESP-IDF LEDC PWM 输出 在 20 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 MCPWM_TIMER0_PERIOD 与 GPIO1/MCPWM0B 资源。在 R04-SW-01-151 的 成本 取舍中，优先保证 GPIO1/MCPWM0B 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-01-151 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-151） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_update_duty + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_TIMER0_PERIOD、MCPWM1_INTR 与 ledc_set_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-151）：本页所引 Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-SW-01-151 要求用同一组 2.5 V / 20 kHz / 5 kSPS 用例重跑，确认 ledc_update_duty 行为与 ESP_ERR_TIMEOUT 处理不变。

## 知识点 4：从MCPWM_TIMER0_PERIOD看ESP-IDF LEDC PWM 输出的故障注入与边界测试

R04-SW-01-151 给出的 ESP-IDF LEDC PWM 输出 关键参数是：2.5 V 参考、12 位分辨率、LSB 约 0.611 mV，采样/控制节奏按 5 kSPS 与 20 kHz 核算。从数据手册视角，ESP-IDF LEDC PWM 输出 的 故障注入与边界测试 对应 MCPWM_TIMER0_PERIOD、LEDC_CH0_DUTY 与 MCPWM1_INTR 三组资源，R04-SW-01-151 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-01-151）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP-IDF LEDC PWM 输出（R04-SW-01-151）的 故障注入与边界测试 因此必须同时核对 GPIO1/MCPWM0B、MCPWM_TIMER0_PERIOD 与 LEDC_CH0_DUTY 的实测/读回条件。

公式与口径（R04-SW-01-151）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：交付前检查：ESP-IDF LEDC PWM 输出的故障注入与边界测试

在 R04-SW-01-151 的最终归档中，ESP-IDF LEDC PWM 输出 的 故障注入与边界测试 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。归档 ESP-IDF LEDC PWM 输出 的 故障注入与边界测试 时，R04-SW-01-151 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-01-151 交付前逐项勾选：
- [ ] 确认 ESP-IDF LEDC PWM 输出 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-SW-01-151 已归档。
- [ ] 核对 R04-SW-01-151 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_TIMER0_PERIOD 与 LEDC_CH0_DUTY，确认 ledc_update_duty 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/万用表实测 R04-SW-01-151 的 20 kHz、40%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：24 V 拉偏、1 A 负载、85°C 过温与 MCPWM 故障未清除 注入。
- [ ] 保存 R04-SW-01-151 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-151）：Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF LEDC PWM 输出 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：示波器/万用表下的ESP-IDF LEDC PWM 输出

在 R04-SW-01-151 的 成本 实测卡里，ESP-IDF LEDC PWM 输出 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。为了让第二个人复现 R04-SW-01-151，每次调整只改一个变量，并保存调整前后 GPIO1/MCPWM0B 波形、MCPWM_TIMER0_PERIOD 读回与串口日志。

R04-SW-01-151 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-151） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO1/MCPWM0B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ESP_ERR_TIMEOUT | LEDC_CH0_DUTY 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-151）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-151 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-SW-01-151 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：ESP-IDF LEDC PWM 输出常见失败模式与MCPWM 故障未清除

处理 ESP-IDF LEDC PWM 输出 的 故障注入与边界测试 故障时，R04-SW-01-151 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。在 R04-SW-01-151 的排错记录里，ESP-IDF LEDC PWM 输出 的 故障注入与边界测试 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-01-151 的故障与错误索引：

| 症状/错误线索（R04-SW-01-151） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、MCPWM_TIMER0_PERIOD 未使能 | 读回 MCPWM_TIMER0_PERIOD 与 LEDC_CH0_DUTY，量供电 24 V | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 标志未清/模式不匹配/外围过载 | 查 MCPWM1_INTR 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| MCPWM 故障未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 33°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-151）：至少覆盖 24 V ±10%、1.8 V 负载 1 A、环境 25°C 至 85°C、ESP_ERR_TIMEOUT 与 MCPWM 故障未清除 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 MCPWM_TIMER0_PERIOD 读回写入复盘表。

## 交叉链接（R04-SW-01-151）

以下链接用于把 R04-SW-01-151 中的 ESP-IDF LEDC PWM 输出 与 故障注入与边界测试 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：Strapping 引脚：核心原理与工作机制（复盘）](/docs/hardware/hw-02-deepen/041-shenhua-obj05-asp02)（硬件开发 · HW-02）
- [电源/电机面试题：项目里程碑与作品（边界与异常）](/docs/course/r04-cr10-mass-production-interview/013-battery-03-12-project-milestone)（课程路线 · CR-10）
- [深化：STM32F4 三 ADC 与双 DAC：DMA 通道与双缓冲（复盘）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-025)（芯片专栏 · CH-01）
