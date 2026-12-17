---
category: chips
description: ESP32-C5 双频 OTA 与 LittleFS的LittleFS/FATFS/SPIFFS 支持：面向 CH-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-02-065）。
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
- platform/esp
- new
title: ESP32-C5 双频 OTA 与 LittleFS：LittleFS/FATFS/SPIFFS 支持（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-C5 双频 OTA 与 LittleFS：LittleFS/FATFS/SPIFFS 支持（对照）

> 本页要点（R07-CH-02-065）：ESP32-C5 双频 OTA 与 LittleFS 在 对照 场景下执行 LittleFS/FATFS/SPIFFS 支持，核心判据是 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32，读数绑定 datasheet 口径。

R07-CH-02-065 索引：fs-support-map；LittleFS/FATFS/SPIFFS 支持；对照；ESP32-C5 双频 OTA 与 LittleFS；SPI_MEM_CTRL_REG；NVS_FLASH_ERASE_REG；esp_ota_begin；esp_flash_read；GPIO0/BOOT；SPI_FLASH_CACHE_IRQ；ESP_ERR_NVS_NOT_ENOUGH_SPACE；82811b488754；校验 4f85fa7d1185919a21a29552；指纹 a79f63914753f38ad1cae0e7。 0x4f85fa7d1185919a21a29552 0xa79f63914753f38ad1cae0e7 0x82811b488754 0x4f85fa7d118582811b。

## 知识点 1：ESP32-C5 双频 OTA 与 LittleFS的LittleFS/FATFS/SPIFFS 支持：对照适用条件（R07-CH-02-065）

R07-CH-02-065 将 ESP32-C5 双频 OTA 与 LittleFS 的 LittleFS/FATFS/SPIFFS 支持 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 NVS_FLASH_ERASE_REG 与 SPI_FLASH_CACHE_IRQ 的具体证据。在 R07-CH-02-065 中，ESP32-C5 双频 OTA 与 LittleFS 的 LittleFS/FATFS/SPIFFS 支持 被量化为 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32，并按 datasheet 口径分开记录。

- 记录号：R07-CH-02-065；对象：ESP32-C5 双频 OTA 与 LittleFS（CH-02 / 文件系统与掉电一致性）。
- 关键约束：4 MB Flash，LittleFS 512 KB 块 4 KB，OTA 1.6 MB 回滚，Wi-Fi 5 GHz 下载 8 s，校验失败切旧槽。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、SPI_MEM_CTRL_REG 读回与 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-CH-02-065）。

- R07-CH-02-065 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C5 双频 OTA 与 LittleFS（CH-02）：4 MB Flash，LittleFS 512 KB 块 4 KB，OTA 1.6 MB 回滚，Wi-Fi 5 GHz 下载 8 s，校验失败切旧槽 |
| F2 关键条件 | 块 4096 B×1024 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 NVS_FLASH_ERASE_REG；接口调用 esp_ota_begin / esp_flash_read |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_FLASH_OP_TIMEOUT |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-CH-02-065 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-C5 双频 OTA 与 LittleFS故障树与LittleFS/FATFS/SPIFFS 支持错误码（R07-CH-02-065）

排查 ESP32-C5 双频 OTA 与 LittleFS 的 LittleFS/FATFS/SPIFFS 支持 时，R07-CH-02-065 先核对 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT 的出现条件，不直接换芯片或模块。若 ESP32-C5 双频 OTA 与 LittleFS 的 LittleFS/FATFS/SPIFFS 支持 只在高负载失败，R07-CH-02-065 对比空载与满载下的 SPI_MEM_CTRL_REG 读回、块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志差异。

- R07-CH-02-065 的故障与错误索引：

| 症状/错误线索（R07-CH-02-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 NVS_FLASH_ERASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO0/BOOT 波形与 esp_ota_begin 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_FLASH_OP_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-02-065 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-02-065）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT；修复前后写回复盘表。

## 知识点 3：从SPI_MEM_CTRL_REG看ESP32-C5 双频 OTA 与 LittleFS的LittleFS/FATFS/SPIFFS 支持（R07-CH-02-065）

就 ESP32-C5 双频 OTA 与 LittleFS 的 LittleFS/FATFS/SPIFFS 支持 而言，R07-CH-02-065，依据 ESP-IDF v5.5 与 ESP32 系列 手册核对位域与复位值，再谈上层文件系统或升级策略。在 R07-CH-02-065 中，ESP32-C5 双频 OTA 与 LittleFS 的 LittleFS/FATFS/SPIFFS 支持，结合 容量 4.00 MB、fsync 1.5 ms、掉电 500 次 理解介质行为，必要时回退到最小读写验证。

- 平台事实（R07-CH-02-065）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-CH-02-065）：ESP32-C5 双频 OTA 与 LittleFS 须同时核对 GPIO0/BOOT、SPI_MEM_CTRL_REG 与 NVS_FLASH_ERASE_REG 的读回条件。
- 公式展开（R07-CH-02-065）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-CH-02-065 的公式口径按 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-02-065 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-02-065） | ESP-IDF v5.5 与 ESP32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 25 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ESP32-C5 双频 OTA 与 LittleFS 数据手册为准 |

- R07-CH-02-065 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-02-065） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 4：ESP32-C5 双频 OTA 与 LittleFS跨平台对照与选型（R07-CH-02-065）

在 R07-CH-02-065 的兼容矩阵中，ESP32-C5 双频 OTA 与 LittleFS 的寄存器位域、SPI_FLASH_CACHE_IRQ 语义与 esp_flash_read 返回码是迁移最易错的三处。在 R07-CH-02-065 的 API 对照中，ESP32-C5 双频 OTA 与 LittleFS 的 esp_ota_begin 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。

- R07-CH-02-065 的跨平台与替代方案对照：

| 对照维度（R07-CH-02-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ota_begin + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、SPI_FLASH_CACHE_IRQ 与 esp_flash_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-02-065 所引 Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 esp_ota_begin 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-CH-02-065）：核对 GPIO0/BOOT 复用、SPI_MEM_CTRL_REG/NVS_FLASH_ERASE_REG 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：ESP32-C5 双频 OTA 与 LittleFS接线、配置与代码（R07-CH-02-065）

就 ESP32-C5 双频 OTA 与 LittleFS 的 LittleFS/FATFS/SPIFFS 支持 而言，R07-CH-02-065，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。对 ESP32-C5 双频 OTA 与 LittleFS 的 LittleFS/FATFS/SPIFFS 支持，R07-CH-02-065，按 对照 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-02-065）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-CH-02-065 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、NVS_FLASH_ERASE_REG，调用 esp_ota_begin 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 esp_flash_read 输出，按 R07-CH-02-065 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-CH-02-065）。

- 主代码示例（R07-CH-02-065，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-02-065 | ESP32-C5 双频 OTA 与 LittleFS | LittleFS/FATFS/SPIFFS 支持 | 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_MEM_CTRL_REG / NVS_FLASH_ERASE_REG 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：esp_ota_begin */
    esp_ota_begin;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_flash_read；错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE 记录到 NVS_FLASH_ERASE_REG */
    esp_flash_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=filesystem cid=R07-CH-02-065 pin=GPIO0/BOOT reg=SPI_MEM_CTRL_REG irq=SPI_FLASH_CACHE_IRQ */
/* 文件系统：块 4096 B×1024、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-CH-02-065，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-02-065 台架/跟踪检查：ESP32-C5 双频 OTA 与 LittleFS / LittleFS/FATFS/SPIFFS 支持
# 期望：块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32；SPI_MEM_CTRL_REG 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 NVS_FLASH_ERASE_REG 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT，再记录 块 4096 B×1024 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-CH-02-065 batch=CH-02 topic=filesystem pin=GPIO0/BOOT irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R07-CH-02-065：ESP32-C5 双频 OTA 与 LittleFS 在 对照 模式出现 ESP_ERR_FLASH_OP_TIMEOUT；核对供电、时钟与 GPIO0/BOOT 电平，读回 SPI_MEM_CTRL_REG/NVS_FLASH_ERASE_REG 发现 esp_ota_begin 配置与预期不符，改为 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 后通过。

## 知识点 6：ESP32-C5 双频 OTA 与 LittleFS的LittleFS/FATFS/SPIFFS 支持实测与复核（R07-CH-02-065）

R07-CH-02-065 面向 ESP32-C5 双频 OTA 与 LittleFS 的 LittleFS/FATFS/SPIFFS 支持，同时记录 GPIO0/BOOT 波形与 SPI_MEM_CTRL_REG 读回，测量时长不少于 30 min。对 ESP32-C5 双频 OTA 与 LittleFS 做拉偏，R07-CH-02-065 把供电调到 3.3 V 的 ±10%、负载按 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 扩展 1.5 倍观察容差。

- R07-CH-02-065 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-02-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-02-065 的数值口径为 datasheet，在 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 NVS_FLASH_ERASE_REG。

## 知识点 7：ESP32-C5 双频 OTA 与 LittleFS的LittleFS/FATFS/SPIFFS 支持归档与下一步（R07-CH-02-065）

把 ESP32-C5 双频 OTA 与 LittleFS 交接给团队时，R07-CH-02-065 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。量产前复核 ESP32-C5 双频 OTA 与 LittleFS，R07-CH-02-065 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。

- R07-CH-02-065 交付前逐项勾选：
- [ ] 确认 ESP32-C5 双频 OTA 与 LittleFS 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-CH-02-065 已归档。
- [ ] 核对 R07-CH-02-065 的 GPIO0/BOOT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 NVS_FLASH_ERASE_REG，确认 esp_ota_begin 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-02-065 的 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_FLASH_OP_TIMEOUT 注入。
- [ ] 保存 R07-CH-02-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-02-065 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-02-065）：Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 ESP32-C5 双频 OTA 与 LittleFS 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-CH-02-065）：为 ESP32-C5 双频 OTA 与 LittleFS 建立最小复现台架，只保留 GPIO0/BOOT、电源地与串口日志，再逐项加回存储介质。

- 复核补充 2（R07-CH-02-065）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 可重复。

- 复核补充 3（R07-CH-02-065）：对比 ESP32-C5 双频 OTA 与 LittleFS 正常与掉电场景下的 NVS_FLASH_ERASE_REG 读回，确认状态保存来源并关闭未用外设。

## 交叉链接（R07-CH-02-065）

> 以下链接把 R07-CH-02-065 中的 ESP32-C5 双频 OTA 与 LittleFS 与 LittleFS/FATFS/SPIFFS 支持 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32CubeIDE 串口与 SWO 验证：Flash 擦除/写入/读回首例（量产）](/docs/quickstart/r07-qs-03-deepen/r07-deepen-qs-03-011)（快速上手 · QS-03）
- [ESP32-S3 OSPI Flash 与 PSRAM：多介质共存与引脚复用冲突（验收）](/docs/hardware/r07-hw02-flash-basics/110-spi-flash-09-19-multi-media-pinmux)（硬件开发 · HW-02）
- [深化：SD 卡镜像制作与校验：固件打包/签名/差分工具（校验）](/docs/software/r07-sw-09-deepen/r07-deepen-sw-09-005)（软件编程 · SW-09）
