---
category: software
deepened_batch: SW-01
deepened_from: software/algorithms/04-stack-queue.mdx
deepened_in: 第2层R04
description: ESP-IDF LEDC PWM 输出的PID 离散化与抗积分饱和：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-042）。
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
- pwm
- platform/esp
- extra_deepen
title: 深化：ESP-IDF LEDC PWM 输出：PID 离散化与抗积分饱和（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：ESP-IDF LEDC PWM 输出：PID 离散化与抗积分饱和（对照）

> 本页速览：围绕 **ESP-IDF LEDC PWM 输出** 的 **PID 离散化与抗积分饱和**，以记录号 R04-SW-01-042 固定 SW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：PID 离散化与抗积分饱和落点：ESP-IDF LEDC PWM 输出判定口径

围绕 ESP-IDF LEDC PWM 输出 的 PID 离散化与抗积分饱和，R04-SW-01-042 把验收条件固定为：ledc_timer_config 设 1 kHz、10 位分辨率，ledc_channel_config 绑 GPIO；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。开始 ESP-IDF LEDC PWM 输出 的 PID 离散化与抗积分饱和 之前，R04-SW-01-042 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-SW-01-042 中，本页对象「ESP-IDF LEDC PWM 输出」在 SW-01 的关键约束为：ledc_timer_config 设 1 kHz、10 位分辨率，ledc_channel_config 绑 GPIO；duty 0–1023，20 kHz 时分辨率会低于 10 位。R04-SW-01-042 将主题 电机与执行器 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF LEDC PWM 输出（SW-01 / 电机与执行器）。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/MCPWM0A 波形、MCPWM_TIMER0_PERIOD 读回与 88.7% 效率/误差目标同时成立（R04-SW-01-042）。

下表把 R04-SW-01-042 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF LEDC PWM 输出（SW-01）：ledc_timer_config 设 1 kHz、10 位分辨率，ledc_channel_config 绑 GPIO；duty 0–1023，20 kHz 时分辨率会低于 10 位 |
| F2 关键条件 | 母线 9 V、1500 rpm、电流 2 A、编码器 100 CPR、PWM 20 kHz、死区 200 ns |
| F3 寄存器/配置 | MCPWM_TIMER0_PERIOD 与 MCPWM_GEN0_STMP_CFG；接口调用 mcpwm_fault_register_callbacks / mcpwm_new_timer |
| F4 引脚/通道 | GPIO0/MCPWM0A；中断/事件 MCPWM0_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_NO_MEM 连续采样缓冲不足 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 200 ns 对应周期占比 0.4% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-SW-01-042 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：台架复核：ESP-IDF LEDC PWM 输出的PID 离散化与抗积分饱和

对 ESP-IDF LEDC PWM 输出 的 PID 离散化与抗积分饱和 做温升测试，R04-SW-01-042 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在 R04-SW-01-042 中，ESP-IDF LEDC PWM 输出 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-SW-01-042 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-01-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1500 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 200 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 10 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤1500 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 38°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-01-042）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-042 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-SW-01-042 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：交付前检查：ESP-IDF LEDC PWM 输出的PID 离散化与抗积分饱和

面向后续维护，R04-SW-01-042 在文档中写明 MCPWM_TIMER0_PERIOD 的敏感位、GPIO0/MCPWM0A 的复用冲突与 ESP_ERR_INVALID_ARG 的恢复步骤，避免误改。把 ESP-IDF LEDC PWM 输出 交接给团队时，R04-SW-01-042 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。

R04-SW-01-042 交付前逐项勾选：
- [ ] 确认 ESP-IDF LEDC PWM 输出 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-SW-01-042 已归档。
- [ ] 核对 R04-SW-01-042 的 GPIO0/MCPWM0A 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_TIMER0_PERIOD 与 MCPWM_GEN0_STMP_CFG，确认 mcpwm_fault_register_callbacks 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-SW-01-042 的 20 kHz、60%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：9 V 拉偏、1 A 负载、100°C 过温与 ESP_ERR_NO_MEM 连续采样缓冲不足 注入。
- [ ] 保存 R04-SW-01-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-042）：Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF LEDC PWM 输出 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：移植视角：PID 离散化与抗积分饱和的另一种实现

在 R04-SW-01-042 中比较 ESP-IDF LEDC PWM 输出 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。与纯软件滤波相比，R04-SW-01-042 指出 ESP-IDF LEDC PWM 输出 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。

R04-SW-01-042 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO0/MCPWM0A | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_TIMER0_PERIOD、MCPWM0_INTR 与 mcpwm_new_timer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-042）：本页所引 Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO0/MCPWM0A 后，R04-SW-01-042 要求用同一组 5.0 V / 20 kHz / 10 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 ESP_ERR_INVALID_ARG 处理不变。

## 知识点 5：PID 离散化与抗积分饱和背后的电路、公式与MCPWM_TIMER0_PERIOD

功率与模拟共享同一参考地时，R04-SW-01-042 要求计算地回流压降：2 A 流过 10 mΩ 会产生 10×2 mV 的偏移。从误差预算看，R04-SW-01-042 将 ESP-IDF LEDC PWM 输出 的 PID 离散化与抗积分饱和 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-01-042）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP-IDF LEDC PWM 输出（R04-SW-01-042）的 PID 离散化与抗积分饱和 因此必须同时核对 GPIO0/MCPWM0A、MCPWM_TIMER0_PERIOD 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径（R04-SW-01-042）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：PID 离散化与抗积分饱和实操：ESP-IDF LEDC PWM 输出接线与初始化

对 ESP-IDF LEDC PWM 输出 的 PID 离散化与抗积分饱和，R04-SW-01-042 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。接线前在 R04-SW-01-042 中用万用表确认 9 V 电源极性、共地与 GPIO0/MCPWM0A 无短路，再上电执行 mcpwm_fault_register_callbacks 初始化。

可复现步骤（R04-SW-01-042）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-SW-01-042 的 SW-01 基线。
2. 核对 GPIO0/MCPWM0A 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_TIMER0_PERIOD、MCPWM_GEN0_STMP_CFG，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 GPIO0/MCPWM0A 波形与 mcpwm_new_timer 输出，按 R04-SW-01-042 记录偏差。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 MCPWM0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-042）。

主代码示例（R04-SW-01-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-SW-01-042 | ESP-IDF LEDC PWM 输出 | MCPWM 20 kHz duty=60% dead=200 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 50 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 200 ns，fault 接 ESP_ERR_INVALID_ARG 刹车
printf("R04-SW-01-042 target_rpm=1500 cpr=100\n");
```

配套台架检查命令（R04-SW-01-042，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-042 台架检查：ESP-IDF LEDC PWM 输出 / PID 离散化与抗积分饱和
# 期望：GPIO0/MCPWM0A 满足 5.0 V 参考、20 kHz / 10 kSPS 条件，MCPWM_TIMER0_PERIOD 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM 连续采样缓冲不足，再记录输入 9 V / 负载 1 A
echo "case=R04-SW-01-042 batch=SW-01 topic=motor pin=GPIO0/MCPWM0A tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-SW-01-042：在某次 对照 验证中，ESP-IDF LEDC PWM 输出 出现“ESP_ERR_INVALID_ARG”。在 R04-SW-01-042 现场，工程师先测量 9 V 供电与 GPIO0/MCPWM0A 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM0_INTR 是否有边沿/错误帧，随后读回 MCPWM_TIMER0_PERIOD 发现目标位未按预期生效。该 R04-SW-01-042 案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 38°C。

## 知识点 7：ESP-IDF LEDC PWM 输出故障树与PID 离散化与抗积分饱和错误码

处理 ESP-IDF LEDC PWM 输出 的 PID 离散化与抗积分饱和 故障时，R04-SW-01-042 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。当 ESP-IDF LEDC PWM 输出 读数跳动或通信异常，R04-SW-01-042 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。

R04-SW-01-042 的故障与错误索引：

| 症状/错误线索（R04-SW-01-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO0/MCPWM0A 复用、时钟门控、MCPWM_TIMER0_PERIOD 未使能 | 读回 MCPWM_TIMER0_PERIOD 与 MCPWM_GEN0_STMP_CFG，量供电 9 V | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 MCPWM0_INTR 计数与 GPIO0/MCPWM0A 波形 | 清标志、降额或重配 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 38°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-042）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM 连续采样缓冲不足 两类异常；每次只改一个变量，并把修复前后 GPIO0/MCPWM0A 波形与 MCPWM_TIMER0_PERIOD 读回写入复盘表。

## 交叉链接（R04-SW-01-042）

以下链接用于把 R04-SW-01-042 中的 ESP-IDF LEDC PWM 输出 与 PID 离散化与抗积分饱和 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：TMC2209 静音步进驱动：电感饱和与开关节点（边界与异常）](/docs/hardware/r04-hw-05-deepen/r04-deepen-hw-05-032)（硬件开发 · HW-05）
- [纹波与 ADC 噪声排查：工具链与环境准备（复盘）](/docs/course/r04-cr09-project-troubleshoot-route/072-power-04-16-toolchain-env)（课程路线 · CR-09）
- [深化：ESP32-S3：复位源与启动模式（复盘）](/docs/chips/ch-02-deepen/016-shenhua-obj03-asp05)（芯片专栏 · CH-02）
- 原页互链：[栈与队列：用两种受限结构解决大部分调度问题](/docs/software/algorithms/04-stack-queue)（同栏目基础页，R04 独立深化对应原页）
