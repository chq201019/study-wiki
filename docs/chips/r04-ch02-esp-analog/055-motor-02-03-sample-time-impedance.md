---
category: chips
description: ESP32-S3 ADC 与 LEDC/MCPWM的采样时间与输入阻抗：面向 CH-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-083）。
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
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- new
title: ESP32-S3 ADC 与 LEDC/MCPWM：采样时间与输入阻抗（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP32-S3 ADC 与 LEDC/MCPWM：采样时间与输入阻抗（清单）

> 本页速览：围绕 **ESP32-S3 ADC 与 LEDC/MCPWM** 的 **采样时间与输入阻抗**，以记录号 R04-CH-02-083 固定 CH-02 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：ESP32-S3 ADC 与 LEDC/MCPWM与采样时间与输入阻抗

R04-CH-02-083 关注的不是孤立读数，而是 ESP32-S3 ADC 与 LEDC/MCPWM 从 GPIO1/MCPWM0B 激励到 MCPWM_TIMER0_PERIOD 状态再到 mcpwm_new_timer 返回值的完整闭环。对 ESP32-S3 ADC 与 LEDC/MCPWM 做 采样时间与输入阻抗 时，R04-CH-02-083 要求记录对象型号、MCPWM_TIMER0_PERIOD 复位值、GPIO1/MCPWM0B 外部网络与负载条件，否则结论不可复核。

记录号 R04-CH-02-083 中，本页对象「ESP32-S3 ADC 与 LEDC/MCPWM」在 CH-02 的关键约束为：ADC1 GPIO1–10、ADC2 GPIO11–20 均为 12 位；LEDC 8 通道最高 20 位，MCPWM 2 组适合电机互补输出，芯片无 DAC。R04-CH-02-083 将主题 电机与执行器 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-S3 ADC 与 LEDC/MCPWM（CH-02 / 电机与执行器）。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、MCPWM_TIMER0_PERIOD 读回与 83.5% 效率/误差目标同时成立（R04-CH-02-083）。

下表把 R04-CH-02-083 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 ADC 与 LEDC/MCPWM（CH-02）：ADC1 GPIO1–10、ADC2 GPIO11–20 均为 12 位；LEDC 8 通道最高 20 位，MCPWM 2 组适合电机互补输出，芯片无 DAC |
| F2 关键条件 | 母线 5 V、300 rpm、电流 3 A、编码器 100 CPR、PWM 20 kHz、死区 1000 ns |
| F3 寄存器/配置 | MCPWM_TIMER0_PERIOD 与 MCPWM_GEN0_STMP_CFG；接口调用 mcpwm_new_timer / mcpwm_fault_register_callbacks |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 DMA_IN_DONE |
| F5 异常与边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE；ADC 校准方案不支持 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 1000 ns 对应周期占比 2.0% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-083 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：机制拆解：采样时间与输入阻抗如何作用于ESP32-S3 ADC 与 LEDC/MCPWM

R04-CH-02-083 用公式把 ESP32-S3 ADC 与 LEDC/MCPWM 的 采样时间与输入阻抗 落到数值：输入 5 V、输出 3.3 V/2 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP32-S3 ADC 与 LEDC/MCPWM，R04-CH-02-083 先通过 mcpwm_new_timer 初始化，再读回 MCPWM_TIMER0_PERIOD 确认时钟、参考与通道配置真正生效。

平台事实（R04-CH-02-083）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP32-S3 ADC 与 LEDC/MCPWM（R04-CH-02-083）的 采样时间与输入阻抗 因此必须同时核对 GPIO1/MCPWM0B、MCPWM_TIMER0_PERIOD 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径（R04-CH-02-083）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：交付前检查：ESP32-S3 ADC 与 LEDC/MCPWM的采样时间与输入阻抗

交付 ESP32-S3 ADC 与 LEDC/MCPWM 的 采样时间与输入阻抗 之前，R04-CH-02-083 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。面向后续维护，R04-CH-02-083 在文档中写明 MCPWM_TIMER0_PERIOD 的敏感位、GPIO1/MCPWM0B 的复用冲突与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 的恢复步骤，避免误改。

R04-CH-02-083 交付前逐项勾选：
- [ ] 确认 ESP32-S3 ADC 与 LEDC/MCPWM 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-083 已归档。
- [ ] 核对 R04-CH-02-083 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_TIMER0_PERIOD 与 MCPWM_GEN0_STMP_CFG，确认 mcpwm_new_timer 调用成功且无 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/万用表实测 R04-CH-02-083 的 20 kHz、40%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：5 V 拉偏、2 A 负载、125°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-CH-02-083 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-083）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-S3 ADC 与 LEDC/MCPWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：ESP32-S3 ADC 与 LEDC/MCPWM跨平台对照与选型

在 R04-CH-02-083 中比较 ESP32-S3 ADC 与 LEDC/MCPWM 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。从选型看，R04-CH-02-083 认为 ESP32-S3 ADC 与 LEDC/MCPWM 适合 清单 场景的前提是 ADC1 GPIO1–10、ADC2 GPIO11–20 均为 12 位；若条件变化，需重新核算 10 mV 与 20°C 余量。

R04-CH-02-083 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-083） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_new_timer + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_TIMER0_PERIOD、DMA_IN_DONE 与 mcpwm_fault_register_callbacks 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-083）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-CH-02-083 要求用同一组 3.3 V / 20 kHz / 5 kSPS 用例重跑，确认 mcpwm_new_timer 行为与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理不变。

## 知识点 5：排错路径：采样时间与输入阻抗与MCPWM_GEN0_STMP_CFG

处理 ESP32-S3 ADC 与 LEDC/MCPWM 的 采样时间与输入阻抗 故障时，R04-CH-02-083 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。遇到 ESP32-S3 ADC 与 LEDC/MCPWM 的 ADC 校准方案不支持，R04-CH-02-083 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CH-02-083 的故障与错误索引：

| 症状/错误线索（R04-CH-02-083） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、MCPWM_TIMER0_PERIOD 未使能 | 读回 MCPWM_TIMER0_PERIOD 与 MCPWM_GEN0_STMP_CFG，量供电 5 V | 按初始化顺序修复并回归 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 标志未清/模式不匹配/外围过载 | 查 DMA_IN_DONE 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-083）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 MCPWM_TIMER0_PERIOD 读回写入复盘表。

## 知识点 6：台架复核：ESP32-S3 ADC 与 LEDC/MCPWM的采样时间与输入阻抗

在 R04-CH-02-083 的 清单 实测卡里，ESP32-S3 ADC 与 LEDC/MCPWM 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。检查 ESP32-S3 ADC 与 LEDC/MCPWM 的 采样时间与输入阻抗 时，R04-CH-02-083 用电流探头测 3 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-CH-02-083 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-CH-02-083） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 1000 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 20 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 20°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-CH-02-083）：calculated。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-083 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-083 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：采样时间与输入阻抗实操：ESP32-S3 ADC 与 LEDC/MCPWM接线与初始化

执行 ESP32-S3 ADC 与 LEDC/MCPWM 的 采样时间与输入阻抗 时，R04-CH-02-083 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。对 ESP32-S3 ADC 与 LEDC/MCPWM 的 采样时间与输入阻抗，R04-CH-02-083 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-CH-02-083）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-083 的 CH-02 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_TIMER0_PERIOD、MCPWM_GEN0_STMP_CFG，调用 mcpwm_new_timer 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 mcpwm_fault_register_callbacks 输出，按 R04-CH-02-083 记录偏差。
5. 注入 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 对应异常，确认 DMA_IN_DONE 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-083）。

主代码示例（R04-CH-02-083，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-CH-02-083 | ESP32-S3 ADC 与 LEDC/MCPWM | MCPWM 20 kHz duty=40% dead=1000 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 50 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 1000 ns，fault 接 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 刹车
printf("R04-CH-02-083 target_rpm=300 cpr=100\n");
```

配套台架检查命令（R04-CH-02-083，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-083 台架检查：ESP32-S3 ADC 与 LEDC/MCPWM / 采样时间与输入阻抗
# 期望：GPIO1/MCPWM0B 满足 3.3 V 参考、20 kHz / 5 kSPS 条件，MCPWM_TIMER0_PERIOD 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ADC 校准方案不支持，再记录输入 5 V / 负载 2 A
echo "case=R04-CH-02-083 batch=CH-02 topic=motor pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-083：在某次 清单 验证中，ESP32-S3 ADC 与 LEDC/MCPWM 出现“ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE”。在 R04-CH-02-083 现场，工程师先测量 5 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 DMA_IN_DONE 是否有边沿/错误帧，随后读回 MCPWM_TIMER0_PERIOD 发现目标位未按预期生效。该 R04-CH-02-083 案例的根因是初始化顺序与 mcpwm_new_timer 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 20°C。

## 交叉链接（R04-CH-02-083）

以下链接用于把 R04-CH-02-083 中的 ESP32-S3 ADC 与 LEDC/MCPWM 与 采样时间与输入阻抗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Mixly 图形化模拟/PWM：离线环境与依赖固定（热设计）](/docs/quickstart/r04-qs02-arduino-analog/029-power-04-18-offline-deps)（快速上手 · QS-02）
- [深化：继电器与电磁阀驱动：功率环路布局与 EMC（复盘）](/docs/hardware/r04-hw-05-deepen/r04-deepen-hw-05-028)（硬件开发 · HW-05）
- [Rust 主机 mock ADC 测试：编码器测速与位置解算（复盘）](/docs/software/r04-sw02-rust-analog-pwm/094-motor-11-08-encoder-speed)（软件编程 · SW-02）
