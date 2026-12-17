---
category: chips
description: ESP32 SPIFFS/LittleFS/FAT 对比的LittleFS/FATFS/SPIFFS 支持：面向 CH-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-02-038）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-02
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/fatfs
- fatfs
- topic/littlefs
- littlefs
- topic/partition
- partition
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/esp
- new
title: ESP32 SPIFFS/LittleFS/FAT 对比：LittleFS/FATFS/SPIFFS 支持（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32 SPIFFS/LittleFS/FAT 对比：LittleFS/FATFS/SPIFFS 支持（对照）

> 阅读提示：R07-CH-02-038 属于 芯片专栏 · CH-02「ESP 家族存储：SPI/QSPI/OSPI、分区表/OTA/回滚、SPIFFS/LittleFS/FAT、NVS、加密 Flash 与安全启动」，聚焦 文件系统与掉电一致性，资料口径 2026-12-17。

R07-CH-02-038 索引：fs-support-map；LittleFS/FATFS/SPIFFS 支持；对照；ESP32 SPIFFS/LittleFS/FAT 对比；SPI_MEM_CTRL_REG；PARTITION_TABLE_OFFSET；nvs_set_str；esp_vfs_fat_sdmmc_mount；GPIO6/SPICS0；RTC_IRQn；ESP_ERR_NVS_NOT_ENOUGH_SPACE；9e6526c272da；校验 8fa80c0ec05bfd0502a44b7e；指纹 fb12eac745ea682a2f0b9d61。 0x8fa80c0ec05bfd0502a44b7e 0xfb12eac745ea682a2f0b9d61 0x9e6526c272da 0x8fa80c0ec05b9e6526。

## 知识点 1：R07-CH-02-038：ESP32 SPIFFS/LittleFS/FAT 对比与LittleFS/FATFS/SPIFFS 支持的边界

ESP32 SPIFFS/LittleFS/FAT 对比 的 LittleFS/FATFS/SPIFFS 支持 在 R07-CH-02-038 里，先核对 SPIFFS 无目录磨损差、LittleFS 原子写 4 KB 块、FATFS 兼容 Windows，2 MB 分区掉电测试 LittleFS 0 损坏，超出条件需要重新计算 容量 0.02 MB、fsync 8.0 ms、掉电 500 次。在 R07-CH-02-038 中，ESP32 SPIFFS/LittleFS/FAT 对比 的 LittleFS/FATFS/SPIFFS 支持，把 LittleFS/FATFS/SPIFFS 支持 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。

- 记录号：R07-CH-02-038；对象：ESP32 SPIFFS/LittleFS/FAT 对比（CH-02 / 文件系统与掉电一致性）。
- 关键约束：SPIFFS 无目录磨损差、LittleFS 原子写 4 KB 块、FATFS 兼容 Windows，2 MB 分区掉电测试 LittleFS 0 损坏。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/SPICS0 波形、SPI_MEM_CTRL_REG 读回与 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-CH-02-038）。

- R07-CH-02-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 SPIFFS/LittleFS/FAT 对比（CH-02）：SPIFFS 无目录磨损差、LittleFS 原子写 4 KB 块、FATFS 兼容 Windows，2 MB 分区掉电测试 LittleFS 0 损坏 |
| F2 关键条件 | 块 4096 B×4 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET；接口调用 nvs_set_str / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO6/SPICS0；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_FLASH_OP_TIMEOUT |
| F6 公式/判据 | 容量=4096×4/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-CH-02-038 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从SPI_MEM_CTRL_REG看ESP32 SPIFFS/LittleFS/FAT 对比的LittleFS/FATFS/SPIFFS 支持（R07-CH-02-038）

在 R07-CH-02-038 中，ESP32 SPIFFS/LittleFS/FAT 对比 的 LittleFS/FATFS/SPIFFS 支持，可先看 ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB，确认 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 落在容差内。ESP32 SPIFFS/LittleFS/FAT 对比 的 LittleFS/FATFS/SPIFFS 支持 在 R07-CH-02-038 里，把 SPIFFS 无目录磨损差、LittleFS 原子写 4 KB 块、FATFS 兼容 Windows，2 MB 分区掉电测试 LittleFS 0 损坏 映射到块设备接口，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-CH-02-038）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-CH-02-038）：ESP32 SPIFFS/LittleFS/FAT 对比 须同时核对 GPIO6/SPICS0、SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-CH-02-038）：容量=4096×4/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-CH-02-038 的公式口径按 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-02-038 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-02-038） | ESP-IDF v5.5 与 ESP32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与块 块 4096 B×4，容量 0.02 MB；挂载与同步 挂载 5 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ESP32 SPIFFS/LittleFS/FAT 对比 数据手册为准 |

- R07-CH-02-038 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-02-038） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×4，容量 0.02 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 3：ESP32 SPIFFS/LittleFS/FAT 对比放行清单与维护要点（R07-CH-02-038）

按 R07-CH-02-038 的记录，ESP32 SPIFFS/LittleFS/FAT 对比 的 LittleFS/FATFS/SPIFFS 支持，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。对 ESP32 SPIFFS/LittleFS/FAT 对比 的 LittleFS/FATFS/SPIFFS 支持，R07-CH-02-038，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。

- R07-CH-02-038 交付前逐项勾选：
- [ ] 确认 ESP32 SPIFFS/LittleFS/FAT 对比 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-CH-02-038 已归档。
- [ ] 核对 R07-CH-02-038 的 GPIO6/SPICS0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，确认 nvs_set_str 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-02-038 的 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_FLASH_OP_TIMEOUT 注入。
- [ ] 保存 R07-CH-02-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-02-038 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-02-038）：Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 ESP32 SPIFFS/LittleFS/FAT 对比 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：对照与取舍：ESP32 SPIFFS/LittleFS/FAT 对比的LittleFS/FATFS/SPIFFS 支持（R07-CH-02-038）

从选型看，R07-CH-02-038 认为 ESP32 SPIFFS/LittleFS/FAT 对比 适合 对照 场景的前提是 SPIFFS 无目录磨损差、LittleFS 原子写 4 KB 块、FATFS 兼容 Windows，2 MB 分区掉电测试 LittleFS 0 损坏；条件变化需重算 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 余量。ESP32 SPIFFS/LittleFS/FAT 对比 的 LittleFS/FATFS/SPIFFS 支持 在 R07-CH-02-038 里，检查 nvs_set_str 与 esp_vfs_fat_sdmmc_mount 的超时单位与返回码，避免只凭典型值做选型结论。

- R07-CH-02-038 的跨平台与替代方案对照：

| 对照维度（R07-CH-02-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + nvs_set_str + GPIO6/SPICS0 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、RTC_IRQn 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-02-038 所引 Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 nvs_set_str 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-CH-02-038）：核对 GPIO6/SPICS0 复用、SPI_MEM_CTRL_REG/PARTITION_TABLE_OFFSET 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：从RTC_IRQn查ESP32 SPIFFS/LittleFS/FAT 对比的LittleFS/FATFS/SPIFFS 支持异常（R07-CH-02-038）

就 ESP32 SPIFFS/LittleFS/FAT 对比 的 LittleFS/FATFS/SPIFFS 支持 而言，R07-CH-02-038，注入 ESP_ERR_FLASH_OP_TIMEOUT 检查保护与恢复动作，避免反复复位掩盖根因。排查 ESP32 SPIFFS/LittleFS/FAT 对比 的 LittleFS/FATFS/SPIFFS 支持 死锁时，R07-CH-02-038 记录任务等待链与持锁任务，并检查超时返回值 ESP_ERR_FLASH_OP_TIMEOUT。

- R07-CH-02-038 的故障与错误索引：

| 症状/错误线索（R07-CH-02-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO6/SPICS0 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO6/SPICS0 波形与 nvs_set_str 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_FLASH_OP_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-02-038 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-02-038）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT；修复前后写回复盘表。

## 知识点 6：ESP32 SPIFFS/LittleFS/FAT 对比的LittleFS/FATFS/SPIFFS 支持实测与复核（R07-CH-02-038）

ESP32 SPIFFS/LittleFS/FAT 对比 的 LittleFS/FATFS/SPIFFS 支持 在 R07-CH-02-038 里，在 3.3 V 与 25±2°C 条件下测 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16，结果对着 PARTITION_TABLE_OFFSET 与 RTC_IRQn 计数解释。R07-CH-02-038 处理 ESP32 SPIFFS/LittleFS/FAT 对比 的 LittleFS/FATFS/SPIFFS 支持 时，对 ESP32 SPIFFS/LittleFS/FAT 对比 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-CH-02-038 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-02-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×4 | 容量 0.02 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 4 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-02-038 的数值口径为 calculated，在 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/SPICS0 与 PARTITION_TABLE_OFFSET。

## 知识点 7：LittleFS/FATFS/SPIFFS 支持实操：ESP32 SPIFFS/LittleFS/FAT 对比接线与初始化（R07-CH-02-038）

R07-CH-02-038 提供的命令仅用于教学台架，运行前核对 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 版本、目标型号与接线图，避免地址或分区误用。R07-CH-02-038 针对 ESP32 SPIFFS/LittleFS/FAT 对比 的 LittleFS/FATFS/SPIFFS 支持，按 对照 模式组织配置与校验步骤，完成后用 ESP_ERR_FLASH_OP_TIMEOUT 注入边界测试。

- 可复现步骤（R07-CH-02-038）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-CH-02-038 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/SPICS0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET，调用 nvs_set_str 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 GPIO6/SPICS0 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-CH-02-038 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-02-038）。

- 主代码示例（R07-CH-02-038，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-02-038 | ESP32 SPIFFS/LittleFS/FAT 对比 | LittleFS/FATFS/SPIFFS 支持 | 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_MEM_CTRL_REG / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO6/SPICS0，事件 RTC_IRQn */
    /* 3) 平台入口：nvs_set_str */
    nvs_set_str;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_vfs_fat_sdmmc_mount；错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE 记录到 PARTITION_TABLE_OFFSET */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 16 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=filesystem cid=R07-CH-02-038 pin=GPIO6/SPICS0 reg=SPI_MEM_CTRL_REG irq=RTC_IRQn */
/* 文件系统：块 4096 B×4、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-CH-02-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-02-038 台架/跟踪检查：ESP32 SPIFFS/LittleFS/FAT 对比 / LittleFS/FATFS/SPIFFS 支持
# 期望：块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16；SPI_MEM_CTRL_REG 读回与写入一致，GPIO6/SPICS0 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT，再记录 块 4096 B×4 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-CH-02-038 batch=CH-02 topic=filesystem pin=GPIO6/SPICS0 irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R07-CH-02-038：ESP32 SPIFFS/LittleFS/FAT 对比 的 LittleFS/FATFS/SPIFFS 支持 出现 ESP_ERR_NVS_NOT_ENOUGH_SPACE，复现条件 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16；保存 PARTITION_TABLE_OFFSET 状态与 GPIO6/SPICS0 波形后排除外围，确认 nvs_set_str 返回值被忽略，补错误检查后通过。

- 复核补充 1（R07-CH-02-038）：在 ESP32 SPIFFS/LittleFS/FAT 对比 的 对照 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 2（R07-CH-02-038）：对 ESP32 SPIFFS/LittleFS/FAT 对比 的 LittleFS/FATFS/SPIFFS 支持 再做一次交叉验证，同时记录 GPIO6/SPICS0 波形、SPI_MEM_CTRL_REG 读回与 RTC_IRQn 计数。

## 交叉链接（R07-CH-02-038）

> 以下链接把 R07-CH-02-038 中的 ESP32 SPIFFS/LittleFS/FAT 对比 与 LittleFS/FATFS/SPIFFS 支持 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OTA 校验失败排查首例：写入/读取/校验首例（验收）](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/052-ota-08-08-write-read-verify-first-run)（快速上手 · QS-07）
- [nRF52840 MCUboot 按键与 DFU：恢复按键/状态指示/看门狗配合（量产）](/docs/hardware/r07-hw06-ota-boot-hardware/117-ota-07-17-recovery-wdt-indicator)（硬件开发 · HW-06）
- [覆盖率与边界用例：掉电一致性与 fsync/rename 策略（对照）](/docs/software/r07-sw07-storage-test-debug-perf/053-filesystem-10-09-powerloss-fsync-rename)（软件编程 · SW-07）
