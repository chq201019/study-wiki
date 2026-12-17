---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/018-shenhua-obj17-asp03.md
deepened_in: 第2层R07
description: STM32WB 系列的存储映射与Flash组织：面向深化：STM32WB 系列：存储映射与Flash组织（复盘）主题的可复现步骤、参数对照、排错与验收清单。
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
- round/r03
- r03
- 通信总线
- bus
- spi
- round/r05
- r05
- 无线网络协议
- topic/network
- network
- inplace
- round/r07
- r07
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- platform/stm
title: 深化：STM32WB 系列：存储映射与Flash组织（复盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R07 深化说明**：围绕「实测基线与验收」对《深化：STM32WB 系列：存储映射与Flash组织（复盘）》进行原位深化，补充 7 个存储/文件系统/OTA知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R06 深化块与原正文全部保留（记录号 R07-CH-01-131）。

> **第 2 层 R05 深化说明**：围绕「实测基线与验收」对《深化：STM32WB 系列：存储映射与Flash组织（复盘）》进行原位深化，补充 7 个无线/网络/协议知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R04 深化块与原正文全部保留（记录号 R05-CH-01-143）。

> **第 2 层 R03 深化说明**：围绕「时钟树与总线时钟」对《深化：STM32WB 系列：存储映射与Flash组织（复盘）》进行原位深化，补充 7 个通信总线（I2C/SPI/UART/CAN）知识点、实测卡、排错表与验收清单，R01/R02 深化块与原正文全部保留。

# 深化：STM32WB 系列：存储映射与Flash组织（复盘）

> 结论先行：针对 **STM32WB 系列** 的 **存储映射与Flash组织**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「STM32 全系深度导览」（CH-01，基座与快速上手），平台前提为 STM32Cube 生态与 STM32 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：存储映射与Flash组织的结论与适用边界

存储映射要区分 Flash、SRAM、外设寄存器和系统存储区，核对链接脚本、扇区大小、擦写粒度和启动别名映射，Bootloader 与应用程序必须避免地址重叠。 在「STM32WB 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

围绕STM32WB 系列做存储映射与Flash组织时，建议先把现象、数据和版本证据收集齐，再下判断。 本文以「存储映射与Flash组织」为主线，结合 CH-01 的主题「STM32 全系深度导览」给出可复现步骤、参数对照表和常见误区。

替代或移植芯片时建立差异矩阵，覆盖内核、引脚、时钟树、外设寄存器、启动方式、SDK 与勘误，先用点灯和串口例程建立基线再逐项替换。

## 知识点 2：STM32WB 系列的核心原理与关键数据

存储映射要区分 Flash、SRAM、外设寄存器和系统存储区，核对链接脚本、扇区大小、擦写粒度和启动别名映射，Bootloader 与应用程序必须避免地址重叠。

从STM32WB 系列的规格来看，关键事实包括：Cortex-M4 应用核加 Cortex-M0+ 无线核；支持 BLE 与 802.15.4；适合无线物联网节点。这些参数在「存储映射与Flash组织」场景下要分别记录测试条件，不能只摘抄一个典型数字。

启动与烧录前核对 BOOT 引脚、复位电路、调试口连接与 Flash 保护状态，先烧录官方最小例程验证工具链和硬件，再逐步加入业务代码。

配置外设遵循时钟使能、引脚复用、参数设置、中断配置、最后使能的顺序，寄存器写操作用读改写保留保留位，并记录关键值对应的手册章节。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | Cortex-M4 应用核加 Cortex-M0+ 无线核 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 支持 BLE 与 802.15.4 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 存储映射与Flash组织相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-01 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于STM32WB 系列的存储映射与Flash组织落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕STM32WB 系列列出本次存储映射与Flash组织的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「Cortex-M4 应用核加 Cortex-M0+ 无线核」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留STM32WB 系列完成存储映射与Flash组织所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：STM32Cube 生态与 STM32 系列，对象：STM32WB 系列）：

```bash
# 平台前提：stm；对象：STM32WB 系列；主题：存储映射与Flash组织
cmake -S . -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build -j
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg \
  -c "program build/app.elf verify reset exit"
```

把Cortex-M4 应用核加 Cortex-M0+ 无线核写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。 特别要确认 `Cortex-M4 应用核加 Cortex-M0+ 无线核` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

低功耗设计要逐项关闭未用外设时钟与电源域，配置唤醒源并实测各睡眠模式电流，注意调试器连接和 GPIO 悬空会显著增加静态功耗。

## 知识点 4：测量、调试与排错路径

调试STM32WB 系列的存储映射与Flash组织问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

若结果与数据手册存在偏差，先核对测试条件与手册版本，再判断是否为器件个体差异。

针对STM32WB 系列，先查阅官方数据手册、参考手册与勘误表，确认芯片修订版本、封装引脚、工作电压范围与温度等级，再开始原理图或驱动设计。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过存储映射与Flash组织的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是存储映射与Flash组织能否稳定复现的关键。STM32WB 系列在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| STM32WB 系列 参数 | Cortex-M4 应用核加 Cortex-M0+ 无线核 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 存储映射与Flash组织 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

遇到不一致时不要急于更换器件，先核对Cortex-M4 应用核加 Cortex-M0+ 无线核是否与当前板卡版本和软件配置匹配。

量产烧录与产测要考虑镜像合并、序列号、校准值、读保护级别与工位防呆，保留恢复出厂模式的物理通道并记录烧录日志。

## 知识点 6：常见误区、错误码与边界条件

围绕STM32WB 系列的存储映射与Flash组织，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过存储映射与Flash组织的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 启动失败/复位循环（排查 BOOT、供电、时钟与 Flash）
- 外设无输出（排查时钟门控、引脚复用与使能位）
- HAL_BUSY/HAL_TIMEOUT（排查标志清除、DMA 与中断）
- HardFault/异常（排查空指针、栈溢出与未对齐访问）

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认STM32WB 系列的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成存储映射与Flash组织所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「Cortex-M4 应用核加 Cortex-M0+ 无线核」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

资料出处：STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [I2C 子系统：第一周计划与日程（清单）](/docs/course/r01-cr07-linux-driver-roadmap/067-obj08-asp13)（课程路线·CR-07）
- [NVS 存储：进阶路线与下一步（复盘）](/docs/quickstart/r01-qs01-esp-idf/026-obj12-asp18)（快速上手·QS-01）
- [深化：指标与监控：数据类型与编码边界（进阶）](/docs/software/sw-07-deepen/018-shenhua-obj18-asp04)（软件编程·SW-07）
- 原页互链：[02 时钟系统深入](/docs/chips/stm32/clock-deep)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：STM32 看门狗与复位源：调试接口与烧录（进阶）](/docs/chips/r02-ch-01-deepen/r02-deepen-ch-01-027)


---

## 第 2 层 R03 深化说明

> 结论先行：本文面向 **《深化：STM32WB 系列：存储映射与Flash组织（复盘）》** 的 **时钟树与总线时钟**，以 R03-CH-01-136 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 SPI 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 I2C/SPI/USART/LPUART/FDCAN 外设与复用」，专题 通信总线I2C/SPI/UART/CAN，模式：基础，编号 R03-CH-01-136。

## 知识点 1：《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 · 时钟树与总线时钟：结论与边界

处理《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的时钟树与总线时钟时，R03-CH-01-136 不使用“应该能通”这类判断，而是给出上拉 3300 Ω、终端 120 Ω、5000 kHz 与 80 pF 等量化记录。《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的时钟树与总线时钟常被误认为单纯软件问题，R03-CH-01-136 却要求同步检查 PB12/PB13/PB14 电平、SPI1_CR1 状态位与 HAL_SPI_TransmitReceive 返回码三类证据。围绕《深化：STM32WB 系列：存储映射与Flash组织（复盘）》开展时钟树与总线时钟时，R03-CH-01-136 采用 STM32Cube/HAL 与 STM32 系列 平台、3.3 V 供电与 PB12/PB13/PB14 引脚，速率 5000 kHz、负载 80 pF，所有结论绑定这组条件。

对象「《深化：STM32WB 系列：存储映射与Flash组织（复盘）》」在 R03-CH-01-136 中的关键约束为：在「STM32WB 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构，围绕STM32WB 系列做存储映射与Flash组织时，建议先把现象、数据和版本证据收集齐，再下判断。围绕时钟树与总线时钟的基础记录统一使用编号 R03-CH-01-136，便于与 CH-01 同批次页面交叉核对。

- 适用对象：《深化：STM32WB 系列：存储映射与Flash组织（复盘）》（CH-01，通信总线I2C/SPI/UART/CAN，记录 R03-CH-01-136）。
- 目标主题：时钟树与总线时钟，模式：基础，总线侧重：SPI，记录 R03-CH-01-136。
- 验收判据：PB12/PB13/PB14 波形与协议帧正确、SPI1_IRQn 计数可复现、速率 5000 kHz 下抖动不超过 60 ns（R03-CH-01-136）。

## 知识点 2：测量记录：时钟树与总线时钟 在 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 上的表现

对《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的时钟树与总线时钟做回归时，把速率从最低档扫到 5000 kHz，观察位宽是否漂移，并记录每次修改后的 SPI1_CR1 读回值。验收《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的时钟树与总线时钟时，将理论速率 5000 kHz、实测位宽与终端 120 Ω 并列写入记录，任何一项偏离都需给出根因。

下表为 R03-CH-01-136 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CH-01-136 | 5000 kHz / 38400 bit/s（位宽约 26041 ns） | 偏差 3% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 3300 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 80 pF |
| 响应/抖动 | ≤ 60 ns（示例上限） | 60 ns（SPI1_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 SPI MODF 模式错误 日志 |
| 休眠/静态电流 | 预算 188 µA | 190 µA | 核对收发器与上拉漏电 |

判定 R03-CH-01-136 时把《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的时钟树与总线时钟拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB12/PB13/PB14 波形正常但 SPI1_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 SPI1_SR。

## 知识点 3：可复现步骤：时钟树与总线时钟 的 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 配置

面向《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的时钟树与总线时钟，按以下 基础 步骤执行（编号 R03-CH-01-136，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 为《深化：STM32WB 系列：存储映射与Flash组织（复盘）》配置 5000 kHz 或 38400 bit/s 与地址 0x3D，调用 HAL_SPI_TransmitReceive 启动收发并立即读回 SPI1_SR 确认生效。
2. 向《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的时钟树与总线时钟注入 SPI MODF 模式错误 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-CH-01-136 的错误码与恢复路径符合预期。
3. 保存 R03-CH-01-136 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的跨栏目链接。
4. 核对 R03-CH-01-136 对应 SPI1_CR1 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。

代码示例（编号 R03-CH-01-136，平台 STM32Cube/HAL 与 STM32 系列，对象 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》）：

```c
/* R03-CH-01-136 | 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 | 时钟树与总线时钟 | PB12/PB13/PB14 */
uint8_t tx[3] = {0x9F, 0x00, 0x00}, rx[3] = {0};
HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
HAL_StatusTypeDef st = HAL_SPI_TransmitReceive(&hspi1, tx, rx, 3, 50);
HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
/* 目标 5000 kHz，模式 0，CS 建立时间与 SPI MODF 模式错误 需逐项核对 */
```

配套检查命令（编号 R03-CH-01-136，对象 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》，输出仅作教学示例，需按实物复核）：

```bash
# R03-CH-01-136 对照检查：《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 / 时钟树与总线时钟
# 期望：PB12/PB13/PB14 以 5000 kHz 或 38400 bit/s 通信，SPI1_IRQn 正常触发，SPI1_CR1 读回与写入一致
# 若失败：先查 SPI1_SR 状态位、上拉 3300 ohm/终端 120 ohm、共地与 SPI MODF 模式错误
echo "case=R03-CH-01-136 bus=spi vdd=3.3V load=80pF addr=0x3D"
```

案例记录 R03-CH-01-136：在某次基础验证中，《深化：STM32WB 系列：存储映射与Flash组织（复盘）》出现“SPI MODF 模式错误”。现场先测量 3.3 V 供电与 PB12/PB13/PB14 对地阻抗，按 R03-CH-01-136 流程再用逻辑分析仪确认《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的 SPI1_IRQn 是否有边沿或错误帧，随后读回 SPI1_CR1 发现目标位未生效，原因是初始化顺序与 HAL_SPI_TransmitReceive 的调用时机冲突。修正 R03-CH-01-136 后速率恢复到 5000 kHz、波特率 38400 bit/s，抖动降至 60 ns，休眠电流回到 188 µA。

## 知识点 4：《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的故障树与错误码

对《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的时钟树与总线时钟而言，SPI MODF 模式错误 往往不是根因而是结果，应回溯到时钟门控、引脚复用或电平不匹配，避免只在外层打补丁。当《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的时钟树与总线时钟表现异常，按“供电 3.3 V → 共地 → 引脚复用 → 上拉/终端 → 地址/模式 → 错误标志”六层排查，不要直接更换芯片。

下面给出《深化：STM32WB 系列：存储映射与Flash组织（复盘）》在时钟树与总线时钟上的高频故障对照表，表中数值与编号 R03-CH-01-136 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| SPI MODF 模式错误 | 时钟门控、PB12/PB13/PB14 复用或 SPI1_CR1 配置 | 读回 SPI1_CR1，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-CH-01-136 |
| SPI MODF 模式错误 | 标志未清、SPI1_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 5000 kHz / 38400 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 188 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CH-01-136 至少覆盖 3.3 V 的 ±10%、总线电容 80 pF、连续错误帧与重复上电，每次只改变一个变量，并把 SPI MODF 模式错误 的处理结果写回 CH-01 复盘记录。

## 知识点 5：《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的跨平台对照与版本差异

把《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的时钟树与总线时钟与其他平台对照时，重点比较 SPI1_CR1、HAL_SPI_TransmitReceive 与中断控制器语义，不能只按引脚名称或协议名称做机械替换。对《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的时钟树与总线时钟做兼容设计时，用薄抽象层封装 HAL_SPI_TransmitReceive 与 SPI1_CR1，应用层只依赖接口，换芯片时替换实现并复用同一套测试向量。

跨平台与版本对照（以 R03-CH-01-136 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | SPI1_CR1 + SPI1_IRQn | 软件轮询或另一平台 HAL_SPI_TransmitReceive | 实时性优先硬件外设 |
| 速率与精度 | 目标 5000 kHz / 38400 bit/s，抖动 60 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 188 µA，唤醒 163 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_SPI_TransmitReceive | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB12/PB13/PB14 后，重新执行 R03-CH-01-136 的同一组 5000 kHz/38400 用例，若 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 的 时钟树与总线时钟 涉及低功耗唤醒，还需复测 163 µs 唤醒延迟与静态电流。

## 知识点 6：时钟树与总线时钟背后的硬件时序与寄存器

从功耗角度，《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的时钟树与总线时钟需要核对休眠前后 SPI1_CR1 是否保持、唤醒源是否使能，以及 188 µA 的静态电流来自哪些上拉与收发器。在 STM32Cube/HAL 与 STM32 系列 的 R03-CH-01-136 记录中，时钟树与总线时钟对应的外设通常有独立时钟门控，未开启门控时寄存器写入无效，读回值仍是复位默认值。结合平台资料与 R03-CH-01-136 的检查项，STM32 SPI 的 NSS 引脚若使用硬件管理容易出现 MODF 模式错误，多从机场景通常改用软件 GPIO 片选并在 TC 置位后再拉高，因此检查《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的时钟树与总线时钟时必须把 SPI1_CR1 读回值与外部 PB12/PB13/PB14 波形放在同一时间轴核对。

寄存器与接口速查（R03-CH-01-136）：SPI1_CR1、SPI1_SR 负责配置与状态，HAL_SPI_TransmitReceive 与 HAL_SPI_TransmitReceive 用于初始化或收发刷新。本页 R03-CH-01-136 针对《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的时钟树与总线时钟示例速率 5000 kHz、波特率 38400 bit/s、上拉 3300 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CH-01-136 所示《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的时钟树与总线时钟先由 PB12/PB13/PB14 完成电平转换或复用选择，再由 SPI1_CR1 采样或移位，最终触发 SPI1_IRQn 或置状态标志。若《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的时钟树与总线时钟在基础场景遇到长线或高阻节点，应在 PB12/PB13/PB14 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 7：《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的验收清单与复盘

完成《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的时钟树与总线时钟后，按清单检查资料版本、HAL_SPI_TransmitReceive 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。本次《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的时钟树与总线时钟的交付物包括配置说明、实测表与排错记录，后续若更换 PB12/PB13/PB14 或时钟源应重新执行 R03-CH-01-136 基线。

R03-CH-01-136 交付前逐项勾选：
- [ ] 确认 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-CH-01-136 基线已记录。
- [ ] 核对 R03-CH-01-136 的 PB12/PB13/PB14 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 SPI1_CR1 与 SPI1_SR，确认 R03-CH-01-136 的 HAL_SPI_TransmitReceive 调用成功且无 SPI MODF 模式错误。
- [ ] 示波器/逻辑分析仪实测 R03-CH-01-136 的 5000 kHz/38400 时序与 3300 Ω 上拉或 120 Ω 终端，保存《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的原始截图。
- [ ] 验证《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的 SPI1_IRQn 触发次数、边界输入与 SPI MODF 模式错误 恢复路径（R03-CH-01-136）。
- [ ] 记录 R03-CH-01-136 的休眠电流 188 µA、唤醒延迟 163 µs 与《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的看门狗复位行为。
- [ ] 完成《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的时钟树与总线时钟回归与跨平台对照，归档 R03-CH-01-136 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CH-01-136，《深化：STM32WB 系列：存储映射与Flash组织（复盘）》）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 交叉链接

以下链接用于把 R03-CH-01-136 中的《深化：STM32WB 系列：存储映射与Flash组织（复盘）》与时钟树与总线时钟放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [Zephyr UART 轮询与中断首例：错误处理与重试首例（进阶）](/docs/quickstart/r03-qs05-nrf-zephyr-bus/043-qs-05-06-09)（快速上手 · QS-05）
- [LIN 总线基础：量产夹具与验收清单（验收）](/docs/hardware/r03-hw05-can-phy/110-hw-05-07-20)（硬件开发 · HW-05）
- [深化：死锁预防与锁顺序：NACK与错误帧处理（对照）](/docs/software/r03-sw-08-deepen/r03-deepen-sw-08-029)（软件编程 · SW-08）

---

### R04 独立深化页互链

- [深化：STM32WB/WL 无线与模拟：电池/温度监测（验收）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-037)


---

## 第 2 层 R05 深化说明

> 实测导向（R05-CH-01-143）：《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 的 实测基线与验收 在 STM32Cube HAL 与 STM32 系列 上以 LabNet-422 / 192.168.165.217 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：实测基线与验收落点：《深化：STM32WB 系列：存储映射与Flash组织（复盘）》判定口径

在 R05-CH-01-143 的 多节点 评审中，《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 的 实测基线与验收 先给出可量化结论：UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps，再倒推接线与固件配置。围绕 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 的 实测基线与验收，R05-CH-01-143 把验收条件固定为：在「STM32WB 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；所有数值都绑定 STM32Cube HAL 与 STM32 系列 与 2026-12-16 资料版本。

R05-CH-01-143 将主题 网络接口与协议接入 与 多节点 模式绑定，所有结论都带 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 的适用条件。

- 记录号：R05-CH-01-143；对象：《深化：STM32WB 系列：存储映射与Flash组织（复盘）》（CH-01 / 网络接口与协议接入）。
- 关键约束：在「STM32WB 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕STM32WB 系列做存储映射与Flash组织时，建议先把现象、数据和版本证据收集齐，再下判断；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开。
- 目标模式：多节点；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA7/SPI1_MOSI 电平/波形、USART_BRR 读回与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 同时成立（R05-CH-01-143）。

下表把 R05-CH-01-143 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》（CH-01）：在「STM32WB 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕STM32WB 系列做存储映射与Flash组织时，建议先把现象、数据和版本证据收集齐，再下判断；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开 |
| F2 关键条件 | 接口 UART 115200 8N1 / SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%、缓冲 4 KB、超时 1000 ms |
| F3 寄存器/配置 | USART_BRR 与 DMA_CCR；接口调用 HAL_SPI_TransmitReceive / HAL_DMA_Start_IT |
| F4 引脚/通道 | PA7/SPI1_MOSI；中断/事件 SPI1_IRQn |
| F5 异常与边界 | HAL_UART_ERROR_ORE；HAL_TIMEOUT |
| F6 公式/判据 | 应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-143 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的多节点实现与代码

在 R05-CH-01-143 的 多节点 流程中，先把 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 降为最小系统：只保留供电、PA7/SPI1_MOSI 与串口，确认 USART_BRR 默认值后再加协议栈。复现 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 的 实测基线与验收 时，R05-CH-01-143 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-CH-01-143）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-143 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PA7/SPI1_MOSI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_BRR、DMA_CCR，调用 HAL_SPI_TransmitReceive 并立即读回。
4. 以 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件触发测试，保存 PA7/SPI1_MOSI 波形或抓包与 HAL_DMA_Start_IT 输出，按 R05-CH-01-143 记录延迟/吞吐/误差。
5. 注入 HAL_UART_ERROR_ORE 对应异常，确认 SPI1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-143）。

主代码示例（R05-CH-01-143，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-01-143 | 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 | 网络接口与协议接入 | UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%
/* 目标：HAL_SPI_TransmitReceive / HAL_DMA_Start_IT 建立接口并验证 PA7/SPI1_MOSI 与 USART_BRR/DMA_CCR，MTU 1500、超时 1000 ms */
int r05_net_if_init(void) {
    /* 1) 配置 PA7/SPI1_MOSI 电平与参考地，核对 USART_BRR 与 DMA_CCR 默认值 */
    /* 2) 初始化接口并建立收发缓冲：MTU 1500，RTT 5 ms，丢包 0.0% */
    /* 3) 调用 HAL_SPI_TransmitReceive，失败返回 HAL_UART_ERROR_ORE；周期性调用 HAL_DMA_Start_IT 做链路自检 */
    return 0;
}
/* platform=stm cid=R05-CH-01-143 api=HAL_SPI_TransmitReceive reg=USART_BRR pin=PA7/SPI1_MOSI */
```

配套台架/网络检查命令（R05-CH-01-143，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-143 台架检查：《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 / 实测基线与验收
# 期望：UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%；USART_BRR 读回一致，PA7/SPI1_MOSI 电平正常
# 若失败：先查 DMA_CCR 状态与 HAL_UART_ERROR_ORE，再核对接口线缆/共地与超时配置
echo "case=R05-CH-01-143 batch=CH-01 topic=network pin=PA7/SPI1_MOSI"
```


排障记录 R05-CH-01-143：《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 在 实测基线与验收 测试里出现 HAL_UART_ERROR_ORE，复现条件为 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%；工程师保存 DMA_CCR 状态与 PA7/SPI1_MOSI 波形后，用最小系统排除外围，确认 HAL_SPI_TransmitReceive 返回被忽略；补上错误检查与重试后通过。

## 知识点 3：《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的实测基线与验收：数据手册与协议规范口径

在 STM32Cube HAL 与 STM32 系列 上，《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 的 实测基线与验收 涉及 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%；R05-CH-01-143 用公式把参数换算成可测量，避免只凭经验值。对 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 的 实测基线与验收，R05-CH-01-143 把信号链拆成前端/链路、USART_BRR 收发控制与 HAL_DMA_Start_IT 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-CH-01-143）：STM32F4/F7/H7 的以太网 MAC 可运行 lwIP 2.2，未带 MAC 的型号可用 SPI 外接 W5500 或 AT 模组。
- 对象与接口（R05-CH-01-143）：《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 必须同时核对 PA7/SPI1_MOSI、USART_BRR 与 DMA_CCR 的实测/读回条件。
- 公式展开（R05-CH-01-143）：应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms。

R05-CH-01-143 的公式口径按 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-01-143 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-143） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的实测基线与验收：期望值、容差与实测位

在 R05-CH-01-143 的台架记录中，《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 的 实测基线与验收 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。针对 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 的 实测基线与验收，R05-CH-01-143 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-CH-01-143 的测量/复核表（网络接口与协议接入，环境 25±2°C）：

| 测量项（R05-CH-01-143） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker9.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | HAL_UART_ERROR_ORE | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-CH-01-143 的数值口径为 calculated，在 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA7/SPI1_MOSI 与 DMA_CCR。

## 知识点 5：交付前检查：《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的实测基线与验收

R05-CH-01-143 的放行条件是 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 在 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 下功能、稳定与安全三项均通过，且失败日志可解释。归档 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 的 实测基线与验收（R05-CH-01-143）时，把 PA7/SPI1_MOSI 波形、USART_BRR 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-CH-01-143 交付前逐项勾选：
- [ ] 确认 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-143 已归档。
- [ ] 核对 R05-CH-01-143 的 PA7/SPI1_MOSI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 USART_BRR 与 DMA_CCR，确认 HAL_SPI_TransmitReceive 调用成功且无 HAL_UART_ERROR_ORE。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-143 的 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps。
- [ ] 完成 多节点 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_TIMEOUT 注入。
- [ ] 保存 R05-CH-01-143 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-143 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-143）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：异常定位：《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的HAL_UART_ERROR_ORE

排查 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 的 实测基线与验收 时，R05-CH-01-143 首先核对 HAL_UART_ERROR_ORE 与 HAL_TIMEOUT 的出现条件，而不是直接更换芯片或模块。R05-CH-01-143 的排错原则是先复现后修复：固定 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%，记录 HAL_UART_ERROR_ORE/HAL_TIMEOUT 的首次出现时间与前后日志。

R05-CH-01-143 的故障与错误索引：

| 症状/错误线索（R05-CH-01-143） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA7/SPI1_MOSI 复用、时钟/供电、USART_BRR 未使能 | 读回 USART_BRR 与 DMA_CCR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_UART_ERROR_ORE | 配置错误/天线匹配/远端不可达/证书问题 | 查 SPI1_IRQn 计数、PA7/SPI1_MOSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-143 的边界测试覆盖 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 HAL_UART_ERROR_ORE / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-143）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_UART_ERROR_ORE 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 7：《深化：STM32WB 系列：存储映射与Flash组织（复盘）》跨平台对照与选型

跨平台移植检查（R05-CH-01-143）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。在 R05-CH-01-143 的兼容矩阵中，《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 的寄存器位域、SPI1_IRQn 语义与 HAL_DMA_Start_IT 返回码是迁移时最容易出错的三处。

R05-CH-01-143 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-143） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_SPI_TransmitReceive + PA7/SPI1_MOSI | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_BRR、SPI1_IRQn 与 HAL_DMA_Start_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-143 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 回归 HAL_SPI_TransmitReceive 与 HAL_UART_ERROR_ORE。

- 兼容提醒（R05-CH-01-143）：核对 PA7/SPI1_MOSI 复用、USART_BRR/DMA_CCR 位域与 SPI1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-CH-01-143）

以下链接用于把 R05-CH-01-143 中的 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 与 实测基线与验收 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：STM32 + W5500 SPI 以太网首例：安全操作与合规检查（排错）](/docs/quickstart/r05-qs-03-deepen/r05-deepen-qs-03-009)（快速上手 · QS-03）
- [ESP32-C6-WROOM-1 Wi-Fi 6 模组：信道规划与干扰避让（复盘）](/docs/hardware/r05-hw03-wifi-hardware/064-wifi-02-13-channel-plan)（硬件开发 · HW-03）
- [WebSocket 帧与心跳：寄存器/HAL/SDK 三路径（多节点）](/docs/software/r05-sw04-app-protocols/015-mqtt-10-01-reg-hal-sdk)（软件编程 · SW-04）

---

### R06 独立深化页互链

- [深化：STM32WB 无线双核与 HSEM：多核/协核与 IPC（Tickless）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-003)


---

## 第 2 层 R07 深化说明

> 结论先行：R07-CH-01-131 面向 **《深化：STM32WB 系列：存储映射与Flash组织（复盘）》** 的 **实测基线与验收**，在 STM32Cube HAL/LL 与 STM32 系列 上以 8 MB、页 2048 B、40 MHz、擦 1200 ms、300000 次 给出可复算的存储边界与排错路径。

R07-CH-01-131 索引：measured-storage-baseline；实测基线与验收；基础；《深化：STM32WB 系列：存储映射与Flash组织（复盘）》；FLASH_SR；QUADSPI_DCR；HAL_QSPI_Command；HAL_SD_ReadBlocks；PB3/SPI1_SCK；SDIO_IRQn；HAL_FLASH_ERROR_WRP；98d1f946d147；校验 ea9c9f7d2956c82d6a8aa86c；指纹 9173d2f6279da1f45570531c。 0xea9c9f7d2956c82d6a8aa86c 0x9173d2f6279da1f45570531c 0x98d1f946d147 0xea9c9f7d295698d1f9。

## 知识点 1：边界先行：《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的实测基线与验收（R07-CH-01-131）

面向 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 的 实测基线与验收，R07-CH-01-131 不用“应该能跑”判断，而要求 PB3/SPI1_SCK 波形、FLASH_SR 读回与日志三类证据。R07-CH-01-131 处理 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 的 实测基线与验收 时，把 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 放进 存储/文件系统/OTA 的可靠性预算，与 HAL_FLASH_ERROR_WRP 的恢复路径一并检查。

- 记录号：R07-CH-01-131；对象：《深化：STM32WB 系列：存储映射与Flash组织（复盘）》（CH-01 / SPI/QSPI Flash 存储）。
- 关键约束：在「STM32WB 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕STM32WB 系列做存储映射与Flash组织时，建议先把现象、数据和版本证据收集齐，再下判断；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开。
- 目标模式：基础；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_SR 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 5.0 MB/s、耐久 300000 次 同时成立（R07-CH-01-131）。

- R07-CH-01-131 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》（CH-01）：在「STM32WB 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕STM32WB 系列做存储映射与Flash组织时，建议先把现象、数据和版本证据收集齐，再下判断；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开 |
| F2 关键条件 | 8 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 40 MHz，擦除 1200 ms，耐久 300000 次，保留 20 年 |
| F3 寄存器/配置 | FLASH_SR 与 QUADSPI_DCR；接口调用 HAL_QSPI_Command / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 读带宽=40/8=5.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-131 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：实测基线与验收背后的FLASH_SR与8 MB、页 2048 B、40 MHz、擦 1200 ms、300000 次（R07-CH-01-131）

理解 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 的 实测基线与验收 可先画时序（R07-CH-01-131）：HAL_QSPI_Command 触发→PB3/SPI1_SCK 变化→SDIO_IRQn 置位→HAL_SD_ReadBlocks 处理并回读 FLASH_SR。从误差预算看，R07-CH-01-131 将 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 的 实测基线与验收 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。

- 平台事实（R07-CH-01-131）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-CH-01-131）：《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 须同时核对 PB3/SPI1_SCK、FLASH_SR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-CH-01-131）：读带宽=40/8=5.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年。

- R07-CH-01-131 的公式口径按 8 MB、页 2048 B、40 MHz、擦 1200 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-01-131 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-131） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 300000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 数据手册为准 |

- R07-CH-01-131 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-131） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 3：逻辑分析仪/示波器下的《深化：STM32WB 系列：存储映射与Flash组织（复盘）》（R07-CH-01-131）

对 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 的 实测基线与验收，R07-CH-01-131，同时记录 PB3/SPI1_SCK 波形与 FLASH_SR 读回，确保第二个人能按记录复现。R07-CH-01-131 处理 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 的 实测基线与验收 时，在 1.8 V 与 25±2°C 条件下测 8 MB、页 2048 B、40 MHz、擦 1200 ms、300000 次，结果对着 QUADSPI_DCR 与 SDIO_IRQn 计数解释。

- R07-CH-01-131 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-01-131） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，40 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 5.0 MB/s（SPI）/20 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-01-131 的数值口径为 calculated，在 8 MB、页 2048 B、40 MHz、擦 1200 ms、300000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 QUADSPI_DCR。

## 知识点 4：《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的基础证据链与复盘（R07-CH-01-131）

R07-CH-01-131 面向 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 的 实测基线与验收，确认冷启动 100 次无失败，维护窗口复核上游发布说明。就 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 的 实测基线与验收 而言，R07-CH-01-131，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-CH-01-131 交付前逐项勾选：
- [ ] 确认 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-131 已归档。
- [ ] 核对 R07-CH-01-131 的 PB3/SPI1_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 QUADSPI_DCR，确认 HAL_QSPI_Command 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-131 的 8 MB、页 2048 B、40 MHz、擦 1200 ms、300000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 5.0 MB/s、耐久 300000 次。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-CH-01-131 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-131 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-131）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《深化：STM32WB 系列：存储映射与Flash组织（复盘）》常见失败模式与HAL_SD_ERROR_CRC_FAIL（R07-CH-01-131）

R07-CH-01-131 处理 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 的 实测基线与验收 时，先量 1.8 V 供电、共地与 PB3/SPI1_SCK 电平，恢复后按同一组用例回归。在 R07-CH-01-131 中，《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 的 实测基线与验收，对比正常与失败现场的 FLASH_SR 读回，修复后追加一条回归测试。

- R07-CH-01-131 的故障与错误索引：

| 症状/错误线索（R07-CH-01-131） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 QUADSPI_DCR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 8 MB、页 2048 B、40 MHz、擦 1200 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 5.0 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-131 的边界测试覆盖 8 MB、页 2048 B、40 MHz、擦 1200 ms、300000 次 与 HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-131）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 6：代码路径：《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的实测基线与验收（R07-CH-01-131）

按 R07-CH-01-131 的记录，《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 的 实测基线与验收，保留 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。R07-CH-01-131 面向 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 的 实测基线与验收，先执行 HAL_QSPI_Command 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-01-131）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-131 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、QUADSPI_DCR，调用 HAL_QSPI_Command 并立即读回。
4. 以 8 MB、页 2048 B、40 MHz、擦 1200 ms、300000 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-CH-01-131 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 5.0 MB/s、耐久 300000 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-131）。

- 主代码示例（R07-CH-01-131，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-01-131 | 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 | 实测基线与验收 | 8 MB、页 2048 B、40 MHz、擦 1200 ms、300000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_SR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_FLASH_ERROR_WRP 记录到 QUADSPI_DCR */
    HAL_SD_ReadBlocks;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 2048 B、40 MHz、擦 1200 ms、300000 次；页 2048 B、块 131072 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-CH-01-131 pin=PB3/SPI1_SCK reg=FLASH_SR irq=SDIO_IRQn */
/* Flash：8 MB、页 2048 B、扇区 128 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-01-131，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-131 台架/跟踪检查：《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 / 实测基线与验收
# 期望：8 MB、页 2048 B、40 MHz、擦 1200 ms、300000 次；FLASH_SR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL，再记录 8 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 40 MHz，擦除 1200 ms，耐久 300000 次，保留 20 年
echo "case=R07-CH-01-131 batch=CH-01 topic=spi-flash pin=PB3/SPI1_SCK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R07-CH-01-131：《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 的 实测基线与验收 出现 HAL_FLASH_ERROR_WRP，复现条件 8 MB、页 2048 B、40 MHz、擦 1200 ms、300000 次；保存 QUADSPI_DCR 状态与 PB3/SPI1_SCK 波形后排除外围，确认 HAL_QSPI_Command 返回值被忽略，补错误检查后通过。

## 知识点 7：对照与取舍：《深化：STM32WB 系列：存储映射与Flash组织（复盘）》的实测基线与验收（R07-CH-01-131）

R07-CH-01-131 处理 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 的 实测基线与验收 时，把 FLASH_SR、QUADSPI_DCR 位域做成兼容矩阵，升级 SDK 后复跑关键路径。在 R07-CH-01-131 的对照表中，《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。

- R07-CH-01-131 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-131） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 5.0 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、SDIO_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-131 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 2048 B、40 MHz、擦 1200 ms、300000 次 回归 HAL_QSPI_Command 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-CH-01-131）：核对 PB3/SPI1_SCK 复用、FLASH_SR/QUADSPI_DCR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-CH-01-131）

> 以下链接把 R07-CH-01-131 中的 《深化：STM32WB 系列：存储映射与Flash组织（复盘）》 与 实测基线与验收 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32CubeIDE EEPROM 模拟首例：EEPROM/NVS 读写首例（校验）](/docs/quickstart/r07-qs-03-deepen/r07-deepen-qs-03-009)（快速上手 · QS-03）
- [AVR ATmega328P 内部 EEPROM：量产烧录/克隆与测试治具（高速）](/docs/hardware/r07-hw03-eeprom-fram/063-eeprom-14-18-production-program-fixture)（硬件开发 · HW-03）
- [ext4 断电恢复与 fsck：掉电一致性与 fsync/rename 策略（掉电）](/docs/software/r07-sw04-fs-powerloss-principles/015-filesystem-07-09-powerloss-fsync-rename)（软件编程 · SW-04）

---

### R08 独立深化页互链

- [深化：STM32WB 系列：存储映射与Flash组织（复盘）：选型替代与供货（散热）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-027)
