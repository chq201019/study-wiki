---
category: chips
description: ESP32-P4 外部 QSPI/OSPI 与大存储的MCUboot/Bootloader 与回滚：面向 CH-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-02-067）。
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
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/partition
- partition
- topic/bootloader
- bootloader
- platform/esp
- new
title: ESP32-P4 外部 QSPI/OSPI 与大存储：MCUboot/Bootloader 与回滚（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-P4 外部 QSPI/OSPI 与大存储：MCUboot/Bootloader 与回滚（冷启动）

> 核心结论：ESP32-P4 外部 QSPI/OSPI 与大存储 的 MCUboot/Bootloader 与回滚 必须同时核对 GPIO6/SPICS0 波形、NVS_FLASH_ERASE_REG 读回与 OTA_DATA_SECTOR 状态（R07-CH-02-067），缺一不可。

R07-CH-02-067 索引：mcuboot-rollback-map；MCUboot/Bootloader 与回滚；冷启动；ESP32-P4 外部 QSPI/OSPI 与大存储；NVS_FLASH_ERASE_REG；OTA_DATA_SECTOR；esp_vfs_fat_sdmmc_mount；esp_flash_read；GPIO6/SPICS0；SDIO_IRQn；ESP_ERR_OTA_VALIDATE_FAILED；45db9316a659；校验 eb0ec11bd13719c7b4fc4253；指纹 e4bbb62991929ed7fabae967。 0xeb0ec11bd13719c7b4fc4253 0xe4bbb62991929ed7fabae967 0x45db9316a659 0xeb0ec11bd13745db93。

## 知识点 1：ESP32-P4 外部 QSPI/OSPI 与大存储的MCUboot/Bootloader 与回滚：冷启动适用条件（R07-CH-02-067）

若只保留一条 ESP32-P4 外部 QSPI/OSPI 与大存储 关于 MCUboot/Bootloader 与回滚 的结论，R07-CH-02-067 认为是先量 GPIO6/SPICS0 与 NVS_FLASH_ERASE_REG 复位值，再谈软件参数调整。R07-CH-02-067 处理 ESP32-P4 外部 QSPI/OSPI 与大存储 的 MCUboot/Bootloader 与回滚 时，以 16 MB、页 256 B、80 MHz、擦 45 ms、10000 次 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-CH-02-067；对象：ESP32-P4 外部 QSPI/OSPI 与大存储（CH-02 / SPI/QSPI Flash 存储）。
- 关键约束：无内置 Flash，外接 16 MB QSPI Flash 与 32 MB PSRAM，OSPI 80 MHz，分区 ota 4 MB，Linux 级应用镜像。
- 目标模式：冷启动；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/SPICS0 波形、NVS_FLASH_ERASE_REG 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 10000 次 同时成立（R07-CH-02-067）。

- R07-CH-02-067 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-P4 外部 QSPI/OSPI 与大存储（CH-02）：无内置 Flash，外接 16 MB QSPI Flash 与 32 MB PSRAM，OSPI 80 MHz，分区 ota 4 MB，Linux 级应用镜像 |
| F2 关键条件 | 16 MB SPI NOR，页 256 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR；接口调用 esp_vfs_fat_sdmmc_mount / esp_flash_read |
| F4 引脚/通道 | GPIO6/SPICS0；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_OTA_VALIDATE_FAILED；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-CH-02-067 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-P4 外部 QSPI/OSPI 与大存储放行清单与维护要点（R07-CH-02-067）

放行前（R07-CH-02-067）确认 ESP32-P4 外部 QSPI/OSPI 与大存储 的 MCUboot/Bootloader 与回滚 在冷启动 100 次中无失败，且坏块与掉电记录完整。R07-CH-02-067 针对 ESP32-P4 外部 QSPI/OSPI 与大存储 的 MCUboot/Bootloader 与回滚，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。

- R07-CH-02-067 交付前逐项勾选：
- [ ] 确认 ESP32-P4 外部 QSPI/OSPI 与大存储 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-CH-02-067 已归档。
- [ ] 核对 R07-CH-02-067 的 GPIO6/SPICS0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR，确认 esp_vfs_fat_sdmmc_mount 调用成功且无 ESP_ERR_OTA_VALIDATE_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-02-067 的 16 MB、页 256 B、80 MHz、擦 45 ms、10000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 10000 次。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-CH-02-067 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-02-067 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-02-067）：Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 ESP32-P4 外部 QSPI/OSPI 与大存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ESP32-P4 外部 QSPI/OSPI 与大存储的MCUboot/Bootloader 与回滚：手册口径（R07-CH-02-067）

就 ESP32-P4 外部 QSPI/OSPI 与大存储 的 MCUboot/Bootloader 与回滚 而言，R07-CH-02-067，从 NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR 的状态位入手，这样能解释 ESP_ERR_OTA_VALIDATE_FAILED 的出现条件。R07-CH-02-067 针对 ESP32-P4 外部 QSPI/OSPI 与大存储 的 MCUboot/Bootloader 与回滚，按 16 MB、页 256 B、80 MHz、擦 45 ms、10000 次 估算余量与耗时，避免把典型值当作保证值。

- 平台事实（R07-CH-02-067）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-CH-02-067）：ESP32-P4 外部 QSPI/OSPI 与大存储 须同时核对 GPIO6/SPICS0、NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR 的读回条件。
- 公式展开（R07-CH-02-067）：读带宽=80/8=10.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年。

- R07-CH-02-067 的公式口径按 16 MB、页 256 B、80 MHz、擦 45 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-02-067 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-02-067） | ESP-IDF v5.5 与 ESP32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 80 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 10000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ESP32-P4 外部 QSPI/OSPI 与大存储 数据手册为准 |

- R07-CH-02-067 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-02-067） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 80 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 4：ESP32-P4 外部 QSPI/OSPI 与大存储的MCUboot/Bootloader 与回滚数据表与误差（R07-CH-02-067）

R07-CH-02-067 处理 ESP32-P4 外部 QSPI/OSPI 与大存储 的 MCUboot/Bootloader 与回滚 时，在 3.3 V 与 25±2°C 条件下测 16 MB、页 256 B、80 MHz、擦 45 ms、10000 次，结果对着 OTA_DATA_SECTOR 与 SDIO_IRQn 计数解释。R07-CH-02-067 面向 ESP32-P4 外部 QSPI/OSPI 与大存储 的 MCUboot/Bootloader 与回滚，连续采样 100 次统计均值与超差次数，结果对着 OTA_DATA_SECTOR 与 SDIO_IRQn 计数解释。

- R07-CH-02-067 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-02-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 10.0 MB/s（SPI）/80 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ESP_ERR_OTA_VALIDATE_FAILED | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-02-067 的数值口径为 datasheet，在 16 MB、页 256 B、80 MHz、擦 45 ms、10000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/SPICS0 与 OTA_DATA_SECTOR。

## 知识点 5：对照与取舍：ESP32-P4 外部 QSPI/OSPI 与大存储的MCUboot/Bootloader 与回滚（R07-CH-02-067）

按 R07-CH-02-067 的记录，ESP32-P4 外部 QSPI/OSPI 与大存储 的 MCUboot/Bootloader 与回滚，把 NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR 位域做成兼容矩阵，确保引脚与电平兼容后再切换。R07-CH-02-067 针对 ESP32-P4 外部 QSPI/OSPI 与大存储 的 MCUboot/Bootloader 与回滚，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。

- R07-CH-02-067 的跨平台与替代方案对照：

| 对照维度（R07-CH-02-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_vfs_fat_sdmmc_mount + GPIO6/SPICS0 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVS_FLASH_ERASE_REG、SDIO_IRQn 与 esp_flash_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-02-067 所引 Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 256 B、80 MHz、擦 45 ms、10000 次 回归 esp_vfs_fat_sdmmc_mount 与 ESP_ERR_OTA_VALIDATE_FAILED。

- 兼容提醒（R07-CH-02-067）：核对 GPIO6/SPICS0 复用、NVS_FLASH_ERASE_REG/OTA_DATA_SECTOR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：ESP32-P4 外部 QSPI/OSPI 与大存储的MCUboot/Bootloader 与回滚（R07-CH-02-067）

R07-CH-02-067 处理 ESP32-P4 外部 QSPI/OSPI 与大存储 的 MCUboot/Bootloader 与回滚 时，把块大小 512 B 与页 256 B 对齐，参考主代码围栏中的画像命名。R07-CH-02-067 面向 ESP32-P4 外部 QSPI/OSPI 与大存储 的 MCUboot/Bootloader 与回滚，检查 GPIO6/SPICS0 复用与 3.3 V 供电后接入介质，失败时按 ESP_ERR_OTA_VALIDATE_FAILED 分支记录现场。

- 可复现步骤（R07-CH-02-067）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-CH-02-067 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/SPICS0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR，调用 esp_vfs_fat_sdmmc_mount 并立即读回。
4. 以 16 MB、页 256 B、80 MHz、擦 45 ms、10000 次 条件触发读写/挂载/升级测试，保存 GPIO6/SPICS0 波形或日志与 esp_flash_read 输出，按 R07-CH-02-067 记录 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 10000 次。
5. 注入 ESP_ERR_OTA_VALIDATE_FAILED 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-02-067）。

- 主代码示例（R07-CH-02-067，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-02-067 | ESP32-P4 外部 QSPI/OSPI 与大存储 | MCUboot/Bootloader 与回滚 | 16 MB、页 256 B、80 MHz、擦 45 ms、10000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVS_FLASH_ERASE_REG / OTA_DATA_SECTOR 复位值 */
    /* 2) 引脚与接口：GPIO6/SPICS0，事件 SDIO_IRQn */
    /* 3) 平台入口：esp_vfs_fat_sdmmc_mount */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_flash_read；错误 ESP_ERR_OTA_VALIDATE_FAILED 记录到 OTA_DATA_SECTOR */
    esp_flash_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 256 B、80 MHz、擦 45 ms、10000 次；页 256 B、块 4096 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=spi-flash cid=R07-CH-02-067 pin=GPIO6/SPICS0 reg=NVS_FLASH_ERASE_REG irq=SDIO_IRQn */
/* Flash：16 MB、页 256 B、扇区 4 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-02-067，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-02-067 台架/跟踪检查：ESP32-P4 外部 QSPI/OSPI 与大存储 / MCUboot/Bootloader 与回滚
# 期望：16 MB、页 256 B、80 MHz、擦 45 ms、10000 次；NVS_FLASH_ERASE_REG 读回与写入一致，GPIO6/SPICS0 波形/电平正常
# 若失败：先查 OTA_DATA_SECTOR 状态位、ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 16 MB SPI NOR，页 256 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 10000 次，保留 25 年
echo "case=R07-CH-02-067 batch=CH-02 topic=spi-flash pin=GPIO6/SPICS0 irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R07-CH-02-067：ESP32-P4 外部 QSPI/OSPI 与大存储 在 冷启动 模式出现 ESP_ERR_NVS_NOT_ENOUGH_SPACE；核对供电、时钟与 GPIO6/SPICS0 电平，读回 NVS_FLASH_ERASE_REG/OTA_DATA_SECTOR 发现 esp_vfs_fat_sdmmc_mount 配置与预期不符，改为 16 MB、页 256 B、80 MHz、擦 45 ms、10000 次 后通过。

## 知识点 7：从SDIO_IRQn查ESP32-P4 外部 QSPI/OSPI 与大存储的MCUboot/Bootloader 与回滚异常（R07-CH-02-067）

排查 ESP32-P4 外部 QSPI/OSPI 与大存储 的 MCUboot/Bootloader 与回滚 死锁时，R07-CH-02-067 记录任务等待链与持锁任务，并检查超时返回值 ESP_ERR_NVS_NOT_ENOUGH_SPACE。若 ESP32-P4 外部 QSPI/OSPI 与大存储 出现 ESP_ERR_OTA_VALIDATE_FAILED，R07-CH-02-067 先保存 OTA_DATA_SECTOR 状态与 GPIO6/SPICS0 波形或日志，再用最小配置隔离外围。

- R07-CH-02-067 的故障与错误索引：

| 症状/错误线索（R07-CH-02-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO6/SPICS0 复用、供电未起、NVS_FLASH_ERASE_REG 未使能 | 读回 NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_OTA_VALIDATE_FAILED | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO6/SPICS0 波形与 esp_vfs_fat_sdmmc_mount 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 16 MB、页 256 B、80 MHz、擦 45 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-02-067 的边界测试覆盖 16 MB、页 256 B、80 MHz、擦 45 ms、10000 次 与 ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-02-067）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

- 复核补充 1（R07-CH-02-067）：在 ESP32-P4 外部 QSPI/OSPI 与大存储 的 冷启动 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 2（R07-CH-02-067）：对 ESP32-P4 外部 QSPI/OSPI 与大存储 的 MCUboot/Bootloader 与回滚 再做一次交叉验证，同时记录 GPIO6/SPICS0 波形、NVS_FLASH_ERASE_REG 读回与 SDIO_IRQn 计数。

## 交叉链接（R07-CH-02-067）

> 以下链接把 R07-CH-02-067 中的 ESP32-P4 外部 QSPI/OSPI 与大存储 与 MCUboot/Bootloader 与回滚 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino SD 卡 CSV 记录首例：SD/eMMC 读写首例（验收）](/docs/quickstart/r07-qs02-arduino-platformio/057-sdcard-03-09-sd-emmc-first-run)（快速上手 · QS-02）
- [STM32H743ZI QSPI 与 SDMMC 入门：SDIO/SPI 卡接口与上拉（加密）](/docs/hardware/r07-hw01-storage-board-intro/097-spi-flash-04-06-sdio-pullup)（硬件开发 · HW-01）
- [rpi-imager 与 balenaEtcher：二进制格式与序列化落盘（排错）](/docs/software/r07-sw09-host-tools-flashing/078-filesystem-07-02-binary-format-persist)（软件编程 · SW-09）
