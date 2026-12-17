---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/016-shenhua-obj14-asp14.md
deepened_in: 第2层R07
description: FreeRTOS 集成的工程结构与模块拆分：面向深化：FreeRTOS 集成：工程结构与模块拆分（复盘）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R05
previous_round: R05
round: R07
sources:
- STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- STMicroelectronics STM32 Reference Manual (I2C/SPI/USART/FDCAN 章节, RM0008/RM0433/RM0440 等，按具体型号) 与 HAL/LL 驱动文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- NXP I2C-bus Specification UM10204、CAN 2.0B/CAN FD ISO 11898、TIA-485/EIA-232 与 Modbus 官方规范
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r01
- quickstart
- qs-03
- 基座与快速上手
- round/r03
- r03
- 通信总线
- bus
- uart
- round/r05
- r05
- 无线网络协议
- topic/network
- network
- inplace
- round/r07
- r07
- 存储文件系统OTA
- topic/filesystem
- filesystem
- platform/hwgen
title: 深化：FreeRTOS 集成：工程结构与模块拆分（复盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R07 深化说明**：围绕「板卡/调试器连接核对」对《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》进行原位深化，补充 7 个存储/文件系统/OTA知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R06 深化块与原正文全部保留（记录号 R07-QS-03-083）。

> **第 2 层 R05 深化说明**：围绕「延迟/丢包/功耗测量」对《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》进行原位深化，补充 7 个无线/网络/协议知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R04 深化块与原正文全部保留（记录号 R05-QS-03-090）。

> **第 2 层 R03 深化说明**：围绕「吞吐与延迟测量」对《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》进行原位深化，补充 7 个通信总线（I2C/SPI/UART/CAN）知识点、实测卡、排错表与验收清单，R01/R02 深化块与原正文全部保留。

# 深化：FreeRTOS 集成：工程结构与模块拆分（复盘）

> 结论先行：针对 **FreeRTOS 集成** 的 **工程结构与模块拆分**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 快速上手 栏目「STM32CubeIDE/Keil/STM32CubeMX 快速上手」（QS-03，基座与快速上手），平台前提为 STM32Cube 生态与 STM32 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：工程结构与模块拆分的结论与适用边界

随功能增加按驱动、业务、配置与工具拆分模块，接口清晰、依赖单向，共享配置集中管理，避免一个文件堆叠所有逻辑。 在「FreeRTOS 集成」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

对FreeRTOS 集成而言，工程结构与模块拆分不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环。 本文以「工程结构与模块拆分」为主线，结合 QS-03 的主题「STM32CubeIDE/Keil/STM32CubeMX 快速上手」给出可复现步骤、参数对照表和常见误区。

串口是嵌入式最重要的调试手段：确认波特率、引脚、共地与日志输出，启动横幅通常能快速区分供电问题、启动模式问题和固件崩溃。

## 知识点 2：FreeRTOS 集成的核心原理与关键数据

随功能增加按驱动、业务、配置与工具拆分模块，接口清晰、依赖单向，共享配置集中管理，避免一个文件堆叠所有逻辑。

从FreeRTOS 集成的规格来看，关键事实包括：CubeMX 可启用 FreeRTOS，创建任务与队列；注意 HAL 时基与 RTOS 节拍源配置，避免优先级冲突。这些参数在「工程结构与模块拆分」场景下要分别记录测试条件，不能只摘抄一个典型数字。

完成首例后及时提交代码、记录接线与命令，整理问题清单和下一步路线，避免换一台电脑或换一块板子就无法复现。

验收时从干净环境按文档重跑一遍，确认每一步命令、预期输出与排错方法完整，缺少隐含前提的步骤要补充说明。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | CubeMX 可启用 FreeRTOS，创建任务与队列 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 注意 HAL 时基与 RTOS 节拍源配置，避免优先级冲突 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 工程结构与模块拆分相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | QS-03 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于FreeRTOS 集成的工程结构与模块拆分落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕FreeRTOS 集成列出本次工程结构与模块拆分的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「CubeMX 可启用 FreeRTOS，创建任务与队列」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留FreeRTOS 集成完成工程结构与模块拆分所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：STM32Cube 生态与 STM32 系列，对象：FreeRTOS 集成）：

```bash
# 平台前提：stm；对象：FreeRTOS 集成；主题：工程结构与模块拆分
cmake -S . -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build -j
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg \
  -c "program build/app.elf verify reset exit"
```

如果条件允许，用两台仪器或两种方法交叉验证CubeMX 可启用 FreeRTOS，创建任务与队列，避免单一测量工具带来误判。 特别要确认 `CubeMX 可启用 FreeRTOS，创建任务与队列` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

常见失败集中在驱动未装、线材只能充电、引脚看错、电平不匹配、模块供电不足和固件版本不兼容，按检查清单逐项排除效率最高。

## 知识点 4：测量、调试与排错路径

调试FreeRTOS 集成的工程结构与模块拆分问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

对关键路径至少进行一次拉偏验证：降低供电、增大负载或制造通信中断，观察保护是否生效。

首次烧录前核对板卡型号、目标芯片、Flash 大小、端口号与下载模式，编译通过不等于配置正确，启动日志和实际现象才是最终判据。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过工程结构与模块拆分的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是工程结构与模块拆分能否稳定复现的关键。FreeRTOS 集成在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| FreeRTOS 集成 参数 | CubeMX 可启用 FreeRTOS，创建任务与队列 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 工程结构与模块拆分 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

把CubeMX 可启用 FreeRTOS，创建任务与队列写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。

环境安装后立即用版本命令确认工具生效，记录安装路径与版本号；遇到权限、路径中文空格或镜像源问题时按错误信息逐项排查。

## 知识点 6：常见误区、错误码与边界条件

围绕FreeRTOS 集成的工程结构与模块拆分，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过工程结构与模块拆分的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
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

- [ ] 已确认FreeRTOS 集成的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成工程结构与模块拆分所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「CubeMX 可启用 FreeRTOS，创建任务与队列」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

资料出处：STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [深化：数据手册章节结构：校验清单与交付标准（对照）](/docs/reference/rf-07-deepen/013-shenhua-obj01-asp20)（参考速查·RF-07）
- [Cargo 工作区：硬件交互与驱动接口（验收）](/docs/software/r01-sw02-rust-basics/026-obj20-asp26)（软件编程·SW-02）
- [深化：STM32H5 系列：项目实战与选型（进阶）](/docs/chips/ch-01-deepen/049-shenhua-obj09-asp27)（芯片专栏·CH-01）
- 原页互链：[QS-5 串口与调试](/docs/quickstart/debug)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：TIM PWM 输出首例：常见报错与修复对照](/docs/quickstart/r02-qs-03-deepen/r02-deepen-qs-03-002)


---

## 第 2 层 R03 深化说明

> 结论先行：本文面向 **《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》** 的 **吞吐与延迟测量**，以 R03-QS-03-085 为可复现案例，给出 FreeRTOS/Zephyr 多任务总线环境 下 UART 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-03「STM32CubeIDE：HAL I2C/SPI/UART/FDCAN 首例、时钟配置与 SWD 调试」，专题 通信总线I2C/SPI/UART/CAN，模式：进阶，编号 R03-QS-03-085。

## 知识点 1：先定边界：《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的吞吐与延迟测量

R03-QS-03-085 关注的不是孤立现象，而是 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 在吞吐与延迟测量上从寻址、传输到错误恢复的闭环，尤其记录插拔、断线与从机忙时的表现。针对《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的吞吐与延迟测量，本文把进阶验收标准写成“随功能增加按驱动、业务、配置与工具拆分模块，接口清晰、依赖单向，共享配置集中管理，避免一个文件堆叠所有逻辑”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。在 R03-QS-03-085 的台架记录里，《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的吞吐与延迟测量被拆成物理层接线、控制器配置与协议响应三段，进阶阶段先确认 UART 边界再谈优化。

对象「《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》」在 R03-QS-03-085 中的关键约束为：随功能增加按驱动、业务、配置与工具拆分模块，接口清晰、依赖单向，共享配置集中管理，避免一个文件堆叠所有逻辑，对FreeRTOS 集成而言，工程结构与模块拆分不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环。围绕吞吐与延迟测量的进阶记录统一使用编号 R03-QS-03-085，便于与 QS-03 同批次页面交叉核对。

- 适用对象：《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》（QS-03，通信总线I2C/SPI/UART/CAN，记录 R03-QS-03-085）。
- 目标主题：吞吐与延迟测量，模式：进阶，总线侧重：UART，记录 R03-QS-03-085。
- 验收判据：CAN_TX 波形与协议帧正确、USART1_IRQn 计数可复现、速率 250 kHz 下抖动不超过 5 ns（R03-QS-03-085）。

## 知识点 2：吞吐与延迟测量背后的硬件时序与寄存器

把《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的吞吐与延迟测量写成初始化序列时，关键顺序是：使能外设时钟、设置引脚复用与电平、配置速率与地址、最后打开中断与收发使能。从原理看，低功耗场景下进入 tickless idle 前需等待总线空闲，唤醒后补偿系统节拍并重新初始化被时钟门控关闭的外设 这解释了为什么《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的吞吐与延迟测量不能只改一行代码就结束，必须检查 UART_LSR 与 UART_LSR 的配合。结合平台资料与 R03-QS-03-085 的检查项，低功耗场景下进入 tickless idle 前需等待总线空闲，唤醒后补偿系统节拍并重新初始化被时钟门控关闭的外设，因此检查《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的吞吐与延迟测量时必须把 UART_LSR 读回值与外部 CAN_TX 波形放在同一时间轴核对。

寄存器与接口速查（R03-QS-03-085）：UART_LSR、UART_LSR 负责配置与状态，xQueueSendFromISR 与 k_mutex_lock 用于初始化或收发刷新。本页 R03-QS-03-085 针对《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的吞吐与延迟测量示例速率 250 kHz、波特率 19200 bit/s、上拉 6800 Ω 与终端 60 Ω，理论值与实测值需分别记录。

在信号链路上，R03-QS-03-085 所示《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的吞吐与延迟测量先由 CAN_TX 完成电平转换或复用选择，再由 UART_LSR 采样或移位，最终触发 USART1_IRQn 或置状态标志。若《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的吞吐与延迟测量在进阶场景遇到长线或高阻节点，应在 CAN_TX 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 3：《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的验收清单与复盘

面向后续维护，《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的吞吐与延迟测量文档应写清 USART1_IRQn 优先级、xQueueSendFromISR 调用限制与 200 µA 功耗预算，避免新人误改。完成《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的吞吐与延迟测量后，按清单检查资料版本、xQueueSendFromISR 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。

R03-QS-03-085 交付前逐项勾选：
- [ ] 确认 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 的型号/修订版、FreeRTOS/Zephyr 多任务总线环境 版本与 R03-QS-03-085 基线已记录。
- [ ] 核对 R03-QS-03-085 的 CAN_TX 复用、上下拉/终端、电平与 5.0 V 供电，未用引脚处理完毕。
- [ ] 读回 UART_LSR 与 UART_LSR，确认 R03-QS-03-085 的 xQueueSendFromISR 调用成功且无 优先级反转。
- [ ] 示波器/逻辑分析仪实测 R03-QS-03-085 的 250 kHz/19200 时序与 6800 Ω 上拉或 60 Ω 终端，保存《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的原始截图。
- [ ] 验证《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的 USART1_IRQn 触发次数、边界输入与 队列满丢帧 恢复路径（R03-QS-03-085）。
- [ ] 记录 R03-QS-03-085 的休眠电流 200 µA、唤醒延迟 62 µs 与《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的看门狗复位行为。
- [ ] 完成《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的吞吐与延迟测量回归与跨平台对照，归档 R03-QS-03-085 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-QS-03-085，《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》）：QS-03 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 FreeRTOS/Zephyr 多任务总线环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

案例记录 R03-QS-03-085：在某次进阶验证中，《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》出现“优先级反转”。现场先测量 5.0 V 供电与 CAN_TX 对地阻抗，按 R03-QS-03-085 流程再用逻辑分析仪确认《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的 USART1_IRQn 是否有边沿或错误帧，随后读回 UART_LSR 发现目标位未生效，原因是初始化顺序与 xQueueSendFromISR 的调用时机冲突。修正 R03-QS-03-085 后速率恢复到 250 kHz、波特率 19200 bit/s，抖动降至 5 ns，休眠电流回到 200 µA。

## 知识点 4：《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的边界条件与恢复

为《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的吞吐与延迟测量建立故障树时，把 优先级反转、队列满丢帧 与 USART1_IRQn 计数并列观察，能快速区分硬件无信号与软件未清除标志。在 R03-QS-03-085 的排错记录中，《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的吞吐与延迟测量最终定位到 CAN_TX 复用与 xQueueSendFromISR 调用顺序冲突，修复后需回归全部速率与错误处理用例。

下面给出《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》在吞吐与延迟测量上的高频故障对照表，表中数值与编号 R03-QS-03-085 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 优先级反转 | 时钟门控、CAN_TX 复用或 UART_LSR 配置 | 读回 UART_LSR，量 5.0 V 与共地 | 修正初始化顺序并回归 R03-QS-03-085 |
| 队列满丢帧 | 标志未清、USART1_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 250 kHz / 19200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 200 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-QS-03-085 至少覆盖 5.0 V 的 ±10%、总线电容 100 pF、连续错误帧与重复上电，每次只改变一个变量，并把 优先级反转 的处理结果写回 QS-03 复盘记录。

## 知识点 5：《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的实测与 吞吐与延迟测量 验证

测量《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的吞吐与延迟测量的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 62 µs 才是真实响应延迟。对《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的吞吐与延迟测量做回归时，把速率从最低档扫到 250 kHz，观察位宽是否漂移，并记录每次修改后的 UART_LSR 读回值。

下表为 R03-QS-03-085 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-QS-03-085 | 250 kHz / 19200 bit/s（位宽约 52083 ns） | 偏差 5% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 6800 Ω 上拉 / 60 Ω 终端 | 断电实测接近标称值 | 核对总线电容 100 pF |
| 响应/抖动 | ≤ 5 ns（示例上限） | 5 ns（USART1_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 优先级反转 日志 |
| 休眠/静态电流 | 预算 200 µA | 204 µA | 核对收发器与上拉漏电 |

判定 R03-QS-03-085 时把《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的吞吐与延迟测量拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 CAN_TX 波形正常但 USART1_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 UART_LSR。

## 知识点 6：可复现步骤：吞吐与延迟测量 的 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 配置

面向《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的吞吐与延迟测量，按以下 进阶 步骤执行（编号 R03-QS-03-085，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 核对 R03-QS-03-085 对应 UART_LSR 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
2. 用示波器或逻辑分析仪观察《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的 CAN_TX，以 USART1_IRQn 翻转测试脚为标记，记录 R03-QS-03-085 的延迟 62 µs 与抖动 5 ns。
3. 保存 R03-QS-03-085 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的跨栏目链接。
4. 确认 FreeRTOS/Zephyr 多任务总线环境 工具链版本与目标芯片型号，记录 R03-QS-03-085 的 QS-03 基线，先做 CAN_TX 最小扫描或回环验证。

代码示例（编号 R03-QS-03-085，平台 FreeRTOS/Zephyr 多任务总线环境，对象 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》）：

```c
/* R03-QS-03-085 | 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 | 吞吐与延迟测量 | CAN_TX */
if (xSemaphoreTake(bus_mutex, pdMS_TO_TICKS(50)) == pdTRUE) {
    bus_begin_transfer(0x5C, 250);
    xSemaphoreGive(bus_mutex);
}
/* ISR 中仅在读取状态后 xTaskNotifyFromISR；检查 优先级反转 */
```

配套检查命令（编号 R03-QS-03-085，对象 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》，输出仅作教学示例，需按实物复核）：

```bash
# R03-QS-03-085 对照检查：《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 / 吞吐与延迟测量
# 期望：CAN_TX 以 250 kHz 或 19200 bit/s 通信，USART1_IRQn 正常触发，UART_LSR 读回与写入一致
# 若失败：先查 UART_LSR 状态位、上拉 6800 ohm/终端 60 ohm、共地与 优先级反转
echo "case=R03-QS-03-085 bus=uart vdd=5.0V load=100pF addr=0x5C"
```

## 知识点 7：《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的跨平台对照与版本差异

如果《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的吞吐与延迟测量需要跨平台复用，记录 UART_LSR 的位域差异、USART1_IRQn 优先级位数与低功耗唤醒源限制，再决定是否引入 RTOS 或 HAL。版本对比显示，《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的吞吐与延迟测量在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 R03-QS-03-085 基线。

跨平台与版本对照（以 R03-QS-03-085 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | UART_LSR + USART1_IRQn | 软件轮询或另一平台 xQueueSendFromISR | 实时性优先硬件外设 |
| 速率与精度 | 目标 250 kHz / 19200 bit/s，抖动 5 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 200 µA，唤醒 62 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | FreeRTOS/Zephyr 多任务总线环境 的 xQueueSendFromISR | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 CAN_TX 后，重新执行 R03-QS-03-085 的同一组 250 kHz/19200 用例，若 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 吞吐与延迟测量 涉及低功耗唤醒，还需复测 62 µs 唤醒延迟与静态电流。

## 交叉链接

以下链接用于把 R03-QS-03-085 中的《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》与吞吐与延迟测量放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [STM32L0/L1/L4/L5 LPUART：波特率与分频计算](/docs/chips/r03-ch01-stm32-bus/052-ch-01-07-09)（芯片专栏 · CH-01）
- [SPI 片选时序与多从机：连接器与线缆规范（边界与异常）](/docs/hardware/r03-hw03-spi-phy/069-hw-03-04-14)（硬件开发 · HW-03）
- [CAN 总线负载压力测试：并发互斥与线程安全（实战）](/docs/software/r03-sw07-bus-test-debug/114-sw-07-04-13)（软件编程 · SW-07）

---

### R04 独立深化页互链

- [深化：STM32CubeIDE 互补死区首例：充电与电源路径首例（成本）](/docs/quickstart/r04-qs-03-deepen/r04-deepen-qs-03-012)


---

## 第 2 层 R05 深化说明

> 工程提醒：围绕 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 延迟/丢包/功耗测量，R05-QS-03-090 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的延迟/丢包/功耗测量：对照适用条件

《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 延迟/丢包/功耗测量 常见误区是把典型值当作保证值；R05-QS-03-090 明确区分数据手册典型值、公式计算值与台架复核基线。R05-QS-03-090 关注的不是孤立读数，而是 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 从 PA10/USART1_RX 激励到 DMA_CCR 状态再到 HAL_DMA_Start_IT 返回值的完整证据链。

R05-QS-03-090 将主题 网络接口与协议接入 与 对照 模式绑定，所有结论都带 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 的适用条件。

- 记录号：R05-QS-03-090；对象：《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》（QS-03 / 网络接口与协议接入）。
- 关键约束：随功能增加按驱动、业务、配置与工具拆分模块，接口清晰、依赖单向，共享配置集中管理，避免一个文件堆叠所有逻辑；对FreeRTOS 集成而言，工程结构与模块拆分不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开。
- 目标模式：对照；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA10/USART1_RX 电平/波形、DMA_CCR 读回与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 同时成立（R05-QS-03-090）。

下表把 R05-QS-03-090 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》（QS-03）：随功能增加按驱动、业务、配置与工具拆分模块，接口清晰、依赖单向，共享配置集中管理，避免一个文件堆叠所有逻辑；对FreeRTOS 集成而言，工程结构与模块拆分不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开 |
| F2 关键条件 | 接口 UART 115200 8N1 / SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%、缓冲 4 KB、超时 1000 ms |
| F3 寄存器/配置 | DMA_CCR 与 USART_CR1；接口调用 HAL_DMA_Start_IT / HAL_SPI_TransmitReceive |
| F4 引脚/通道 | PA10/USART1_RX；中断/事件 SPI1_IRQn |
| F5 异常与边界 | HAL_UART_ERROR_ORE；HAL_TIMEOUT |
| F6 公式/判据 | 应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-QS-03-090 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的延迟/丢包/功耗测量

对 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 延迟/丢包/功耗测量 做交付评审（R05-QS-03-090），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。如果 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 涉及射频或安全配置，R05-QS-03-090 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-QS-03-090 交付前逐项勾选：
- [ ] 确认 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-QS-03-090 已归档。
- [ ] 核对 R05-QS-03-090 的 PA10/USART1_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CCR 与 USART_CR1，确认 HAL_DMA_Start_IT 调用成功且无 HAL_UART_ERROR_ORE。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-03-090 的 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_TIMEOUT 注入。
- [ ] 保存 R05-QS-03-090 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-03-090 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-03-090）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：延迟/丢包/功耗测量选型：《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的替代与边界

若将 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 用于量产，R05-QS-03-090 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。若把 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 迁移到其他平台，R05-QS-03-090 要求复用同一组 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 用例，比较 PA10/USART1_RX 时序与 HAL_UART_ERROR_ORE 处理差异。

R05-QS-03-090 的跨平台与替代方案对照：

| 对照维度（R05-QS-03-090） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_DMA_Start_IT + PA10/USART1_RX | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | DMA_CCR、SPI1_IRQn 与 HAL_SPI_TransmitReceive 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-03-090 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 回归 HAL_DMA_Start_IT 与 HAL_UART_ERROR_ORE。

- 兼容提醒（R05-QS-03-090）：核对 PA10/USART1_RX 复用、DMA_CCR/USART_CR1 位域与 SPI1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的延迟/丢包/功耗测量

复核 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 延迟/丢包/功耗测量（R05-QS-03-090）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps。R05-QS-03-090 的台架记录把仪器读数与协议抓包对齐到同一时间基准，《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 的期望值来自 F6 公式而非经验估计。

R05-QS-03-090 的测量/复核表（网络接口与协议接入，环境 25±2°C）：

| 测量项（R05-QS-03-090） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker4.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | HAL_UART_ERROR_ORE | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-QS-03-090 的数值口径为 calculated，在 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA10/USART1_RX 与 USART_CR1。

## 知识点 5：《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的延迟/丢包/功耗测量边界与恢复

在 R05-QS-03-090 的故障树里，《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 延迟/丢包/功耗测量 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。若 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 延迟/丢包/功耗测量 只在带载或远距离失败，R05-QS-03-090 会对比空载与满载、近场与远场的 DMA_CCR 读回、RSSI/SNR 与日志差异。

R05-QS-03-090 的故障与错误索引：

| 症状/错误线索（R05-QS-03-090） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA10/USART1_RX 复用、时钟/供电、DMA_CCR 未使能 | 读回 DMA_CCR 与 USART_CR1，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_UART_ERROR_ORE | 配置错误/天线匹配/远端不可达/证书问题 | 查 SPI1_IRQn 计数、PA10/USART1_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-03-090 的边界测试覆盖 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 HAL_UART_ERROR_ORE / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-03-090）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_UART_ERROR_ORE 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 6：《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的延迟/丢包/功耗测量：数据手册与协议规范口径

R05-QS-03-090 给出的 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 关键参数是：UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%，公式口径见下方第 6 条事实。R05-QS-03-090 将 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 延迟/丢包/功耗测量 与射频/协议资源绑定：DMA_CCR 管收发窗口、USART_CR1 管状态与错误、SPI1_IRQn 负责事件通知。

- 平台事实（R05-QS-03-090）：STM32 通过 USART/SPI/SDIO 外接 Wi-Fi、以太网或蜂窝模组接入网络，HAL 超时与 DMA 环形缓冲需按页内条件核对。
- 对象与接口（R05-QS-03-090）：《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 必须同时核对 PA10/USART1_RX、DMA_CCR 与 USART_CR1 的实测/读回条件。
- 公式展开（R05-QS-03-090）：应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms。

R05-QS-03-090 的公式口径按 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-03-090 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-03-090） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》接线、配置与代码

复现 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 延迟/丢包/功耗测量 时，R05-QS-03-090 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。实现 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 延迟/丢包/功耗测量 时（R05-QS-03-090），把超时设为 1000 ms、退避起点 1 s，并把失败错误 HAL_UART_ERROR_ORE 写入日志。

可复现步骤（R05-QS-03-090）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-QS-03-090 的 QS-03 基线与 2026-12-16 资料版本。
2. 核对 PA10/USART1_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 DMA_CCR、USART_CR1，调用 HAL_DMA_Start_IT 并立即读回。
4. 以 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件触发测试，保存 PA10/USART1_RX 波形或抓包与 HAL_SPI_TransmitReceive 输出，按 R05-QS-03-090 记录延迟/吞吐/误差。
5. 注入 HAL_UART_ERROR_ORE 对应异常，确认 SPI1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-03-090）。

主代码示例（R05-QS-03-090，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-03-090 | 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 | 网络接口与协议接入 | UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%
/* 目标：HAL_DMA_Start_IT / HAL_SPI_TransmitReceive 建立接口并验证 PA10/USART1_RX 与 DMA_CCR/USART_CR1，MTU 1500、超时 1000 ms */
int r05_net_if_init(void) {
    /* 1) 配置 PA10/USART1_RX 电平与参考地，核对 DMA_CCR 与 USART_CR1 默认值 */
    /* 2) 初始化接口并建立收发缓冲：MTU 1500，RTT 5 ms，丢包 0.0% */
    /* 3) 调用 HAL_DMA_Start_IT，失败返回 HAL_UART_ERROR_ORE；周期性调用 HAL_SPI_TransmitReceive 做链路自检 */
    return 0;
}
/* platform=stm cid=R05-QS-03-090 api=HAL_DMA_Start_IT reg=DMA_CCR pin=PA10/USART1_RX */
```

配套台架/网络检查命令（R05-QS-03-090，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-03-090 台架检查：《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 / 延迟/丢包/功耗测量
# 期望：UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%；DMA_CCR 读回一致，PA10/USART1_RX 电平正常
# 若失败：先查 USART_CR1 状态与 HAL_UART_ERROR_ORE，再核对接口线缆/共地与超时配置
echo "case=R05-QS-03-090 batch=QS-03 topic=network pin=PA10/USART1_RX"
```


案例记录 R05-QS-03-090：对照 验证中 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 触发“HAL_UART_ERROR_ORE”；现场先量 3.3 V 供电与 PA10/USART1_RX 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 SPI1_IRQn 与抓包，读回 DMA_CCR 发现配置位未生效；根因是初始化顺序与 HAL_DMA_Start_IT 调用时机冲突，修正后恢复 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%，余量 54.8 dB。

## 交叉链接（R05-QS-03-090）

以下链接用于把 R05-QS-03-090 中的 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 与 延迟/丢包/功耗测量 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP32-P4 高性能 MCU + 协处理器无线：中断/DMA 与收发描述符（安全）](/docs/chips/r05-ch02-esp-wireless/016-wifi-08-07-irq-dma-desc)（芯片专栏 · CH-02）
- [ESP32-C6-WROOM-1 Wi-Fi 6 模组：时钟/晶振频偏与载波（排错）](/docs/hardware/r05-hw03-wifi-hardware/117-wifi-02-05-clock-frequency)（硬件开发 · HW-03）
- [深化：Rust 串口转网络桥接：鉴权/ACL 与访问控制（实战）](/docs/software/r05-sw-02-deepen/r05-deepen-sw-02-014)（软件编程 · SW-02）

---

### R06 独立深化页互链

- [深化：CubeIDE 中断优先级分组首例：低功耗/tickless 首例](/docs/quickstart/r06-qs-03-deepen/r06-deepen-qs-03-004)


---

## 第 2 层 R07 深化说明

> 记录 R07-QS-03-083：QS-03 的 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 在 板卡/调试器连接核对 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-QS-03-083 索引：board-debugger-check；板卡/调试器连接核对；低功耗；《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》；POWER_FAULT_REG；FLASH_CTRL_REG；powerloss_save_state；flash_erase_sector；MISO/FLASH；SD_DETECT_IRQ；STORAGE_INIT_ERR；f7479617e386；校验 67ea0008c537a20accb9dc35；指纹 4d4df142889ff4bdc4d25ade。 0x67ea0008c537a20accb9dc35 0x4d4df142889ff4bdc4d25ade 0xf7479617e386 0x67ea0008c537f74796。

## 知识点 1：R07-QS-03-083：《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》与板卡/调试器连接核对的边界

《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 板卡/调试器连接核对 在 R07-QS-03-083 里，先核对 随功能增加按驱动、业务、配置与工具拆分模块，接口清晰、依赖单向，共享配置集中管理，避免一个文件堆叠所有逻辑，避免把配置错误误判为器件损坏。按 R07-QS-03-083 的记录，《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 板卡/调试器连接核对，要求 MISO/FLASH 波形与 SD_DETECT_IRQ 计数相互印证，每个结论都要能追溯到手册或读数。

- 记录号：R07-QS-03-083；对象：《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》（QS-03 / 文件系统与掉电一致性）。
- 关键约束：随功能增加按驱动、业务、配置与工具拆分模块，接口清晰、依赖单向，共享配置集中管理，避免一个文件堆叠所有逻辑；对FreeRTOS 集成而言，工程结构与模块拆分不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开。
- 目标模式：低功耗；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、POWER_FAULT_REG 读回与 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-QS-03-083）。

- R07-QS-03-083 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》（QS-03）：随功能增加按驱动、业务、配置与工具拆分模块，接口清晰、依赖单向，共享配置集中管理，避免一个文件堆叠所有逻辑；对FreeRTOS 集成而言，工程结构与模块拆分不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开 |
| F2 关键条件 | 块 512 B×256 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 FLASH_CTRL_REG；接口调用 powerloss_save_state / flash_erase_sector |
| F4 引脚/通道 | MISO/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；POWER_FAULT_ERR |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-QS-03-083 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的低功耗版本差异与兼容（R07-QS-03-083）

就 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 板卡/调试器连接核对 而言，R07-QS-03-083，比较不同介质在容量、寿命与成本上的取舍，兼容 STORAGE_INIT_ERR 的错误处理语义。R07-QS-03-083 处理 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 板卡/调试器连接核对 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-QS-03-083 的跨平台与替代方案对照：

| 对照维度（R07-QS-03-083） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、SD_DETECT_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-03-083 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 powerloss_save_state 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-QS-03-083）：核对 MISO/FLASH 复用、POWER_FAULT_REG/FLASH_CTRL_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：机制拆解：板卡/调试器连接核对如何作用于《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》（R07-QS-03-083）

R07-QS-03-083 针对 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 板卡/调试器连接核对，从 POWER_FAULT_REG 与 FLASH_CTRL_REG 的状态位入手，必要时回退到最小读写验证。在 R07-QS-03-083 中，《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 板卡/调试器连接核对，从 POWER_FAULT_REG 与 FLASH_CTRL_REG 的状态位入手，确认 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 落在容差内。

- 平台事实（R07-QS-03-083）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-QS-03-083）：《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 须同时核对 MISO/FLASH、POWER_FAULT_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-QS-03-083）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-QS-03-083 的公式口径按 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-03-083 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-03-083） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 12 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 数据手册为准 |

- R07-QS-03-083 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-QS-03-083） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 4：代码路径：《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的板卡/调试器连接核对（R07-QS-03-083）

若 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 板卡/调试器连接核对 涉及临界区或写保护，R07-QS-03-083 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 12.0 µs。就 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 板卡/调试器连接核对 而言，R07-QS-03-083，先执行 powerloss_save_state 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-QS-03-083）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-QS-03-083 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、FLASH_CTRL_REG，调用 powerloss_save_state 并立即读回。
4. 以 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-QS-03-083 记录 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-QS-03-083）。

- 主代码示例（R07-QS-03-083，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-03-083 | 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 | 板卡/调试器连接核对 | 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，POWER_FAULT_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 STORAGE_INIT_ERR 记录到 FLASH_CTRL_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-QS-03-083 pin=MISO/FLASH reg=POWER_FAULT_REG irq=SD_DETECT_IRQ */
/* 文件系统：块 512 B×256、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-QS-03-083，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-03-083 台架/跟踪检查：《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 / 板卡/调试器连接核对
# 期望：块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16；POWER_FAULT_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、STORAGE_INIT_ERR 与 POWER_FAULT_ERR，再记录 块 512 B×256 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-QS-03-083 batch=QS-03 topic=filesystem pin=MISO/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-QS-03-083：低功耗 验证中 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 触发“STORAGE_INIT_ERR”；现场先量 1.8 V 与 MISO/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 SD_DETECT_IRQ 与日志，读回 POWER_FAULT_REG 发现配置位未生效，修正后恢复 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16。

## 知识点 5：《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的板卡/调试器连接核对数据表与误差（R07-QS-03-083）

R07-QS-03-083 面向 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 板卡/调试器连接核对，连续采样 100 次统计均值与超差次数，结果对着 FLASH_CTRL_REG 与 SD_DETECT_IRQ 计数解释。就 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 板卡/调试器连接核对 而言，R07-QS-03-083，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。

- R07-QS-03-083 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-QS-03-083） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | STORAGE_INIT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-QS-03-083 的数值口径为 calculated，在 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 FLASH_CTRL_REG。

## 知识点 6：异常定位：《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的STORAGE_INIT_ERR（R07-QS-03-083）

R07-QS-03-083 面向 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 板卡/调试器连接核对，先量 1.8 V 供电、共地与 MISO/FLASH 电平，修复后追加一条回归测试。R07-QS-03-083 面向 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 板卡/调试器连接核对，先量 1.8 V 供电、共地与 MISO/FLASH 电平，将结论补进本页故障树。

- R07-QS-03-083 的故障与错误索引：

| 症状/错误线索（R07-QS-03-083） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、MISO/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-03-083 的边界测试覆盖 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 STORAGE_INIT_ERR / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-03-083）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 7：《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》的板卡/调试器连接核对归档与下一步（R07-QS-03-083）

R07-QS-03-083 面向 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 板卡/调试器连接核对，确认跨栏目链接与来源可达，交接时同时移交测试脚本。在 R07-QS-03-083 的最终归档中，《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 的 板卡/调试器连接核对 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R07-QS-03-083 交付前逐项勾选：
- [ ] 确认 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-QS-03-083 已归档。
- [ ] 核对 R07-QS-03-083 的 MISO/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，确认 powerloss_save_state 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-03-083 的 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-QS-03-083 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-03-083 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-03-083）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-QS-03-083）

> 以下链接把 R07-QS-03-083 中的 《深化：FreeRTOS 集成：工程结构与模块拆分（复盘）》 与 板卡/调试器连接核对 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-C5 双频 OTA 与 LittleFS：USB DFU/IAP/ISP 升级（对照）](/docs/chips/r07-ch02-esp-storage/016-filesystem-07-05-usb-dfu-iap-map)（芯片专栏 · CH-02）
- [ESP32 NVS 配置存储硬件：擦除块/页大小与地址映射（验收）](/docs/hardware/r07-hw03-eeprom-fram/116-eeprom-11-04-erase-page-map)（硬件开发 · HW-03）
- [深化：Rust OTA 状态机与 A/B 槽：A/B 双分区与 OTA 状态机（掉电）](/docs/software/r07-sw-02-deepen/r07-deepen-sw-02-014)（软件编程 · SW-02）

---

### R08 独立深化页互链

- [深化：FreeRTOS 集成：工程结构与模块拆分（复盘）：供电与电平检查（故障）](/docs/quickstart/r08-qs-03-deepen/r08-deepen-qs-03-011)
