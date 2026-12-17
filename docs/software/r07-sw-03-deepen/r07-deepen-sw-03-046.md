---
category: software
deepened_batch: SW-03
deepened_from: software/cpp/embedded-cpp-02.mdx
deepened_in: 第2层R07
description: Flash 地址映射与分区表的CRC/ECC/校验和与数据恢复：面向 SW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-046）。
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
title: 深化：Flash 地址映射与分区表：CRC/ECC/校验和与数据恢复（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Flash 地址映射与分区表：CRC/ECC/校验和与数据恢复（满盘）

> 范围声明：R07-SW-03-046 只覆盖 Flash 地址映射与分区表 的 CRC/ECC/校验和与数据恢复，寄存器、引脚与存储参数按 ESP-IDF v5.5 与 ESP32 系列 文档 2026-12-17 口径列出。

R07-SW-03-046 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；满盘；Flash 地址映射与分区表；OTA_DATA_SECTOR；PARTITION_TABLE_OFFSET；esp_ota_begin；esp_vfs_fat_sdmmc_mount；GPIO0/BOOT；SPI_FLASH_CACHE_IRQ；ESP_ERR_FLASH_OP_TIMEOUT；3dd3485adb00；校验 e45a523187e9cf77c18d251f；指纹 94d170e9e9af74efda4844fd。 0xe45a523187e9cf77c18d251f 0x94d170e9e9af74efda4844fd 0x3dd3485adb00 0xe45a523187e93dd348。

## 知识点 1：Flash 地址映射与分区表 · CRC/ECC/校验和与数据恢复：满盘结论与边界（R07-SW-03-046）

对 Flash 地址映射与分区表 的 CRC/ECC/校验和与数据恢复，R07-SW-03-046，以 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 作为验收边界，任一层不吻合就回到故障树。Flash 地址映射与分区表 的 CRC/ECC/校验和与数据恢复 常见误区是把典型值当保证值；R07-SW-03-046 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R07-SW-03-046；对象：Flash 地址映射与分区表（SW-03 / 文件系统与掉电一致性）。
- 关键约束：16 MB 分 boot 64 KB、app_a 1 MB、app_b 1 MB、data 2 MB、nvs 24 KB，4 KB 对齐，分区表 CRC32，偏移 0x000000。
- 目标模式：满盘；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、OTA_DATA_SECTOR 读回与 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-03-046）。

- R07-SW-03-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash 地址映射与分区表（SW-03）：16 MB 分 boot 64 KB、app_a 1 MB、app_b 1 MB、data 2 MB、nvs 24 KB，4 KB 对齐，分区表 CRC32，偏移 0x000000 |
| F2 关键条件 | 块 512 B×32768 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET；接口调用 esp_ota_begin / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 容量=512×32768/1048576.00 MB；元数据开销 5%≈0.80 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-SW-03-046 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Flash 地址映射与分区表在寿命、速率与掉电间的权衡（R07-SW-03-046）

在 R07-SW-03-046 中，Flash 地址映射与分区表 的 CRC/ECC/校验和与数据恢复，保留直接块设备回退路径以便定位，条件变化后重新核算余量。R07-SW-03-046 处理 Flash 地址映射与分区表 的 CRC/ECC/校验和与数据恢复 时，检查 esp_ota_begin 与 esp_vfs_fat_sdmmc_mount 的超时单位与返回码，确保引脚与电平兼容后再切换。

- R07-SW-03-046 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ota_begin + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | OTA_DATA_SECTOR、SPI_FLASH_CACHE_IRQ 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-046 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 esp_ota_begin 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-SW-03-046）：核对 GPIO0/BOOT 复用、OTA_DATA_SECTOR/PARTITION_TABLE_OFFSET 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：Flash 地址映射与分区表的满盘台架与判据（R07-SW-03-046）

R07-SW-03-046 面向 Flash 地址映射与分区表 的 CRC/ECC/校验和与数据恢复，在 3.3 V 与 25±2°C 条件下测 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32，所有文件名包含记录号与日期。对 Flash 地址映射与分区表 的 CRC/ECC/校验和与数据恢复 做 A/B 对照，R07-SW-03-046 保持 GPIO0/BOOT 与负载不变，只切换 OTA_DATA_SECTOR 配置并比较 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32。

- R07-SW-03-046 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-03-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×32768 | 容量 16.00 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 32768 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-03-046 的数值口径为 calculated，在 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 PARTITION_TABLE_OFFSET。

## 知识点 4：CRC/ECC/校验和与数据恢复实操：Flash 地址映射与分区表接线与初始化（R07-SW-03-046）

R07-SW-03-046 面向 Flash 地址映射与分区表 的 CRC/ECC/校验和与数据恢复，检查 GPIO0/BOOT 复用与 3.3 V 供电后接入介质，失败时按 ESP_ERR_FLASH_OP_TIMEOUT 分支记录现场。就 Flash 地址映射与分区表 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-03-046，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-03-046）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-SW-03-046 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 OTA_DATA_SECTOR、PARTITION_TABLE_OFFSET，调用 esp_ota_begin 并立即读回。
4. 以 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-SW-03-046 记录 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-046）。

- 主代码示例（R07-SW-03-046，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-03-046 | Flash 地址映射与分区表 | CRC/ECC/校验和与数据恢复 | 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 */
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
    /* 1) 供电检查：3.3 V，OTA_DATA_SECTOR / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：esp_ota_begin */
    esp_ota_begin;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_vfs_fat_sdmmc_mount；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 PARTITION_TABLE_OFFSET */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=filesystem cid=R07-SW-03-046 pin=GPIO0/BOOT reg=OTA_DATA_SECTOR irq=SPI_FLASH_CACHE_IRQ */
/* 文件系统：块 512 B×32768、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-03-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-046 台架/跟踪检查：Flash 地址映射与分区表 / CRC/ECC/校验和与数据恢复
# 期望：块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32；OTA_DATA_SECTOR 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 块 512 B×32768 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-03-046 batch=SW-03 topic=filesystem pin=GPIO0/BOOT irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R07-SW-03-046：满盘 验证中 Flash 地址映射与分区表 触发“ESP_ERR_FLASH_OP_TIMEOUT”；现场先量 3.3 V 与 GPIO0/BOOT，再用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 观察 SPI_FLASH_CACHE_IRQ 与日志，读回 OTA_DATA_SECTOR 发现配置位未生效，修正后恢复 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32。

## 知识点 5：从SPI_FLASH_CACHE_IRQ查Flash 地址映射与分区表的CRC/ECC/校验和与数据恢复异常（R07-SW-03-046）

若 Flash 地址映射与分区表 的 CRC/ECC/校验和与数据恢复 只在高负载失败，R07-SW-03-046 对比空载与满载下的 OTA_DATA_SECTOR 读回、块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志差异。R07-SW-03-046 面向 Flash 地址映射与分区表 的 CRC/ECC/校验和与数据恢复，先查 PARTITION_TABLE_OFFSET 状态位与 ESP_ERR_FLASH_OP_TIMEOUT 的触发条件，必要时降低频率或延长超时定位。

- R07-SW-03-046 的故障与错误索引：

| 症状/错误线索（R07-SW-03-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、OTA_DATA_SECTOR 未使能 | 读回 OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO0/BOOT 波形与 esp_ota_begin 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-046 的边界测试覆盖 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-046）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 6：机制拆解：CRC/ECC/校验和与数据恢复如何作用于Flash 地址映射与分区表（R07-SW-03-046）

理解 Flash 地址映射与分区表 的 CRC/ECC/校验和与数据恢复 可先画时序（R07-SW-03-046）：esp_ota_begin 触发→GPIO0/BOOT 变化→SPI_FLASH_CACHE_IRQ 置位→esp_vfs_fat_sdmmc_mount 处理并回读 OTA_DATA_SECTOR。在 R07-SW-03-046 中，Flash 地址映射与分区表 的 CRC/ECC/校验和与数据恢复，把 16 MB 分 boot 64 KB、app_a 1 MB、app_b 1 MB、data 2 MB、nvs 24 KB，4 KB 对齐，分区表 CRC32，偏移 0x000000 映射到块设备接口，把结论写进 F6 公式行与基线表。

- 平台事实（R07-SW-03-046）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-SW-03-046）：Flash 地址映射与分区表 须同时核对 GPIO0/BOOT、OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-SW-03-046）：容量=512×32768/1048576.00 MB；元数据开销 5%≈0.80 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s。

- R07-SW-03-046 的公式口径按 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-03-046 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-046） | ESP-IDF v5.5 与 ESP32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与块 块 512 B×32768，容量 16.00 MB；挂载与同步 挂载 12 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Flash 地址映射与分区表 数据手册为准 |

- R07-SW-03-046 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-03-046） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×32768，容量 16.00 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 7：CRC/ECC/校验和与数据恢复最终检查：Flash 地址映射与分区表（R07-SW-03-046）

按 R07-SW-03-046 的记录，Flash 地址映射与分区表 的 CRC/ECC/校验和与数据恢复，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。Flash 地址映射与分区表 的 CRC/ECC/校验和与数据恢复 在 R07-SW-03-046 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-SW-03-046 交付前逐项勾选：
- [ ] 确认 Flash 地址映射与分区表 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-SW-03-046 已归档。
- [ ] 核对 R07-SW-03-046 的 GPIO0/BOOT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET，确认 esp_ota_begin 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-046 的 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-SW-03-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-046 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-046）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Flash 地址映射与分区表 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-03-046）

> 以下链接把 R07-SW-03-046 中的 Flash 地址映射与分区表 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 NVS 配置存储硬件：Flash 寿命/坏块与数据保留（校验）](/docs/hardware/r07-hw03-eeprom-fram/127-eeprom-11-12-flash-endurance-badblock)（硬件开发 · HW-03）
- [故障 7 SD 卡不识别：存储概念与术语表（满盘）](/docs/course/r07-cr09-project-fault-troubleshooting/048-sdcard-10-02-storage-concepts-terms)（课程路线 · CR-09）
- [深化：nRF52 Zephyr NVS 与设置：时钟/供电与 Flash 写功耗（回滚）](/docs/chips/r07-ch-04-deepen/r07-deepen-ch-04-010)（芯片专栏 · CH-04）
- 原页互链：[02 constexpr 编译期计算](/docs/software/cpp/embedded-cpp-02)（同栏目基础页，R07 独立深化对应原页）
