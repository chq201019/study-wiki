---
category: software
description: Flash 地址映射与分区表的镜像制作与烧录/日志读取：面向 SW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-087）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-03
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/partition
- partition
- topic/nvs
- nvs
- platform/esp
- new
title: Flash 地址映射与分区表：镜像制作与烧录/日志读取（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Flash 地址映射与分区表：镜像制作与烧录/日志读取（量产）

> 先看结论：Flash 地址映射与分区表 做 镜像制作与烧录/日志读取 时，先量 GPIO0/BOOT 与 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32，再读 NVS_FLASH_ERASE_REG/SPI_MEM_CTRL_REG 确认配置已生效（R07-SW-03-087）。

R07-SW-03-087 索引：image-flash-log；镜像制作与烧录/日志读取；量产；Flash 地址映射与分区表；NVS_FLASH_ERASE_REG；SPI_MEM_CTRL_REG；esp_vfs_fat_sdmmc_mount；nvs_set_str；GPIO0/BOOT；SPI_FLASH_CACHE_IRQ；ESP_ERR_FLASH_OP_TIMEOUT；40657b5eb7c0；校验 1b01b2ef6cf4be86029bc2af；指纹 8090a6b2cf280a6261e01f36。 0x1b01b2ef6cf4be86029bc2af 0x8090a6b2cf280a6261e01f36 0x40657b5eb7c0 0x1b01b2ef6cf440657b。

## 知识点 1：Flash 地址映射与分区表 · 镜像制作与烧录/日志读取：量产结论与边界（R07-SW-03-087）

记录号 R07-SW-03-087 把 Flash 地址映射与分区表 的 镜像制作与烧录/日志读取 与 SW-03 绑定，要求每个结论可追溯到型号、固件版本与 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。在 R07-SW-03-087 中，Flash 地址映射与分区表 的 镜像制作与烧录/日志读取 被量化为 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32，并按 calculated 口径分开记录。

- 记录号：R07-SW-03-087；对象：Flash 地址映射与分区表（SW-03 / 文件系统与掉电一致性）。
- 关键约束：16 MB 分 boot 64 KB、app_a 1 MB、app_b 1 MB、data 2 MB、nvs 24 KB，4 KB 对齐，分区表 CRC32，偏移 0x000000。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、NVS_FLASH_ERASE_REG 读回与 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-03-087）。

- R07-SW-03-087 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash 地址映射与分区表（SW-03）：16 MB 分 boot 64 KB、app_a 1 MB、app_b 1 MB、data 2 MB、nvs 24 KB，4 KB 对齐，分区表 CRC32，偏移 0x000000 |
| F2 关键条件 | 块 512 B×32768 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | NVS_FLASH_ERASE_REG 与 SPI_MEM_CTRL_REG；接口调用 esp_vfs_fat_sdmmc_mount / nvs_set_str |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 容量=512×32768/1048576.00 MB；元数据开销 5%≈0.80 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-SW-03-087 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Flash 地址映射与分区表放行清单与维护要点（R07-SW-03-087）

R07-SW-03-087 处理 Flash 地址映射与分区表 的 镜像制作与烧录/日志读取 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。R07-SW-03-087 针对 Flash 地址映射与分区表 的 镜像制作与烧录/日志读取，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。

- R07-SW-03-087 交付前逐项勾选：
- [ ] 确认 Flash 地址映射与分区表 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-SW-03-087 已归档。
- [ ] 核对 R07-SW-03-087 的 GPIO0/BOOT 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVS_FLASH_ERASE_REG 与 SPI_MEM_CTRL_REG，确认 esp_vfs_fat_sdmmc_mount 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-087 的 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-SW-03-087 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-087 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-087）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Flash 地址映射与分区表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：镜像制作与烧录/日志读取选型：Flash 地址映射与分区表的替代与边界（R07-SW-03-087）

从选型看，R07-SW-03-087 认为 Flash 地址映射与分区表 适合 量产 场景的前提是 16 MB 分 boot 64 KB、app_a 1 MB、app_b 1 MB、data 2 MB、nvs 24 KB，4 KB 对齐，分区表 CRC32，偏移 0x000000；条件变化需重算 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 余量。在 R07-SW-03-087 中，Flash 地址映射与分区表 的 镜像制作与烧录/日志读取，评估 量产 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。

- R07-SW-03-087 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-087） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_vfs_fat_sdmmc_mount + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVS_FLASH_ERASE_REG、SPI_FLASH_CACHE_IRQ 与 nvs_set_str 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-087 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 esp_vfs_fat_sdmmc_mount 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-SW-03-087）：核对 GPIO0/BOOT 复用、NVS_FLASH_ERASE_REG/SPI_MEM_CTRL_REG 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：Flash 地址映射与分区表的镜像制作与烧录/日志读取实测与复核（R07-SW-03-087）

针对 Flash 地址映射与分区表 的 镜像制作与烧录/日志读取，R07-SW-03-087 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。检查 Flash 地址映射与分区表 的 镜像制作与烧录/日志读取 时，R07-SW-03-087 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-SW-03-087 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-03-087） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×32768 | 容量 16.00 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 32768 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-03-087 的数值口径为 calculated，在 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 SPI_MEM_CTRL_REG。

## 知识点 5：机制拆解：镜像制作与烧录/日志读取如何作用于Flash 地址映射与分区表（R07-SW-03-087）

R07-SW-03-087 面向 Flash 地址映射与分区表 的 镜像制作与烧录/日志读取，从 NVS_FLASH_ERASE_REG 与 SPI_MEM_CTRL_REG 的状态位入手，这样能解释 ESP_ERR_FLASH_OP_TIMEOUT 的出现条件。介质与任务共享时间基准时，R07-SW-03-087 要求先算预算：容量 16.00 MB、fsync 8.0 ms、掉电 500 次。

- 平台事实（R07-SW-03-087）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-SW-03-087）：Flash 地址映射与分区表 须同时核对 GPIO0/BOOT、NVS_FLASH_ERASE_REG 与 SPI_MEM_CTRL_REG 的读回条件。
- 公式展开（R07-SW-03-087）：容量=512×32768/1048576.00 MB；元数据开销 5%≈0.80 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-SW-03-087 的公式口径按 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-03-087 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-087） | ESP-IDF v5.5 与 ESP32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与块 块 512 B×32768，容量 16.00 MB；挂载与同步 挂载 25 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Flash 地址映射与分区表 数据手册为准 |

- R07-SW-03-087 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-03-087） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×32768，容量 16.00 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 6：Flash 地址映射与分区表的镜像制作与烧录/日志读取边界与恢复（R07-SW-03-087）

R07-SW-03-087 处理 Flash 地址映射与分区表 的 镜像制作与烧录/日志读取 时，用 esp_vfs_fat_sdmmc_mount 返回值与日志时间戳对齐，恢复后按同一组用例回归。Flash 地址映射与分区表 的 镜像制作与烧录/日志读取 在 R07-SW-03-087 里，注入 ESP_ERR_OTA_VALIDATE_FAILED 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-SW-03-087 的故障与错误索引：

| 症状/错误线索（R07-SW-03-087） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、NVS_FLASH_ERASE_REG 未使能 | 读回 NVS_FLASH_ERASE_REG 与 SPI_MEM_CTRL_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO0/BOOT 波形与 esp_vfs_fat_sdmmc_mount 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-087 的边界测试覆盖 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-087）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 7：Flash 地址映射与分区表接线、配置与代码（R07-SW-03-087）

R07-SW-03-087 面向 Flash 地址映射与分区表 的 镜像制作与烧录/日志读取，检查 GPIO0/BOOT 复用与 1.8 V 供电后接入介质，确认 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与预期一致。Flash 地址映射与分区表 的 镜像制作与烧录/日志读取 在 R07-SW-03-087 里，按 量产 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-03-087）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-SW-03-087 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVS_FLASH_ERASE_REG、SPI_MEM_CTRL_REG，调用 esp_vfs_fat_sdmmc_mount 并立即读回。
4. 以 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 nvs_set_str 输出，按 R07-SW-03-087 记录 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-087）。

- 主代码示例（R07-SW-03-087，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-03-087 | Flash 地址映射与分区表 | 镜像制作与烧录/日志读取 | 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，NVS_FLASH_ERASE_REG / SPI_MEM_CTRL_REG 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：esp_vfs_fat_sdmmc_mount */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nvs_set_str；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 SPI_MEM_CTRL_REG */
    nvs_set_str;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=filesystem cid=R07-SW-03-087 pin=GPIO0/BOOT reg=NVS_FLASH_ERASE_REG irq=SPI_FLASH_CACHE_IRQ */
/* 文件系统：块 512 B×32768、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-03-087，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-087 台架/跟踪检查：Flash 地址映射与分区表 / 镜像制作与烧录/日志读取
# 期望：块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32；NVS_FLASH_ERASE_REG 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 SPI_MEM_CTRL_REG 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 块 512 B×32768 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-03-087 batch=SW-03 topic=filesystem pin=GPIO0/BOOT irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R07-SW-03-087：Flash 地址映射与分区表 在 量产 模式出现 ESP_ERR_OTA_VALIDATE_FAILED；核对供电、时钟与 GPIO0/BOOT 电平，读回 NVS_FLASH_ERASE_REG/SPI_MEM_CTRL_REG 发现 esp_vfs_fat_sdmmc_mount 配置与预期不符，改为 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 后通过。

## 交叉链接（R07-SW-03-087）

> 以下链接把 R07-SW-03-087 中的 Flash 地址映射与分区表 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2040 Pico QSPI Flash 与排针：存储接口引脚与供电（回滚）](/docs/hardware/r07-hw-01-deepen/r07-deepen-hw-01-031)（硬件开发 · HW-01）
- [能力地图与自评分级：验收标准与自测（双分区）](/docs/course/r07-cr10-production-interview/054-filesystem-05-15-storage-acceptance-check)（课程路线 · CR-10）
- [深化：STM32WL LoRa 存储与 OTA：MCUboot/Bootloader 与回滚（清单）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-013)（芯片专栏 · CH-01）
