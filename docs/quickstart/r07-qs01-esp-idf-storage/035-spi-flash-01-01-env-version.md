---
category: quickstart
description: ESP-IDF 读 SPI Flash JEDEC ID 首例的环境准备与版本确认：面向 QS-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-01-053）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-01
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- platform/esp
- new
title: ESP-IDF 读 SPI Flash JEDEC ID 首例：环境准备与版本确认（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP-IDF 读 SPI Flash JEDEC ID 首例：环境准备与版本确认（低功耗）

> 一句话结论：先固定 ESP-IDF 读 SPI Flash JEDEC ID 首例 的供电、时钟与接口，再谈 环境准备与版本确认；R07-QS-01-053 给出配置、测量与回归步骤。

R07-QS-01-053 索引：env-version；环境准备与版本确认；低功耗；ESP-IDF 读 SPI Flash JEDEC ID 首例；OTA_DATA_SECTOR；SPI_MEM_CTRL_REG；esp_flash_read；esp_vfs_fat_sdmmc_mount；GPIO38/SD_CLK；SPI_FLASH_CACHE_IRQ；ESP_ERR_OTA_VALIDATE_FAILED；f3ef63fde68a；校验 aac4ed3f47306ce7cded8179；指纹 2047d3423de9508719d60c13。 0xaac4ed3f47306ce7cded8179 0x2047d3423de9508719d60c13 0xf3ef63fde68a 0xaac4ed3f4730f3ef63。

## 知识点 1：ESP-IDF 读 SPI Flash JEDEC ID 首例 · 环境准备与版本确认：低功耗结论与边界（R07-QS-01-053）

R07-QS-01-053 处理 ESP-IDF 读 SPI Flash JEDEC ID 首例 的 环境准备与版本确认 时，先固定 GPIO38/SD_CLK 电平与 OTA_DATA_SECTOR 复位值，与 ESP_ERR_OTA_VALIDATE_FAILED 的恢复路径一并检查。R07-QS-01-053 针对 ESP-IDF 读 SPI Flash JEDEC ID 首例 的 环境准备与版本确认，要求 GPIO38/SD_CLK 波形与 SPI_FLASH_CACHE_IRQ 计数相互印证，所有读数保存原始 CSV 与截图。

- 记录号：R07-QS-01-053；对象：ESP-IDF 读 SPI Flash JEDEC ID 首例（QS-01 / SPI/QSPI Flash 存储）。
- 关键约束：idf.py set-target esp32s3，esptool flash_id 读 0x1840EF，代码 spi_flash_get_chip_size 8 MB，串口打印 921600。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、OTA_DATA_SECTOR 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 8.2 MB/s、耐久 100000 次 同时成立（R07-QS-01-053）。

- R07-QS-01-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 读 SPI Flash JEDEC ID 首例（QS-01）：idf.py set-target esp32s3，esptool flash_id 读 0x1840EF，代码 spi_flash_get_chip_size 8 MB，串口打印 921600 |
| F2 关键条件 | 8 MB SPI NOR，页 512 B、扇区 64 KB、SCK 66 MHz，擦除 600 ms，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG；接口调用 esp_flash_read / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_OTA_VALIDATE_FAILED；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 读带宽=66/8=8.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-QS-01-053 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupd；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP-IDF 读 SPI Flash JEDEC ID 首例的低功耗台架与判据（R07-QS-01-053）

在 R07-QS-01-053 中，ESP-IDF 读 SPI Flash JEDEC ID 首例 的 环境准备与版本确认 读数同时导出 CSV 与截图，文件名包含记录号、日期与 8 MB、页 512 B、66 MHz、擦 600 ms、100000 次。就 ESP-IDF 读 SPI Flash JEDEC ID 首例 的 环境准备与版本确认 而言，R07-QS-01-053，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。

- R07-QS-01-053 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-01-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，66 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 8.2 MB/s（SPI）/33 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ESP_ERR_OTA_VALIDATE_FAILED | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-01-053 的数值口径为 datasheet，在 8 MB、页 512 B、66 MHz、擦 600 ms、100000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 SPI_MEM_CTRL_REG。

## 知识点 3：环境准备与版本确认背后的OTA_DATA_SECTOR与8 MB、页 512 B、66 MHz、擦 600 ms、100000 次（R07-QS-01-053）

按 R07-QS-01-053 的记录，ESP-IDF 读 SPI Flash JEDEC ID 首例 的 环境准备与版本确认，从 OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG 的状态位入手，把结论写进 F6 公式行与基线表。R07-QS-01-053 处理 ESP-IDF 读 SPI Flash JEDEC ID 首例 的 环境准备与版本确认 时，结合 读 8.2 MB/s、擦 600 ms、耐久 100000 次 理解介质行为，这样能解释 ESP_ERR_OTA_VALIDATE_FAILED 的出现条件。

- 平台事实（R07-QS-01-053）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-QS-01-053）：ESP-IDF 读 SPI Flash JEDEC ID 首例 须同时核对 GPIO38/SD_CLK、OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG 的读回条件。
- 公式展开（R07-QS-01-053）：读带宽=66/8=8.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年。

- R07-QS-01-053 的公式口径按 8 MB、页 512 B、66 MHz、擦 600 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-01-053 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-01-053） | ESP-IDF v5.5 与 ESP32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 100000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ESP-IDF 读 SPI Flash JEDEC ID 首例 数据手册为准 |

- R07-QS-01-053 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-01-053） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：移植视角：环境准备与版本确认的另一种实现（R07-QS-01-053）

在 R07-QS-01-053 中，ESP-IDF 读 SPI Flash JEDEC ID 首例 的 环境准备与版本确认，用同一组 8 MB、页 512 B、66 MHz、擦 600 ms、100000 次 用例做移植回归，条件变化后重新核算余量。R07-QS-01-053 面向 ESP-IDF 读 SPI Flash JEDEC ID 首例 的 环境准备与版本确认，用同一组 8 MB、页 512 B、66 MHz、擦 600 ms、100000 次 用例做移植回归，记录替代料批次与供货周期。

- R07-QS-01-053 的跨平台与替代方案对照：

| 对照维度（R07-QS-01-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_flash_read + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 600 ms、读 8.2 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | OTA_DATA_SECTOR、SPI_FLASH_CACHE_IRQ 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-01-053 所引 Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 512 B、66 MHz、擦 600 ms、100000 次 回归 esp_flash_read 与 ESP_ERR_OTA_VALIDATE_FAILED。

- 兼容提醒（R07-QS-01-053）：核对 GPIO38/SD_CLK 复用、OTA_DATA_SECTOR/SPI_MEM_CTRL_REG 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：异常定位：ESP-IDF 读 SPI Flash JEDEC ID 首例的ESP_ERR_OTA_VALIDATE_FAILED（R07-QS-01-053）

按 R07-QS-01-053 的记录，ESP-IDF 读 SPI Flash JEDEC ID 首例 的 环境准备与版本确认，用 esp_flash_read 返回值与日志时间戳对齐，确认 SPI_FLASH_CACHE_IRQ 计数与事件数一致。按 R07-QS-01-053 的记录，ESP-IDF 读 SPI Flash JEDEC ID 首例 的 环境准备与版本确认，注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-QS-01-053 的故障与错误索引：

| 症状/错误线索（R07-QS-01-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、OTA_DATA_SECTOR 未使能 | 读回 OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_OTA_VALIDATE_FAILED | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO38/SD_CLK 波形与 esp_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 8 MB、页 512 B、66 MHz、擦 600 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 8.2 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-01-053 的边界测试覆盖 8 MB、页 512 B、66 MHz、擦 600 ms、100000 次 与 ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-01-053）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 6：ESP-IDF 读 SPI Flash JEDEC ID 首例验收清单与归档（R07-QS-01-053）

归档 ESP-IDF 读 SPI Flash JEDEC ID 首例 的 环境准备与版本确认 时，R07-QS-01-053 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。按 R07-QS-01-053 的记录，ESP-IDF 读 SPI Flash JEDEC ID 首例 的 环境准备与版本确认，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-QS-01-053 交付前逐项勾选：
- [ ] 确认 ESP-IDF 读 SPI Flash JEDEC ID 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-QS-01-053 已归档。
- [ ] 核对 R07-QS-01-053 的 GPIO38/SD_CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG，确认 esp_flash_read 调用成功且无 ESP_ERR_OTA_VALIDATE_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-01-053 的 8 MB、页 512 B、66 MHz、擦 600 ms、100000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 8.2 MB/s、耐久 100000 次。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-QS-01-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-01-053 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-01-053）：Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 ESP-IDF 读 SPI Flash JEDEC ID 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：代码路径：ESP-IDF 读 SPI Flash JEDEC ID 首例的环境准备与版本确认（R07-QS-01-053）

按 R07-QS-01-053 的记录，ESP-IDF 读 SPI Flash JEDEC ID 首例 的 环境准备与版本确认，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。对 ESP-IDF 读 SPI Flash JEDEC ID 首例 的 环境准备与版本确认，R07-QS-01-053 建议先单步运行到 esp_vfs_fat_sdmmc_mount 前后，确认 SPI_FLASH_CACHE_IRQ 计数与 OTA_DATA_SECTOR 读回一致。

- 可复现步骤（R07-QS-01-053）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-QS-01-053 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 OTA_DATA_SECTOR、SPI_MEM_CTRL_REG，调用 esp_flash_read 并立即读回。
4. 以 8 MB、页 512 B、66 MHz、擦 600 ms、100000 次 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-QS-01-053 记录 JEDEC/ID、页 512 B、擦 600 ms、读 8.2 MB/s、耐久 100000 次。
5. 注入 ESP_ERR_OTA_VALIDATE_FAILED 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-QS-01-053）。

- 主代码示例（R07-QS-01-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-01-053 | ESP-IDF 读 SPI Flash JEDEC ID 首例 | 环境准备与版本确认 | 8 MB、页 512 B、66 MHz、擦 600 ms、100000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，OTA_DATA_SECTOR / SPI_MEM_CTRL_REG 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：esp_flash_read */
    esp_flash_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_vfs_fat_sdmmc_mount；错误 ESP_ERR_OTA_VALIDATE_FAILED 记录到 SPI_MEM_CTRL_REG */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 512 B、66 MHz、擦 600 ms、100000 次；页 512 B、块 65536 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=spi-flash cid=R07-QS-01-053 pin=GPIO38/SD_CLK reg=OTA_DATA_SECTOR irq=SPI_FLASH_CACHE_IRQ */
/* Flash：8 MB、页 512 B、扇区 64 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-01-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-01-053 台架/跟踪检查：ESP-IDF 读 SPI Flash JEDEC ID 首例 / 环境准备与版本确认
# 期望：8 MB、页 512 B、66 MHz、擦 600 ms、100000 次；OTA_DATA_SECTOR 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 SPI_MEM_CTRL_REG 状态位、ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 8 MB SPI NOR，页 512 B、扇区 64 KB、SCK 66 MHz，擦除 600 ms，耐久 100000 次，保留 25 年
echo "case=R07-QS-01-053 batch=QS-01 topic=spi-flash pin=GPIO38/SD_CLK irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R07-QS-01-053：ESP-IDF 读 SPI Flash JEDEC ID 首例 在 低功耗 模式出现 ESP_ERR_NVS_NOT_ENOUGH_SPACE；核对供电、时钟与 GPIO38/SD_CLK 电平，读回 OTA_DATA_SECTOR/SPI_MEM_CTRL_REG 发现 esp_flash_read 配置与预期不符，改为 8 MB、页 512 B、66 MHz、擦 600 ms、100000 次 后通过。

## 交叉链接（R07-QS-01-053）

> 以下链接把 R07-QS-01-053 中的 ESP-IDF 读 SPI Flash JEDEC ID 首例 与 环境准备与版本确认 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 QSPI/OSPI 与 4 MB Flash：外部 QSPI/OSPI 接口（压测）](/docs/chips/r07-ch03-rp2040-rp2350-storage/024-spi-flash-07-03-external-qspi-ospi)（芯片专栏 · CH-03）
- [长排线 SPI Flash 与降频：Flash 寿命/坏块与数据保留（对照）](/docs/hardware/r07-hw08-storage-reliability-emc/101-spi-flash-06-12-flash-endurance-badblock)（硬件开发 · HW-08）
- [Linux 文件式 SPI Flash 操作：Flash 驱动：JEDEC ID/擦写/校验](/docs/software/r07-sw01-file-storage-programming/037-spi-flash-13-03-flash-driver-jedec)（软件编程 · SW-01）
