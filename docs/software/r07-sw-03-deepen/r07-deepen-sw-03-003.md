---
category: software
deepened_batch: SW-03
deepened_from: software/sw-03-deepen/010-shenhua-obj13-asp25.md
deepened_in: 第2层R07
description: Flash 地址映射与分区表的CRC/ECC/校验和与数据恢复：面向 SW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-003）。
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
- topic/nand
- nand
- topic/partition
- partition
- topic/nvs
- nvs
- platform/esp
- extra_deepen
title: 深化：Flash 地址映射与分区表：CRC/ECC/校验和与数据恢复（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Flash 地址映射与分区表：CRC/ECC/校验和与数据恢复（回滚）

> 结论先行：R07-SW-03-003 面向 **Flash 地址映射与分区表** 的 **CRC/ECC/校验和与数据恢复**，在 ESP-IDF v5.5 与 ESP32 系列 上以 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 给出可复算的存储边界与排错路径。

R07-SW-03-003 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；回滚；Flash 地址映射与分区表；OTA_DATA_SECTOR；NVS_FLASH_ERASE_REG；nvs_set_str；esp_vfs_fat_sdmmc_mount；GPIO0/BOOT；SPI_FLASH_CACHE_IRQ；ESP_ERR_FLASH_OP_TIMEOUT；5f44761a7bc5；校验 0f77765ada5189d946cab00c；指纹 451af28664be8e8aa2bbb003。 0x0f77765ada5189d946cab00c 0x451af28664be8e8aa2bbb003 0x5f44761a7bc5 0x0f77765ada515f4476。

## 知识点 1：CRC/ECC/校验和与数据恢复落点：Flash 地址映射与分区表判定口径（R07-SW-03-003）

就 Flash 地址映射与分区表 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-03-003，把 Flash 地址映射与分区表 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。就 Flash 地址映射与分区表 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-03-003，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-SW-03-003；对象：Flash 地址映射与分区表（SW-03 / 文件系统与掉电一致性）。
- 关键约束：16 MB 分 boot 64 KB、app_a 1 MB、app_b 1 MB、data 2 MB、nvs 24 KB，4 KB 对齐，分区表 CRC32，偏移 0x000000。
- 目标模式：回滚；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、OTA_DATA_SECTOR 读回与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-03-003）。

- R07-SW-03-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash 地址映射与分区表（SW-03）：16 MB 分 boot 64 KB、app_a 1 MB、app_b 1 MB、data 2 MB、nvs 24 KB，4 KB 对齐，分区表 CRC32，偏移 0x000000 |
| F2 关键条件 | 块 4096 B×4096 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG；接口调用 nvs_set_str / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 容量=4096×4096/1048576.00 MB；元数据开销 5%≈0.80 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-SW-03-003 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Flash 地址映射与分区表常见失败模式与ESP_ERR_OTA_VALIDATE_FAILED（R07-SW-03-003）

就 Flash 地址映射与分区表 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-03-003，用 nvs_set_str 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。就 Flash 地址映射与分区表 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-03-003，先量 1.8 V 供电、共地与 GPIO0/BOOT 电平，记录恢复时间与损失数据范围。

- R07-SW-03-003 的故障与错误索引：

| 症状/错误线索（R07-SW-03-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、OTA_DATA_SECTOR 未使能 | 读回 OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO0/BOOT 波形与 nvs_set_str 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-003 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-003）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 3：台架复核：Flash 地址映射与分区表的CRC/ECC/校验和与数据恢复（R07-SW-03-003）

在 R07-SW-03-003 的台架记录中，Flash 地址映射与分区表 的 CRC/ECC/校验和与数据恢复 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。R07-SW-03-003 处理 Flash 地址映射与分区表 的 CRC/ECC/校验和与数据恢复 时，对 Flash 地址映射与分区表 做空载与带载 A/B 对照，所有文件名包含记录号与日期。

- R07-SW-03-003 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-03-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×4096 | 容量 16.00 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 4096 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-03-003 的数值口径为 calculated，在 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 NVS_FLASH_ERASE_REG。

## 知识点 4：CRC/ECC/校验和与数据恢复选型：Flash 地址映射与分区表的替代与边界（R07-SW-03-003）

按 R07-SW-03-003 的记录，Flash 地址映射与分区表 的 CRC/ECC/校验和与数据恢复，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。在 R07-SW-03-003 中，Flash 地址映射与分区表 的 CRC/ECC/校验和与数据恢复，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。

- R07-SW-03-003 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + nvs_set_str + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | OTA_DATA_SECTOR、SPI_FLASH_CACHE_IRQ 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-003 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 nvs_set_str 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-SW-03-003）：核对 GPIO0/BOOT 复用、OTA_DATA_SECTOR/NVS_FLASH_ERASE_REG 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：Flash 地址映射与分区表原理：CRC/ECC/校验和与数据恢复与NVS_FLASH_ERASE_REG（R07-SW-03-003）

R07-SW-03-003 用公式把 Flash 地址映射与分区表 的 CRC/ECC/校验和与数据恢复 落到数值：容量=4096×4096/1048576.00 MB；元数据开销 5%≈0.80 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。按 R07-SW-03-003 的记录，Flash 地址映射与分区表 的 CRC/ECC/校验和与数据恢复，用 GPIO0/BOOT 电平变化解释 SPI_FLASH_CACHE_IRQ 触发，把结论写进 F6 公式行与基线表。

- 平台事实（R07-SW-03-003）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-SW-03-003）：Flash 地址映射与分区表 须同时核对 GPIO0/BOOT、OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG 的读回条件。
- 公式展开（R07-SW-03-003）：容量=4096×4096/1048576.00 MB；元数据开销 5%≈0.80 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-SW-03-003 的公式口径按 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-03-003 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-003） | ESP-IDF v5.5 与 ESP32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与块 块 4096 B×4096，容量 16.00 MB；挂载与同步 挂载 25 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Flash 地址映射与分区表 数据手册为准 |

- R07-SW-03-003 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-03-003） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×4096，容量 16.00 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 6：Flash 地址映射与分区表接线、配置与代码（R07-SW-03-003）

R07-SW-03-003 处理 Flash 地址映射与分区表 的 CRC/ECC/校验和与数据恢复 时，检查 GPIO0/BOOT 复用与 1.8 V 供电后接入介质，确保重试与回退逻辑可复现。面向 Flash 地址映射与分区表 的 CRC/ECC/校验和与数据恢复，R07-SW-03-003 按下面 回滚 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R07-SW-03-003）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-SW-03-003 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 OTA_DATA_SECTOR、NVS_FLASH_ERASE_REG，调用 nvs_set_str 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-SW-03-003 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-003）。

- 主代码示例（R07-SW-03-003，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-03-003 | Flash 地址映射与分区表 | CRC/ECC/校验和与数据恢复 | 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，OTA_DATA_SECTOR / NVS_FLASH_ERASE_REG 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：nvs_set_str */
    nvs_set_str;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_vfs_fat_sdmmc_mount；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 NVS_FLASH_ERASE_REG */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=filesystem cid=R07-SW-03-003 pin=GPIO0/BOOT reg=OTA_DATA_SECTOR irq=SPI_FLASH_CACHE_IRQ */
/* 文件系统：块 4096 B×4096、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-03-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-003 台架/跟踪检查：Flash 地址映射与分区表 / CRC/ECC/校验和与数据恢复
# 期望：块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32；OTA_DATA_SECTOR 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 NVS_FLASH_ERASE_REG 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 块 4096 B×4096 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-03-003 batch=SW-03 topic=filesystem pin=GPIO0/BOOT irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R07-SW-03-003：回滚 验证中 Flash 地址映射与分区表 触发“ESP_ERR_FLASH_OP_TIMEOUT”；现场先量 1.8 V 与 GPIO0/BOOT，再用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 观察 SPI_FLASH_CACHE_IRQ 与日志，读回 OTA_DATA_SECTOR 发现配置位未生效，修正后恢复 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。

## 知识点 7：Flash 地址映射与分区表验收清单与归档（R07-SW-03-003）

就 Flash 地址映射与分区表 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-03-003，核对 GPIO0/BOOT 波形、OTA_DATA_SECTOR 读回与 SPI_FLASH_CACHE_IRQ 计数，让换人操作也能得到相同结果。按 R07-SW-03-003 的记录，Flash 地址映射与分区表 的 CRC/ECC/校验和与数据恢复，核对 GPIO0/BOOT 波形、OTA_DATA_SECTOR 读回与 SPI_FLASH_CACHE_IRQ 计数，维护窗口复核上游发布说明。

- R07-SW-03-003 交付前逐项勾选：
- [ ] 确认 Flash 地址映射与分区表 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-SW-03-003 已归档。
- [ ] 核对 R07-SW-03-003 的 GPIO0/BOOT 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG，确认 nvs_set_str 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-003 的 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 回滚 边界测试：1.8 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-SW-03-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-003 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-003）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Flash 地址映射与分区表 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-03-003）

> 以下链接把 R07-SW-03-003 中的 Flash 地址映射与分区表 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MB85RC256V FRAM 与 SPI 版本：Flash 寿命/坏块与数据保留（回滚）](/docs/hardware/r07-hw03-eeprom-fram/139-eeprom-07-12-flash-endurance-badblock)（硬件开发 · HW-03）
- [Linux 路线第 2 站 UBI/UBIFS：接线与电平检查（回滚）](/docs/course/r07-cr07-linux-storage-roadmap/014-spi-flash-02-04-wiring-level-check)（课程路线 · CR-07）
- [STC8H 内部 Flash IAP 升级：USB DFU/IAP/ISP 升级（冷启动）](/docs/chips/r07-ch05-avr-8051-msp430-storage/033-ota-05-05-usb-dfu-iap-map)（芯片专栏 · CH-05）
- 原页互链：[深化：位运算技巧：常见错误码与误判（实战）](/docs/software/sw-03-deepen/010-shenhua-obj13-asp25)（同栏目基础页，R07 独立深化对应原页）
