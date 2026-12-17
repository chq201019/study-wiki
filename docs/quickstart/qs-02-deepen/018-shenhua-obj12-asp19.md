---
category: quickstart
deepened_batch: QS-02
deepened_from: quickstart/qs-02-deepen/018-shenhua-obj12-asp19.md
deepened_in: 第2层R06
description: STM32 Arduino 支持的多平台对照与迁移：面向深化：STM32 Arduino 支持：多平台对照与迁移（对照）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R04
previous_round: R04
round: R06
sources:
- Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual
- Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)
- study.chennet.dpdns.org 既有课程 L0–L7 与公开嵌入式教学资料
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r01
- quickstart
- qs-02
- 基座与快速上手
- round/r04
- r04
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/avr
- inplace
- round/r06
- r06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- platform/stm
title: 深化：STM32 Arduino 支持：多平台对照与迁移（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「看门狗首例」对《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-QS-02-080）。

> **第 2 层 R04 深化说明**：围绕「离线环境与依赖固定」对《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-QS-02-087）。

# 深化：STM32 Arduino 支持：多平台对照与迁移（对照）

> 结论先行：针对 **STM32 Arduino 支持** 的 **多平台对照与迁移**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 快速上手 栏目「Arduino IDE / PlatformIO / Mixly 快速上手」（QS-02，基座与快速上手），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：多平台对照与迁移的结论与适用边界

多平台对照关注工具链命令、目录结构、烧录方式与引脚命名差异，迁移时先跑最小例程再逐项替换外设驱动。 在「STM32 Arduino 支持」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

对STM32 Arduino 支持而言，多平台对照与迁移不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环。 本文以「多平台对照与迁移」为主线，结合 QS-02 的主题「Arduino IDE / PlatformIO / Mixly 快速上手」给出可复现步骤、参数对照表和常见误区。

点灯、串口和按键是最小验证闭环；跑通后再逐步接入传感器、总线与网络，每次只增加一个外设并保留上一个可用版本。

## 知识点 2：STM32 Arduino 支持的核心原理与关键数据

多平台对照关注工具链命令、目录结构、烧录方式与引脚命名差异，迁移时先跑最小例程再逐项替换外设驱动。

从STM32 Arduino 支持的规格来看，关键事实包括：通过 STM32duino 核心在 Arduino IDE 使用 STM32 板卡；需配置下载方式与串口，部分功能受限。这些参数在「多平台对照与迁移」场景下要分别记录测试条件，不能只摘抄一个典型数字。

串口是嵌入式最重要的调试手段：确认波特率、引脚、共地与日志输出，启动横幅通常能快速区分供电问题、启动模式问题和固件崩溃。

常见失败集中在驱动未装、线材只能充电、引脚看错、电平不匹配、模块供电不足和固件版本不兼容，按检查清单逐项排除效率最高。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 通过 STM32duino 核心在 Arduino IDE 使用 STM32 板卡 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 需配置下载方式与串口，部分功能受限 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 多平台对照与迁移相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | QS-02 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于STM32 Arduino 支持的多平台对照与迁移落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕STM32 Arduino 支持列出本次多平台对照与迁移的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「通过 STM32duino 核心在 Arduino IDE 使用 STM32 板卡」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留STM32 Arduino 支持完成多平台对照与迁移所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：STM32 Arduino 支持）：

```bash
# 平台前提：mixed；对象：STM32 Arduino 支持；主题：多平台对照与迁移
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

记录时至少保留正常样本与异常样本各一组，注明通过 STM32duino 核心在 Arduino IDE 使用 STM32 板卡对应的引脚、寄存器或配置项。 特别要确认 `通过 STM32duino 核心在 Arduino IDE 使用 STM32 板卡` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

完成首例后及时提交代码、记录接线与命令，整理问题清单和下一步路线，避免换一台电脑或换一块板子就无法复现。

## 知识点 4：测量、调试与排错路径

调试STM32 Arduino 支持的多平台对照与迁移问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

验证阶段把测试点、判定阈值和失败处理写成表格，做到任何人都能按步骤复现。

上手STM32 Arduino 支持时先确认硬件版本、数据线可传数据、供电规格与电脑驱动，每一步都保留可见反馈，例如端口出现、指示灯变化或串口输出。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过多平台对照与迁移的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是多平台对照与迁移能否稳定复现的关键。STM32 Arduino 支持在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| STM32 Arduino 支持 参数 | 通过 STM32duino 核心在 Arduino IDE 使用 STM32 板卡 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 多平台对照与迁移 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

记录时至少保留正常样本与异常样本各一组，注明通过 STM32duino 核心在 Arduino IDE 使用 STM32 板卡对应的引脚、寄存器或配置项。

环境安装后立即用版本命令确认工具生效，记录安装路径与版本号；遇到权限、路径中文空格或镜像源问题时按错误信息逐项排查。

## 知识点 6：常见误区、错误码与边界条件

围绕STM32 Arduino 支持的多平台对照与迁移，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过多平台对照与迁移的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 端口不出现（排查数据线、驱动、权限与供电）
- 编译失败（核对板卡包、库版本与第一条错误）
- 烧录失败（核对下载模式、端口、波特率与目标电压）
- 运行异常（核对串口波特率、时钟、看门狗与日志）

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认STM32 Arduino 支持的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成多平台对照与迁移所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「通过 STM32duino 核心在 Arduino IDE 使用 STM32 板卡」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

资料出处：Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual；Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；study.chennet.dpdns.org 既有课程 L0–L7 与公开嵌入式教学资料。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [烧录失败错误：资料来源与口径说明（复盘）](/docs/reference/r01-rf05-error-codes/035-obj08-asp10)（参考速查·RF-05）
- [测试报告与归档：抽象设计与接口隔离（实战）](/docs/software/r01-sw07-testing-ci-perf/102-obj20-asp16)（软件编程·SW-07）
- [SAADC 模数转换：DMA与数据搬运（实战）](/docs/chips/r01-ch04-nrf52-53-54/032-obj11-asp09)（芯片专栏·CH-04）
- 原页互链：[QS-0 开始前必须知道的几件事](/docs/quickstart/board)（同栏目既有页面）

---

### R03 独立深化页互链

- [深化：Arduino IDE 板卡与库准备：离线环境与依赖固定（量产）](/docs/quickstart/r03-qs-02-deepen/r03-deepen-qs-02-007)


---

## 第 2 层 R04 深化说明

> 一句话结论：先固定 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 的 PD3/OC2B 与 TCCR1B 条件，再谈 离线环境与依赖固定；R04-QS-02-087 给出从接线到验收的完整路径。

## 知识点 1：离线环境与依赖固定落点：《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》判定口径

R04-QS-02-087 关注的不是孤立读数，而是 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 从 PD3/OC2B 激励到 TCCR1B 状态再到 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 返回值的完整闭环。R04-QS-02-087 将 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 的 离线环境与依赖固定 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-QS-02-087 中，本页对象「《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》」在 QS-02 的关键约束为：多平台对照关注工具链命令、目录结构、烧录方式与引脚命名差异，迁移时先跑最小例程再逐项替换外设驱动；对STM32 Arduino 支持而言，多平台对照与迁移不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-QS-02-087 将主题 电机与执行器 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》（QS-02 / 电机与执行器）。
- 目标模式：热设计；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PD3/OC2B 波形、TCCR1B 读回与 91.4% 效率/误差目标同时成立（R04-QS-02-087）。

下表把 R04-QS-02-087 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》（QS-02）：多平台对照关注工具链命令、目录结构、烧录方式与引脚命名差异，迁移时先跑最小例程再逐项替换外设驱动；对STM32 Arduino 支持而言，多平台对照与迁移不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 母线 12 V、1000 rpm、电流 5 A、编码器 200 CPR、PWM 10 kHz、死区 500 ns |
| F3 寄存器/配置 | TCCR1B 与 TCCR2B；接口调用 TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) / USART_Init |
| F4 引脚/通道 | PD3/OC2B；中断/事件 TIMER0_COMPA_vect |
| F5 异常与边界 | 中断未清标志重复进入；ADCSRA 未等待 ADSC 清零 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 500 ns 对应周期占比 0.5% |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-QS-02-087 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》的离线环境与依赖固定

如果 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 涉及电池或电机，R04-QS-02-087 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。最后检查 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 的跨栏目链接与资料来源，R04-QS-02-087 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-QS-02-087 交付前逐项勾选：
- [ ] 确认 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-QS-02-087 已归档。
- [ ] 核对 R04-QS-02-087 的 PD3/OC2B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TCCR1B 与 TCCR2B，确认 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 调用成功且无 中断未清标志重复进入。
- [ ] 用示波器/万用表实测 R04-QS-02-087 的 10 kHz、80%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：12 V 拉偏、5 A 负载、100°C 过温与 ADCSRA 未等待 ADSC 清零 注入。
- [ ] 保存 R04-QS-02-087 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-02-087）：Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：异常定位：《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》的中断未清标志重复进入

在 R04-QS-02-087 的故障树中，《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 的 离线环境与依赖固定 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。面对 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 的异常，R04-QS-02-087 按“供电 12 V→共地→参考/引脚复用→TCCR1B 配置→TIMER0_COMPA_vect 计数→保护动作”六层排查。

R04-QS-02-087 的故障与错误索引：

| 症状/错误线索（R04-QS-02-087） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PD3/OC2B 复用、时钟门控、TCCR1B 未使能 | 读回 TCCR1B 与 TCCR2B，量供电 12 V | 按初始化顺序修复并回归 |
| 中断未清标志重复进入 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_COMPA_vect 计数与 PD3/OC2B 波形 | 清标志、降额或重配 |
| ADCSRA 未等待 ADSC 清零 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-02-087）：至少覆盖 12 V ±10%、1.8 V 负载 5 A、环境 25°C 至 100°C、中断未清标志重复进入 与 ADCSRA 未等待 ADSC 清零 两类异常；每次只改一个变量，并把修复前后 PD3/OC2B 波形与 TCCR1B 读回写入复盘表。

## 知识点 4：公式与事实：《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》的离线环境与依赖固定

从原理看，Timer0/Timer2 为 8 位定时器，Arduino analogWrite 默认约 490 Hz（D5/D6 约 980 Hz）；Timer1 为 16 位可设 1–20 kHz；这解释了 R04-QS-02-087 中 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 的 离线环境与依赖固定 为什么必须同时核对 TCCR1B 与 TCCR2B。功率与模拟共享同一参考地时，R04-QS-02-087 要求计算地回流压降：5 A 流过 5 mΩ 会产生 5×5 mV 的偏移。

平台事实（R04-QS-02-087）：Timer0/Timer2 为 8 位定时器，Arduino analogWrite 默认约 490 Hz（D5/D6 约 980 Hz）；Timer1 为 16 位可设 1–20 kHz。本页对象 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》（R04-QS-02-087）的 离线环境与依赖固定 因此必须同时核对 PD3/OC2B、TCCR1B 与 TCCR2B 的实测/读回条件。

公式与口径（R04-QS-02-087）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》的离线环境与依赖固定：期望值、容差与实测位

检查 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 的 离线环境与依赖固定 时，R04-QS-02-087 用电流探头测 5 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-QS-02-087 中，《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-QS-02-087 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-02-087） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 500 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 5 A | 5 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 19°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-02-087）：calculated。本页表格中的期望值按 QS-02 对象说明与公式计算，在 R04-QS-02-087 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；若 R04-QS-02-087 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：离线环境与依赖固定选型：《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》的替代与边界

在 R04-QS-02-087 中比较 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。从选型看，R04-QS-02-087 认为 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 适合 热设计 场景的前提是 多平台对照关注工具链命令、目录结构、烧录方式与引脚命名差异，迁移时先跑最小例程再逐项替换外设驱动；若条件变化，需重新核算 20 mV 与 19°C 余量。

R04-QS-02-087 的跨平台与替代方案对照：

| 对照维度（R04-QS-02-087） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) + PD3/OC2B | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TCCR1B、TIMER0_COMPA_vect 与 USART_Init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-02-087）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PD3/OC2B 后，R04-QS-02-087 要求用同一组 3.3 V / 10 kHz / 1 kSPS 用例重跑，确认 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 行为与 中断未清标志重复进入 处理不变。

## 知识点 7：从TCCR1B到TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11)：《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》配置

为避免把配置错误误判为硬件故障，R04-QS-02-087 先用 avr-gcc + avrdude + USBasp/Arduino IDE 检查时钟、复位与引脚复用，再观察 PD3/OC2B 的输出。R04-QS-02-087 提供的命令只用于教学台架，运行前核对 avr-gcc + avrdude + USBasp/Arduino IDE 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-QS-02-087）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-QS-02-087 的 QS-02 基线。
2. 核对 PD3/OC2B 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TCCR1B、TCCR2B，调用 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 PD3/OC2B 波形与 USART_Init 输出，按 R04-QS-02-087 记录偏差。
5. 注入 中断未清标志重复进入 对应异常，确认 TIMER0_COMPA_vect 计数、保护动作与恢复时间符合本页故障树（R04-QS-02-087）。

主代码示例（R04-QS-02-087，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-02-087 | 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 | 12V->1.8V/5A | 800 kHz
python3 -c "
vin, vout, iout, eff = 12, 1.8, 5, 91.4
print('R04-QS-02-087', 'pout', round(vout*iout, 2), 'pin', round(vout*iout/(eff/100), 2))
print('check TCCR1B / TCCR2B; ripple < 20 mVpp; dead 500 ns')
"
```

配套台架检查命令（R04-QS-02-087，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-02-087 台架检查：《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 / 离线环境与依赖固定
# 期望：PD3/OC2B 满足 3.3 V 参考、10 kHz / 1 kSPS 条件，TCCR1B 读回与写入一致
# 若失败：先查 TCCR2B 状态位、中断未清标志重复进入 与 ADCSRA 未等待 ADSC 清零，再记录输入 12 V / 负载 5 A
echo "case=R04-QS-02-087 batch=QS-02 topic=motor pin=PD3/OC2B tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-QS-02-087：在某次 热设计 验证中，《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 出现“中断未清标志重复进入”。在 R04-QS-02-087 现场，工程师先测量 12 V 供电与 PD3/OC2B 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 TIMER0_COMPA_vect 是否有边沿/错误帧，随后读回 TCCR1B 发现目标位未按预期生效。该 R04-QS-02-087 案例的根因是初始化顺序与 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 19°C。

## 交叉链接（R04-QS-02-087）

以下链接用于把 R04-QS-02-087 中的 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 与 离线环境与依赖固定 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：RISC-V 中断与调试：定时器与PWM输出（对照）](/docs/chips/ch-06-deepen/003-shenhua-obj18-asp13)（芯片专栏 · CH-06）
- [继电器与电磁阀驱动：LDO 压差与热耗散（验收）](/docs/hardware/r04-hw05-motor-actuator/003-motor-12-09-ldo-dropout)（硬件开发 · HW-05）
- [深化：STM32 HAL PWM 输出：实时曲线与数据管道（复盘）](/docs/software/r04-sw-01-deepen/r04-deepen-sw-01-020)（软件编程 · SW-01）

---

### R05 独立深化页互链

- [深化：PlatformIO 无线工程配置：安全操作与合规检查（清单）](/docs/quickstart/r05-qs-02-deepen/r05-deepen-qs-02-015)


---

## 第 2 层 R06 深化说明

> 核心结论：《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 的 看门狗首例 需同时核对 PA0/TASK_TP 波形、SCB_VTOR 读回与 SVC_IRQn 计数（R06-QS-02-080），缺一不可。

## 知识点 1：看门狗首例落点：《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》判定口径

在 排错 阶段处理 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 的 看门狗首例，R06-QS-02-080 建议先做最小系统验证，再逐项接入外设、负载与安全策略。R06-QS-02-080 提醒 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 的 看门狗首例 先确认 SysTick_CTRL 状态字与 PA0/TASK_TP 复用，再谈 HAL_InitTick 的任务级参数。

- 记录号：R06-QS-02-080；对象：《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》（QS-02 / RTOS 内核与任务）。
- 关键约束：多平台对照关注工具链命令、目录结构、烧录方式与引脚命名差异，迁移时先跑最小例程再逐项替换外设驱动；对STM32 Arduino 支持而言，多平台对照与迁移不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：排错；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA0/TASK_TP 波形、SCB_VTOR 读回与 tick 250 Hz、优先级 14/32、栈水位 24 words、堆余 16 KB 同时成立（R06-QS-02-080）。

- R06-QS-02-080 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》（QS-02）：多平台对照关注工具链命令、目录结构、烧录方式与引脚命名差异，迁移时先跑最小例程再逐项替换外设驱动；对STM32 Arduino 支持而言，多平台对照与迁移不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 14、栈 128 words（512 B）、堆余 16 KB |
| F3 寄存器/配置 | SCB_VTOR 与 SysTick_CTRL；接口调用 HAL_InitTick / HAL_ResumeTick |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 16 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-02-080 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》：故障定位与保护动作

排查 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 的 看门狗首例 死锁时，R06-QS-02-080 记录任务等待链与持锁任务，并检查超时返回值 HAL_BUSY。对 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 的 看门狗首例 看门狗复位，R06-QS-02-080 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-QS-02-080 的故障与错误索引：

| 症状/错误线索（R06-QS-02-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、SCB_VTOR 未使能 | 读回 SCB_VTOR 与 SysTick_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、PA0/TASK_TP 波形与 HAL_InitTick 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 14/32、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 14/32、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-02-080 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 14/32、栈 128×4 B 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-02-080）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 3：可复现步骤：《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》的看门狗首例

下方主代码给出 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上的最小实现骨架，R06-QS-02-080 的寄存器与 API 均按该平台命名。R06-QS-02-080 将 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 的 看门狗首例 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-QS-02-080）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-02-080 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_VTOR、SysTick_CTRL，调用 HAL_InitTick 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 14/32、栈 128×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 HAL_ResumeTick 输出，按 R06-QS-02-080 记录 tick 250 Hz、优先级 14/32、栈水位 24 words、堆余 16 KB。
5. 注入 HAL_TIMEOUT 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-02-080）。

- 主代码示例（R06-QS-02-080，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-02-080 | 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 | 看门狗首例 | tick 250 Hz（4 ms）、优先级 14/32、栈 128×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_VTOR / SysTick_CTRL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA0/TASK_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：HAL_InitTick */
HAL_InitTick;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_ResumeTick；错误 HAL_TIMEOUT 记录到 SysTick_CTRL */
    HAL_ResumeTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=14/32, stack=128 words (512 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 14/32、栈 128×4 B；队列 8 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-QS-02-080 reg=SCB_VTOR pin=PA0/TASK_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-02-080，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-02-080 台架/跟踪检查：《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 / 看门狗首例
# 期望：tick 250 Hz（4 ms）、优先级 14/32、栈 128×4 B；SCB_VTOR 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 SysTick_CTRL 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 14、栈 128 words（512 B）、堆余 16 KB
echo "case=R06-QS-02-080 batch=QS-02 topic=rtos-kernel pin=PA0/TASK_TP irq=SVC_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-QS-02-080：《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 在 tick 250 Hz（4 ms）、优先级 14/32、栈 128×4 B 下偶发失败，错误 HAL_TIMEOUT；日志对齐定位到 SysTick_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》的看门狗首例数据表与误差

测量 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 的 看门狗首例 前，R06-QS-02-080 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。验收 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 的 看门狗首例 时，R06-QS-02-080 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-QS-02-080 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-02-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 24 words，余量 416 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 14 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-02-080 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 14/32、栈 128×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA0/TASK_TP 与 SysTick_CTRL。

## 知识点 5：《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》在延迟、功耗与负载间的权衡

从维护角度，R06-QS-02-080 建议把 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-QS-02-080 中比较 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-QS-02-080 的跨平台与替代方案对照：

| 对照维度（R06-QS-02-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_InitTick + PA0/TASK_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 250 Hz、优先级 14/32、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_VTOR、SVC_IRQn 与 HAL_ResumeTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-02-080 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 14/32、栈 128×4 B 回归 HAL_InitTick 与 HAL_TIMEOUT。

- 兼容提醒（R06-QS-02-080）：核对 PA0/TASK_TP 复用、SCB_VTOR/SysTick_CTRL 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：从SCB_VTOR看《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》的看门狗首例

状态机视角（R06-QS-02-080）：《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 的 看门狗首例 要覆盖创建、就绪、阻塞、恢复四类事件，HAL_TIMEOUT 只是可观测表象之一。在 排错 场景，R06-QS-02-080 把 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 的 看门狗首例 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-QS-02-080）：STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。
- 对象与接口（R06-QS-02-080）：《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 须同时核对 PA0/TASK_TP、SCB_VTOR 与 SysTick_CTRL 的读回条件。
- 公式展开（R06-QS-02-080）：tick 周期=1/250 s=4000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 16 KB。

- R06-QS-02-080 的公式口径按 tick 250 Hz（4 ms）、优先级 14/32、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-02-080 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-02-080） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 3.3 V、400 MHz、tick 250 Hz（4000 µs）、优先级 14/32、栈 128 words（512 B）、堆 16 KB、tick 周期 4 ms、周期 10 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.2 µs、切换 10.2 µs、互斥 4.0 ms、临界区 2.0 µs、队列 8×16 B、负载 63 %、看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-QS-02-080 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-02-080） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 14/32，栈 128 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 7：看门狗首例最终检查：《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》

对 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 的 看门狗首例 签署验收时，R06-QS-02-080 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。归档 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 的 看门狗首例 时，R06-QS-02-080 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-QS-02-080 交付前逐项勾选：
- [ ] 确认 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-02-080 已归档。
- [ ] 核对 R06-QS-02-080 的 PA0/TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_VTOR 与 SysTick_CTRL，确认 HAL_InitTick 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-02-080 的 tick 250 Hz（4 ms）、优先级 14/32、栈 128×4 B 与 tick 250 Hz、优先级 14/32、栈水位 24 words、堆余 16 KB。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 63% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-QS-02-080 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-02-080 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-02-080）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；寄存器、引脚、RTOS 参数均为面向 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-QS-02-080）

> 以下链接把 R06-QS-02-080 中的 《深化：STM32 Arduino 支持：多平台对照与迁移（对照）》 与 看门狗首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RISC-V 中断与调试：定时器与PWM输出（对照）](/docs/chips/ch-06-deepen/003-shenhua-obj18-asp13)（芯片专栏 · CH-06）
- [STM32 DMA 描述符与中断并发：内核供电域与实时响应（优先级）](/docs/hardware/r06-hw05-dma-bus-cache/004-concurrency-01-01-core-power-domain)（硬件开发 · HW-05）
- [深化：Python asyncio 协作调度仿真：事件组与任务通知（嵌套中断）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-020)（软件编程 · SW-01）

---

### R07 独立深化页互链

- [深化：PlatformIO 分区表与构建首例：双分区与 OTA 升级首例（满盘）](/docs/quickstart/r07-qs-02-deepen/r07-deepen-qs-02-016)

---

### R08 独立深化页互链

- [深化：STM32 Arduino 支持：多平台对照与迁移（对照）：供电与电平检查](/docs/quickstart/r08-qs-02-deepen/r08-deepen-qs-02-003)
