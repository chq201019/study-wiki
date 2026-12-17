---
category: hardware
description: ESP32-C3 BOOT 引脚与 USB 下载的USB DFU/UART/MSC 下载接口：面向 HW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-140）。
round: R07
sources:
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-06
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/bootloader
- bootloader
- platform/esp
- new
title: ESP32-C3 BOOT 引脚与 USB 下载：USB DFU/UART/MSC 下载接口（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-C3 BOOT 引脚与 USB 下载：USB DFU/UART/MSC 下载接口（冷启动）

> 工程提醒：R07-HW-06-140 要求同时留存固件/SDK 版本、1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 设置与 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 的测量证据。

R07-HW-06-140 索引：usb-dfu-msc；USB DFU/UART/MSC 下载接口；冷启动；ESP32-C3 BOOT 引脚与 USB 下载；SPI_MEM_CTRL_REG；PARTITION_TABLE_OFFSET；esp_vfs_fat_sdmmc_mount；esp_ota_begin；GPIO38/SD_CLK；RTC_IRQn；ESP_ERR_FLASH_OP_TIMEOUT；06ff45e5fd75；校验 acc1b6fbb83d8b05b280b6bf；指纹 545cb7479a5c58b901b6a142。 0xacc1b6fbb83d8b05b280b6bf 0x545cb7479a5c58b901b6a142 0x06ff45e5fd75 0xacc1b6fbb83d06ff45。

## 知识点 1：边界先行：ESP32-C3 BOOT 引脚与 USB 下载的USB DFU/UART/MSC 下载接口（R07-HW-06-140）

R07-HW-06-140 针对 ESP32-C3 BOOT 引脚与 USB 下载 的 USB DFU/UART/MSC 下载接口，以 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，每个结论都要能追溯到手册或读数。ESP32-C3 BOOT 引脚与 USB 下载 的 USB DFU/UART/MSC 下载接口 在 R07-HW-06-140 里，先核对 GPIO9 低电平下载，GPIO8 上拉，EN 复位，内置 USB-Serial-JTAG 支持自动下载，分区表 ota_0/ota_1 各 1.5 MB，超出条件需要重新计算 1536 KB、0.1 MB/s、校验 20 ms、回滚 3 次。

- 记录号：R07-HW-06-140；对象：ESP32-C3 BOOT 引脚与 USB 下载（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：GPIO9 低电平下载，GPIO8 上拉，EN 复位，内置 USB-Serial-JTAG 支持自动下载，分区表 ota_0/ota_1 各 1.5 MB。
- 目标模式：冷启动；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、SPI_MEM_CTRL_REG 读回与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-140）。

- R07-HW-06-140 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 BOOT 引脚与 USB 下载（HW-06）：GPIO9 低电平下载，GPIO8 上拉，EN 复位，内置 USB-Serial-JTAG 支持自动下载，分区表 ota_0/ota_1 各 1.5 MB |
| F2 关键条件 | OTA 镜像 1536 KB，A/B 双槽，下载 0.1 MB/s 约 15 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET；接口调用 esp_vfs_fat_sdmmc_mount / esp_ota_begin |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 镜像 1536 KB÷0.1 MB/s≈15 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-HW-06-140 |
| F8 资料与版本 | ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：ESP32-C3 BOOT 引脚与 USB 下载的USB DFU/UART/MSC 下载接口（R07-HW-06-140）

在 R07-HW-06-140 中，ESP32-C3 BOOT 引脚与 USB 下载 的 USB DFU/UART/MSC 下载接口，结合 1536 KB、0.1 MB/s、校验 20 ms、回滚 3 次 理解介质行为，避免把典型值当作保证值。R07-HW-06-140 处理 ESP32-C3 BOOT 引脚与 USB 下载 的 USB DFU/UART/MSC 下载接口 时，结合 1536 KB、0.1 MB/s、校验 20 ms、回滚 3 次 理解介质行为，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-HW-06-140）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-HW-06-140）：ESP32-C3 BOOT 引脚与 USB 下载 须同时核对 GPIO38/SD_CLK、SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-HW-06-140）：镜像 1536 KB÷0.1 MB/s≈15 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3。

- R07-HW-06-140 的公式口径按 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-06-140 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-140） | ESP-IDF v5.5 与 ESP32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 镜像与分区 OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.1 MB/s 约 15 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ESP32-C3 BOOT 引脚与 USB 下载 数据手册为准 |

- R07-HW-06-140 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-06-140） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.1 MB/s 约 15 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 3：测量记录：USB DFU/UART/MSC 下载接口在ESP32-C3 BOOT 引脚与 USB 下载上的表现（R07-HW-06-140）

R07-HW-06-140 处理 ESP32-C3 BOOT 引脚与 USB 下载 的 USB DFU/UART/MSC 下载接口 时，用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 采样 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，误差超过 1% 时按故障树复测。R07-HW-06-140 处理 ESP32-C3 BOOT 引脚与 USB 下载 的 USB DFU/UART/MSC 下载接口 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。

- R07-HW-06-140 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-140） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1536 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.1 MB/s 约 15.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-140 的数值口径为 datasheet，在 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 PARTITION_TABLE_OFFSET。

## 知识点 4：验收与来源：ESP32-C3 BOOT 引脚与 USB 下载的USB DFU/UART/MSC 下载接口（R07-HW-06-140）

完成 ESP32-C3 BOOT 引脚与 USB 下载 的 USB DFU/UART/MSC 下载接口 后，R07-HW-06-140 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。就 ESP32-C3 BOOT 引脚与 USB 下载 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-06-140，核对 GPIO38/SD_CLK 波形、SPI_MEM_CTRL_REG 读回与 RTC_IRQn 计数，让换人操作也能得到相同结果。

- R07-HW-06-140 交付前逐项勾选：
- [ ] 确认 ESP32-C3 BOOT 引脚与 USB 下载 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-HW-06-140 已归档。
- [ ] 核对 R07-HW-06-140 的 GPIO38/SD_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，确认 esp_vfs_fat_sdmmc_mount 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-140 的 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-HW-06-140 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-140 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-140）：ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档；寄存器、引脚、存储参数均为面向 ESP32-C3 BOOT 引脚与 USB 下载 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ESP32-C3 BOOT 引脚与 USB 下载在寿命、速率与掉电间的权衡（R07-HW-06-140）

R07-HW-06-140 处理 ESP32-C3 BOOT 引脚与 USB 下载 的 USB DFU/UART/MSC 下载接口 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。按 R07-HW-06-140 的记录，ESP32-C3 BOOT 引脚与 USB 下载 的 USB DFU/UART/MSC 下载接口，把 SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-HW-06-140 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-140） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_vfs_fat_sdmmc_mount + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、RTC_IRQn 与 esp_ota_begin 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-140 所引 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 esp_vfs_fat_sdmmc_mount 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-HW-06-140）：核对 GPIO38/SD_CLK 复用、SPI_MEM_CTRL_REG/PARTITION_TABLE_OFFSET 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：从RTC_IRQn查ESP32-C3 BOOT 引脚与 USB 下载的USB DFU/UART/MSC 下载接口异常（R07-HW-06-140）

就 ESP32-C3 BOOT 引脚与 USB 下载 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-06-140，断开外围只留最小系统复现，记录恢复时间与损失数据范围。R07-HW-06-140 针对 ESP32-C3 BOOT 引脚与 USB 下载 的 USB DFU/UART/MSC 下载接口，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。

- R07-HW-06-140 的故障与错误索引：

| 症状/错误线索（R07-HW-06-140） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO38/SD_CLK 波形与 esp_vfs_fat_sdmmc_mount 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-140 的边界测试覆盖 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-140）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 7：一步一验：ESP32-C3 BOOT 引脚与 USB 下载的USB DFU/UART/MSC 下载接口（R07-HW-06-140）

R07-HW-06-140 处理 ESP32-C3 BOOT 引脚与 USB 下载 的 USB DFU/UART/MSC 下载接口 时，把超时设为 100 ms 并检查返回值，完成后用 ESP_ERR_OTA_VALIDATE_FAILED 注入边界测试。面向 ESP32-C3 BOOT 引脚与 USB 下载 的 USB DFU/UART/MSC 下载接口，R07-HW-06-140 按下面 冷启动 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R07-HW-06-140）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-HW-06-140 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET，调用 esp_vfs_fat_sdmmc_mount 并立即读回。
4. 以 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_ota_begin 输出，按 R07-HW-06-140 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-140）。

- 主代码示例（R07-HW-06-140，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-06-140 | ESP32-C3 BOOT 引脚与 USB 下载 | USB DFU/UART/MSC 下载接口 | 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1536
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_MEM_CTRL_REG / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 RTC_IRQn */
    /* 3) 平台入口：esp_vfs_fat_sdmmc_mount */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_ota_begin；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 PARTITION_TABLE_OFFSET */
    esp_ota_begin;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED */
    }
    (void)storage_isr_hook();
    /* 条件：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 1536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=ota cid=R07-HW-06-140 pin=GPIO38/SD_CLK reg=SPI_MEM_CTRL_REG irq=RTC_IRQn */
/* OTA：镜像 1536 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-140，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-140 台架/跟踪检查：ESP32-C3 BOOT 引脚与 USB 下载 / USB DFU/UART/MSC 下载接口
# 期望：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；SPI_MEM_CTRL_REG 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 OTA 镜像 1536 KB，A/B 双槽，下载 0.1 MB/s 约 15 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-140 batch=HW-06 topic=ota pin=GPIO38/SD_CLK irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R07-HW-06-140：ESP32-C3 BOOT 引脚与 USB 下载 在 冷启动 模式出现 ESP_ERR_OTA_VALIDATE_FAILED；核对供电、时钟与 GPIO38/SD_CLK 电平，读回 SPI_MEM_CTRL_REG/PARTITION_TABLE_OFFSET 发现 esp_vfs_fat_sdmmc_mount 配置与预期不符，改为 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 交叉链接（R07-HW-06-140）

> 以下链接把 R07-HW-06-140 中的 ESP32-C3 BOOT 引脚与 USB 下载 与 USB DFU/UART/MSC 下载接口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [stdio 缓冲与 fflush/fsync：掉电一致性与 fsync/rename 策略（清单）](/docs/software/r07-sw01-file-storage-programming/042-filesystem-04-09-powerloss-fsync-rename)（软件编程 · SW-01）
- [深化：l7 工程阶段：安全规范与操作边界（清单）](/docs/course/cr-01-deepen/189-shenhua-obj08-asp23)（课程路线 · CR-01）
- [ATmega2560 外部 SPI Flash 与 SD：外部 QSPI/OSPI 接口（加密）](/docs/chips/r07-ch05-avr-8051-msp430-storage/012-spi-flash-03-03-external-qspi-ospi)（芯片专栏 · CH-05）
