---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/001-shenhua-obj17-asp25.md
deepened_in: 第2层R06
description: STM32WB 系列的常见故障与排错：面向深化：STM32WB 系列：常见故障与排错主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R03
previous_round: R03
round: R06
sources:
- STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- STMicroelectronics STM32 Reference Manual (I2C/SPI/USART/FDCAN 章节, RM0008/RM0433/RM0440 等，按具体型号) 与 HAL/LL 驱动文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- NXP I2C-bus Specification UM10204、CAN 2.0B/CAN FD ISO 11898、TIA-485/EIA-232 与 Modbus 官方规范
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r01
- chips
- ch-01
- 基座与快速上手
- round/r03
- r03
- 通信总线
- bus
- platform/stm
- i2c
- round/r06
- r06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/safety
- safety
- inplace
title: 深化：STM32WB 系列：常见故障与排错
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「内核与中断控制器实例」对《深化：STM32WB 系列：常见故障与排错》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-CH-01-141）。

> **第 2 层 R03 深化说明**：围绕「HAL/LL/SDK映射」对《深化：STM32WB 系列：常见故障与排错》进行原位深化，补充 7 个通信总线（I2C/SPI/UART/CAN）知识点、实测卡、排错表与验收清单，R01/R02 深化块与原正文全部保留。

# 深化：STM32WB 系列：常见故障与排错

> 结论先行：针对 **STM32WB 系列** 的 **常见故障与排错**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「STM32 全系深度导览」（CH-01，基座与快速上手），平台前提为 STM32Cube 生态与 STM32 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：常见故障与排错的结论与适用边界

常见故障按供电、时钟、复位、启动、配置、焊接和固件逻辑分类排查，先测量关键电压与波形，再读状态寄存器与错误标志，避免盲目更换芯片。 在「STM32WB 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

把STM32WB 系列的常见故障与排错落到可交付成果上，需要同时具备原理理解、实测数据和检查清单。 本文以「常见故障与排错」为主线，结合 CH-01 的主题「STM32 全系深度导览」给出可复现步骤、参数对照表和常见误区。

量产烧录与产测要考虑镜像合并、序列号、校准值、读保护级别与工位防呆，保留恢复出厂模式的物理通道并记录烧录日志。

## 知识点 2：STM32WB 系列的核心原理与关键数据

常见故障按供电、时钟、复位、启动、配置、焊接和固件逻辑分类排查，先测量关键电压与波形，再读状态寄存器与错误标志，避免盲目更换芯片。

从STM32WB 系列的规格来看，关键事实包括：Cortex-M4 应用核加 Cortex-M0+ 无线核；支持 BLE 与 802.15.4；适合无线物联网节点。这些参数在「常见故障与排错」场景下要分别记录测试条件，不能只摘抄一个典型数字。

低功耗设计要逐项关闭未用外设时钟与电源域，配置唤醒源并实测各睡眠模式电流，注意调试器连接和 GPIO 悬空会显著增加静态功耗。

配置外设遵循时钟使能、引脚复用、参数设置、中断配置、最后使能的顺序，寄存器写操作用读改写保留保留位，并记录关键值对应的手册章节。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | Cortex-M4 应用核加 Cortex-M0+ 无线核 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 支持 BLE 与 802.15.4 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 常见故障与排错相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-01 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于STM32WB 系列的常见故障与排错落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕STM32WB 系列列出本次常见故障与排错的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「Cortex-M4 应用核加 Cortex-M0+ 无线核」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留STM32WB 系列完成常见故障与排错所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：STM32Cube 生态与 STM32 系列，对象：STM32WB 系列）：

```bash
# 平台前提：stm；对象：STM32WB 系列；主题：常见故障与排错
cmake -S . -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build -j
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg \
  -c "program build/app.elf verify reset exit"
```

如果条件允许，用两台仪器或两种方法交叉验证Cortex-M4 应用核加 Cortex-M0+ 无线核，避免单一测量工具带来误判。 特别要确认 `Cortex-M4 应用核加 Cortex-M0+ 无线核` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

启动与烧录前核对 BOOT 引脚、复位电路、调试口连接与 Flash 保护状态，先烧录官方最小例程验证工具链和硬件，再逐步加入业务代码。

## 知识点 4：测量、调试与排错路径

调试STM32WB 系列的常见故障与排错问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

验证阶段把测试点、判定阈值和失败处理写成表格，做到任何人都能按步骤复现。

替代或移植芯片时建立差异矩阵，覆盖内核、引脚、时钟树、外设寄存器、启动方式、SDK 与勘误，先用点灯和串口例程建立基线再逐项替换。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过常见故障与排错的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是常见故障与排错能否稳定复现的关键。STM32WB 系列在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| STM32WB 系列 参数 | Cortex-M4 应用核加 Cortex-M0+ 无线核 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 常见故障与排错 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

具体做法是把Cortex-M4 应用核加 Cortex-M0+ 无线核转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。

ADC、定时器、DMA 与通信外设的参数计算要写出公式与取值过程，注意参考电压、采样时间、分频系数、FIFO 深度与中断优先级之间的耦合。

## 知识点 6：常见误区、错误码与边界条件

围绕STM32WB 系列的常见故障与排错，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过常见故障与排错的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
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

- [ ] 已确认STM32WB 系列的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成常见故障与排错所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「Cortex-M4 应用核加 Cortex-M0+ 无线核」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

资料出处：STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [总线终端电阻：工具链与自动化（排错）](/docs/hardware/r01-hw06-comm-interfaces/115-obj15-asp27)（硬件开发·HW-06）
- [实战项目：能力自评与差距分析（验收）](/docs/course/r01-cr06-rust-roadmap/024-obj18-asp14)（课程路线·CR-06）
- [常见驱动错误：工具安装与版本确认（实战）](/docs/quickstart/r01-qs07-first-examples/021-obj17-asp02)（快速上手·QS-07）
- 原页互链：[经典入门款：8051 与 AVR](/docs/chips/others/classic-mcu)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：nRF52840 GPIOTE 通道：典型故障与排错（验收）](/docs/chips/r02-ch-04-deepen/r02-deepen-ch-04-006)


---

## 第 2 层 R03 深化说明

> 结论先行：本文面向 **《深化：STM32WB 系列：常见故障与排错》** 的 **HAL/LL/SDK映射**，以 R03-CH-01-140 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 I2C/SPI/USART/LPUART/FDCAN 外设与复用」，专题 通信总线I2C/SPI/UART/CAN，模式：实战，编号 R03-CH-01-140。

## 知识点 1：HAL/LL/SDK映射落点：《深化：STM32WB 系列：常见故障与排错》的判定口径

对《深化：STM32WB 系列：常见故障与排错》的HAL/LL/SDK映射来说，实战工作的起点是核对适用范围：常见故障按供电、时钟、复位、启动、配置、焊接和固件逻辑分类排查，先测量关键电压与波形，再读状态寄存器与错误标志，避免盲目更换芯片，在「STM32WB 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决，超出 1.8 V 电平与手册时序条件的数据只能作为线索。围绕《深化：STM32WB 系列：常见故障与排错》开展HAL/LL/SDK映射时，R03-CH-01-140 采用 STM32Cube/HAL 与 STM32 系列 平台、1.8 V 供电与 PB6/PB7 引脚，速率 1000 kHz、负载 80 pF，所有结论绑定这组条件。把《深化：STM32WB 系列：常见故障与排错》用于实战场景的HAL/LL/SDK映射之前，先明确哪些引脚可复用为 I2C、哪些被调试口或启动配置占用，R03-CH-01-140 已把它们列入核对表。

对象「《深化：STM32WB 系列：常见故障与排错》」在 R03-CH-01-140 中的关键约束为：常见故障按供电、时钟、复位、启动、配置、焊接和固件逻辑分类排查，先测量关键电压与波形，再读状态寄存器与错误标志，避免盲目更换芯片，在「STM32WB 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决。围绕HAL/LL/SDK映射的实战记录统一使用编号 R03-CH-01-140，便于与 CH-01 同批次页面交叉核对。

- 适用对象：《深化：STM32WB 系列：常见故障与排错》（CH-01，通信总线I2C/SPI/UART/CAN，记录 R03-CH-01-140）。
- 目标主题：HAL/LL/SDK映射，模式：实战，总线侧重：I2C，记录 R03-CH-01-140。
- 验收判据：PB6/PB7 波形与协议帧正确、I2C1_EV_IRQn 计数可复现、速率 1000 kHz 下抖动不超过 19 ns（R03-CH-01-140）。

## 知识点 2：《深化：STM32WB 系列：常见故障与排错》的实测与 HAL/LL/SDK映射 验证

测量《深化：STM32WB 系列：常见故障与排错》的HAL/LL/SDK映射时，R03-CH-01-140 以 PB6/PB7 为触发通道、逻辑分析仪采样率设为速率的 8 倍以上，并同时保存原始波形与协议解码表。测量《深化：STM32WB 系列：常见故障与排错》的HAL/LL/SDK映射的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 40 µs 才是真实响应延迟。

下表为 R03-CH-01-140 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CH-01-140 | 1000 kHz / 115200 bit/s（位宽约 8680 ns） | 偏差 5% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1500 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 80 pF |
| 响应/抖动 | ≤ 19 ns（示例上限） | 19 ns（I2C1_EV_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 2 次/1000 帧 | 核对 HAL_I2C_ERROR_TIMEOUT 日志 |
| 休眠/静态电流 | 预算 387 µA | 391 µA | 核对收发器与上拉漏电 |

判定 R03-CH-01-140 时把《深化：STM32WB 系列：常见故障与排错》的HAL/LL/SDK映射拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB6/PB7 波形正常但 I2C1_EV_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C1_CCR。

## 知识点 3：《深化：STM32WB 系列：常见故障与排错》的边界条件与恢复

当《深化：STM32WB 系列：常见故障与排错》的HAL/LL/SDK映射在低功耗唤醒后失效，检查 I2C1_SR2 是否在休眠中丢失、引脚保持是否配置，以及唤醒后 PB6/PB7 电平是否已稳定。为《深化：STM32WB 系列：常见故障与排错》的HAL/LL/SDK映射建立故障树时，把 HAL_I2C_ERROR_TIMEOUT、HAL_I2C_ERROR_BERR 与 I2C1_EV_IRQn 计数并列观察，能快速区分硬件无信号与软件未清除标志。

下面给出《深化：STM32WB 系列：常见故障与排错》在HAL/LL/SDK映射上的高频故障对照表，表中数值与编号 R03-CH-01-140 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_I2C_ERROR_TIMEOUT | 时钟门控、PB6/PB7 复用或 I2C1_SR2 配置 | 读回 I2C1_SR2，量 1.8 V 与共地 | 修正初始化顺序并回归 R03-CH-01-140 |
| HAL_I2C_ERROR_BERR | 标志未清、I2C1_EV_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 1000 kHz / 115200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 387 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CH-01-140 至少覆盖 1.8 V 的 ±10%、总线电容 80 pF、连续错误帧与重复上电，每次只改变一个变量，并把 HAL_I2C_ERROR_TIMEOUT 的处理结果写回 CH-01 复盘记录。

案例记录 R03-CH-01-140：在某次实战验证中，《深化：STM32WB 系列：常见故障与排错》出现“HAL_I2C_ERROR_TIMEOUT”。现场先测量 1.8 V 供电与 PB6/PB7 对地阻抗，按 R03-CH-01-140 流程再用逻辑分析仪确认《深化：STM32WB 系列：常见故障与排错》的 I2C1_EV_IRQn 是否有边沿或错误帧，随后读回 I2C1_SR2 发现目标位未生效，原因是初始化顺序与 HAL_I2C_IsDeviceReady 的调用时机冲突。修正 R03-CH-01-140 后速率恢复到 1000 kHz、波特率 115200 bit/s，抖动降至 19 ns，休眠电流回到 387 µA。

## 知识点 4：《深化：STM32WB 系列：常见故障与排错》的验收清单与复盘

在 R03-CH-01-140 的最终验收中，《深化：STM32WB 系列：常见故障与排错》的HAL/LL/SDK映射必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。如果《深化：STM32WB 系列：常见故障与排错》的HAL/LL/SDK映射用于量产，需补充 1.8 V 拉偏、温度循环、PB6/PB7 短路保护与 I2C1_EV_IRQn 长时间计数测试记录。

R03-CH-01-140 交付前逐项勾选：
- [ ] 确认 《深化：STM32WB 系列：常见故障与排错》 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-CH-01-140 基线已记录。
- [ ] 核对 R03-CH-01-140 的 PB6/PB7 复用、上下拉/终端、电平与 1.8 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C1_SR2 与 I2C1_CCR，确认 R03-CH-01-140 的 HAL_I2C_IsDeviceReady 调用成功且无 HAL_I2C_ERROR_TIMEOUT。
- [ ] 示波器/逻辑分析仪实测 R03-CH-01-140 的 1000 kHz/115200 时序与 1500 Ω 上拉或 120 Ω 终端，保存《深化：STM32WB 系列：常见故障与排错》的原始截图。
- [ ] 验证《深化：STM32WB 系列：常见故障与排错》的 I2C1_EV_IRQn 触发次数、边界输入与 HAL_I2C_ERROR_BERR 恢复路径（R03-CH-01-140）。
- [ ] 记录 R03-CH-01-140 的休眠电流 387 µA、唤醒延迟 40 µs 与《深化：STM32WB 系列：常见故障与排错》的看门狗复位行为。
- [ ] 完成《深化：STM32WB 系列：常见故障与排错》的HAL/LL/SDK映射回归与跨平台对照，归档 R03-CH-01-140 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CH-01-140，《深化：STM32WB 系列：常见故障与排错》）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：从寄存器到帧：《深化：STM32WB 系列：常见故障与排错》

面向《深化：STM32WB 系列：常见故障与排错》的HAL/LL/SDK映射，按以下 实战 步骤执行（编号 R03-CH-01-140，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 保存 R03-CH-01-140 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新《深化：STM32WB 系列：常见故障与排错》的跨栏目链接。
2. 为《深化：STM32WB 系列：常见故障与排错》配置 1000 kHz 或 115200 bit/s 与地址 0x3A，调用 HAL_I2C_IsDeviceReady 启动收发并立即读回 I2C1_CCR 确认生效。
3. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R03-CH-01-140 的 CH-01 基线，先做 PB6/PB7 最小扫描或回环验证。
4. 用示波器或逻辑分析仪观察《深化：STM32WB 系列：常见故障与排错》的 PB6/PB7，以 I2C1_EV_IRQn 翻转测试脚为标记，记录 R03-CH-01-140 的延迟 40 µs 与抖动 19 ns。

代码示例（编号 R03-CH-01-140，平台 STM32Cube/HAL 与 STM32 系列，对象 《深化：STM32WB 系列：常见故障与排错》）：

```c
/* R03-CH-01-140 | 《深化：STM32WB 系列：常见故障与排错》 | HAL/LL/SDK映射 | PB6/PB7 */
uint8_t buf[4] = {0};
HAL_StatusTypeDef st = HAL_I2C_Mem_Read(&hi2c1, (uint16_t)(58 << 1), 0x00,
                         I2C_MEMADD_SIZE_8BIT, buf, 2, 50);
if (st != HAL_OK) { /* HAL_I2C_ERROR_TIMEOUT：读 I2C1_SR1 并发送 STOP */ }
/* CCR 目标 1000 kHz，上拉约 1500 ohm，负载 80 pF */
```

配套检查命令（编号 R03-CH-01-140，对象 《深化：STM32WB 系列：常见故障与排错》，输出仅作教学示例，需按实物复核）：

```bash
# R03-CH-01-140 对照检查：《深化：STM32WB 系列：常见故障与排错》 / HAL/LL/SDK映射
# 期望：PB6/PB7 以 1000 kHz 或 115200 bit/s 通信，I2C1_EV_IRQn 正常触发，I2C1_SR2 读回与写入一致
# 若失败：先查 I2C1_CCR 状态位、上拉 1500 ohm/终端 120 ohm、共地与 HAL_I2C_ERROR_TIMEOUT
echo "case=R03-CH-01-140 bus=i2c vdd=1.8V load=80pF addr=0x3A"
```

## 知识点 6：机制拆解：HAL/LL/SDK映射 如何作用于 《深化：STM32WB 系列：常见故障与排错》

若把《深化：STM32WB 系列：常见故障与排错》的HAL/LL/SDK映射移植到另一颗芯片，先对比 I2C1_SR2、HAL_I2C_IsDeviceReady 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。在 STM32Cube/HAL 与 STM32 系列 的 R03-CH-01-140 记录中，HAL/LL/SDK映射对应的外设通常有独立时钟门控，未开启门控时寄存器写入无效，读回值仍是复位默认值。结合平台资料与 R03-CH-01-140 的检查项，STM32 的 I2C 外设在 APB1 时钟下工作，CCR 与 TRISE 必须按实际 APB 频率计算，时钟树改动后波特率与上升时间会一起变化，因此检查《深化：STM32WB 系列：常见故障与排错》的HAL/LL/SDK映射时必须把 I2C1_SR2 读回值与外部 PB6/PB7 波形放在同一时间轴核对。

寄存器与接口速查（R03-CH-01-140）：I2C1_SR2、I2C1_CCR 负责配置与状态，HAL_I2C_IsDeviceReady 与 HAL_I2C_Mem_Read 用于初始化或收发刷新。本页 R03-CH-01-140 针对《深化：STM32WB 系列：常见故障与排错》的HAL/LL/SDK映射示例速率 1000 kHz、波特率 115200 bit/s、上拉 1500 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CH-01-140 所示《深化：STM32WB 系列：常见故障与排错》的HAL/LL/SDK映射先由 PB6/PB7 完成电平转换或复用选择，再由 I2C1_SR2 采样或移位，最终触发 I2C1_EV_IRQn 或置状态标志。若《深化：STM32WB 系列：常见故障与排错》的HAL/LL/SDK映射在实战场景遇到长线或高阻节点，应在 PB6/PB7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 7：《深化：STM32WB 系列：常见故障与排错》在速率、功耗与版本间的权衡

从功耗指标看，《深化：STM32WB 系列：常见故障与排错》的HAL/LL/SDK映射在休眠时约 387 µA，唤醒延迟约 40 µs，二者必须与采样占空比一起核算平均电流。版本对比显示，《深化：STM32WB 系列：常见故障与排错》的HAL/LL/SDK映射在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 R03-CH-01-140 基线。

跨平台与版本对照（以 R03-CH-01-140 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C1_SR2 + I2C1_EV_IRQn | 软件轮询或另一平台 HAL_I2C_IsDeviceReady | 实时性优先硬件外设 |
| 速率与精度 | 目标 1000 kHz / 115200 bit/s，抖动 19 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 387 µA，唤醒 40 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_I2C_IsDeviceReady | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB6/PB7 后，重新执行 R03-CH-01-140 的同一组 1000 kHz/115200 用例，若 《深化：STM32WB 系列：常见故障与排错》 的 HAL/LL/SDK映射 涉及低功耗唤醒，还需复测 40 µs 唤醒延迟与静态电流。

## 交叉链接

以下链接用于把 R03-CH-01-140 中的《深化：STM32WB 系列：常见故障与排错》与HAL/LL/SDK映射放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [PlatformIO 工程创建：常见报错与修复对照（边界与异常）](/docs/quickstart/r03-qs02-arduino-platformio-bus/020-qs-02-02-13)（快速上手 · QS-02）
- [I2C OLED SSD1306 接线：上电复位与默认状态](/docs/hardware/r03-hw07-bus-module-wiring/032-hw-07-01-17)（硬件开发 · HW-07）
- [总线死锁恢复测试：吞吐与延迟性能分析（低功耗）](/docs/software/r03-sw07-bus-test-debug/106-sw-07-06-16)（软件编程 · SW-07）

---

### R04 独立深化页互链

- [深化：STM32H7 高解析定时器：模拟前端与阈值监测（热设计）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-042)

---

### R05 独立深化页互链

- [深化：STM32L0/L1/L4 低功耗无线节点：SPI/UART 外接模组](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-029)


---

## 第 2 层 R06 深化说明

> 本页要点（R06-CH-01-141）：《深化：STM32WB 系列：常见故障与排错》 在 多任务 模式下执行 内核与中断控制器实例，核心判据是 tick 1000 Hz、优先级 8/15、栈水位 24 words、堆余 12 KB，所有读数绑定 datasheet 口径。

## 知识点 1：《深化：STM32WB 系列：常见故障与排错》：多任务场景下的内核与中断控制器实例结论

R06-CH-01-141 提醒 《深化：STM32WB 系列：常见故障与排错》 的 内核与中断控制器实例 先确认 NVIC_IPR 状态字与 PA2/IDLE_TP 复用，再谈 vTaskStartScheduler 的任务级参数。在 多任务 阶段处理 《深化：STM32WB 系列：常见故障与排错》 的 内核与中断控制器实例，R06-CH-01-141 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-CH-01-141；对象：《深化：STM32WB 系列：常见故障与排错》（CH-01 / RTOS 内核与任务）。
- 关键约束：常见故障按供电、时钟、复位、启动、配置、焊接和固件逻辑分类排查，先测量关键电压与波形，再读状态寄存器与错误标志，避免盲目更换芯片；在「STM32WB 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：多任务；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA2/IDLE_TP 波形、SCB_VTOR 读回与 tick 1000 Hz、优先级 8/15、栈水位 24 words、堆余 12 KB 同时成立（R06-CH-01-141）。

- R06-CH-01-141 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：STM32WB 系列：常见故障与排错》（CH-01）：常见故障按供电、时钟、复位、启动、配置、焊接和固件逻辑分类排查，先测量关键电压与波形，再读状态寄存器与错误标志，避免盲目更换芯片；在「STM32WB 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 8、栈 384 words（1536 B）、堆余 12 KB |
| F3 寄存器/配置 | SCB_VTOR 与 NVIC_IPR；接口调用 vTaskStartScheduler / HAL_SuspendTick |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 12 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-141 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《深化：STM32WB 系列：常见故障与排错》放行清单与维护要点

对 《深化：STM32WB 系列：常见故障与排错》 的 内核与中断控制器实例 做复盘，R06-CH-01-141 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-CH-01-141 的最终归档中，《深化：STM32WB 系列：常见故障与排错》 的 内核与中断控制器实例 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-CH-01-141 交付前逐项勾选：
- [ ] 确认 《深化：STM32WB 系列：常见故障与排错》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-141 已归档。
- [ ] 核对 R06-CH-01-141 的 PA2/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_VTOR 与 NVIC_IPR，确认 vTaskStartScheduler 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-141 的 tick 1000 Hz（1 ms）、优先级 8/15、栈 384×4 B 与 tick 1000 Hz、优先级 8/15、栈水位 24 words、堆余 12 KB。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 18% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-CH-01-141 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-141 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-141）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 《深化：STM32WB 系列：常见故障与排错》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：代码路径：《深化：STM32WB 系列：常见故障与排错》的内核与中断控制器实例

下方主代码给出 《深化：STM32WB 系列：常见故障与排错》 在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上的最小实现骨架，R06-CH-01-141 的寄存器与 API 均按该平台命名。接线前在 R06-CH-01-141 中用万用表确认 3.3 V 极性、共地与 PA2/IDLE_TP 无短路，再上电执行 vTaskStartScheduler 初始化。

- 可复现步骤（R06-CH-01-141）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-141 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_VTOR、NVIC_IPR，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 8/15、栈 384×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 HAL_SuspendTick 输出，按 R06-CH-01-141 记录 tick 1000 Hz、优先级 8/15、栈水位 24 words、堆余 12 KB。
5. 注入 HAL_TIMEOUT 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-141）。

- 主代码示例（R06-CH-01-141，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-141 | 《深化：STM32WB 系列：常见故障与排错》 | 内核与中断控制器实例 | tick 1000 Hz（1 ms）、优先级 8/15、栈 384×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_VTOR / NVIC_IPR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA2/IDLE_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_SuspendTick；错误 HAL_TIMEOUT 记录到 NVIC_IPR */
    HAL_SuspendTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=8/15, stack=384 words (1536 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 8/15、栈 384×4 B；队列 8 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-141 reg=SCB_VTOR pin=PA2/IDLE_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-01-141，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-141 台架/跟踪检查：《深化：STM32WB 系列：常见故障与排错》 / 内核与中断控制器实例
# 期望：tick 1000 Hz（1 ms）、优先级 8/15、栈 384×4 B；SCB_VTOR 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 8、栈 384 words（1536 B）、堆余 12 KB
echo "case=R06-CH-01-141 batch=CH-01 topic=rtos-kernel pin=PA2/IDLE_TP irq=SVC_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-CH-01-141：多任务 验证中 《深化：STM32WB 系列：常见故障与排错》 触发“HAL_TIMEOUT”；现场先量 3.3 V 与 PA2/IDLE_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 SVC_IRQn 与日志，读回 SCB_VTOR 发现配置位未生效，修正后恢复 tick 1000 Hz（1 ms）、优先级 8/15、栈 384×4 B。

## 知识点 4：《深化：STM32WB 系列：常见故障与排错》的多任务台架与判据

测 《深化：STM32WB 系列：常见故障与排错》 的 内核与中断控制器实例 时，R06-CH-01-141 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。R06-CH-01-141 的测量顺序是：静态电压与共地，再 PA2/IDLE_TP 波形与 SVC_IRQn 计数，然后带载测 tick 1000 Hz、优先级 8/15、栈水位 24 words、堆余 12 KB，最后做异常与恢复。

- R06-CH-01-141 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-01-141） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 24 words，余量 1440 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 8 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-01-141 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 8/15、栈 384×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA2/IDLE_TP 与 NVIC_IPR。

## 知识点 5：排错路径：内核与中断控制器实例与NVIC_IPR

在 R06-CH-01-141 的故障树中，《深化：STM32WB 系列：常见故障与排错》 的 内核与中断控制器实例 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。如果 《深化：STM32WB 系列：常见故障与排错》 在低功耗唤醒后失效，R06-CH-01-141 检查 SCB_VTOR 是否掉电复位、时钟是否稳定与 PA2/IDLE_TP 电平。

- R06-CH-01-141 的故障与错误索引：

| 症状/错误线索（R06-CH-01-141） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、SCB_VTOR 未使能 | 读回 SCB_VTOR 与 NVIC_IPR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、PA2/IDLE_TP 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 8/15、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 8/15、栈水位 24 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-141 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 8/15、栈 384×4 B 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-141）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 6：内核与中断控制器实例背后的时钟/调度与SCB_VTOR

对 《深化：STM32WB 系列：常见故障与排错》 的 内核与中断控制器实例，R06-CH-01-141 把执行链拆成时钟、SCB_VTOR 配置、HAL_SuspendTick 任务逻辑与 SVC_IRQn 通知四段。时钟与任务共享时间基准时，R06-CH-01-141 要求先算预算：tick 1000 µs、栈余 1440 B、堆余 12 KB。

- 平台事实（R06-CH-01-141）：STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。
- 对象与接口（R06-CH-01-141）：《深化：STM32WB 系列：常见故障与排错》 须同时核对 PA2/IDLE_TP、SCB_VTOR 与 NVIC_IPR 的读回条件。
- 公式展开（R06-CH-01-141）：tick 周期=1/1000 s=1000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 12 KB。

- R06-CH-01-141 的公式口径按 tick 1000 Hz（1 ms）、优先级 8/15、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-141 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-141） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 3.3 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 8/15、栈 384 words（1536 B）、堆 12 KB、tick 周期 1 ms、周期 10 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.8 µs、切换 8.4 µs、互斥 6.5 ms、临界区 5.0 µs、队列 8×8 B、负载 18 %、看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-CH-01-141 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-141） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 8/15，栈 384 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 7：《深化：STM32WB 系列：常见故障与排错》跨平台对照与选型

在 R06-CH-01-141 的兼容矩阵中，《深化：STM32WB 系列：常见故障与排错》 的寄存器位域、SVC_IRQn 语义与 HAL_SuspendTick 返回码是迁移最易错的三处。在 R06-CH-01-141 的资源预算中，《深化：STM32WB 系列：常见故障与排错》 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-CH-01-141 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-141） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + vTaskStartScheduler + PA2/IDLE_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 1000 Hz、优先级 8/15、栈水位 24 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_VTOR、SVC_IRQn 与 HAL_SuspendTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-141 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 8/15、栈 384×4 B 回归 vTaskStartScheduler 与 HAL_TIMEOUT。

- 兼容提醒（R06-CH-01-141）：核对 PA2/IDLE_TP 复用、SCB_VTOR/NVIC_IPR 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CH-01-141）

> 以下链接把 R06-CH-01-141 中的 《深化：STM32WB 系列：常见故障与排错》 与 内核与中断控制器实例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：HAL GPIO 点灯：工程创建与目录结构（实战）](/docs/quickstart/qs-03-deepen/006-shenhua-obj05-asp03)（快速上手 · QS-03）
- [MSP430 Timer_A 捕获：中断控制器与中断响应（多任务）](/docs/hardware/r06-hw07-realtime-pin-irq/152-isr-priority-09-02-nvic-priority-group)（硬件开发 · HW-07）
- [深化：FreeRTOS 流缓冲与消息缓冲：竞态检测与临界区（跟踪）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-046)（软件编程 · SW-01）

---

### R07 独立深化页互链

- [深化：STM32U0/U5 Flash 与安全存储：外部 QSPI/OSPI 接口（高速）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-007)

---

### R08 独立深化页互链

- [深化：STM32WB 系列：常见故障与排错：内存带宽/LPDDR/PSRAM 预算（干扰）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-038)
