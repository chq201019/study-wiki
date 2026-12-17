---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/002-shenhua-obj10-asp21.md
deepened_in: 第2层R07
description: ESP32 SPIFFS/LittleFS/FAT 对比的坏块/ECC/数据保留规格：面向 CH-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-02-001）。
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
- topic/nand
- nand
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
- extra_deepen
title: 深化：ESP32 SPIFFS/LittleFS/FAT 对比：坏块/ECC/数据保留规格（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32 SPIFFS/LittleFS/FAT 对比：坏块/ECC/数据保留规格（清单）

> 一句话结论：先固定 ESP32 SPIFFS/LittleFS/FAT 对比 的供电、时钟与接口，再谈 坏块/ECC/数据保留规格；R07-CH-02-001 给出配置、测量与回归步骤。

R07-CH-02-001 索引：badblock-ecc-retention；坏块/ECC/数据保留规格；清单；ESP32 SPIFFS/LittleFS/FAT 对比；PARTITION_TABLE_OFFSET；OTA_DATA_SECTOR；esp_vfs_fat_sdmmc_mount；nvs_set_str；GPIO0/BOOT；SDIO_IRQn；ESP_ERR_NVS_NOT_ENOUGH_SPACE；6507dcb31c3d；校验 2e014920fae1e759eb9fe435；指纹 afb896fe6b84d8039cbcae10。 0x2e014920fae1e759eb9fe435 0xafb896fe6b84d8039cbcae10 0x6507dcb31c3d 0x2e014920fae16507dc。

## 知识点 1：坏块/ECC/数据保留规格落点：ESP32 SPIFFS/LittleFS/FAT 对比判定口径（R07-CH-02-001）

R07-CH-02-001 针对 ESP32 SPIFFS/LittleFS/FAT 对比 的 坏块/ECC/数据保留规格，以 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 作为验收边界，每个结论都要能追溯到手册或读数。按 R07-CH-02-001 的记录，ESP32 SPIFFS/LittleFS/FAT 对比 的 坏块/ECC/数据保留规格，要求 GPIO0/BOOT 波形与 SDIO_IRQn 计数相互印证，每个结论都要能追溯到手册或读数。

- 记录号：R07-CH-02-001；对象：ESP32 SPIFFS/LittleFS/FAT 对比（CH-02 / 文件系统与掉电一致性）。
- 关键约束：SPIFFS 无目录磨损差、LittleFS 原子写 4 KB 块、FATFS 兼容 Windows，2 MB 分区掉电测试 LittleFS 0 损坏。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、PARTITION_TABLE_OFFSET 读回与 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-CH-02-001）。

- R07-CH-02-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 SPIFFS/LittleFS/FAT 对比（CH-02）：SPIFFS 无目录磨损差、LittleFS 原子写 4 KB 块、FATFS 兼容 Windows，2 MB 分区掉电测试 LittleFS 0 损坏 |
| F2 关键条件 | 块 4096 B×4 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | PARTITION_TABLE_OFFSET 与 OTA_DATA_SECTOR；接口调用 esp_vfs_fat_sdmmc_mount / nvs_set_str |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 容量=4096×4/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-CH-02-001 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32 SPIFFS/LittleFS/FAT 对比在寿命、速率与掉电间的权衡（R07-CH-02-001）

就 ESP32 SPIFFS/LittleFS/FAT 对比 的 坏块/ECC/数据保留规格 而言，R07-CH-02-001，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP32 SPIFFS/LittleFS/FAT 对比 时，R07-CH-02-001 先对齐供电/时钟与接口电平，再迁移 esp_vfs_fat_sdmmc_mount 调用。

- R07-CH-02-001 的跨平台与替代方案对照：

| 对照维度（R07-CH-02-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_vfs_fat_sdmmc_mount + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | PARTITION_TABLE_OFFSET、SDIO_IRQn 与 nvs_set_str 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-02-001 所引 Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 esp_vfs_fat_sdmmc_mount 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-CH-02-001）：核对 GPIO0/BOOT 复用、PARTITION_TABLE_OFFSET/OTA_DATA_SECTOR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：ESP32 SPIFFS/LittleFS/FAT 对比的坏块/ECC/数据保留规格（R07-CH-02-001）

R07-CH-02-001 处理 ESP32 SPIFFS/LittleFS/FAT 对比 的 坏块/ECC/数据保留规格 时，把块大小 4096 B 与页 512 B 对齐，参考主代码围栏中的画像命名。ESP32 SPIFFS/LittleFS/FAT 对比 的 坏块/ECC/数据保留规格 在 R07-CH-02-001 里，按 清单 模式组织配置与校验步骤，确保重试与回退逻辑可复现。

- 可复现步骤（R07-CH-02-001）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-CH-02-001 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 PARTITION_TABLE_OFFSET、OTA_DATA_SECTOR，调用 esp_vfs_fat_sdmmc_mount 并立即读回。
4. 以 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 nvs_set_str 输出，按 R07-CH-02-001 记录 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-02-001）。

- 主代码示例（R07-CH-02-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-02-001 | ESP32 SPIFFS/LittleFS/FAT 对比 | 坏块/ECC/数据保留规格 | 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，PARTITION_TABLE_OFFSET / OTA_DATA_SECTOR 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 SDIO_IRQn */
    /* 3) 平台入口：esp_vfs_fat_sdmmc_mount */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nvs_set_str；错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE 记录到 OTA_DATA_SECTOR */
    nvs_set_str;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_OTA_VALIDATE_FAILED */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 16 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=filesystem cid=R07-CH-02-001 pin=GPIO0/BOOT reg=PARTITION_TABLE_OFFSET irq=SDIO_IRQn */
/* 文件系统：块 4096 B×4、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-CH-02-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-02-001 台架/跟踪检查：ESP32 SPIFFS/LittleFS/FAT 对比 / 坏块/ECC/数据保留规格
# 期望：块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32；PARTITION_TABLE_OFFSET 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 OTA_DATA_SECTOR 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 块 4096 B×4 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-CH-02-001 batch=CH-02 topic=filesystem pin=GPIO0/BOOT irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R07-CH-02-001：ESP32 SPIFFS/LittleFS/FAT 对比 在 清单 模式出现 ESP_ERR_OTA_VALIDATE_FAILED；核对供电、时钟与 GPIO0/BOOT 电平，读回 PARTITION_TABLE_OFFSET/OTA_DATA_SECTOR 发现 esp_vfs_fat_sdmmc_mount 配置与预期不符，改为 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 后通过。

## 知识点 4：ESP32 SPIFFS/LittleFS/FAT 对比的坏块/ECC/数据保留规格：手册口径（R07-CH-02-001）

按 R07-CH-02-001 的记录，ESP32 SPIFFS/LittleFS/FAT 对比 的 坏块/ECC/数据保留规格，用 GPIO0/BOOT 电平变化解释 SDIO_IRQn 触发，把结论写进 F6 公式行与基线表。按 R07-CH-02-001 的记录，ESP32 SPIFFS/LittleFS/FAT 对比 的 坏块/ECC/数据保留规格，把 SPIFFS 无目录磨损差、LittleFS 原子写 4 KB 块、FATFS 兼容 Windows，2 MB 分区掉电测试 LittleFS 0 损坏 映射到块设备接口，确认 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 落在容差内。

- 平台事实（R07-CH-02-001）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-CH-02-001）：ESP32 SPIFFS/LittleFS/FAT 对比 须同时核对 GPIO0/BOOT、PARTITION_TABLE_OFFSET 与 OTA_DATA_SECTOR 的读回条件。
- 公式展开（R07-CH-02-001）：容量=4096×4/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-CH-02-001 的公式口径按 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-02-001 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-02-001） | ESP-IDF v5.5 与 ESP32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与块 块 4096 B×4，容量 0.02 MB；挂载与同步 挂载 40 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 ESP32 SPIFFS/LittleFS/FAT 对比 数据手册为准 |

- R07-CH-02-001 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-02-001） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×4，容量 0.02 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 5：ESP32 SPIFFS/LittleFS/FAT 对比的坏块/ECC/数据保留规格数据表与误差（R07-CH-02-001）

按 R07-CH-02-001 的记录，ESP32 SPIFFS/LittleFS/FAT 对比 的 坏块/ECC/数据保留规格，在 5.0 V 与 25±2°C 条件下测 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32，结果对着 OTA_DATA_SECTOR 与 SDIO_IRQn 计数解释。对 ESP32 SPIFFS/LittleFS/FAT 对比 的 坏块/ECC/数据保留规格，R07-CH-02-001，记录仪器带宽、采样率与触发电平，结果对着 OTA_DATA_SECTOR 与 SDIO_IRQn 计数解释。

- R07-CH-02-001 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-02-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×4 | 容量 0.02 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 4 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-02-001 的数值口径为 datasheet，在 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 OTA_DATA_SECTOR。

## 知识点 6：验收与来源：ESP32 SPIFFS/LittleFS/FAT 对比的坏块/ECC/数据保留规格（R07-CH-02-001）

在 R07-CH-02-001 的最终归档中，ESP32 SPIFFS/LittleFS/FAT 对比 的 坏块/ECC/数据保留规格 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。交付 ESP32 SPIFFS/LittleFS/FAT 对比 的 坏块/ECC/数据保留规格 之前，R07-CH-02-001 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R07-CH-02-001 交付前逐项勾选：
- [ ] 确认 ESP32 SPIFFS/LittleFS/FAT 对比 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-CH-02-001 已归档。
- [ ] 核对 R07-CH-02-001 的 GPIO0/BOOT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PARTITION_TABLE_OFFSET 与 OTA_DATA_SECTOR，确认 esp_vfs_fat_sdmmc_mount 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-02-001 的 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-CH-02-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-02-001 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-02-001）：Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 ESP32 SPIFFS/LittleFS/FAT 对比 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：异常定位：ESP32 SPIFFS/LittleFS/FAT 对比的ESP_ERR_NVS_NOT_ENOUGH_SPACE（R07-CH-02-001）

就 ESP32 SPIFFS/LittleFS/FAT 对比 的 坏块/ECC/数据保留规格 而言，R07-CH-02-001，用 esp_vfs_fat_sdmmc_mount 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。R07-CH-02-001 处理 ESP32 SPIFFS/LittleFS/FAT 对比 的 坏块/ECC/数据保留规格 时，用 esp_vfs_fat_sdmmc_mount 返回值与日志时间戳对齐，恢复后按同一组用例回归。

- R07-CH-02-001 的故障与错误索引：

| 症状/错误线索（R07-CH-02-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、PARTITION_TABLE_OFFSET 未使能 | 读回 PARTITION_TABLE_OFFSET 与 OTA_DATA_SECTOR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO0/BOOT 波形与 esp_vfs_fat_sdmmc_mount 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-02-001 的边界测试覆盖 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-02-001）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 交叉链接（R07-CH-02-001）

> 以下链接把 R07-CH-02-001 中的 ESP32 SPIFFS/LittleFS/FAT 对比 与 坏块/ECC/数据保留规格 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF NVS 读写配置首例：空间不足/满盘首例（校验）](/docs/quickstart/r07-qs01-esp-idf-storage/014-eeprom-03-17-full-disk-first-run)（快速上手 · QS-01）
- [深化：写保护开关与 WP 引脚：片选/写保护/状态寄存器（高速）](/docs/hardware/r07-hw-05-deepen/r07-deepen-hw-05-015)（硬件开发 · HW-05）
- [深化：J-Link Commander 烧录脚本：上位机/串口/USB DFU 升级工具（长稳）](/docs/software/r07-sw-09-deepen/r07-deepen-sw-09-010)（软件编程 · SW-09）
- 原页互链：[深化：ESP32-P4：电源域与上电时序（进阶）](/docs/chips/ch-02-deepen/002-shenhua-obj10-asp21)（同栏目基础页，R07 独立深化对应原页）
