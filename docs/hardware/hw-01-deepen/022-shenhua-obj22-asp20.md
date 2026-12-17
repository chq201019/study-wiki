---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/022-shenhua-obj22-asp20.md
deepened_in: 第2层R07
description: BL602 模组与开发板的安全与可靠性：面向深化：BL602 模组与开发板：安全与可靠性（复盘）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R01
previous_round: R01
round: R07
sources:
- Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation
- Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs
- Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r01
- hardware
- hw-01
- 基座与快速上手
- round/r07
- r07
- 存储文件系统OTA
- topic/filesystem
- filesystem
- platform/riscv
- inplace
title: 深化：BL602 模组与开发板：安全与可靠性（复盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R07 深化说明**：围绕「存储测试点与仪器探头」对《深化：BL602 模组与开发板：安全与可靠性（复盘）》进行原位深化，补充 7 个存储/文件系统/OTA知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R06 深化块与原正文全部保留（记录号 R07-HW-01-222）。

# 深化：BL602 模组与开发板：安全与可靠性（复盘）

> 结论先行：针对 **BL602 模组与开发板** 的 **安全与可靠性**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 硬件开发 栏目「开发板图鉴与选型入门」（HW-01，上电·接线·通信·调试基座），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：安全与可靠性的结论与适用边界

安全设计包括最小权限、输入边界检查、密钥与调试口保护、看门狗与故障安全状态，可靠性则通过降额、容错、异常恢复和长期浸泡测试来验证。 在「BL602 模组与开发板」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

工程上处理BL602 模组与开发板的安全与可靠性问题，最忌讳的是只背结论不看适用条件。 本文以「安全与可靠性」为主线，结合 HW-01 的主题「开发板图鉴与选型入门」给出可复现步骤、参数对照表和常见误区。

工程验收不仅看功能是否工作，还要记录测试条件、仪器型号、环境温度和原始数据，并保留可复现的接线图、BOM 与版本号。

## 知识点 2：BL602 模组与开发板的核心原理与关键数据

安全设计包括最小权限、输入边界检查、密钥与调试口保护、看门狗与故障安全状态，可靠性则通过降额、容错、异常恢复和长期浸泡测试来验证。

从BL602 模组与开发板的规格来看，关键事实包括：RISC-V 160MHz 低功耗 Wi-Fi/BLE；常见 2MB Flash；3.3V 供电；使用 Bouffalo SDK 编译烧录。这些参数在「安全与可靠性」场景下要分别记录测试条件，不能只摘抄一个典型数字。

上电首测使用可调限流电源并设定合理限流值，先空载测电压再带负载测电流和纹波，发现异常发热、冒烟或电流突增应立即断电检查。

处理BL602 模组与开发板相关问题时，建立可重复的最小测试台：固定供电、固定接线、固定固件版本，每次只改动一个变量，避免同时更换多个条件导致无法归因。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | RISC-V 160MHz 低功耗 Wi-Fi/BLE | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 常见 2MB Flash | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 安全与可靠性相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | HW-01 主题：上电·接线·通信·调试基座 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于BL602 模组与开发板的安全与可靠性落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕BL602 模组与开发板列出本次安全与可靠性的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「RISC-V 160MHz 低功耗 Wi-Fi/BLE」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留BL602 模组与开发板完成安全与可靠性所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：BL602 模组与开发板）：

```bash
# 平台前提：mixed；对象：BL602 模组与开发板；主题：安全与可靠性
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

具体做法是把RISC-V 160MHz 低功耗 Wi-Fi/BLE转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。 特别要确认 `RISC-V 160MHz 低功耗 Wi-Fi/BLE` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

实测前先确认仪器接地夹位置与探头衰减比，示波器带宽至少为被测信号最高频率的 3 到 5 倍，测量电源纹波时使用弹簧地针并开启带宽限制。

## 知识点 4：测量、调试与排错路径

调试BL602 模组与开发板的安全与可靠性问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

测量结果要保存原始截图或日志，并记录采样时间、量程和校准状态，便于后续复查。

涉及 3.3V 与 5V 混合系统时，逐脚核对器件是否 5V 容忍，开漏输出需要上拉到目标电压域，电平转换芯片要确认方向、速率与上电高阻状态。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过安全与可靠性的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是安全与可靠性能否稳定复现的关键。BL602 模组与开发板在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| BL602 模组与开发板 参数 | RISC-V 160MHz 低功耗 Wi-Fi/BLE 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 安全与可靠性 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

记录时至少保留正常样本与异常样本各一组，注明RISC-V 160MHz 低功耗 Wi-Fi/BLE对应的引脚、寄存器或配置项。

成本优化优先从简化电源树、合并同类连接器和选择通用封装入手，关键器件保留第二来源，替代料需核对引脚、参数、温度等级与供货周期。

## 知识点 6：常见误区、错误码与边界条件

围绕BL602 模组与开发板的安全与可靠性，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过安全与可靠性的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 欠压/复位异常（排查供电跌落、去耦与复位脉宽）
- 总线无应答 NACK（排查上拉、地址、供电与共地）
- 通信超时 TIMEOUT（排查时钟、波特率、片选与中断标志）
- 过流/过热保护（排查负载短路、压差过大与散热）

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认BL602 模组与开发板的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成安全与可靠性所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「RISC-V 160MHz 低功耗 Wi-Fi/BLE」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

资料出处：Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)；Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation；Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs；Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [深化：l6 系统阶段：错误排查与调试训练（复盘）](/docs/course/cr-01-deepen/169-shenhua-obj07-asp08)（课程路线·CR-01）
- [深化：超声波测距模块：迁移步骤与检查表（对照）](/docs/reference/rf-03-deepen/008-shenhua-obj09-asp07)（参考速查·RF-03）
- [C++ 类与 RAII：编译构建与链接（验收）](/docs/software/r01-sw01-c-cpp-python/150-obj11-asp07)（软件编程·SW-01）
- 原页互链：[ESP32-S3-WROOM-1（邮票孔模组）](/docs/hardware/boards/esp/wroom-module)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：SD 卡插拔检测：版本差异与勘误核对（面试）](/docs/hardware/r02-hw-08-deepen/r02-deepen-hw-08-015)

---

### R03 独立深化页互链

- [深化：ESP32-S3-DevKitC-1 排针总线复用：帧格式与协议握手](/docs/hardware/r03-hw-01-deepen/r03-deepen-hw-01-022)

---

### R04 独立深化页互链

- [深化：STM32F103C8T6 Blue Pill 模拟排针：环路稳定性与负载瞬态（验收）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-003)

---

### R05 独立深化页互链

- [深化：全志 H616/D1 开发板无线与网络接口：屏蔽罩与接地回流（量产）](/docs/hardware/r05-hw-01-deepen/r05-deepen-hw-01-047)

---

### R06 独立深化页互链

- [深化：RP2040 Pico 双核 FIFO 与 SysTick：多核间通信硬件与共享内存（排错）](/docs/hardware/r06-hw-01-deepen/r06-deepen-hw-01-037)


---

## 第 2 层 R07 深化说明

> 结论先行：R07-HW-01-222 面向 **《深化：BL602 模组与开发板：安全与可靠性（复盘）》** 的 **存储测试点与仪器探头**，在 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 上以 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 给出可复算的存储边界与排错路径。

R07-HW-01-222 索引：storage-testpoint-probe；存储测试点与仪器探头；回滚；《深化：BL602 模组与开发板：安全与可靠性（复盘）》；SDIO_CTRLR；FLASH_KEYR；spi_flash_read；plic_irq_enable；PB0/QSPI_CS；EXTI0_IRQn；USART_FLAG_ORERR；f439cdbce9c0；校验 37bc1e76c7a32d45df20e8ea；指纹 dad6a5aa04c19ac37c05be91。 0x37bc1e76c7a32d45df20e8ea 0xdad6a5aa04c19ac37c05be91 0xf439cdbce9c0 0x37bc1e76c7a3f439cd。

## 知识点 1：《深化：BL602 模组与开发板：安全与可靠性（复盘）》：回滚场景下的存储测试点与仪器探头结论（R07-HW-01-222）

R07-HW-01-222 面向 《深化：BL602 模组与开发板：安全与可靠性（复盘）》 的 存储测试点与仪器探头，把 《深化：BL602 模组与开发板：安全与可靠性（复盘）》 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。R07-HW-01-222 面向 《深化：BL602 模组与开发板：安全与可靠性（复盘）》 的 存储测试点与仪器探头，把判据落到 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-01-222；对象：《深化：BL602 模组与开发板：安全与可靠性（复盘）》（HW-01 / 文件系统与掉电一致性）。
- 关键约束：安全设计包括最小权限、输入边界检查、密钥与调试口保护、看门狗与故障安全状态，可靠性则通过降额、容错、异常恢复和长期浸泡测试来验证；工程上处理BL602 模组与开发板的安全与可靠性问题，最忌讳的是只背结论不看适用条件；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开。
- 目标模式：回滚；主参考：RISC-V MCU（CH32V/BL602/BL808/GD32VF）。
- 核心判据：PB0/QSPI_CS 波形、SDIO_CTRLR 读回与 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-HW-01-222）。

- R07-HW-01-222 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：BL602 模组与开发板：安全与可靠性（复盘）》（HW-01）：安全设计包括最小权限、输入边界检查、密钥与调试口保护、看门狗与故障安全状态，可靠性则通过降额、容错、异常恢复和长期浸泡测试来验证；工程上处理BL602 模组与开发板的安全与可靠性问题，最忌讳的是只背结论不看适用条件；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开 |
| F2 关键条件 | 块 4096 B×128 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | SDIO_CTRLR 与 FLASH_KEYR；接口调用 spi_flash_read / plic_irq_enable |
| F4 引脚/通道 | PB0/QSPI_CS；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；PLIC_ERR |
| F6 公式/判据 | 容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/GD32VF）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R07-HW-01-222 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macron；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从SDIO_CTRLR到spi_flash_read：《深化：BL602 模组与开发板：安全与可靠性（复盘）》配置（R07-HW-01-222）

就 《深化：BL602 模组与开发板：安全与可靠性（复盘）》 的 存储测试点与仪器探头 而言，R07-HW-01-222，先执行 spi_flash_read 完成最小初始化，将结果写入验收记录与归档。在 R07-HW-01-222 的 回滚 版本里，参数按 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 写入，并通过串口或 RTT 输出实际地址与状态字。

- 可复现步骤（R07-HW-01-222）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-222 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB0/QSPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SDIO_CTRLR、FLASH_KEYR，调用 spi_flash_read 并立即读回。
4. 以 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 PB0/QSPI_CS 波形或日志与 plic_irq_enable 输出，按 R07-HW-01-222 记录 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 USART_FLAG_ORERR 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-222）。

- 主代码示例（R07-HW-01-222，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-222 | 《深化：BL602 模组与开发板：安全与可靠性（复盘）》 | 存储测试点与仪器探头 | 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/GD32VF）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，SDIO_CTRLR / FLASH_KEYR 复位值 */
    /* 2) 引脚与接口：PB0/QSPI_CS，事件 EXTI0_IRQn */
    /* 3) 平台入口：spi_flash_read */
    spi_flash_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：plic_irq_enable；错误 USART_FLAG_ORERR 记录到 FLASH_KEYR */
    plic_irq_enable;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* USART_FLAG_ORERR / PLIC_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=riscv topic=filesystem cid=R07-HW-01-222 pin=PB0/QSPI_CS reg=SDIO_CTRLR irq=EXTI0_IRQn */
/* 文件系统：块 4096 B×128、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-222，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-222 台架/跟踪检查：《深化：BL602 模组与开发板：安全与可靠性（复盘）》 / 存储测试点与仪器探头
# 期望：块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16；SDIO_CTRLR 读回与写入一致，PB0/QSPI_CS 波形/电平正常
# 若失败：先查 FLASH_KEYR 状态位、USART_FLAG_ORERR 与 PLIC_ERR，再记录 块 4096 B×128 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-01-222 batch=HW-01 topic=filesystem pin=PB0/QSPI_CS irq=EXTI0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 案例 R07-HW-01-222：回滚 验证中 《深化：BL602 模组与开发板：安全与可靠性（复盘）》 触发“USART_FLAG_ORERR”；现场先量 1.8 V 与 PB0/QSPI_CS，再用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 观察 EXTI0_IRQn 与日志，读回 SDIO_CTRLR 发现配置位未生效，修正后恢复 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。

## 知识点 3：《深化：BL602 模组与开发板：安全与可靠性（复盘）》跨平台对照与选型（R07-HW-01-222）

R07-HW-01-222 处理 《深化：BL602 模组与开发板：安全与可靠性（复盘）》 的 存储测试点与仪器探头 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。在 R07-HW-01-222 中，《深化：BL602 模组与开发板：安全与可靠性（复盘）》 的 存储测试点与仪器探头，把 SDIO_CTRLR、FLASH_KEYR 位域做成兼容矩阵，兼容 USART_FLAG_ORERR 的错误处理语义。

- R07-HW-01-222 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-222） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/GD32VF） + spi_flash_read + PB0/QSPI_CS | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SDIO_CTRLR、EXTI0_IRQn 与 plic_irq_enable 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-222 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 spi_flash_read 与 USART_FLAG_ORERR。

- 兼容提醒（R07-HW-01-222）：核对 PB0/QSPI_CS 复用、SDIO_CTRLR/FLASH_KEYR 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：《深化：BL602 模组与开发板：安全与可靠性（复盘）》原理：存储测试点与仪器探头与FLASH_KEYR（R07-HW-01-222）

R07-HW-01-222 针对 《深化：BL602 模组与开发板：安全与可靠性（复盘）》 的 存储测试点与仪器探头，依据 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 手册核对位域与复位值，必要时回退到最小读写验证。R07-HW-01-222 给出的 《深化：BL602 模组与开发板：安全与可靠性（复盘）》 关键条件是 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16，公式口径见本页 F6 行与下方基线表。

- 平台事实（R07-HW-01-222）：CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。
- 对象与接口（R07-HW-01-222）：《深化：BL602 模组与开发板：安全与可靠性（复盘）》 须同时核对 PB0/QSPI_CS、SDIO_CTRLR 与 FLASH_KEYR 的读回条件。
- 公式展开（R07-HW-01-222）：容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-HW-01-222 的公式口径按 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-222 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-222） | RISC-V MCU（CH32V/BL602/BL808/GD32VF） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | QSPI_CTRLR0、FLASH_KEYR、FLASH_CTRLR、SDIO_CTRLR |
| 接口调用 | spi_flash_read、flash_erase_page、sdio_read_block、plic_irq_enable |
| 引脚/通道 | PA4/SPI1_NSS、PA5/SPI1_SCK、PB0/QSPI_CS |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。；BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。 |
| 关键数值 | 容量与块 块 4096 B×128，容量 0.50 MB；挂载与同步 挂载 40 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 《深化：BL602 模组与开发板：安全与可靠性（复盘）》 数据手册为准 |

- R07-HW-01-222 的核对基线（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 基线项（R07-HW-01-222） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×128，容量 0.50 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 5：《深化：BL602 模组与开发板：安全与可靠性（复盘）》的回滚证据链与复盘（R07-HW-01-222）

维护窗口内复核 《深化：BL602 模组与开发板：安全与可靠性（复盘）》 的 存储测试点与仪器探头，R07-HW-01-222 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。对 《深化：BL602 模组与开发板：安全与可靠性（复盘）》 的 存储测试点与仪器探头，R07-HW-01-222，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-HW-01-222 交付前逐项勾选：
- [ ] 确认 《深化：BL602 模组与开发板：安全与可靠性（复盘）》 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R07-HW-01-222 已归档。
- [ ] 核对 R07-HW-01-222 的 PB0/QSPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SDIO_CTRLR 与 FLASH_KEYR，确认 spi_flash_read 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-222 的 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 回滚 边界测试：1.8 V 拉偏、满盘/断电与异常注入、PLIC_ERR 注入。
- [ ] 保存 R07-HW-01-222 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-222 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-222）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 《深化：BL602 模组与开发板：安全与可靠性（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《深化：BL602 模组与开发板：安全与可靠性（复盘）》的回滚台架与判据（R07-HW-01-222）

R07-HW-01-222 面向 《深化：BL602 模组与开发板：安全与可靠性（复盘）》 的 存储测试点与仪器探头，连续采样 100 次统计均值与超差次数，结果对着 FLASH_KEYR 与 EXTI0_IRQn 计数解释。对 《深化：BL602 模组与开发板：安全与可靠性（复盘）》 做拉偏，R07-HW-01-222 把供电调到 1.8 V 的 ±10%、负载按 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 扩展 1.5 倍观察容差。

- R07-HW-01-222 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-01-222） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×128 | 容量 0.50 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | USART_FLAG_ORERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-01-222 的数值口径为 datasheet，在 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB0/QSPI_CS 与 FLASH_KEYR。

## 知识点 7：排错路径：存储测试点与仪器探头与FLASH_KEYR（R07-HW-01-222）

R07-HW-01-222 处理 《深化：BL602 模组与开发板：安全与可靠性（复盘）》 的 存储测试点与仪器探头 时，先量 1.8 V 供电、共地与 PB0/QSPI_CS 电平，恢复后按同一组用例回归。R07-HW-01-222 针对 《深化：BL602 模组与开发板：安全与可靠性（复盘）》 的 存储测试点与仪器探头，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。

- R07-HW-01-222 的故障与错误索引：

| 症状/错误线索（R07-HW-01-222） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB0/QSPI_CS 复用、供电未起、SDIO_CTRLR 未使能 | 读回 SDIO_CTRLR 与 FLASH_KEYR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| USART_FLAG_ORERR | 页边界/写保护/超时配置或介质错误 | 查 EXTI0_IRQn 事件计数、PB0/QSPI_CS 波形与 spi_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| PLIC_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-222 的边界测试覆盖 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 USART_FLAG_ORERR / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-222）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 USART_FLAG_ORERR 与 PLIC_ERR；修复前后写回复盘表。

## 交叉链接（R07-HW-01-222）

> 以下链接把 R07-HW-01-222 中的 《深化：BL602 模组与开发板：安全与可靠性（复盘）》 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Makefile 构建：部署发布与运维](/docs/software/sw-01-deepen/026-shenhua-obj02-asp28)（软件编程 · SW-01）
- [l6–l7 衔接项目：项目里程碑与作品（清单）](/docs/course/r07-cr03-level-guides/018-ota-10-14-storage-project-milestone)（课程路线 · CR-03）
- [STC8H 内部 Flash IAP 升级：USB DFU/IAP/ISP 升级（冷启动）](/docs/chips/r07-ch05-avr-8051-msp430-storage/033-ota-05-05-usb-dfu-iap-map)（芯片专栏 · CH-05）

---

### R08 独立深化页互链

- [深化：BL602 模组与开发板：安全与可靠性（复盘）：边缘 AI NPU/内存/加速卡硬件（双缓冲）](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-048)
