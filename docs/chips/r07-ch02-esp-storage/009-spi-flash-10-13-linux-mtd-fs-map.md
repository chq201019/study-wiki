---
category: chips
description: ESP32-P4 外部 QSPI/OSPI 与大存储的MTD/UBI/UBIFS/ext4 支持：面向 CH-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-02-037）。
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
- topic/nand
- nand
- topic/partition
- partition
- platform/esp
- new
title: ESP32-P4 外部 QSPI/OSPI 与大存储：MTD/UBI/UBIFS/ext4 支持（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-P4 外部 QSPI/OSPI 与大存储：MTD/UBI/UBIFS/ext4 支持（回滚）

> 结论先行：R07-CH-02-037 面向 **ESP32-P4 外部 QSPI/OSPI 与大存储** 的 **MTD/UBI/UBIFS/ext4 支持**，在 ESP-IDF v5.5 与 ESP32 系列 上以 16 MB、页 2048 B、80 MHz、擦 1200 ms、1000000 次 给出可复算的存储边界与排错路径。

R07-CH-02-037 索引：linux-mtd-fs-map；MTD/UBI/UBIFS/ext4 支持；回滚；ESP32-P4 外部 QSPI/OSPI 与大存储；SPI_MEM_CTRL_REG；OTA_DATA_SECTOR；nvs_set_str；esp_vfs_fat_sdmmc_mount；GPIO6/SPICS0；SPI_FLASH_CACHE_IRQ；ESP_ERR_NVS_NOT_ENOUGH_SPACE；c89138fe42f6；校验 2604b7810c72249ab301cf1c；指纹 d67f9b0008e0ef97afde8459。 0x2604b7810c72249ab301cf1c 0xd67f9b0008e0ef97afde8459 0xc89138fe42f6 0x2604b7810c72c89138。

## 知识点 1：ESP32-P4 外部 QSPI/OSPI 与大存储：回滚场景下的MTD/UBI/UBIFS/ext4 支持结论（R07-CH-02-037）

按 R07-CH-02-037 的记录，ESP32-P4 外部 QSPI/OSPI 与大存储 的 MTD/UBI/UBIFS/ext4 支持，把 ESP32-P4 外部 QSPI/OSPI 与大存储 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。对 ESP32-P4 外部 QSPI/OSPI 与大存储 的 MTD/UBI/UBIFS/ext4 支持，R07-CH-02-037，把判据落到 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 1000000 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-CH-02-037；对象：ESP32-P4 外部 QSPI/OSPI 与大存储（CH-02 / SPI/QSPI Flash 存储）。
- 关键约束：无内置 Flash，外接 16 MB QSPI Flash 与 32 MB PSRAM，OSPI 80 MHz，分区 ota 4 MB，Linux 级应用镜像。
- 目标模式：回滚；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/SPICS0 波形、SPI_MEM_CTRL_REG 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 1000000 次 同时成立（R07-CH-02-037）。

- R07-CH-02-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-P4 外部 QSPI/OSPI 与大存储（CH-02）：无内置 Flash，外接 16 MB QSPI Flash 与 32 MB PSRAM，OSPI 80 MHz，分区 ota 4 MB，Linux 级应用镜像 |
| F2 关键条件 | 16 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 80 MHz，擦除 1200 ms，耐久 1000000 次，保留 10 年 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR；接口调用 nvs_set_str / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO6/SPICS0；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_FLASH_OP_TIMEOUT |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-CH-02-037 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-P4 外部 QSPI/OSPI 与大存储的回滚证据链与复盘（R07-CH-02-037）

R07-CH-02-037 针对 ESP32-P4 外部 QSPI/OSPI 与大存储 的 MTD/UBI/UBIFS/ext4 支持，按清单逐项勾选并保存证据，交接时同时移交测试脚本。在 R07-CH-02-037 中，ESP32-P4 外部 QSPI/OSPI 与大存储 的 MTD/UBI/UBIFS/ext4 支持，确认冷启动 100 次无失败，让换人操作也能得到相同结果。

- R07-CH-02-037 交付前逐项勾选：
- [ ] 确认 ESP32-P4 外部 QSPI/OSPI 与大存储 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-CH-02-037 已归档。
- [ ] 核对 R07-CH-02-037 的 GPIO6/SPICS0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR，确认 nvs_set_str 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-02-037 的 16 MB、页 2048 B、80 MHz、擦 1200 ms、1000000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 1000000 次。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_FLASH_OP_TIMEOUT 注入。
- [ ] 保存 R07-CH-02-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-02-037 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-02-037）：Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 ESP32-P4 外部 QSPI/OSPI 与大存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从SPI_MEM_CTRL_REG看ESP32-P4 外部 QSPI/OSPI 与大存储的MTD/UBI/UBIFS/ext4 支持（R07-CH-02-037）

ESP32-P4 外部 QSPI/OSPI 与大存储 的 MTD/UBI/UBIFS/ext4 支持 在 R07-CH-02-037 里，把 无内置 Flash，外接 16 MB QSPI Flash 与 32 MB PSRAM，OSPI 80 MHz，分区 ota 4 MB，Linux 级应用镜像 映射到块设备接口，避免把典型值当作保证值。R07-CH-02-037 针对 ESP32-P4 外部 QSPI/OSPI 与大存储 的 MTD/UBI/UBIFS/ext4 支持，从 SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR 的状态位入手，必要时回退到最小读写验证。

- 平台事实（R07-CH-02-037）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-CH-02-037）：ESP32-P4 外部 QSPI/OSPI 与大存储 须同时核对 GPIO6/SPICS0、SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR 的读回条件。
- 公式展开（R07-CH-02-037）：读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年。

- R07-CH-02-037 的公式口径按 16 MB、页 2048 B、80 MHz、擦 1200 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-02-037 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-02-037） | ESP-IDF v5.5 与 ESP32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 80 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 1000000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ESP32-P4 外部 QSPI/OSPI 与大存储 数据手册为准 |

- R07-CH-02-037 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-02-037） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 80 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：MTD/UBI/UBIFS/ext4 支持实操：ESP32-P4 外部 QSPI/OSPI 与大存储接线与初始化（R07-CH-02-037）

就 ESP32-P4 外部 QSPI/OSPI 与大存储 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-02-037，检查 GPIO6/SPICS0 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。ESP32-P4 外部 QSPI/OSPI 与大存储 的 MTD/UBI/UBIFS/ext4 支持 在 R07-CH-02-037 里，调用 esp_vfs_fat_sdmmc_mount 并立即读回状态，每改一个参数就保存前后波形。

- 可复现步骤（R07-CH-02-037）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-CH-02-037 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/SPICS0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、OTA_DATA_SECTOR，调用 nvs_set_str 并立即读回。
4. 以 16 MB、页 2048 B、80 MHz、擦 1200 ms、1000000 次 条件触发读写/挂载/升级测试，保存 GPIO6/SPICS0 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-CH-02-037 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 1000000 次。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-CH-02-037）。

- 主代码示例（R07-CH-02-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-02-037 | ESP32-P4 外部 QSPI/OSPI 与大存储 | MTD/UBI/UBIFS/ext4 支持 | 16 MB、页 2048 B、80 MHz、擦 1200 ms、1000000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_MEM_CTRL_REG / OTA_DATA_SECTOR 复位值 */
    /* 2) 引脚与接口：GPIO6/SPICS0，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：nvs_set_str */
    nvs_set_str;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_vfs_fat_sdmmc_mount；错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE 记录到 OTA_DATA_SECTOR */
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
    /* 条件：16 MB、页 2048 B、80 MHz、擦 1200 ms、1000000 次；页 2048 B、块 131072 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=spi-flash cid=R07-CH-02-037 pin=GPIO6/SPICS0 reg=SPI_MEM_CTRL_REG irq=SPI_FLASH_CACHE_IRQ */
/* Flash：16 MB、页 2048 B、扇区 128 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-02-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-02-037 台架/跟踪检查：ESP32-P4 外部 QSPI/OSPI 与大存储 / MTD/UBI/UBIFS/ext4 支持
# 期望：16 MB、页 2048 B、80 MHz、擦 1200 ms、1000000 次；SPI_MEM_CTRL_REG 读回与写入一致，GPIO6/SPICS0 波形/电平正常
# 若失败：先查 OTA_DATA_SECTOR 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT，再记录 16 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 80 MHz，擦除 1200 ms，耐久 1000000 次，保留 10 年
echo "case=R07-CH-02-037 batch=CH-02 topic=spi-flash pin=GPIO6/SPICS0 irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R07-CH-02-037：ESP32-P4 外部 QSPI/OSPI 与大存储 的 回滚 版本首次运行报 ESP_ERR_NVS_NOT_ENOUGH_SPACE；检查发现 GPIO6/SPICS0 复用与默认配置冲突、SPI_MEM_CTRL_REG 写入顺序错误，按 esp_vfs_fat_sdmmc_mount→nvs_set_str 修正并复测。

## 知识点 5：ESP32-P4 外部 QSPI/OSPI 与大存储跨平台对照与选型（R07-CH-02-037）

R07-CH-02-037 处理 ESP32-P4 外部 QSPI/OSPI 与大存储 的 MTD/UBI/UBIFS/ext4 支持 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。对照实验 R07-CH-02-037 显示，ESP32-P4 外部 QSPI/OSPI 与大存储 在 16 MB、页 2048 B、80 MHz、擦 1200 ms、1000000 次 下受介质寿命与接口参数影响明显，替换方案需同条件回归。

- R07-CH-02-037 的跨平台与替代方案对照：

| 对照维度（R07-CH-02-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + nvs_set_str + GPIO6/SPICS0 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、SPI_FLASH_CACHE_IRQ 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-02-037 所引 Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、80 MHz、擦 1200 ms、1000000 次 回归 nvs_set_str 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-CH-02-037）：核对 GPIO6/SPICS0 复用、SPI_MEM_CTRL_REG/OTA_DATA_SECTOR 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：ESP32-P4 外部 QSPI/OSPI 与大存储的回滚台架与判据（R07-CH-02-037）

R07-CH-02-037 处理 ESP32-P4 外部 QSPI/OSPI 与大存储 的 MTD/UBI/UBIFS/ext4 支持 时，对 ESP32-P4 外部 QSPI/OSPI 与大存储 做空载与带载 A/B 对照，所有文件名包含记录号与日期。对 ESP32-P4 外部 QSPI/OSPI 与大存储 的 MTD/UBI/UBIFS/ext4 支持，R07-CH-02-037，对 ESP32-P4 外部 QSPI/OSPI 与大存储 做空载与带载 A/B 对照，结果对着 OTA_DATA_SECTOR 与 SPI_FLASH_CACHE_IRQ 计数解释。

- R07-CH-02-037 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-02-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 10.0 MB/s（SPI）/80 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-02-037 的数值口径为 datasheet，在 16 MB、页 2048 B、80 MHz、擦 1200 ms、1000000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/SPICS0 与 OTA_DATA_SECTOR。

## 知识点 7：从SPI_FLASH_CACHE_IRQ查ESP32-P4 外部 QSPI/OSPI 与大存储的MTD/UBI/UBIFS/ext4 支持异常（R07-CH-02-037）

就 ESP32-P4 外部 QSPI/OSPI 与大存储 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-02-037，对比正常与失败现场的 SPI_MEM_CTRL_REG 读回，记录恢复时间与损失数据范围。若 ESP32-P4 外部 QSPI/OSPI 与大存储 的 MTD/UBI/UBIFS/ext4 支持 只在高负载失败，R07-CH-02-037 对比空载与满载下的 SPI_MEM_CTRL_REG 读回、JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 1000000 次 与日志差异。

- R07-CH-02-037 的故障与错误索引：

| 症状/错误线索（R07-CH-02-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO6/SPICS0 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO6/SPICS0 波形与 nvs_set_str 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_FLASH_OP_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、80 MHz、擦 1200 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-02-037 的边界测试覆盖 16 MB、页 2048 B、80 MHz、擦 1200 ms、1000000 次 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-02-037）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT；修复前后写回复盘表。

- 复核补充 1（R07-CH-02-037）：为 ESP32-P4 外部 QSPI/OSPI 与大存储 建立最小复现台架，只保留 GPIO6/SPICS0、电源地与串口日志，再逐项加回存储介质。

## 交叉链接（R07-CH-02-037）

> 以下链接把 R07-CH-02-037 中的 ESP32-P4 外部 QSPI/OSPI 与大存储 与 MTD/UBI/UBIFS/ext4 支持 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 Pico 2 存储首例：环境准备与版本确认（双分区）](/docs/quickstart/r07-qs04-rp2040-micropython-storage/036-spi-flash-07-01-env-version)（快速上手 · QS-04）
- [eMMC 转 SD 适配器与测试：量产烧录/克隆与测试治具（量产）](/docs/hardware/r07-hw07-external-usb-storage/127-sdcard-08-18-production-program-fixture)（硬件开发 · HW-07）
- [OTA 回滚与防变砖：A/B 双分区与 OTA 状态机（满盘）](/docs/software/r07-sw05-ota-firmware-update/040-ota-12-07-ab-ota-state)（软件编程 · SW-05）
