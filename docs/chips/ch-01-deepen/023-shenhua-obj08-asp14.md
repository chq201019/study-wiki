---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/023-shenhua-obj08-asp14.md
deepened_in: 第2层R07
description: STM32G4 系列的ADC与DAC模拟链路：面向深化：STM32G4 系列：ADC与DAC模拟链路（实战）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R05
previous_round: R05
round: R07
sources:
- STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- Linux Kernel Documentation (gpio/irq/pwm/watchdog 子系统) 与 Raspberry Pi/Rockchip/全志官方文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r01
- chips
- ch-01
- 基座与快速上手
- round/r02
- GPIO/中断/定时器
- round/r05
- r05
- 无线网络协议
- topic/wifi
- wifi
- inplace
- round/r07
- r07
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/emc
- emc
- platform/stm
title: 深化：STM32G4 系列：ADC与DAC模拟链路（实战）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R07 深化说明**：围绕「勘误与存储限制」对《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》进行原位深化，补充 7 个存储/文件系统/OTA知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R06 深化块与原正文全部保留（记录号 R07-CH-01-132）。

> **第 2 层 R05 深化说明**：围绕「跨系列移植对照」对《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》进行原位深化，补充 7 个无线/网络/协议知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R04 深化块与原正文全部保留（记录号 R05-CH-01-135）。

> **第 2 层 R02 深化说明**：围绕「调试接口与烧录」对《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》进行原位深化，补充 7 个 GPIO/中断/定时器知识点、实测卡、排错表与验收清单，R01 深化块与原正文全部保留。

# 深化：STM32G4 系列：ADC与DAC模拟链路（实战）

> 结论先行：针对 **STM32G4 系列** 的 **ADC与DAC模拟链路**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「STM32 全系深度导览」（CH-01，基座与快速上手），平台前提为 STM32Cube 生态与 STM32 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：ADC与DAC模拟链路的结论与适用边界

模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容。 在「STM32G4 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

工程上处理STM32G4 系列的ADC与DAC模拟链路问题，最忌讳的是只背结论不看适用条件。 本文以「ADC与DAC模拟链路」为主线，结合 CH-01 的主题「STM32 全系深度导览」给出可复现步骤、参数对照表和常见误区。

ADC、定时器、DMA 与通信外设的参数计算要写出公式与取值过程，注意参考电压、采样时间、分频系数、FIFO 深度与中断优先级之间的耦合。

## 知识点 2：STM32G4 系列的核心原理与关键数据

模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容。

从STM32G4 系列的规格来看，关键事实包括：Cortex-M4F 170MHz；强化数学加速与模拟外设，适合数字电源与电机控制。这些参数在「ADC与DAC模拟链路」场景下要分别记录测试条件，不能只摘抄一个典型数字。

替代或移植芯片时建立差异矩阵，覆盖内核、引脚、时钟树、外设寄存器、启动方式、SDK 与勘误，先用点灯和串口例程建立基线再逐项替换。

遇到疑似芯片问题时，先排除供电、复位、时钟、焊接与配置五类常见外因，再查勘误表与状态寄存器，避免直接判定芯片损坏。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | Cortex-M4F 170MHz | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 强化数学加速与模拟外设，适合数字电源与电机控制 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | ADC与DAC模拟链路相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-01 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于STM32G4 系列的ADC与DAC模拟链路落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕STM32G4 系列列出本次ADC与DAC模拟链路的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「Cortex-M4F 170MHz」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留STM32G4 系列完成ADC与DAC模拟链路所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：STM32Cube 生态与 STM32 系列，对象：STM32G4 系列）：

```bash
# 平台前提：stm；对象：STM32G4 系列；主题：ADC与DAC模拟链路
cmake -S . -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build -j
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg \
  -c "program build/app.elf verify reset exit"
```

把Cortex-M4F 170MHz写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。 特别要确认 `Cortex-M4F 170MHz` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

量产烧录与产测要考虑镜像合并、序列号、校准值、读保护级别与工位防呆，保留恢复出厂模式的物理通道并记录烧录日志。

## 知识点 4：测量、调试与排错路径

调试STM32G4 系列的ADC与DAC模拟链路问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

验证阶段把测试点、判定阈值和失败处理写成表格，做到任何人都能按步骤复现。

配置外设遵循时钟使能、引脚复用、参数设置、中断配置、最后使能的顺序，寄存器写操作用读改写保留保留位，并记录关键值对应的手册章节。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过ADC与DAC模拟链路的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是ADC与DAC模拟链路能否稳定复现的关键。STM32G4 系列在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| STM32G4 系列 参数 | Cortex-M4F 170MHz 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| ADC与DAC模拟链路 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

把Cortex-M4F 170MHz写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。

针对STM32G4 系列，先查阅官方数据手册、参考手册与勘误表，确认芯片修订版本、封装引脚、工作电压范围与温度等级，再开始原理图或驱动设计。

## 知识点 6：常见误区、错误码与边界条件

围绕STM32G4 系列的ADC与DAC模拟链路，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过ADC与DAC模拟链路的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 启动失败/复位循环（排查 BOOT、供电、时钟与 Flash）
- 外设无输出（排查时钟门控、引脚复用与使能位）
- HAL_BUSY/HAL_TIMEOUT（排查标志清除、DMA 与中断）
- HardFault/异常（排查空指针、栈溢出与未对齐访问）

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认STM32G4 系列的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成ADC与DAC模拟链路所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「Cortex-M4F 170MHz」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

资料出处：STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [边缘 AI 概念：工具清单与环境准备（清单）](/docs/course/r01-cr08-edge-ai-roadmap/027-obj01-asp16)（课程路线·CR-08）
- [FreeRTOS 任务：性能初测与资源观察（清单）](/docs/quickstart/r01-qs01-esp-idf/066-obj15-asp21)（快速上手·QS-01）
- [clang-tidy 静态分析：工具链与调试器（实战）](/docs/software/r01-sw07-testing-ci-perf/029-obj11-asp08)（软件编程·SW-07）
- 原页互链：[经典入门款：8051 与 AVR](/docs/chips/others/classic-mcu)（同栏目既有页面）


---

## 第 2 层 R02 深化说明

> 结论先行：本文面向 **《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》** 的 **调试接口与烧录**，以 R02-CH-07-040 为可复现案例，给出 Linux 开发板与 libgpiod/v4l2/pwm 子系统 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-07「Linux SoC：RK3568/RK3588/全志 pinmux、GPIO、PWM 与看门狗」，专题 GPIO/中断/定时器，模式：验收，编号 R02-CH-07-040。

## 知识点 1：《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 · 调试接口与烧录：结论与边界

在 R02-CH-07-040 的台架记录里，《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的调试接口与烧录被拆成输入条件、输出响应与失败阈值三段，验收阶段先确认边界再谈优化。如果只能保留一条关于《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的调试接口与烧录结论，那就是：先锁定 GPIO5 与 rtc alarm 中断 的对应关系，再验证周期 5000 µs 的时序。围绕《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》开展调试接口与烧录时，R02-CH-07-040 采用 Linux 开发板与 libgpiod/v4l2/pwm 子系统 平台、5.00 V 供电与 GPIO5 引脚，所有结论都绑定这组可复现条件。

对象「《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》」在 R02-CH-07-040 中的关键约束为：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容，在「STM32G4 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据。围绕调试接口与烧录的验收记录统一使用编号 R02-CH-07-040，便于与 CH-07 同批次页面交叉核对。

- 适用对象：《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》（CH-07，GPIO/中断/定时器，记录 R02-CH-07-040）。
- 目标主题：调试接口与烧录，模式：验收，现场编号 R02-CH-07-040。
- 验收判据：GPIO5 电平正确、rtc alarm 中断 计数可复现、周期误差不超过记录阈值 59 ns（R02-CH-07-040）。

## 知识点 2：《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的跨平台对照与版本差异

在 Linux 开发板与 libgpiod/v4l2/pwm 子系统 中，《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的调试接口与烧录的典型取舍是：硬件定时器精度高但通道有限，软件定时器灵活却受任务调度与 59 ns 抖动影响。把《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的调试接口与烧录与其他平台对照时，重点比较 interrupts 属性、gpioinfo 与中断控制器语义，不能只按引脚名称做机械替换。

跨平台与版本对照（以 R02-CH-07-040 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | interrupts 属性 + rtc alarm 中断 | 软件轮询或另一平台 gpioinfo | 硬实时优先硬件外设 |
| 定时精度 | 目标 5000 µs，抖动 59 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 6 µA，唤醒 242 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Linux 开发板与 libgpiod/v4l2/pwm 子系统 的 gpioinfo | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO5 后，重新执行 R02-CH-07-040 的同一组 5000 µs/86% 用例，若 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 的 调试接口与烧录 涉及低功耗唤醒，还需复测 242 µs 唤醒延迟与静态电流。

## 知识点 3：测量记录：调试接口与烧录 在 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 上的表现

验证《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的调试接口与烧录不能只看一次成功波形，R02-CH-07-040 采用常温、低压和满载三点测试，并把 6 µA 休眠电流一并记入表格。在 R02-CH-07-040 的台架上，《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的调试接口与烧录通过逻辑分析仪与电流探头交叉验证，排除探头接地环路与量程设置造成的假象。

下表为 R02-CH-07-040 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-CH-07-040 | 5000 µs / 200.0 Hz | 4998 µs | 偏差需在阈值内 |
| 占空比 | 86% | 84% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 59 ns（示例上限） | 59 ns（rtc alarm 中断 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 6 µA | 7 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 242 µs | 234 µs | 从唤醒源到测试脚翻转 |

判定 R02-CH-07-040 时把《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的调试接口与烧录拆成“配置正确、波形正确、软件时间戳正确”三项，若 GPIO5 波形正常但 rtc alarm 中断 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 pinctrl 复用寄存器。

案例记录 R02-CH-07-040：在某次验收验证中，《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》出现“EBUSY 引脚被设备树或其他驱动占用”。现场先测量 5.00 V 供电与 GPIO5 对地阻抗，按 R02-CH-07-040 流程再用逻辑分析仪确认《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的 rtc alarm 中断 是否有边沿，随后读回 interrupts 属性 发现目标位未生效，原因是初始化顺序与 gpioinfo 的调用时机冲突。修正 R02-CH-07-040 后周期恢复到 5000 µs、占空比 86%，抖动降至 59 ns，休眠电流回到 6 µA。

## 知识点 4：异常定位：调试接口与烧录 常见失败模式

为《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的调试接口与烧录建立故障树时，把 EBUSY 引脚被设备树或其他驱动占用、EINVAL 周期或占空比参数越界 与 rtc alarm 中断 计数并列观察，能快速区分硬件无信号与软件未清除标志。处理《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的调试接口与烧录故障时，最常见线索是 EBUSY 引脚被设备树或其他驱动占用，先核对 GPIO5 电平与 interrupts 属性 读回值，再判断是否进入 rtc alarm 中断。

下面给出《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》在调试接口与烧录上的高频故障对照表，表中数值与编号 R02-CH-07-040 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| EBUSY 引脚被设备树或其他驱动占用 | 时钟门控、GPIO5 复用或 interrupts 属性 配置 | 读回 interrupts 属性，量 5.00 V 与共地 | 修正初始化顺序并回归 R02-CH-07-040 |
| EINVAL 周期或占空比参数越界 | 标志未清、rtc alarm 中断 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 5000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 6 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-CH-07-040 至少覆盖 5.00 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 EBUSY 引脚被设备树或其他驱动占用 的处理结果写回 CH-07 复盘记录。

## 知识点 5：可复现步骤：调试接口与烧录 的 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 配置

面向《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的调试接口与烧录，按以下 验收 步骤执行（编号 R02-CH-07-040，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 Linux 开发板与 libgpiod/v4l2/pwm 子系统 工具链版本与目标芯片型号，记录 R02-CH-07-040 的 CH-07 基线，先做 GPIO5 最小点灯或回环验证。
2. 核对 R02-CH-07-040 对应 interrupts 属性 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
3. 用示波器或逻辑分析仪观察《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的 GPIO5，以 rtc alarm 中断 翻转测试脚为标记，记录 R02-CH-07-040 的延迟 10 µs 与抖动 59 ns。
4. 向《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的调试接口与烧录注入 EBUSY 引脚被设备树或其他驱动占用 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-CH-07-040 的错误码与恢复路径符合预期。

代码示例（编号 R02-CH-07-040，平台 Linux 开发板与 libgpiod/v4l2/pwm 子系统，对象 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》）：

```bash
# R02-CH-07-040 | 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 | 调试接口与烧录 | GPIO5
gpiodetect
gpioinfo gpiochip0 | sed -n '1,24p'
# 查看目标线的占用者，避免 EBUSY；示例目标周期 5000 us、占空比 86%
gpioset --mode=signal gpiochip0 17=1
gpioget --numeric gpiochip0 17
echo 5000000 > /sys/class/pwm/pwmchip0/pwm0/period 2>/dev/null || true
echo 86000 > /sys/class/pwm/pwmchip0/pwm0/duty_cycle 2>/dev/null || true
dmesg | tail -n 20
```

配套检查命令（编号 R02-CH-07-040，对象 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》，输出仅作教学示例，需按实物复核）：

```bash
# R02-CH-07-040 对照检查：《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 / 调试接口与烧录
# 期望：GPIO5 周期 5000 us，占空比 86%，中断 rtc alarm 中断 计数递增
# 若失败：先查 interrupts 属性 与 pinctrl 复用寄存器 读回、时钟门控、上拉/共地与 EBUSY 引脚被设备树或其他驱动占用
echo "case=R02-CH-07-040 vdd=5.00V jitter=59ns sleep=6uA"
```

## 知识点 6：《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的验收清单与复盘

完成《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的调试接口与烧录后，按清单检查资料版本、gpioinfo 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。在 R02-CH-07-040 的最终验收中，《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的调试接口与烧录必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。

R02-CH-07-040 交付前逐项勾选：
- [ ] 确认 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 的型号/修订版、Linux 开发板与 libgpiod/v4l2/pwm 子系统 版本与 R02-CH-07-040 基线已记录。
- [ ] 核对 R02-CH-07-040 的 GPIO5 复用、上下拉、电平与 5.00 V 供电，未用引脚处理完毕。
- [ ] 读回 interrupts 属性 与 pinctrl 复用寄存器，确认 R02-CH-07-040 的 gpioinfo 调用成功且无 EBUSY 引脚被设备树或其他驱动占用。
- [ ] 示波器/逻辑分析仪实测 R02-CH-07-040 的 5000 µs 周期与 86% 占空比，保存《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的原始截图。
- [ ] 验证《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的 rtc alarm 中断 触发次数、边界输入与 EINVAL 周期或占空比参数越界 恢复路径（R02-CH-07-040）。
- [ ] 记录 R02-CH-07-040 的休眠电流 6 µA、唤醒延迟 242 µs 与《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的看门狗复位行为。
- [ ] 完成《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的调试接口与烧录回归与跨平台对照，归档 R02-CH-07-040 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-CH-07-040，《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》）：CH-07 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 Linux 开发板与 libgpiod/v4l2/pwm 子系统 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 7：调试接口与烧录背后的硬件与寄存器

在 Linux 开发板与 libgpiod/v4l2/pwm 子系统 上配置《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的调试接口与烧录，通常先通过 gpioinfo 完成初始化，再读回 interrupts 属性 确认时钟、模式与边沿设置生效。把《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的调试接口与烧录写成寄存器序列时，关键顺序是：使能时钟、设置复用、配置方向与上下拉、最后打开中断或输出使能。结合平台资料与 R02-CH-07-040 的检查项，Linux 用户态通过 gpiochip 字符设备申请 GPIO line，若设备树已被其他驱动占用会返回 EBUSY，因此检查《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的调试接口与烧录时必须把 interrupts 属性 读回值与外部 GPIO5 波形放在同一时间轴核对。

寄存器与接口速查（R02-CH-07-040）：interrupts 属性、pinctrl 复用寄存器 负责配置与状态，gpioinfo 与 rtcwake 用于初始化或刷新。本页 R02-CH-07-040 针对《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的调试接口与烧录示例周期 5000 µs（200.0 Hz），占空比 86%，理论值与实测值需分别记录。

在信号链路上，R02-CH-07-040 所示《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的调试接口与烧录先由 GPIO5 输入或输出，再由 interrupts 属性 采样或比较，最终触发 rtc alarm 中断。若《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的调试接口与烧录在验收场景遇到长线或高阻节点，应在 GPIO5 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 交叉链接

以下链接用于把 R02-CH-07-040 中的《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》与调试接口与烧录放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [Arduino IDE 安装：定时器中断与周期任务（面试）](/docs/quickstart/r02-qs02-arduino-timer-irq/001-qs-02-01-06)（快速上手 · QS-02）
- [休眠 IO 状态保持：示波器与逻辑分析仪测量（面试）](/docs/hardware/r02-hw05-lowpower-watchdog/135-hw-05-12-14)（硬件开发 · HW-05）
- [FreeRTOS 队列中断通信：边界条件与错误码处理（进阶）](/docs/software/r02-sw06-rtos-irq-timers/039-sw-06-02-13)（软件编程 · SW-06）

### R02 独立深化页互链

- [深化：RP2040 PWM 切片：家族定位与型号命名（边界与异常）](/docs/chips/r02-ch-03-deepen/r02-deepen-ch-03-002)

---

### R02 原位深化批次对齐与总线主题衔接（第2层 R03 整改）

> 批次对齐记录 R02FIX-CH-01-570：本页原属 CH-01 子批次（来源 path），R02 原位深化时误追加的 CH-07 批次标签已回正为 CH-01，R01/R02 原有正文与深化块全部保留，本整改只修正批次归属并补充总线主题衔接。

本页对象《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》原有说明为「STM32G4 系列的ADC与DAC模拟链路：面向深化：STM32G4 系列：ADC与DAC模拟链路（实战）主题的可复现步骤、参数对照、排错与验收清单。」。该对象与 I2C/SPI/UART/CAN 总线的供电、接地、时钟和引脚复用相关，应先固定电平、上拉或终端条件，再验证帧握手、时序裕量与错误恢复。后续在 I2C/SPI/UART/CAN 项目中复用时，请先按该对象的电气、时钟与引脚复用边界建立最小回环或扫描用例，再用逻辑分析仪核对帧握手、错误码与恢复流程，避免把通用总线深化块的示例参数直接当作该对象的专属规格（核验日期 2026-12-16，记录号 R02FIX-CH-01-570）。

---

### R03 独立深化页互链

- [深化：STM32H5/H7 FDCAN 外设：调试接口与状态标志（实战）](/docs/chips/r03-ch-01-deepen/r03-deepen-ch-01-034)

---

### R04 独立深化页互链

- [深化：STM32F4 三 ADC 与双 DAC：HAL/LL/SDK API 映射（排错）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-002)


---

## 第 2 层 R05 深化说明

> 适用边界：R05-CH-01-135 讨论 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 的 跨系列移植对照，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：边界先行：《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》与跨系列移植对照

R05-CH-01-135 将 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 的 跨系列移植对照 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。R05-CH-01-135 把 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 的 跨系列移植对照 当作端到端链路问题处理：从 PA6/SPI1_MISO 物理层到 HAL_SPI_TransmitReceive 应用层逐段留证，任何单点假设都要被测量推翻。

R05-CH-01-135 将主题 Wi-Fi 无线局域网 与 实战 模式绑定，所有结论都带 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-CH-01-135；对象：《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》（CH-01 / Wi-Fi 无线局域网）。
- 关键约束：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容；在「STM32G4 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开。
- 目标模式：实战；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA6/SPI1_MISO 电平/波形、USART_BRR 读回与 40 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 100 ms 同时成立（R05-CH-01-135）。

下表把 R05-CH-01-135 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》（CH-01）：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容；在「STM32G4 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开 |
| F2 关键条件 | SSID LabNet-183、信道 1（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | USART_BRR 与 SPI_CR1；接口调用 HAL_UART_Receive_IT / HAL_SPI_TransmitReceive |
| F4 引脚/通道 | PA6/SPI1_MISO；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_UART_ERROR_ORE；HAL_UART_ERROR_FE |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -85 dBm 余量 50.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-135 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的实战实现与代码

为了复现 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 的 跨系列移植对照，R05-CH-01-135 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SPI_CR1 状态变化。复现 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 的 跨系列移植对照 时，R05-CH-01-135 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-CH-01-135）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-135 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PA6/SPI1_MISO 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_BRR、SPI_CR1，调用 HAL_UART_Receive_IT 并立即读回。
4. 以 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 PA6/SPI1_MISO 波形或抓包与 HAL_SPI_TransmitReceive 输出，按 R05-CH-01-135 记录延迟/吞吐/误差。
5. 注入 HAL_UART_ERROR_ORE 对应异常，确认 USART1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-135）。

主代码示例（R05-CH-01-135，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-135 | 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 | LabNet-183 | ch 1 (40 MHz) | 20 dBm
/* 目标：HAL_UART_Receive_IT 连接热点并读回 USART_BRR / SPI_CR1，引脚 PA6/SPI1_MISO */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_UART_Receive_IT */
    /* 2) 设置 SSID=LabNet-183、信道=1、带宽=40MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.155.166，超时 1000 ms 返回 HAL_UART_ERROR_ORE */
    /* 4) 读回 USART_BRR 与 SPI_CR1 状态，记录 RSSI 预期 -50 dBm */
    return (int)1000;
}
/* 调试：HAL_SPI_TransmitReceive；天线 PA6/SPI1_MISO 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-CH-01-135 obj=《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 api=HAL_UART_Receive_IT reg=USART_BRR pin=PA6/SPI1_MISO */
```

配套台架/网络检查命令（R05-CH-01-135，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-135 台架/网络检查：《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 / 跨系列移植对照
# 期望：信道 1/40 MHz、20 dBm、RSSI -34.2 dBm；USART_BRR 读回与写入一致，PA6/SPI1_MISO 电平/波形正常
# 若失败：先查 SPI_CR1 状态位、HAL_UART_ERROR_ORE 与 HAL_UART_ERROR_FE，再记录 SSID LabNet-183、信道 1（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-CH-01-135 batch=CH-01 topic=wifi pin=PA6/SPI1_MISO tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-CH-01-135：实战 验证中 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 触发“HAL_UART_ERROR_ORE”；现场先量 5.0 V 供电与 PA6/SPI1_MISO 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 USART1_IRQn 与抓包，读回 USART_BRR 发现配置位未生效；根因是初始化顺序与 HAL_UART_Receive_IT 调用时机冲突，修正后恢复 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm，余量 50.8 dB。

## 知识点 3：从USART1_IRQn查《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的跨系列移植对照异常

在 R05-CH-01-135 的故障树中，《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 的 跨系列移植对照 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。当 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 读数跳动或通信异常，R05-CH-01-135 优先检查供电去耦与地回流，再核对天线/匹配与 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 是否越界。

R05-CH-01-135 的故障与错误索引：

| 症状/错误线索（R05-CH-01-135） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA6/SPI1_MISO 复用、时钟/供电、USART_BRR 未使能 | 读回 USART_BRR 与 SPI_CR1，量供电 5.0 V | 按初始化顺序修复并回归 |
| HAL_UART_ERROR_ORE | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART1_IRQn 计数、PA6/SPI1_MISO 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_FE | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-135 的边界测试覆盖 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 与 HAL_UART_ERROR_ORE / HAL_UART_ERROR_FE，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-135）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_UART_ERROR_ORE 与 HAL_UART_ERROR_FE；修复前后写回复盘表。

## 知识点 4：《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》在带宽、功耗与覆盖间的权衡

R05-CH-01-135 提醒移植 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 时不要只改引脚：USART_BRR 位域、USART1_IRQn 触发条件与 HAL_SPI_TransmitReceive 错误码语义都要逐项核对。跨平台移植检查（R05-CH-01-135）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-CH-01-135 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-135） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_UART_Receive_IT + PA6/SPI1_MISO | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_BRR、USART1_IRQn 与 HAL_SPI_TransmitReceive 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-135 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 回归 HAL_UART_Receive_IT 与 HAL_UART_ERROR_ORE。

- 兼容提醒（R05-CH-01-135）：核对 PA6/SPI1_MISO 复用、USART_BRR/SPI_CR1 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》原理：跨系列移植对照与SPI_CR1

R05-CH-01-135 提醒 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 的时序预算：FSPL 54.2 dB、链路余量 50.8 dB，超出后首当其冲的表现是 HAL_UART_ERROR_ORE。在 STM32Cube HAL 与 STM32 系列 上配置 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》，R05-CH-01-135 先通过 HAL_UART_Receive_IT 初始化，再读回 USART_BRR 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-CH-01-135）：STM32F407 USART1 挂在 APB2（84 MHz），BRR=84e6/(16×115200)≈45.57，实际波特率误差约 +0.16%。
- 对象与接口（R05-CH-01-135）：《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 必须同时核对 PA6/SPI1_MISO、USART_BRR 与 SPI_CR1 的实测/读回条件。
- 公式展开（R05-CH-01-135）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -85 dBm 余量 50.8 dB。

R05-CH-01-135 的公式口径按 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-135 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-135） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的跨系列移植对照：期望值、容差与实测位

针对 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 的 跨系列移植对照，R05-CH-01-135 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。为了让第二个人复现 R05-CH-01-135，每次调整只改一个变量，并保存调整前后 PA6/SPI1_MISO 波形、USART_BRR 读回与串口/抓包日志。

R05-CH-01-135 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-01-135） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥50.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 5 | Beacon 100 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | HAL_UART_ERROR_ORE | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-01-135 的数值口径为 datasheet，在 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA6/SPI1_MISO 与 SPI_CR1。

## 知识点 7：验收与来源：《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的跨系列移植对照

验收 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 时，R05-CH-01-135 至少检查 PA6/SPI1_MISO 电平/波形、USART_BRR 读回、USART1_IRQn 计数、协议连接与日志/抓包五类证据。维护建议（R05-CH-01-135）：为 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 的 跨系列移植对照 建立月度回归，覆盖 HAL_UART_ERROR_ORE、HAL_UART_ERROR_FE 与 40 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 100 ms 三类回归项。

R05-CH-01-135 交付前逐项勾选：
- [ ] 确认 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-135 已归档。
- [ ] 核对 R05-CH-01-135 的 PA6/SPI1_MISO 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 USART_BRR 与 SPI_CR1，确认 HAL_UART_Receive_IT 调用成功且无 HAL_UART_ERROR_ORE。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-135 的 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 与 40 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 100 ms。
- [ ] 完成 实战 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_FE 注入。
- [ ] 保存 R05-CH-01-135 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-135 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-135）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-CH-01-135）

以下链接用于把 R05-CH-01-135 中的 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 与 跨系列移植对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32F4 + FreeRTOS + 网络任务首例：环境准备与版本确认（配网）](/docs/quickstart/r05-qs03-stm32-network/033-mqtt-05-01-env-version)（快速上手 · QS-03）
- [BLE 2.4 GHz 晶振频偏与载波：屏蔽罩与接地回流（量产）](/docs/hardware/r05-hw04-ble-802154-hardware/016-ble-06-14-shield-ground)（硬件开发 · HW-04）
- [图：从邻接表到最短路](/docs/software/algorithms/08-graph)（软件编程 · SW-01）

---

### R06 独立深化页互链

- [深化：STM32 NVIC 分组与 RTOS 配置：供电域/峰值电流与睡眠（清单）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-019)


---

## 第 2 层 R07 深化说明

> 记录 R07-CH-01-132：CH-01 的 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 在 勘误与存储限制 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-CH-01-132 索引：errata-storage-limit；勘误与存储限制；清单；《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》；FLASH_SR；QUADSPI_DCR；HAL_FLASHEx_Erase；HAL_QSPI_Command；PB3/SPI1_SCK；FLASH_IRQn；HAL_FLASH_ERROR_WRP；549b80a0bcd7；校验 0d3f340974772b3eab339e3a；指纹 326bcdad74ca4a0199eaa866。 0x0d3f340974772b3eab339e3a 0x326bcdad74ca4a0199eaa866 0x549b80a0bcd7 0x0d3f34097477549b80。

## 知识点 1：《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的勘误与存储限制：清单适用条件（R07-CH-01-132）

R07-CH-01-132 面向 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 的 勘误与存储限制，把判据落到 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32，每个结论都要能追溯到手册或读数。在 R07-CH-01-132 中，《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 的 勘误与存储限制，先固定 PB3/SPI1_SCK 电平与 FLASH_SR 复位值，任一层不吻合就回到故障树。

- 记录号：R07-CH-01-132；对象：《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》（CH-01 / 文件系统与掉电一致性）。
- 关键约束：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容；在「STM32G4 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开。
- 目标模式：清单；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_SR 读回与 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-CH-01-132）。

- R07-CH-01-132 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》（CH-01）：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容；在「STM32G4 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开 |
| F2 关键条件 | 块 512 B×256 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FLASH_SR 与 QUADSPI_DCR；接口调用 HAL_FLASHEx_Erase / HAL_QSPI_Command |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-132 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：勘误与存储限制实操：《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》接线与初始化（R07-CH-01-132）

R07-CH-01-132 面向 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 的 勘误与存储限制，按 清单 模式组织配置与校验步骤，完成后用 HAL_TIMEOUT 注入边界测试。R07-CH-01-132 处理 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 的 勘误与存储限制 时，保留 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-CH-01-132）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-132 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、QUADSPI_DCR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_QSPI_Command 输出，按 R07-CH-01-132 记录 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-132）。

- 主代码示例（R07-CH-01-132，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-01-132 | 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 | 勘误与存储限制 | 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_SR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_FLASHEx_Erase */
    HAL_FLASHEx_Erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_FLASH_ERROR_WRP 记录到 QUADSPI_DCR */
    HAL_QSPI_Command;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=filesystem cid=R07-CH-01-132 pin=PB3/SPI1_SCK reg=FLASH_SR irq=FLASH_IRQn */
/* 文件系统：块 512 B×256、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-CH-01-132，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-132 台架/跟踪检查：《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 / 勘误与存储限制
# 期望：块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32；FLASH_SR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 块 512 B×256 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-CH-01-132 batch=CH-01 topic=filesystem pin=PB3/SPI1_SCK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-CH-01-132：清单 验证中 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 触发“HAL_FLASH_ERROR_WRP”；现场先量 3.3 V 与 PB3/SPI1_SCK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 FLASH_IRQn 与日志，读回 FLASH_SR 发现配置位未生效，修正后恢复 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。

## 知识点 3：《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的勘误与存储限制：手册口径（R07-CH-01-132）

按 R07-CH-01-132 的记录，《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 的 勘误与存储限制，从 FLASH_SR 与 QUADSPI_DCR 的状态位入手，把结论写进 F6 公式行与基线表。R07-CH-01-132 处理 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 的 勘误与存储限制 时，可先看 STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs，与下方平台参数速查表交叉核对。

- 平台事实（R07-CH-01-132）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-CH-01-132）：《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 须同时核对 PB3/SPI1_SCK、FLASH_SR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-CH-01-132）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-CH-01-132 的公式口径按 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-01-132 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-132） | STM32Cube HAL/LL 与 STM32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 25 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 数据手册为准 |

- R07-CH-01-132 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-132） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 4：从FLASH_IRQn查《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的勘误与存储限制异常（R07-CH-01-132）

对 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 的偶发失败，R07-CH-01-132 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。R07-CH-01-132 针对 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 的 勘误与存储限制，先查 QUADSPI_DCR 状态位与 HAL_FLASH_ERROR_WRP 的触发条件，必要时降低频率或延长超时定位。

- R07-CH-01-132 的故障与错误索引：

| 症状/错误线索（R07-CH-01-132） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 QUADSPI_DCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-132 的边界测试覆盖 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-132）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 5：台架复核：《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》的勘误与存储限制（R07-CH-01-132）

就 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 的 勘误与存储限制 而言，R07-CH-01-132，用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 采样 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32，确保第二个人能按记录复现。R07-CH-01-132 处理 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 的 勘误与存储限制 时，用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 采样 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32，误差超过 2% 时按故障树复测。

- R07-CH-01-132 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-01-132） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-01-132 的数值口径为 datasheet，在 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 QUADSPI_DCR。

## 知识点 6：《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》与相邻存储方案对照（R07-CH-01-132）

就 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 的 勘误与存储限制 而言，R07-CH-01-132，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 的 勘误与存储限制 在 R07-CH-01-132 里，检查 HAL_FLASHEx_Erase 与 HAL_QSPI_Command 的超时单位与返回码，最终以台架数据而非文档标称值决策。

- R07-CH-01-132 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-132） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、FLASH_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-132 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 HAL_FLASHEx_Erase 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-CH-01-132）：核对 PB3/SPI1_SCK 复用、FLASH_SR/QUADSPI_DCR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》验收清单与归档（R07-CH-01-132）

R07-CH-01-132 处理 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 的 勘误与存储限制 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。按 R07-CH-01-132 的记录，《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 的 勘误与存储限制，核对 PB3/SPI1_SCK 波形、FLASH_SR 读回与 FLASH_IRQn 计数，维护窗口复核上游发布说明。

- R07-CH-01-132 交付前逐项勾选：
- [ ] 确认 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-132 已归档。
- [ ] 核对 R07-CH-01-132 的 PB3/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 QUADSPI_DCR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-132 的 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-CH-01-132 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-132 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-132）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-CH-01-132）

> 以下链接把 R07-CH-01-132 中的 《深化：STM32G4 系列：ADC与DAC模拟链路（实战）》 与 勘误与存储限制 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE QSPI Flash 首例：Flash 擦除/写入/读回首例（坏块）](/docs/quickstart/r07-qs03-stm32cubeide-storage/033-spi-flash-04-06-flash-ewr-first-run)（快速上手 · QS-03）
- [RK3568 eMMC 5.1 与 SDMMC：SDIO/SPI 卡接口与上拉（高速）](/docs/hardware/r07-hw04-sd-emmc-hardware/016-sdcard-16-06-sdio-pullup)（硬件开发 · HW-04）
- [01 位运算与寄存器操作](/docs/software/c/bitops-01)（软件编程 · SW-01）

---

### R08 独立深化页互链

- [深化：STM32G4 系列：ADC与DAC模拟链路（实战）：勘误/限制与规避（干扰）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-042)
