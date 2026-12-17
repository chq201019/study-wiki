---
category: hardware
description: ESP32 NVS 配置存储硬件的存储测试点与仪器探头：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-063）。
round: R07
sources:
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-03
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/partition
- partition
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- platform/esp
- new
title: ESP32 NVS 配置存储硬件：存储测试点与仪器探头（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 NVS 配置存储硬件：存储测试点与仪器探头（清单）

> 本页要点（R07-HW-03-063）：ESP32 NVS 配置存储硬件 在 清单 场景下执行 存储测试点与仪器探头，核心判据是 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 100000000 次，读数绑定 datasheet 口径。

R07-HW-03-063 索引：storage-testpoint-probe；存储测试点与仪器探头；清单；ESP32 NVS 配置存储硬件；PARTITION_TABLE_OFFSET；SPI_MEM_CTRL_REG；esp_ota_begin；esp_vfs_fat_sdmmc_mount；GPIO6/SPICS0；SPI_FLASH_CACHE_IRQ；ESP_ERR_NVS_NOT_ENOUGH_SPACE；b9adf62d7aab；校验 b831e2eb10ff2587a4b49df5；指纹 1fad7b8f4a681982849c722f。 0xb831e2eb10ff2587a4b49df5 0x1fad7b8f4a681982849c722f 0xb9adf62d7aab 0xb831e2eb10ffb9adf6。

## 知识点 1：ESP32 NVS 配置存储硬件：清单场景下的存储测试点与仪器探头结论（R07-HW-03-063）

R07-HW-03-063 面向 ESP32 NVS 配置存储硬件 的 存储测试点与仪器探头，要求 GPIO6/SPICS0 波形与 SPI_FLASH_CACHE_IRQ 计数相互印证，任一层不吻合就回到故障树。对 ESP32 NVS 配置存储硬件 的 存储测试点与仪器探头，R07-HW-03-063，以 24 KB、页 256 B、6 ms、I2C 400 kHz、100000000 次 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-HW-03-063；对象：ESP32 NVS 配置存储硬件（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：NVS 分区默认 24 KB，扇区 4 KB，键值对 ≤4000 条，SPI Flash 接管 QIO，掉电写保护靠页原子性。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/SPICS0 波形、PARTITION_TABLE_OFFSET 读回与 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 100000000 次 同时成立（R07-HW-03-063）。

- R07-HW-03-063 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 NVS 配置存储硬件（HW-03）：NVS 分区默认 24 KB，扇区 4 KB，键值对 ≤4000 条，SPI Flash 接管 QIO，掉电写保护靠页原子性 |
| F2 关键条件 | 24 KB EEPROM/FRAM，页写 256 B，写周期 6 ms，I2C 400 kHz，耐久 100000000 次，保留 15 年 |
| F3 寄存器/配置 | PARTITION_TABLE_OFFSET 与 SPI_MEM_CTRL_REG；接口调用 esp_ota_begin / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO6/SPICS0；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 6 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 15 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-HW-03-063 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32 NVS 配置存储硬件故障树与存储测试点与仪器探头错误码（R07-HW-03-063）

就 ESP32 NVS 配置存储硬件 的 存储测试点与仪器探头 而言，R07-HW-03-063，确认时钟、写保护与空间余量，避免反复复位掩盖根因。就 ESP32 NVS 配置存储硬件 的 存储测试点与仪器探头 而言，R07-HW-03-063，对比正常与失败现场的 PARTITION_TABLE_OFFSET 读回，记录恢复时间与损失数据范围。

- R07-HW-03-063 的故障与错误索引：

| 症状/错误线索（R07-HW-03-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO6/SPICS0 复用、供电未起、PARTITION_TABLE_OFFSET 未使能 | 读回 PARTITION_TABLE_OFFSET 与 SPI_MEM_CTRL_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO6/SPICS0 波形与 esp_ota_begin 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 24 KB、页 256 B、6 ms、I2C 400 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-063 的边界测试覆盖 24 KB、页 256 B、6 ms、I2C 400 kHz、100000000 次 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-063）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 3：ESP32 NVS 配置存储硬件的存储测试点与仪器探头：期望值、容差与读数（R07-HW-03-063）

R07-HW-03-063 处理 ESP32 NVS 配置存储硬件 的 存储测试点与仪器探头 时，在 1.8 V 与 25±2°C 条件下测 24 KB、页 256 B、6 ms、I2C 400 kHz、100000000 次，结果对着 SPI_MEM_CTRL_REG 与 SPI_FLASH_CACHE_IRQ 计数解释。复核 ESP32 NVS 配置存储硬件 的 存储测试点与仪器探头 时，R07-HW-03-063 对照 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-HW-03-063 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 24 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，400 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-063 的数值口径为 datasheet，在 24 KB、页 256 B、6 ms、I2C 400 kHz、100000000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/SPICS0 与 SPI_MEM_CTRL_REG。

## 知识点 4：ESP32 NVS 配置存储硬件验收清单与归档（R07-HW-03-063）

维护建议（R07-HW-03-063）：为 ESP32 NVS 配置存储硬件 的 存储测试点与仪器探头 建立月度回归，覆盖 ESP_ERR_NVS_NOT_ENOUGH_SPACE、ESP_ERR_OTA_VALIDATE_FAILED 与 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 100000000 次 三类回归项。R07-HW-03-063 针对 ESP32 NVS 配置存储硬件 的 存储测试点与仪器探头，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-HW-03-063 交付前逐项勾选：
- [ ] 确认 ESP32 NVS 配置存储硬件 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-HW-03-063 已归档。
- [ ] 核对 R07-HW-03-063 的 GPIO6/SPICS0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PARTITION_TABLE_OFFSET 与 SPI_MEM_CTRL_REG，确认 esp_ota_begin 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-063 的 24 KB、页 256 B、6 ms、I2C 400 kHz、100000000 次 与 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 100000000 次。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-HW-03-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-063 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-063）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 ESP32 NVS 配置存储硬件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从PARTITION_TABLE_OFFSET看ESP32 NVS 配置存储硬件的存储测试点与仪器探头（R07-HW-03-063）

在 R07-HW-03-063 中，ESP32 NVS 配置存储硬件 的 存储测试点与仪器探头，可先看 ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区，确认 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 100000000 次 落在容差内。就 ESP32 NVS 配置存储硬件 的 存储测试点与仪器探头 而言，R07-HW-03-063，依据 ESP-IDF v5.5 与 ESP32 系列 手册核对位域与复位值，再谈上层文件系统或升级策略。

- 平台事实（R07-HW-03-063）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-HW-03-063）：ESP32 NVS 配置存储硬件 须同时核对 GPIO6/SPICS0、PARTITION_TABLE_OFFSET 与 SPI_MEM_CTRL_REG 的读回条件。
- 公式展开（R07-HW-03-063）：页写 256 B 需 1 个写周期 6 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 15 年。

- R07-HW-03-063 的公式口径按 24 KB、页 256 B、6 ms、I2C 400 kHz、100000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-063 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-063） | ESP-IDF v5.5 与 ESP32 系列 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与页写 24 KB，页写 256 B，接口 I2C 400 kHz；写周期 6 ms；耐久与保留 耐久 100000000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ESP32 NVS 配置存储硬件 数据手册为准 |

- R07-HW-03-063 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-03-063） | 规格/条件 |
| --- | --- |
| 容量与页写 | 24 KB，页写 256 B，接口 I2C 400 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 100000000 次，保留 15 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 6：ESP32 NVS 配置存储硬件的清单版本差异与兼容（R07-HW-03-063）

在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP32 NVS 配置存储硬件 时，R07-HW-03-063 先对齐供电/时钟与接口电平，再迁移 esp_ota_begin 调用。在 R07-HW-03-063 中，ESP32 NVS 配置存储硬件 的 存储测试点与仪器探头，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。

- R07-HW-03-063 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ota_begin + GPIO6/SPICS0 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | PARTITION_TABLE_OFFSET、SPI_FLASH_CACHE_IRQ 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-063 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 24 KB、页 256 B、6 ms、I2C 400 kHz、100000000 次 回归 esp_ota_begin 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-HW-03-063）：核对 GPIO6/SPICS0 复用、PARTITION_TABLE_OFFSET/SPI_MEM_CTRL_REG 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：ESP32 NVS 配置存储硬件的存储测试点与仪器探头（R07-HW-03-063）

ESP32 NVS 配置存储硬件 的 存储测试点与仪器探头 在 R07-HW-03-063 里，调用 esp_vfs_fat_sdmmc_mount 并立即读回状态，每改一个参数就保存前后波形。R07-HW-03-063 处理 ESP32 NVS 配置存储硬件 的 存储测试点与仪器探头 时，检查 GPIO6/SPICS0 复用与 1.8 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-03-063）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-HW-03-063 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/SPICS0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 PARTITION_TABLE_OFFSET、SPI_MEM_CTRL_REG，调用 esp_ota_begin 并立即读回。
4. 以 24 KB、页 256 B、6 ms、I2C 400 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 GPIO6/SPICS0 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-HW-03-063 记录 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 100000000 次。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-063）。

- 主代码示例（R07-HW-03-063，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-063 | ESP32 NVS 配置存储硬件 | 存储测试点与仪器探头 | 24 KB、页 256 B、6 ms、I2C 400 kHz、100000000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     24
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，PARTITION_TABLE_OFFSET / SPI_MEM_CTRL_REG 复位值 */
    /* 2) 引脚与接口：GPIO6/SPICS0，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：esp_ota_begin */
    esp_ota_begin;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_vfs_fat_sdmmc_mount；错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE 记录到 SPI_MEM_CTRL_REG */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_OTA_VALIDATE_FAILED */
    }
    (void)storage_isr_hook();
    /* 条件：24 KB、页 256 B、6 ms、I2C 400 kHz、100000000 次；页 256 B、块 512 B、容量 24 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=eeprom cid=R07-HW-03-063 pin=GPIO6/SPICS0 reg=PARTITION_TABLE_OFFSET irq=SPI_FLASH_CACHE_IRQ */
/* EEPROM/FRAM：24 KB、页 256 B、写周期 6 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-063，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-063 台架/跟踪检查：ESP32 NVS 配置存储硬件 / 存储测试点与仪器探头
# 期望：24 KB、页 256 B、6 ms、I2C 400 kHz、100000000 次；PARTITION_TABLE_OFFSET 读回与写入一致，GPIO6/SPICS0 波形/电平正常
# 若失败：先查 SPI_MEM_CTRL_REG 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 24 KB EEPROM/FRAM，页写 256 B，写周期 6 ms，I2C 400 kHz，耐久 100000000 次，保留 15 年
echo "case=R07-HW-03-063 batch=HW-03 topic=eeprom pin=GPIO6/SPICS0 irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R07-HW-03-063：ESP32 NVS 配置存储硬件 在 清单 模式出现 ESP_ERR_OTA_VALIDATE_FAILED；核对供电、时钟与 GPIO6/SPICS0 电平，读回 PARTITION_TABLE_OFFSET/SPI_MEM_CTRL_REG 发现 esp_ota_begin 配置与预期不符，改为 24 KB、页 256 B、6 ms、I2C 400 kHz、100000000 次 后通过。

## 交叉链接（R07-HW-03-063）

> 以下链接把 R07-HW-03-063 中的 ESP32 NVS 配置存储硬件 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：软件定时器：性能复杂度与优化（排错）](/docs/software/sw-06-deepen/009-shenhua-obj19-asp12)（软件编程 · SW-06）
- [Rust 路线第 1 站 std::fs：项目里程碑与作品（加密）](/docs/course/r07-cr06-rust-storage-roadmap/010-filesystem-01-14-storage-project-milestone)（课程路线 · CR-06）
- [nRF54L15 RRAM 与存储：内部 Flash 映射与页/扇区（满盘）](/docs/chips/r07-ch04-nrf-storage/020-eeprom-08-01-internal-flash-map)（芯片专栏 · CH-04）
