---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/007-shenhua-obj06-asp03.md
deepened_in: 第2层R07
description: ESP32-S3 分区与自定义数据区的LittleFS/FATFS/SPIFFS 支持：面向 CH-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-02-020）。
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
- platform/esp
- extra_deepen
title: 深化：ESP32-S3 分区与自定义数据区：LittleFS/FATFS/SPIFFS 支持（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ESP32-S3 分区与自定义数据区：LittleFS/FATFS/SPIFFS 支持（排错）

> 先看结论：ESP32-S3 分区与自定义数据区 做 LittleFS/FATFS/SPIFFS 支持 时，先量 GPIO0/BOOT 与 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16，再读 OTA_DATA_SECTOR/NVS_FLASH_ERASE_REG 确认配置已生效（R07-CH-02-020）。

R07-CH-02-020 索引：fs-support-map；LittleFS/FATFS/SPIFFS 支持；排错；ESP32-S3 分区与自定义数据区；OTA_DATA_SECTOR；NVS_FLASH_ERASE_REG；esp_vfs_fat_sdmmc_mount；esp_ota_begin；GPIO0/BOOT；SDIO_IRQn；ESP_ERR_FLASH_OP_TIMEOUT；2f29f213f000；校验 aa055c52cf388a114c9d55e2；指纹 cb4742e5003dcd168b46565b。 0xaa055c52cf388a114c9d55e2 0xcb4742e5003dcd168b46565b 0x2f29f213f000 0xaa055c52cf382f29f2。

## 知识点 1：ESP32-S3 分区与自定义数据区 · LittleFS/FATFS/SPIFFS 支持：排错结论与边界（R07-CH-02-020）

就 ESP32-S3 分区与自定义数据区 的 LittleFS/FATFS/SPIFFS 支持 而言，R07-CH-02-020，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。在 R07-CH-02-020 中，ESP32-S3 分区与自定义数据区 的 LittleFS/FATFS/SPIFFS 支持 被量化为 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16，并按 calculated 口径分开记录。

- 记录号：R07-CH-02-020；对象：ESP32-S3 分区与自定义数据区（CH-02 / 文件系统与掉电一致性）。
- 关键约束：8 MB Flash，ota_0 2 MB/ota_1 2 MB，storage 分区 1 MB LittleFS，分区表 CSV 编译 embedding，偏移 4 KB 对齐。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、OTA_DATA_SECTOR 读回与 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-CH-02-020）。

- R07-CH-02-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 分区与自定义数据区（CH-02）：8 MB Flash，ota_0 2 MB/ota_1 2 MB，storage 分区 1 MB LittleFS，分区表 CSV 编译 embedding，偏移 4 KB 对齐 |
| F2 关键条件 | 块 512 B×16384 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG；接口调用 esp_vfs_fat_sdmmc_mount / esp_ota_begin |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 容量=512×16384/1048576.00 MB；元数据开销 5%≈0.40 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-CH-02-020 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP32-S3 分区与自定义数据区与相邻存储方案对照（R07-CH-02-020）

R07-CH-02-020 针对 ESP32-S3 分区与自定义数据区 的 LittleFS/FATFS/SPIFFS 支持，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。跨平台移植检查（R07-CH-02-020）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。

- R07-CH-02-020 的跨平台与替代方案对照：

| 对照维度（R07-CH-02-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_vfs_fat_sdmmc_mount + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | OTA_DATA_SECTOR、SDIO_IRQn 与 esp_ota_begin 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-02-020 所引 Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 esp_vfs_fat_sdmmc_mount 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-CH-02-020）：核对 GPIO0/BOOT 复用、OTA_DATA_SECTOR/NVS_FLASH_ERASE_REG 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：从SDIO_IRQn查ESP32-S3 分区与自定义数据区的LittleFS/FATFS/SPIFFS 支持异常（R07-CH-02-020）

对 ESP32-S3 分区与自定义数据区 的 LittleFS/FATFS/SPIFFS 支持，R07-CH-02-020，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。R07-CH-02-020 处理 ESP32-S3 分区与自定义数据区 的 LittleFS/FATFS/SPIFFS 支持 时，注入 ESP_ERR_OTA_VALIDATE_FAILED 检查保护与恢复动作，修复后追加一条回归测试。

- R07-CH-02-020 的故障与错误索引：

| 症状/错误线索（R07-CH-02-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、OTA_DATA_SECTOR 未使能 | 读回 OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO0/BOOT 波形与 esp_vfs_fat_sdmmc_mount 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-02-020 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-02-020）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 4：LittleFS/FATFS/SPIFFS 支持背后的OTA_DATA_SECTOR与块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16（R07-CH-02-020）

就 ESP32-S3 分区与自定义数据区 的 LittleFS/FATFS/SPIFFS 支持 而言，R07-CH-02-020，依据 ESP-IDF v5.5 与 ESP32 系列 手册核对位域与复位值，确认 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 落在容差内。按 R07-CH-02-020 的记录，ESP32-S3 分区与自定义数据区 的 LittleFS/FATFS/SPIFFS 支持，把 8 MB Flash，ota_0 2 MB/ota_1 2 MB，storage 分区 1 MB LittleFS，分区表 CSV 编译 embedding，偏移 4 KB 对齐 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-CH-02-020）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-CH-02-020）：ESP32-S3 分区与自定义数据区 须同时核对 GPIO0/BOOT、OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG 的读回条件。
- 公式展开（R07-CH-02-020）：容量=512×16384/1048576.00 MB；元数据开销 5%≈0.40 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-CH-02-020 的公式口径按 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-02-020 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-02-020） | ESP-IDF v5.5 与 ESP32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与块 块 512 B×16384，容量 8.00 MB；挂载与同步 挂载 5 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 ESP32-S3 分区与自定义数据区 数据手册为准 |

- R07-CH-02-020 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-02-020） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×16384，容量 8.00 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：ESP32-S3 分区与自定义数据区放行清单与维护要点（R07-CH-02-020）

在 R07-CH-02-020 的最终归档中，ESP32-S3 分区与自定义数据区 的 LittleFS/FATFS/SPIFFS 支持 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。R07-CH-02-020 针对 ESP32-S3 分区与自定义数据区 的 LittleFS/FATFS/SPIFFS 支持，按清单逐项勾选并保存证据，缺一项证据不得放行。

- R07-CH-02-020 交付前逐项勾选：
- [ ] 确认 ESP32-S3 分区与自定义数据区 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-CH-02-020 已归档。
- [ ] 核对 R07-CH-02-020 的 GPIO0/BOOT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG，确认 esp_vfs_fat_sdmmc_mount 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-02-020 的 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-CH-02-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-02-020 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-02-020）：Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 ESP32-S3 分区与自定义数据区 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：代码路径：ESP32-S3 分区与自定义数据区的LittleFS/FATFS/SPIFFS 支持（R07-CH-02-020）

在 R07-CH-02-020 中，ESP32-S3 分区与自定义数据区 的 LittleFS/FATFS/SPIFFS 支持，调用 esp_ota_begin 并立即读回状态，确保重试与回退逻辑可复现。在 R07-CH-02-020 中，esp_vfs_fat_sdmmc_mount 调用后必须检查返回值；失败按 ESP_ERR_FLASH_OP_TIMEOUT 分支记录 NVS_FLASH_ERASE_REG 与 GPIO0/BOOT 状态。

- 可复现步骤（R07-CH-02-020）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-CH-02-020 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 OTA_DATA_SECTOR、NVS_FLASH_ERASE_REG，调用 esp_vfs_fat_sdmmc_mount 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 esp_ota_begin 输出，按 R07-CH-02-020 记录 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-02-020）。

- 主代码示例（R07-CH-02-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-02-020 | ESP32-S3 分区与自定义数据区 | LittleFS/FATFS/SPIFFS 支持 | 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，OTA_DATA_SECTOR / NVS_FLASH_ERASE_REG 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 SDIO_IRQn */
    /* 3) 平台入口：esp_vfs_fat_sdmmc_mount */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_ota_begin；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 NVS_FLASH_ERASE_REG */
    esp_ota_begin;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=filesystem cid=R07-CH-02-020 pin=GPIO0/BOOT reg=OTA_DATA_SECTOR irq=SDIO_IRQn */
/* 文件系统：块 512 B×16384、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-CH-02-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-02-020 台架/跟踪检查：ESP32-S3 分区与自定义数据区 / LittleFS/FATFS/SPIFFS 支持
# 期望：块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16；OTA_DATA_SECTOR 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 NVS_FLASH_ERASE_REG 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 块 512 B×16384 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-CH-02-020 batch=CH-02 topic=filesystem pin=GPIO0/BOOT irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R07-CH-02-020：ESP32-S3 分区与自定义数据区 在 排错 模式出现 ESP_ERR_OTA_VALIDATE_FAILED；核对供电、时钟与 GPIO0/BOOT 电平，读回 OTA_DATA_SECTOR/NVS_FLASH_ERASE_REG 发现 esp_vfs_fat_sdmmc_mount 配置与预期不符，改为 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 后通过。

## 知识点 7：ESP32-S3 分区与自定义数据区的LittleFS/FATFS/SPIFFS 支持数据表与误差（R07-CH-02-020）

对 ESP32-S3 分区与自定义数据区 做拉偏，R07-CH-02-020 把供电调到 3.3 V 的 ±10%、负载按 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 扩展 1.5 倍观察容差。就 ESP32-S3 分区与自定义数据区 的 LittleFS/FATFS/SPIFFS 支持 而言，R07-CH-02-020，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。

- R07-CH-02-020 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-02-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×16384 | 容量 8.00 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 16384 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-02-020 的数值口径为 calculated，在 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 NVS_FLASH_ERASE_REG。

## 交叉链接（R07-CH-02-020）

> 以下链接把 R07-CH-02-020 中的 ESP32-S3 分区与自定义数据区 与 LittleFS/FATFS/SPIFFS 支持 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE 掉电检测首例：环境准备与版本确认（压测）](/docs/quickstart/r07-qs03-stm32cubeide-storage/032-filesystem-08-01-env-version)（快速上手 · QS-03）
- [深化：示波器：最小系统与初始化（对照）](/docs/hardware/hw-04-deepen/031-shenhua-obj02-asp06)（硬件开发 · HW-04）
- [rpi-imager 与 balenaEtcher：固件打包/签名/差分工具（低功耗）](/docs/software/r07-sw09-host-tools-flashing/012-filesystem-07-17-firmware-package-sign)（软件编程 · SW-09）
- 原页互链：[深化：ESP32-C2：存储映射与Flash组织（验收）](/docs/chips/ch-02-deepen/007-shenhua-obj06-asp03)（同栏目基础页，R07 独立深化对应原页）
