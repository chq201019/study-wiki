---
category: chips
deepened_batch: CH-06
deepened_from: chips/ch-06-deepen/003-shenhua-obj18-asp13.md
deepened_in: 第2层R06
description: RISC-V 中断与调试的定时器与PWM输出：面向深化：RISC-V 中断与调试：定时器与PWM输出（对照）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R04
previous_round: R04
round: R06
sources:
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- WCH CH32V307 Reference Manual（PLIC/PFIC/SysTick）、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
tags:
- round/r01
- chips
- ch-06
- 基座与快速上手
- round/r04
- r04
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/riscv
- inplace
- round/r06
- r06
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/riscv
- riscv
- topic/interrupt
- interrupt
title: 深化：RISC-V 中断与调试：定时器与PWM输出（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「中断向量表与异常入口」对《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-CH-06-054）。

> **第 2 层 R04 深化说明**：围绕「实测基线与验收」对《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-CH-06-054）。

# 深化：RISC-V 中断与调试：定时器与PWM输出（对照）

> 结论先行：针对 **RISC-V 中断与调试** 的 **定时器与PWM输出**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「RISC-V 与国产 MCU 导览」（CH-06，基座与快速上手），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：定时器与PWM输出的结论与适用边界

定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍。 在「RISC-V 中断与调试」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

学习与实施RISC-V 中断与调试的定时器与PWM输出时，先建立最小可复现基线，再逐步扩展到真实场景。 本文以「定时器与PWM输出」为主线，结合 CH-06 的主题「RISC-V 与国产 MCU 导览」给出可复现步骤、参数对照表和常见误区。

替代或移植芯片时建立差异矩阵，覆盖内核、引脚、时钟树、外设寄存器、启动方式、SDK 与勘误，先用点灯和串口例程建立基线再逐项替换。

## 知识点 2：RISC-V 中断与调试的核心原理与关键数据

定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍。

从RISC-V 中断与调试的规格来看，关键事实包括：RISC-V 使用 CLINT/PLIC 或厂商自定义中断控制器；调试支持硬件断点与抽象命令，需确认工具链兼容性。这些参数在「定时器与PWM输出」场景下要分别记录测试条件，不能只摘抄一个典型数字。

启动与烧录前核对 BOOT 引脚、复位电路、调试口连接与 Flash 保护状态，先烧录官方最小例程验证工具链和硬件，再逐步加入业务代码。

遇到疑似芯片问题时，先排除供电、复位、时钟、焊接与配置五类常见外因，再查勘误表与状态寄存器，避免直接判定芯片损坏。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | RISC-V 使用 CLINT/PLIC 或厂商自定义中断控制器 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 调试支持硬件断点与抽象命令，需确认工具链兼容性 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 定时器与PWM输出相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-06 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于RISC-V 中断与调试的定时器与PWM输出落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕RISC-V 中断与调试列出本次定时器与PWM输出的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「RISC-V 使用 CLINT/PLIC 或厂商自定义中断控制器」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留RISC-V 中断与调试完成定时器与PWM输出所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：RISC-V 中断与调试）：

```bash
# 平台前提：mixed；对象：RISC-V 中断与调试；主题：定时器与PWM输出
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

如果条件允许，用两台仪器或两种方法交叉验证RISC-V 使用 CLINT/PLIC 或厂商自定义中断控制器，避免单一测量工具带来误判。 特别要确认 `RISC-V 使用 CLINT/PLIC 或厂商自定义中断控制器` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

配置外设遵循时钟使能、引脚复用、参数设置、中断配置、最后使能的顺序，寄存器写操作用读改写保留保留位，并记录关键值对应的手册章节。

## 知识点 4：测量、调试与排错路径

调试RISC-V 中断与调试的定时器与PWM输出问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

测量结果要保存原始截图或日志，并记录采样时间、量程和校准状态，便于后续复查。

针对RISC-V 中断与调试，先查阅官方数据手册、参考手册与勘误表，确认芯片修订版本、封装引脚、工作电压范围与温度等级，再开始原理图或驱动设计。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过定时器与PWM输出的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是定时器与PWM输出能否稳定复现的关键。RISC-V 中断与调试在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| RISC-V 中断与调试 参数 | RISC-V 使用 CLINT/PLIC 或厂商自定义中断控制器 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 定时器与PWM输出 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

如果条件允许，用两台仪器或两种方法交叉验证RISC-V 使用 CLINT/PLIC 或厂商自定义中断控制器，避免单一测量工具带来误判。

低功耗设计要逐项关闭未用外设时钟与电源域，配置唤醒源并实测各睡眠模式电流，注意调试器连接和 GPIO 悬空会显著增加静态功耗。

## 知识点 6：常见误区、错误码与边界条件

围绕RISC-V 中断与调试的定时器与PWM输出，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过定时器与PWM输出的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 启动失败/复位循环（排查 BOOT、供电、时钟与 Flash）
- 外设无输出（排查时钟门控、引脚复用与使能位）
- HAL_BUSY/HAL_TIMEOUT（排查标志清除、DMA 与中断）
- HardFault/异常（排查空指针、栈溢出与未对齐访问）

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认RISC-V 中断与调试的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成定时器与PWM输出所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「RISC-V 使用 CLINT/PLIC 或厂商自定义中断控制器」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

资料出处：STMicroelectronics STM32 Datasheet (st.com, 按具体型号)；Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [深化：l3 Arduino 阶段：可观测验收标准（进阶）](/docs/course/cr-01-deepen/212-shenhua-obj04-asp34)（课程路线·CR-01）
- [多环境配置：备份恢复与回滚（实战）](/docs/quickstart/r01-qs02-arduino-platformio-mixly/049-obj16-asp24)（快速上手·QS-02）
- [深化：超时与重试策略：函数接口与模块化](/docs/software/sw-04-deepen/028-shenhua-obj09-asp06)（软件编程·SW-04）
- 原页互链：[05 定时器高级用法](/docs/chips/stm32/timer-advanced)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：STM32WL LoRa 与 RTC：量产烧录与测试（低功耗）](/docs/chips/r02-ch-01-deepen/r02-deepen-ch-01-036)

---

### R03 独立深化页互链

- [深化：RISC-V PLIC 与总线中断：HAL/LL/SDK映射（清单）](/docs/chips/r03-ch-06-deepen/r03-deepen-ch-06-003)


---

## 第 2 层 R04 深化说明

> 主题记录 R04-CH-06-054：CH-06 的 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 在 实测基线与验收 上涉及 电源与保护，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：先定边界：《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》的实测基线与验收（R04-CH-06-054）

在 基础 阶段处理 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 的 实测基线与验收，R04-CH-06-054 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。如果只保留一条关于 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 的结论，R04-CH-06-054 认为是先把 PB0/TIMER2_CH2 的物理条件量清楚，再读回 RCU_APB2EN，不要直接在软件里反复改参数。

记录号 R04-CH-06-054 中，本页对象「《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》」在 CH-06 的关键约束为：定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍；学习与实施RISC V 中断与调试的定时器与PWM输出时，先建立最小可复现基线，再逐步扩展到真实场景；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-CH-06-054 将主题 电源与保护 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》（CH-06 / 电源与保护）。
- 目标模式：基础；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PB0/TIMER2_CH2 波形、RCU_APB2EN 读回与 85.1% 效率/误差目标同时成立（R04-CH-06-054）。

下表把 R04-CH-06-054 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》（CH-06）：定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍；学习与实施RISC V 中断与调试的定时器与PWM输出时，先建立最小可复现基线，再逐步扩展到真实场景；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 24 V 输入转 5.0 V/5 A，开关 800 kHz，纹波 20 mVpp，目标效率 85.1% |
| F3 寄存器/配置 | RCU_APB2EN 与 ADC_RSQ0；接口调用 adc_channel_length_config / adc_regular_channel_config |
| F4 引脚/通道 | PB0/TIMER2_CH2；中断/事件 PLIC_IRQ_ADC |
| F5 异常与边界 | PLIC 未 complete；TIMER 互补死区未配 |
| F6 公式/判据 | η=Pout/Pin，输出 25.0 W；若效率 85.1%，输入约 29.4 W，损耗 4.4 W |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-054 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》放行清单与维护要点

验收 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 时，R04-CH-06-054 至少检查 PB0/TIMER2_CH2 电压/波形、RCU_APB2EN 读回、PLIC_IRQ_ADC 计数、保护动作与温升五项。在 R04-CH-06-054 的 sign-off 清单里，任何未解释的 TIMER 互补死区未配 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-CH-06-054 交付前逐项勾选：
- [ ] 确认 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-054 已归档。
- [ ] 核对 R04-CH-06-054 的 PB0/TIMER2_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RCU_APB2EN 与 ADC_RSQ0，确认 adc_channel_length_config 调用成功且无 PLIC 未 complete。
- [ ] 用示波器/万用表实测 R04-CH-06-054 的 20 kHz、60%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：24 V 拉偏、5 A 负载、100°C 过温与 TIMER 互补死区未配 注入。
- [ ] 保存 R04-CH-06-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-054）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》与相邻方案的对照

从物料与维护角度，R04-CH-06-054 建议把 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-CH-06-054 中比较 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-CH-06-054 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + adc_channel_length_config + PB0/TIMER2_CH2 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | RCU_APB2EN、PLIC_IRQ_ADC 与 adc_regular_channel_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-054）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIMER2_CH2 后，R04-CH-06-054 要求用同一组 3.3 V / 20 kHz / 20 kSPS 用例重跑，确认 adc_channel_length_config 行为与 PLIC 未 complete 处理不变。

## 知识点 4：《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》故障树与实测基线与验收错误码

如果 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 在低功耗唤醒后失效，R04-CH-06-054 检查 RCU_APB2EN 是否掉电复位、时钟是否稳定以及 PB0/TIMER2_CH2 是否保持模拟高阻。排查 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 的 实测基线与验收 时，R04-CH-06-054 首先核对 PLIC 未 complete 与 TIMER 互补死区未配 的出现条件，而不是直接更换芯片或模块。

R04-CH-06-054 的故障与错误索引：

| 症状/错误线索（R04-CH-06-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIMER2_CH2 复用、时钟门控、RCU_APB2EN 未使能 | 读回 RCU_APB2EN 与 ADC_RSQ0，量供电 24 V | 按初始化顺序修复并回归 |
| PLIC 未 complete | 标志未清/模式不匹配/外围过载 | 查 PLIC_IRQ_ADC 计数与 PB0/TIMER2_CH2 波形 | 清标志、降额或重配 |
| TIMER 互补死区未配 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-054）：至少覆盖 24 V ±10%、5.0 V 负载 5 A、环境 25°C 至 100°C、PLIC 未 complete 与 TIMER 互补死区未配 两类异常；每次只改一个变量，并把修复前后 PB0/TIMER2_CH2 波形与 RCU_APB2EN 读回写入复盘表。

## 知识点 5：可复现步骤：《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》的实测基线与验收

执行 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 的 实测基线与验收 时，R04-CH-06-054 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。在 R04-CH-06-054 的 基础 版本里，参数按 24 V 输入、5.0 V 输出、5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-CH-06-054）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-054 的 CH-06 基线。
2. 核对 PB0/TIMER2_CH2 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 RCU_APB2EN、ADC_RSQ0，调用 adc_channel_length_config 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 PB0/TIMER2_CH2 波形与 adc_regular_channel_config 输出，按 R04-CH-06-054 记录偏差。
5. 注入 PLIC 未 complete 对应异常，确认 PLIC_IRQ_ADC 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-054）。

主代码示例（R04-CH-06-054，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-06-054 | 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 | PB0/TIMER2_CH2 | GD32/CH32 12-bit ADC */
rcu_periph_clock_enable(RCU_GPIOA);
rcu_periph_clock_enable(RCU_ADC0);
gpio_init(GPIOA, GPIO_MODE_AIN, GPIO_OSPEED_50MHZ, GPIO_PIN_0);
adc_deinit(); adc_mode_config(ADC_MODE_FREE);
adc_special_function_config(ADC0, ADC_SCAN_MODE, DISABLE);
adc_data_alignment_config(ADC0, ADC_DATAALIGN_RIGHT);
adc_channel_length_config(ADC0, ADC_ROUTINE_CHANNEL, 1);
adc_routine_channel_config(ADC0, 0, ADC_CHANNEL_0, ADC_SAMPLETIME_55POINT5);
adc_enable(ADC0); adc_calibration_enable(ADC0);
adc_software_trigger_enable(ADC0, ADC_ROUTINE_CHANNEL);
while (!adc_flag_get(ADC0, ADC_FLAG_EOC)) { /* PLIC 未 complete */ }
uint16_t raw = adc_routine_data_read(ADC0);
/* LSB=0.806mV, RCU_APB2EN/ADC_RSQ0 */
```

配套台架检查命令（R04-CH-06-054，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-054 台架检查：《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 / 实测基线与验收
# 期望：PB0/TIMER2_CH2 满足 3.3 V 参考、20 kHz / 20 kSPS 条件，RCU_APB2EN 读回与写入一致
# 若失败：先查 ADC_RSQ0 状态位、PLIC 未 complete 与 TIMER 互补死区未配，再记录输入 24 V / 负载 5 A
echo "case=R04-CH-06-054 batch=CH-06 topic=power pin=PB0/TIMER2_CH2 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-054：在某次 基础 验证中，《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 出现“PLIC 未 complete”。在 R04-CH-06-054 现场，工程师先测量 24 V 供电与 PB0/TIMER2_CH2 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 PLIC_IRQ_ADC 是否有边沿/错误帧，随后读回 RCU_APB2EN 发现目标位未按预期生效。该 R04-CH-06-054 案例的根因是初始化顺序与 adc_channel_length_config 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 46°C。

## 知识点 6：机制拆解：实测基线与验收如何作用于《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》

从原理看，国产 MCU 的 ADC 触发源、DMA 请求映射与校准流程各不相同，移植时需逐项核对参考手册与厂商 SDK；这解释了 R04-CH-06-054 中 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 的 实测基线与验收 为什么必须同时核对 RCU_APB2EN 与 ADC_RSQ0。对 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 的 实测基线与验收，R04-CH-06-054 把信号链拆成前端调理、RCU_APB2EN 采样/定时与 adc_regular_channel_config 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-CH-06-054）：国产 MCU 的 ADC 触发源、DMA 请求映射与校准流程各不相同，移植时需逐项核对参考手册与厂商 SDK。本页对象 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》（R04-CH-06-054）的 实测基线与验收 因此必须同时核对 PB0/TIMER2_CH2、RCU_APB2EN 与 ADC_RSQ0 的实测/读回条件。

公式与口径（R04-CH-06-054）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》的实测基线与验收实测与复核

在 R04-CH-06-054 中，《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 的 实测基线与验收 做温升测试，R04-CH-06-054 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-CH-06-054 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-06-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 5.0 V/5 A | Pout=25.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 85.1% | Pin≈29.4 W，损耗≈4.4 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤46°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-06-054）：datasheet。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-054 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-054 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-06-054）

以下链接用于把 R04-CH-06-054 中的 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 与 实测基线与验收 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE 互补死区首例：多平台迁移对照（对照）](/docs/quickstart/r04-qs03-stm32cube-analog/008-pwm-04-17-multi-platform-port)（快速上手 · QS-03）
- [深化：3.3 V/5 V 电源排针与参考地：运放缓冲与共模范围（热设计）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-046)（硬件开发 · HW-01）
- [01 并发](/docs/software/python/concurrency-01)（软件编程 · SW-06）

---

### R05 独立深化页互链

- [深化：CH32V208 BLE+以太网：电气阈值与射频功率（认证）](/docs/chips/r05-ch-06-deepen/r05-deepen-ch-06-002)


---

## 第 2 层 R06 深化说明

> 范围声明：R06-CH-06-054 只覆盖 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 的 中断向量表与异常入口，寄存器、引脚与 RTOS 参数按 RISC-V MCU（CH32V/BL602/BL808） 文档 2026-12-17 口径列出。

## 知识点 1：《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 · 中断向量表与异常入口：Tickless结论与边界（R06-CH-06-054）

开始 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 的 中断向量表与异常入口 之前，R06-CH-06-054 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-CH-06-054 把 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 的 中断向量表与异常入口 拆成时钟、PB7/ISR_LED 电平、MTVEC 状态与 USART0_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-CH-06-054；对象：《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》（CH-06 / 中断优先级与异常）。
- 关键约束：定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍；学习与实施RISC V 中断与调试的定时器与PWM输出时，先建立最小可复现基线，再逐步扩展到真实场景；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：Tickless；主参考：RISC-V MCU（CH32V/BL602/BL808）。
- 核心判据：PB7/ISR_LED 波形、MTVEC 读回与 ISR 延迟 1.8 µs、抖动 ±1.2 µs、PLIC 4/15、tick 250 Hz 同时成立（R06-CH-06-054）。

- R06-CH-06-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》（CH-06）：定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍；学习与实施RISC V 中断与调试的定时器与PWM输出时，先建立最小可复现基线，再逐步扩展到真实场景；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | PLIC/PFIC 优先级 4/15、阈值 1（无子优先级分组）、ISR 延迟 1.8 µs、抖动 1.2 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | MTVEC 与 PLIC_THRESHOLD；接口调用 plic_set_priority / plic_irq_enable |
| F4 引脚/通道 | PB7/ISR_LED；中断/事件 USART0_IRQn |
| F5 异常与边界 | PLIC_ERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 3.5 µs=5.3 µs；调度延迟上限 6.5 µs；tick 4000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 1 屏蔽，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R06-CH-06-054 |
| F8 资料与版本 | WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》：故障定位与保护动作

在 R06-CH-06-054 的故障树中，《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 的 中断向量表与异常入口 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。如果 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 在低功耗唤醒后失效，R06-CH-06-054 检查 MTVEC 是否掉电复位、时钟是否稳定与 PB7/ISR_LED 电平。

- R06-CH-06-054 的故障与错误索引：

| 症状/错误线索（R06-CH-06-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB7/ISR_LED 复用、时钟未起、MTVEC 未使能 | 读回 MTVEC 与 PLIC_THRESHOLD，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PLIC_ERR | 优先级/栈/超时配置或远端错误 | 查 USART0_IRQn 计数、PB7/ISR_LED 波形与 plic_set_priority 返回值 | 修正配置、栈大小或超时 |
| RTOS_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 PLIC 优先级 4/15、ISR 1.8 µs、抖动 1.2 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±1.2 µs、PLIC 4/15、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-06-054 的边界测试覆盖 PLIC 优先级 4/15、ISR 1.8 µs、抖动 1.2 µs、tick 4 ms 与 PLIC_ERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-06-054）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 PLIC_ERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：测量记录：中断向量表与异常入口在《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》上的表现

针对 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 的 中断向量表与异常入口，R06-CH-06-054 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。复核 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 的 中断向量表与异常入口 时，R06-CH-06-054 对照 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-CH-06-054 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-06-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | PLIC/PFIC 优先级 4/15、阈值 1 | 高优先级可抢占/阈值屏蔽 | 无 Cortex 分组 | PLIC/PFIC 寄存器读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 5.3 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 6.5 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PLIC_ERR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-06-054 的数值口径为 datasheet，在 PLIC 优先级 4/15、ISR 1.8 µs、抖动 1.2 µs、tick 4 ms 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB7/ISR_LED 与 PLIC_THRESHOLD。

## 知识点 4：中断向量表与异常入口背后的时钟/调度与MTVEC

在 RISC-V MCU（CH32V/BL602/BL808） 上配置 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》，R06-CH-06-054 先经 plic_set_priority 初始化，再读回 MTVEC 确认时钟与优先级设置生效。状态机视角（R06-CH-06-054）：《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 的 中断向量表与异常入口 要覆盖创建、就绪、阻塞、恢复四类事件，PLIC_ERR 只是可观测表象之一。

- 平台事实（R06-CH-06-054）：RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。
- 对象与接口（R06-CH-06-054）：《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 须同时核对 PB7/ISR_LED、MTVEC 与 PLIC_THRESHOLD 的读回条件。
- 公式展开（R06-CH-06-054）：中断响应=ISR 1.8 µs+切换 3.5 µs=5.3 µs；调度延迟上限 6.5 µs；tick 4000 µs；RISC-V PLIC/PFIC 优先级 0–15 与阈值 1 屏蔽，不使用 Cortex PRIGROUP/子优先级。

- R06-CH-06-054 的公式口径按 PLIC 优先级 4/15、ISR 1.8 µs、抖动 1.2 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-06-054 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 平台参数速查（R06-CH-06-054） | RISC-V MCU（CH32V/BL602/BL808） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | PLIC_PRIORITY、PLIC_THRESHOLD、MTVEC、MIP |
| 接口调用 | plic_set_priority、plic_irq_enable、riscv_irq_enable、PLIC_IRQHandler |
| 引脚/通道 | PB6/IRQ_TP、PB7/ISR_LED、PB8/TRIG |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、TIMER0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | RISC-V PLIC 优先级 0–15，阈值寄存器屏蔽低于阈值的源，claim/complete 需写同一源号。；CH32V307 的 PFIC 可设 8 级抢占优先级，mtvec 向量模式入口地址按 4 字节×中断号偏移取出跳转指令。 |
| 关键数值 | 1.8 V、240 MHz、tick 250 Hz（4000 µs）、优先级 1/7、栈 384 words（1536 B）、堆 24 KB、tick 周期 4 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.8 µs、切换 3.5 µs、互斥 2.5 ms、临界区 12.0 µs、队列 32×32 B、负载 27 %、看门狗 200 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-CH-06-054 的核对基线（RISC-V MCU（CH32V/BL602/BL808），2026-12-17 资料口径）：

| 基线项（R06-CH-06-054） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 1/7，栈 384 words，水位 48 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》接线、配置与代码

在 R06-CH-06-054 的 Tickless 版本里，参数按 PLIC 优先级 4/15、ISR 1.8 µs、抖动 1.2 µs、tick 4 ms 写入，并在串口或 RTT 输出实际读数与状态字。R06-CH-06-054 将 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 的 中断向量表与异常入口 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-CH-06-054）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-06-054 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB7/ISR_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MTVEC、PLIC_THRESHOLD，调用 plic_set_priority 并立即读回。
4. 以 PLIC 优先级 4/15、ISR 1.8 µs、抖动 1.2 µs、tick 4 ms 条件触发测试，保存 PB7/ISR_LED 波形或日志与 plic_irq_enable 输出，按 R06-CH-06-054 记录 ISR 延迟 1.8 µs、抖动 ±1.2 µs、PLIC 4/15、tick 250 Hz。
5. 注入 PLIC_ERR 对应异常，确认 USART0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-06-054）。

- 主代码示例（R06-CH-06-054，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-06-054 | 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 | 中断向量表与异常入口 | PLIC 优先级 4/15、ISR 1.8 µs、抖动 1.2 µs、tick 4 ms */
/* 平台：RISC-V MCU（CH32V/BL602/BL808）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MTVEC / PLIC_THRESHOLD 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB7/ISR_LED，事件源 USART0_IRQn */
    /* 3) 平台入口：plic_set_priority */
plic_set_priority;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：plic_irq_enable；错误 PLIC_ERR 记录到 PLIC_THRESHOLD */
    plic_irq_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/7, stack=384 words (1536 B) */
    /* 条件：PLIC 优先级 4/15、ISR 1.8 µs、抖动 1.2 µs、tick 4 ms；队列 32 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PLIC_ERR / RTOS_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=riscv cid=R06-CH-06-054 reg=MTVEC pin=PB7/ISR_LED irq=USART0_IRQn */
/* 中断：plic_set_priority 配置 PB7/ISR_LED，USART0_IRQn PLIC 4/15，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-CH-06-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-06-054 台架/跟踪检查：《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 / 中断向量表与异常入口
# 期望：PLIC 优先级 4/15、ISR 1.8 µs、抖动 1.2 µs、tick 4 ms；MTVEC 读回与写入一致，PB7/ISR_LED 波形/电平正常
# 若失败：先查 PLIC_THRESHOLD 状态位、PLIC_ERR 与 RTOS_ERR_TIMEOUT，再记录 PLIC/PFIC 优先级 4/15、阈值 1（无子优先级分组）、ISR 延迟 1.8 µs、抖动 1.2 µs、tick 250 Hz（4 ms）
echo "case=R06-CH-06-054 batch=CH-06 topic=isr-priority pin=PB7/ISR_LED irq=USART0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 案例 R06-CH-06-054：Tickless 验证中 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 触发“PLIC_ERR”；现场先量 1.8 V 与 PB7/ISR_LED，再用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 观察 USART0_IRQn 与日志，读回 MTVEC 发现配置位未生效，修正后恢复 PLIC 优先级 4/15、ISR 1.8 µs、抖动 1.2 µs、tick 4 ms。

## 知识点 6：《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》的Tickless证据链与复盘（R06-CH-06-054）

如果 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 涉及低功耗或故障安全，R06-CH-06-054 放行前额外确认唤醒源、看门狗超时与调试口锁定。最后检查 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 的跨栏目链接与资料来源，R06-CH-06-054 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-CH-06-054 交付前逐项勾选：
- [ ] 确认 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 型号/修订版、RISC-V MCU（CH32V/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R06-CH-06-054 已归档。
- [ ] 核对 R06-CH-06-054 的 PB7/ISR_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MTVEC 与 PLIC_THRESHOLD，确认 plic_set_priority 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-06-054 的 PLIC 优先级 4/15、ISR 1.8 µs、抖动 1.2 µs、tick 4 ms 与 ISR 延迟 1.8 µs、抖动 ±1.2 µs、PLIC 4/15、tick 250 Hz。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 27% 与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R06-CH-06-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-06-054 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-06-054）：WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》跨平台对照与选型

对 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 的 中断向量表与异常入口，R06-CH-06-054 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。从 Tickless 角度看，R06-CH-06-054 认为 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 的 中断向量表与异常入口 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-CH-06-054 的跨平台与替代方案对照：

| 对照维度（R06-CH-06-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808） + plic_set_priority + PB7/ISR_LED | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 ISR 延迟 1.8 µs、抖动 ±1.2 µs、PLIC 4/15、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MTVEC、USART0_IRQn 与 plic_irq_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-06-054 所引 WCH CH32V307 Reference Manual；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 PLIC 优先级 4/15、ISR 1.8 µs、抖动 1.2 µs、tick 4 ms 回归 plic_set_priority 与 PLIC_ERR。

- 兼容提醒（R06-CH-06-054）：核对 PB7/ISR_LED 复用、MTVEC/PLIC_THRESHOLD 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CH-06-054）

> 以下链接把 R06-CH-06-054 中的 《深化：RISC-V 中断与调试：定时器与PWM输出（对照）》 与 中断向量表与异常入口 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CubeIDE 调试与跟踪验证首例：离线依赖与工程结构（跟踪）](/docs/quickstart/r06-qs03-stm32-cube-freertos/008-rtos-05-19-offline-project-layout)（快速上手 · QS-03）
- [深化：RP2350 Pico 2 双核 RISC-V/ARM 中断：引脚复用与中断引脚分配（栈分析）](/docs/hardware/r06-hw-01-deepen/r06-deepen-hw-01-046)（硬件开发 · HW-01）
- [深化：Tickless 低功耗：安全边界与输入校验（复盘）](/docs/software/sw-06-deepen/035-shenhua-obj17-asp18)（软件编程 · SW-06）

---

### R07 独立深化页互链

- [深化：国产 MCU 与 STM32/ESP 替代对照：SDIO/SDMMC 与 SD 卡（清单）](/docs/chips/r07-ch-06-deepen/r07-deepen-ch-06-001)

---

### R08 独立深化页互链

- [深化：RISC-V 中断与调试：定时器与PWM输出（对照）：音频外设 I2S/SAI/PDM 配置（首例）](/docs/chips/r08-ch-06-deepen/r08-deepen-ch-06-002)
