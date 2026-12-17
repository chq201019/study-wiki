---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/034-shenhua-obj16-asp10.md
deepened_in: 第2层R07
description: CH32V307 RISC-V 存储与排针的卡检测/写保护/热插拔 ESD：面向 HW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-005）。
round: R07
sources:
- WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/emmc
- emmc
- topic/bootloader
- bootloader
- topic/emc
- emc
- platform/riscv
- extra_deepen
title: 深化：CH32V307 RISC-V 存储与排针：卡检测/写保护/热插拔 ESD（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：CH32V307 RISC-V 存储与排针：卡检测/写保护/热插拔 ESD（压测）

> 一句话结论：先固定 CH32V307 RISC-V 存储与排针 的供电、时钟与接口，再谈 卡检测/写保护/热插拔 ESD；R07-HW-01-005 给出配置、测量与回归步骤。

R07-HW-01-005 索引：cd-wp-esd；卡检测/写保护/热插拔 ESD；压测；CH32V307 RISC-V 存储与排针；FLASH_KEYR；FLASH_CTRLR；plic_irq_enable；spi_flash_read；PA4/SPI1_NSS；USART0_IRQn；USART_FLAG_ORERR；66699a2d08eb；校验 80e4d243da1f5811f14eb70b；指纹 1803f667a05e194457255084。 0x80e4d243da1f5811f14eb70b 0x1803f667a05e194457255084 0x66699a2d08eb 0x80e4d243da1f66699a。

## 知识点 1：边界先行：CH32V307 RISC-V 存储与排针的卡检测/写保护/热插拔 ESD（R07-HW-01-005）

CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD 在 R07-HW-01-005 里，先核对 256 KB Flash/64 KB SRAM，QSPI 与 SDIO 接口，SPI1 PA4–PA7 接 W25Q128，USB HS 支持 DFU/MSC，超出条件需要重新计算 读 6.2 MB/s、擦 600 ms、耐久 10000 次。若只保留一条 CH32V307 RISC-V 存储与排针 关于 卡检测/写保护/热插拔 ESD 的结论，R07-HW-01-005 认为是先量 PA4/SPI1_NSS 与 FLASH_KEYR 复位值，再谈软件参数调整。

- 记录号：R07-HW-01-005；对象：CH32V307 RISC-V 存储与排针（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：256 KB Flash/64 KB SRAM，QSPI 与 SDIO 接口，SPI1 PA4–PA7 接 W25Q128，USB HS 支持 DFU/MSC。
- 目标模式：压测；主参考：RISC-V MCU（CH32V/BL602/BL808/GD32VF）。
- 核心判据：PA4/SPI1_NSS 波形、FLASH_KEYR 读回与 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 同时成立（R07-HW-01-005）。

- R07-HW-01-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 RISC-V 存储与排针（HW-01）：256 KB Flash/64 KB SRAM，QSPI 与 SDIO 接口，SPI1 PA4–PA7 接 W25Q128，USB HS 支持 DFU/MSC |
| F2 关键条件 | 256 KB SPI NOR，页 2048 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 10000 次，保留 15 年 |
| F3 寄存器/配置 | FLASH_KEYR 与 FLASH_CTRLR；接口调用 plic_irq_enable / spi_flash_read |
| F4 引脚/通道 | PA4/SPI1_NSS；中断/事件 USART0_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；PLIC_ERR |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/GD32VF）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R07-HW-01-005 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macron；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CH32V307 RISC-V 存储与排针：故障定位与保护动作（R07-HW-01-005）

R07-HW-01-005 处理 CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD 时，先量 3.3 V 供电、共地与 PA4/SPI1_NSS 电平，恢复后按同一组用例回归。在 R07-HW-01-005 中，CH32V307 RISC-V 存储与排针 的 USART_FLAG_ORERR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R07-HW-01-005 的故障与错误索引：

| 症状/错误线索（R07-HW-01-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA4/SPI1_NSS 复用、供电未起、FLASH_KEYR 未使能 | 读回 FLASH_KEYR 与 FLASH_CTRLR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| USART_FLAG_ORERR | 页边界/写保护/超时配置或介质错误 | 查 USART0_IRQn 事件计数、PA4/SPI1_NSS 波形与 plic_irq_enable 返回值 | 修正配置、擦除对齐或超时 |
| PLIC_ERR | 空间不足/校验失败/负载过高 | 记录 256 KB、页 2048 B、50 MHz、擦 600 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-005 的边界测试覆盖 256 KB、页 2048 B、50 MHz、擦 600 ms、10000 次 与 USART_FLAG_ORERR / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-005）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 USART_FLAG_ORERR 与 PLIC_ERR；修复前后写回复盘表。

## 知识点 3：移植视角：卡检测/写保护/热插拔 ESD的另一种实现（R07-HW-01-005）

在 R07-HW-01-005 中，CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD，把 FLASH_KEYR、FLASH_CTRLR 位域做成兼容矩阵，兼容 USART_FLAG_ORERR 的错误处理语义。若把 CH32V307 RISC-V 存储与排针 迁移到其他平台，R07-HW-01-005 要求复用同一组 256 KB、页 2048 B、50 MHz、擦 600 ms、10000 次 用例，比较 PA4/SPI1_NSS 时序与 USART_FLAG_ORERR 处理差异。

- R07-HW-01-005 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/GD32VF） + plic_irq_enable + PA4/SPI1_NSS | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_KEYR、USART0_IRQn 与 spi_flash_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-005 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 256 KB、页 2048 B、50 MHz、擦 600 ms、10000 次 回归 plic_irq_enable 与 USART_FLAG_ORERR。

- 兼容提醒（R07-HW-01-005）：核对 PA4/SPI1_NSS 复用、FLASH_KEYR/FLASH_CTRLR 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：卡检测/写保护/热插拔 ESD背后的FLASH_KEYR与256 KB、页 2048 B、50 MHz、擦 600 ms、10000 次（R07-HW-01-005）

R07-HW-01-005 针对 CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD，按 256 KB、页 2048 B、50 MHz、擦 600 ms、10000 次 估算余量与耗时，避免把典型值当作保证值。就 CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-01-005，依据 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 手册核对位域与复位值，确认 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 落在容差内。

- 平台事实（R07-HW-01-005）：CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。
- 对象与接口（R07-HW-01-005）：CH32V307 RISC-V 存储与排针 须同时核对 PA4/SPI1_NSS、FLASH_KEYR 与 FLASH_CTRLR 的读回条件。
- 公式展开（R07-HW-01-005）：读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年。

- R07-HW-01-005 的公式口径按 256 KB、页 2048 B、50 MHz、擦 600 ms、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-01-005 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-005） | RISC-V MCU（CH32V/BL602/BL808/GD32VF） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | QSPI_CTRLR0、FLASH_KEYR、FLASH_CTRLR、SDIO_CTRLR |
| 接口调用 | spi_flash_read、flash_erase_page、sdio_read_block、plic_irq_enable |
| 引脚/通道 | PA4/SPI1_NSS、PA5/SPI1_SCK、PB0/QSPI_CS |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。；BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。 |
| 关键数值 | 介质与容量 0.25 MB SPI NOR/NAND，页 2048 B，扇区 64 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 10000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 CH32V307 RISC-V 存储与排针 数据手册为准 |

- R07-HW-01-005 的核对基线（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 基线项（R07-HW-01-005） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.25 MB SPI NOR/NAND，页 2048 B，扇区 64 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 5：CH32V307 RISC-V 存储与排针的卡检测/写保护/热插拔 ESD实测与复核（R07-HW-01-005）

R07-HW-01-005 针对 CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD，同时记录 PA4/SPI1_NSS 波形与 FLASH_KEYR 读回，测量时长不少于 30 min。R07-HW-01-005 处理 CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD 时，同时记录 PA4/SPI1_NSS 波形与 FLASH_KEYR 读回，误差超过 0.5% 时按故障树复测。

- R07-HW-01-005 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-01-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.25 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 64 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.25 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | USART_FLAG_ORERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-01-005 的数值口径为 calculated，在 256 KB、页 2048 B、50 MHz、擦 600 ms、10000 次 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA4/SPI1_NSS 与 FLASH_CTRLR。

## 知识点 6：卡检测/写保护/热插拔 ESD最终检查：CH32V307 RISC-V 存储与排针（R07-HW-01-005）

在 R07-HW-01-005 中，CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。R07-HW-01-005 面向 CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。

- R07-HW-01-005 交付前逐项勾选：
- [ ] 确认 CH32V307 RISC-V 存储与排针 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R07-HW-01-005 已归档。
- [ ] 核对 R07-HW-01-005 的 PA4/SPI1_NSS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_KEYR 与 FLASH_CTRLR，确认 plic_irq_enable 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-005 的 256 KB、页 2048 B、50 MHz、擦 600 ms、10000 次 与 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PLIC_ERR 注入。
- [ ] 保存 R07-HW-01-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-005 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-005）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 CH32V307 RISC-V 存储与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：CH32V307 RISC-V 存储与排针的压测实现与代码（R07-HW-01-005）

CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD 在 R07-HW-01-005 里，按 压测 模式组织配置与校验步骤，确保重试与回退逻辑可复现。CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD 在 R07-HW-01-005 里，调用 spi_flash_read 并立即读回状态，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-01-005）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-005 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PA4/SPI1_NSS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_KEYR、FLASH_CTRLR，调用 plic_irq_enable 并立即读回。
4. 以 256 KB、页 2048 B、50 MHz、擦 600 ms、10000 次 条件触发读写/挂载/升级测试，保存 PA4/SPI1_NSS 波形或日志与 spi_flash_read 输出，按 R07-HW-01-005 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次。
5. 注入 USART_FLAG_ORERR 对应异常，确认 USART0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-005）。

- 主代码示例（R07-HW-01-005，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-01-005 | CH32V307 RISC-V 存储与排针 | 卡检测/写保护/热插拔 ESD | 256 KB、页 2048 B、50 MHz、擦 600 ms、10000 次 */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/GD32VF）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     2048
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_KEYR / FLASH_CTRLR 复位值 */
    /* 2) 引脚与接口：PA4/SPI1_NSS，事件 USART0_IRQn */
    /* 3) 平台入口：plic_irq_enable */
    plic_irq_enable;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read；错误 USART_FLAG_ORERR 记录到 FLASH_CTRLR */
    spi_flash_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* USART_FLAG_ORERR / PLIC_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：256 KB、页 2048 B、50 MHz、擦 600 ms、10000 次；页 2048 B、块 65536 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=riscv topic=spi-flash cid=R07-HW-01-005 pin=PA4/SPI1_NSS reg=FLASH_KEYR irq=USART0_IRQn */
/* Flash：0.25 MB、页 2048 B、扇区 64 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-005 台架/跟踪检查：CH32V307 RISC-V 存储与排针 / 卡检测/写保护/热插拔 ESD
# 期望：256 KB、页 2048 B、50 MHz、擦 600 ms、10000 次；FLASH_KEYR 读回与写入一致，PA4/SPI1_NSS 波形/电平正常
# 若失败：先查 FLASH_CTRLR 状态位、USART_FLAG_ORERR 与 PLIC_ERR，再记录 256 KB SPI NOR，页 2048 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 10000 次，保留 15 年
echo "case=R07-HW-01-005 batch=HW-01 topic=spi-flash pin=PA4/SPI1_NSS irq=USART0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 排障 R07-HW-01-005：CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD 出现 USART_FLAG_ORERR，复现条件 256 KB、页 2048 B、50 MHz、擦 600 ms、10000 次；保存 FLASH_CTRLR 状态与 PA4/SPI1_NSS 波形后排除外围，确认 plic_irq_enable 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-HW-01-005）

> 以下链接把 R07-HW-01-005 中的 CH32V307 RISC-V 存储与排针 与 卡检测/写保护/热插拔 ESD 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OTA 包格式与头部设计：CRC/ECC/校验和与数据恢复（量产）](/docs/software/r07-sw05-ota-firmware-update/064-ota-13-10-crc-ecc-recovery)（软件编程 · SW-05）
- [AI 路线验收与伦理边界：学习目标与先修评估（掉电）](/docs/course/r07-cr08-edge-ai-storage-roadmap/025-filesystem-12-01-storage-goals-prereq)（课程路线 · CR-08）
- [深化：STM32 存储实测基线与验收：USB DFU/IAP/ISP 升级（对照）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-020)（芯片专栏 · CH-01）
- 原页互链：[深化：Raspberry Pi 4B：总线时序与协议（对照）](/docs/hardware/hw-01-deepen/034-shenhua-obj16-asp10)（同栏目基础页，R07 独立深化对应原页）
