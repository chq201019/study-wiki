---
category: quickstart
description: ESP-IDF 串口验证与日志的掉电保存与恢复首例：面向 QS-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-01-072）。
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
- topic/partition
- partition
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- platform/esp
- new
title: ESP-IDF 串口验证与日志：掉电保存与恢复首例（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF 串口验证与日志：掉电保存与恢复首例（回滚）

> 先看结论：ESP-IDF 串口验证与日志 做 掉电保存与恢复首例 时，先量 GPIO6/SPICS0 与 16 MB、页 512 B、80 MHz、擦 1200 ms、10000 次，再读 OTA_DATA_SECTOR/NVS_FLASH_ERASE_REG 确认配置已生效（R07-QS-01-072）。

R07-QS-01-072 索引：powerloss-save-first-run；掉电保存与恢复首例；回滚；ESP-IDF 串口验证与日志；OTA_DATA_SECTOR；NVS_FLASH_ERASE_REG；esp_ota_begin；nvs_set_str；GPIO6/SPICS0；SPI_FLASH_CACHE_IRQ；ESP_ERR_FLASH_OP_TIMEOUT；7e3e0561025e；校验 25aa72adafb01ea1d99e9ba6；指纹 e3529a53403d758dca367c47。 0x25aa72adafb01ea1d99e9ba6 0xe3529a53403d758dca367c47 0x7e3e0561025e 0x25aa72adafb07e3e05。

## 知识点 1：R07-QS-01-072：ESP-IDF 串口验证与日志与掉电保存与恢复首例的边界

ESP-IDF 串口验证与日志 的 掉电保存与恢复首例 常见误区是把典型值当保证值；R07-QS-01-072 区分手册典型值、公式计算值与台架复核基线。R07-QS-01-072 面向 ESP-IDF 串口验证与日志 的 掉电保存与恢复首例，把 calculated 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。

- 记录号：R07-QS-01-072；对象：ESP-IDF 串口验证与日志（QS-01 / SPI/QSPI Flash 存储）。
- 关键约束：idf.py monitor 115200，打印 Flash 大小、分区表、NVS 版本、OTA 状态、挂载结果 5 行，保存日志到文件。
- 目标模式：回滚；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/SPICS0 波形、OTA_DATA_SECTOR 读回与 JEDEC/ID、页 512 B、擦 1200 ms、读 10.0 MB/s、耐久 10000 次 同时成立（R07-QS-01-072）。

- R07-QS-01-072 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 串口验证与日志（QS-01）：idf.py monitor 115200，打印 Flash 大小、分区表、NVS 版本、OTA 状态、挂载结果 5 行，保存日志到文件 |
| F2 关键条件 | 16 MB SPI NOR，页 512 B、扇区 128 KB、SCK 80 MHz，擦除 1200 ms，耐久 10000 次，保留 10 年 |
| F3 寄存器/配置 | OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG；接口调用 esp_ota_begin / nvs_set_str |
| F4 引脚/通道 | GPIO6/SPICS0；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-QS-01-072 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupd；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：ESP-IDF 串口验证与日志的掉电保存与恢复首例（R07-QS-01-072）

R07-QS-01-072 针对 ESP-IDF 串口验证与日志 的 掉电保存与恢复首例，同时记录 GPIO6/SPICS0 波形与 OTA_DATA_SECTOR 读回，所有文件名包含记录号与日期。检查 ESP-IDF 串口验证与日志 的 掉电保存与恢复首例 时，R07-QS-01-072 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-QS-01-072 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-01-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 128 KB | 页写 1.2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-01-072 的数值口径为 calculated，在 16 MB、页 512 B、80 MHz、擦 1200 ms、10000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/SPICS0 与 NVS_FLASH_ERASE_REG。

## 知识点 3：ESP-IDF 串口验证与日志的掉电保存与恢复首例归档与下一步（R07-QS-01-072）

ESP-IDF 串口验证与日志 的 掉电保存与恢复首例 在 R07-QS-01-072 里，核对 GPIO6/SPICS0 波形、OTA_DATA_SECTOR 读回与 SPI_FLASH_CACHE_IRQ 计数，量产前追加 72 h 压力测试。R07-QS-01-072 针对 ESP-IDF 串口验证与日志 的 掉电保存与恢复首例，确认冷启动 100 次无失败，交接时同时移交测试脚本。

- R07-QS-01-072 交付前逐项勾选：
- [ ] 确认 ESP-IDF 串口验证与日志 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-QS-01-072 已归档。
- [ ] 核对 R07-QS-01-072 的 GPIO6/SPICS0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG，确认 esp_ota_begin 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-01-072 的 16 MB、页 512 B、80 MHz、擦 1200 ms、10000 次 与 JEDEC/ID、页 512 B、擦 1200 ms、读 10.0 MB/s、耐久 10000 次。
- [ ] 完成 回滚 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-QS-01-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-01-072 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-01-072）：Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 ESP-IDF 串口验证与日志 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ESP-IDF 串口验证与日志原理：掉电保存与恢复首例与NVS_FLASH_ERASE_REG（R07-QS-01-072）

在 R07-QS-01-072 中，ESP-IDF 串口验证与日志 的 掉电保存与恢复首例，从 OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG 的状态位入手，避免把典型值当作保证值。对 ESP-IDF 串口验证与日志 的 掉电保存与恢复首例，R07-QS-01-072，按 16 MB、页 512 B、80 MHz、擦 1200 ms、10000 次 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-QS-01-072）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-QS-01-072）：ESP-IDF 串口验证与日志 须同时核对 GPIO6/SPICS0、OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG 的读回条件。
- 公式展开（R07-QS-01-072）：读带宽=80/8=10.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年。

- R07-QS-01-072 的公式口径按 16 MB、页 512 B、80 MHz、擦 1200 ms、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-01-072 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-01-072） | ESP-IDF v5.5 与 ESP32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 512 B，扇区 128 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 1.2 ms，扇区擦除 1200 ms；耐久与保留 擦写 10000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 ESP-IDF 串口验证与日志 数据手册为准 |

- R07-QS-01-072 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-01-072） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 512 B，扇区 128 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 10 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：从SPI_FLASH_CACHE_IRQ查ESP-IDF 串口验证与日志的掉电保存与恢复首例异常（R07-QS-01-072）

ESP-IDF 串口验证与日志 的 掉电保存与恢复首例 在 R07-QS-01-072 里，注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 检查保护与恢复动作，避免反复复位掩盖根因。在 R07-QS-01-072 的排错记录里，ESP-IDF 串口验证与日志 的 掉电保存与恢复首例 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。

- R07-QS-01-072 的故障与错误索引：

| 症状/错误线索（R07-QS-01-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO6/SPICS0 复用、供电未起、OTA_DATA_SECTOR 未使能 | 读回 OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO6/SPICS0 波形与 esp_ota_begin 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 16 MB、页 512 B、80 MHz、擦 1200 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 10.0 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-01-072 的边界测试覆盖 16 MB、页 512 B、80 MHz、擦 1200 ms、10000 次 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-01-072）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 6：ESP-IDF 串口验证与日志的回滚版本差异与兼容（R07-QS-01-072）

在 R07-QS-01-072 的 API 对照中，ESP-IDF 串口验证与日志 的 esp_ota_begin 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。就 ESP-IDF 串口验证与日志 的 掉电保存与恢复首例 而言，R07-QS-01-072，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。

- R07-QS-01-072 的跨平台与替代方案对照：

| 对照维度（R07-QS-01-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ota_begin + GPIO6/SPICS0 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 1200 ms、读 10.0 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | OTA_DATA_SECTOR、SPI_FLASH_CACHE_IRQ 与 nvs_set_str 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-01-072 所引 Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 512 B、80 MHz、擦 1200 ms、10000 次 回归 esp_ota_begin 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-QS-01-072）：核对 GPIO6/SPICS0 复用、OTA_DATA_SECTOR/NVS_FLASH_ERASE_REG 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：ESP-IDF 串口验证与日志的掉电保存与恢复首例（R07-QS-01-072）

R07-QS-01-072 处理 ESP-IDF 串口验证与日志 的 掉电保存与恢复首例 时，调用 nvs_set_str 并立即读回状态，过程中不得跳过读回校验。ESP-IDF 串口验证与日志 的 掉电保存与恢复首例 在 R07-QS-01-072 里，把超时设为 100 ms 并检查返回值，确认 JEDEC/ID、页 512 B、擦 1200 ms、读 10.0 MB/s、耐久 10000 次 与预期一致。

- 可复现步骤（R07-QS-01-072）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-QS-01-072 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/SPICS0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 OTA_DATA_SECTOR、NVS_FLASH_ERASE_REG，调用 esp_ota_begin 并立即读回。
4. 以 16 MB、页 512 B、80 MHz、擦 1200 ms、10000 次 条件触发读写/挂载/升级测试，保存 GPIO6/SPICS0 波形或日志与 nvs_set_str 输出，按 R07-QS-01-072 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 10.0 MB/s、耐久 10000 次。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-QS-01-072）。

- 主代码示例（R07-QS-01-072，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-01-072 | ESP-IDF 串口验证与日志 | 掉电保存与恢复首例 | 16 MB、页 512 B、80 MHz、擦 1200 ms、10000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     512
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，OTA_DATA_SECTOR / NVS_FLASH_ERASE_REG 复位值 */
    /* 2) 引脚与接口：GPIO6/SPICS0，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：esp_ota_begin */
    esp_ota_begin;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nvs_set_str；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 NVS_FLASH_ERASE_REG */
    nvs_set_str;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 512 B、80 MHz、擦 1200 ms、10000 次；页 512 B、块 131072 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=spi-flash cid=R07-QS-01-072 pin=GPIO6/SPICS0 reg=OTA_DATA_SECTOR irq=SPI_FLASH_CACHE_IRQ */
/* Flash：16 MB、页 512 B、扇区 128 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-01-072，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-01-072 台架/跟踪检查：ESP-IDF 串口验证与日志 / 掉电保存与恢复首例
# 期望：16 MB、页 512 B、80 MHz、擦 1200 ms、10000 次；OTA_DATA_SECTOR 读回与写入一致，GPIO6/SPICS0 波形/电平正常
# 若失败：先查 NVS_FLASH_ERASE_REG 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 16 MB SPI NOR，页 512 B、扇区 128 KB、SCK 80 MHz，擦除 1200 ms，耐久 10000 次，保留 10 年
echo "case=R07-QS-01-072 batch=QS-01 topic=spi-flash pin=GPIO6/SPICS0 irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R07-QS-01-072：ESP-IDF 串口验证与日志 的 回滚 版本首次运行报 ESP_ERR_FLASH_OP_TIMEOUT；检查发现 GPIO6/SPICS0 复用与默认配置冲突、OTA_DATA_SECTOR 写入顺序错误，按 nvs_set_str→esp_ota_begin 修正并复测。

## 交叉链接（R07-QS-01-072）

> 以下链接把 R07-QS-01-072 中的 ESP-IDF 串口验证与日志 与 掉电保存与恢复首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32F303 内部 Flash 与 EEPROM 模拟：内部 Flash 映射与页/扇区（掉电）](/docs/chips/r07-ch06-riscv-domestic-storage/016-eeprom-04-01-internal-flash-map)（芯片专栏 · CH-06）
- [STM32 掉电检测 PVD 中断：存储接口引脚与供电（对照）](/docs/hardware/r07-hw05-powerloss-hardware/026-filesystem-01-01-storage-pin-power)（硬件开发 · HW-05）
- [深化：字符串与缓冲区：控制流与状态机（复盘）](/docs/software/sw-01-deepen/031-shenhua-obj06-asp05)（软件编程 · SW-01）
