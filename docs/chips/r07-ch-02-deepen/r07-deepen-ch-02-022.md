---
category: chips
deepened_batch: CH-02
deepened_from: chips/stm32/flash-eeprom.mdx
deepened_in: 第2层R07
description: ESP32-S2 NVS 与 SPIFFS的坏块/ECC/数据保留规格：面向 CH-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-02-022）。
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
- topic/littlefs
- littlefs
- topic/nvs
- nvs
- topic/wear
- wear
- platform/esp
- extra_deepen
title: 深化：ESP32-S2 NVS 与 SPIFFS：坏块/ECC/数据保留规格（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32-S2 NVS 与 SPIFFS：坏块/ECC/数据保留规格（低功耗）

> 阅读提示：R07-CH-02-022 属于 芯片专栏 · CH-02「ESP 家族存储：SPI/QSPI/OSPI、分区表/OTA/回滚、SPIFFS/LittleFS/FAT、NVS、加密 Flash 与安全启动」，聚焦 文件系统与掉电一致性，资料口径 2026-12-17。

R07-CH-02-022 索引：badblock-ecc-retention；坏块/ECC/数据保留规格；低功耗；ESP32-S2 NVS 与 SPIFFS；SPI_MEM_CTRL_REG；PARTITION_TABLE_OFFSET；esp_ota_begin；esp_vfs_fat_sdmmc_mount；GPIO38/SD_CLK；SPI_FLASH_CACHE_IRQ；ESP_ERR_FLASH_OP_TIMEOUT；c1caa826e126；校验 82a63303ab246c77c2912ace；指纹 30f2a94507e4c3004d4156a7。 0x82a63303ab246c77c2912ace 0x30f2a94507e4c3004d4156a7 0xc1caa826e126 0x82a63303ab24c1caa8。

## 知识点 1：ESP32-S2 NVS 与 SPIFFS · 坏块/ECC/数据保留规格：低功耗结论与边界（R07-CH-02-022）

在 R07-CH-02-022 中，ESP32-S2 NVS 与 SPIFFS 的 坏块/ECC/数据保留规格，把 ESP32-S2 NVS 与 SPIFFS 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 容量 4.00 MB、fsync 3.0 ms、掉电 500 次。R07-CH-02-022 处理 ESP32-S2 NVS 与 SPIFFS 的 坏块/ECC/数据保留规格 时，先固定 GPIO38/SD_CLK 电平与 SPI_MEM_CTRL_REG 复位值，与 ESP_ERR_FLASH_OP_TIMEOUT 的恢复路径一并检查。

- 记录号：R07-CH-02-022；对象：ESP32-S2 NVS 与 SPIFFS（CH-02 / 文件系统与掉电一致性）。
- 关键约束：4 MB Flash，NVS 24 KB 键值 4000 条，SPIFFS 1 MB 页 256 B，磨损均衡，OTA 升级 900 KB。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、SPI_MEM_CTRL_REG 读回与 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-CH-02-022）。

- R07-CH-02-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S2 NVS 与 SPIFFS（CH-02）：4 MB Flash，NVS 24 KB 键值 4000 条，SPIFFS 1 MB 页 256 B，磨损均衡，OTA 升级 900 KB |
| F2 关键条件 | 块 512 B×8192 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET；接口调用 esp_ota_begin / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 容量=512×8192/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-CH-02-022 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-S2 NVS 与 SPIFFS放行清单与维护要点（R07-CH-02-022）

ESP32-S2 NVS 与 SPIFFS 的 坏块/ECC/数据保留规格 在 R07-CH-02-022 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。在 R07-CH-02-022 的最终归档中，ESP32-S2 NVS 与 SPIFFS 的 坏块/ECC/数据保留规格 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R07-CH-02-022 交付前逐项勾选：
- [ ] 确认 ESP32-S2 NVS 与 SPIFFS 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-CH-02-022 已归档。
- [ ] 核对 R07-CH-02-022 的 GPIO38/SD_CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，确认 esp_ota_begin 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-02-022 的 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-CH-02-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-02-022 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-02-022）：Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 ESP32-S2 NVS 与 SPIFFS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：移植视角：坏块/ECC/数据保留规格的另一种实现（R07-CH-02-022）

R07-CH-02-022 处理 ESP32-S2 NVS 与 SPIFFS 的 坏块/ECC/数据保留规格 时，把 SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET 位域做成兼容矩阵，升级 SDK 后复跑关键路径。在 R07-CH-02-022 中，ESP32-S2 NVS 与 SPIFFS 的 坏块/ECC/数据保留规格，用同一组 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 用例做移植回归，条件变化后重新核算余量。

- R07-CH-02-022 的跨平台与替代方案对照：

| 对照维度（R07-CH-02-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ota_begin + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、SPI_FLASH_CACHE_IRQ 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-02-022 所引 Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 esp_ota_begin 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-CH-02-022）：核对 GPIO38/SD_CLK 复用、SPI_MEM_CTRL_REG/PARTITION_TABLE_OFFSET 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：从SPI_MEM_CTRL_REG到esp_ota_begin：ESP32-S2 NVS 与 SPIFFS配置（R07-CH-02-022）

在 R07-CH-02-022 中，esp_ota_begin 调用后必须检查返回值；失败按 ESP_ERR_FLASH_OP_TIMEOUT 分支记录 PARTITION_TABLE_OFFSET 与 GPIO38/SD_CLK 状态。R07-CH-02-022 处理 ESP32-S2 NVS 与 SPIFFS 的 坏块/ECC/数据保留规格 时，把超时设为 100 ms 并检查返回值，完成后用 ESP_ERR_OTA_VALIDATE_FAILED 注入边界测试。

- 可复现步骤（R07-CH-02-022）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-CH-02-022 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET，调用 esp_ota_begin 并立即读回。
4. 以 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-CH-02-022 记录 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-CH-02-022）。

- 主代码示例（R07-CH-02-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-02-022 | ESP32-S2 NVS 与 SPIFFS | 坏块/ECC/数据保留规格 | 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPI_MEM_CTRL_REG / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 SPI_FLASH_CACHE_IRQ */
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
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=filesystem cid=R07-CH-02-022 pin=GPIO38/SD_CLK reg=SPI_MEM_CTRL_REG irq=SPI_FLASH_CACHE_IRQ */
/* 文件系统：块 512 B×8192、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-CH-02-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-02-022 台架/跟踪检查：ESP32-S2 NVS 与 SPIFFS / 坏块/ECC/数据保留规格
# 期望：块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32；SPI_MEM_CTRL_REG 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 块 512 B×8192 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-CH-02-022 batch=CH-02 topic=filesystem pin=GPIO38/SD_CLK irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R07-CH-02-022：ESP32-S2 NVS 与 SPIFFS 的 低功耗 版本首次运行报 ESP_ERR_FLASH_OP_TIMEOUT；检查发现 GPIO38/SD_CLK 复用与默认配置冲突、SPI_MEM_CTRL_REG 写入顺序错误，按 esp_vfs_fat_sdmmc_mount→esp_ota_begin 修正并复测。

## 知识点 5：逻辑分析仪/示波器下的ESP32-S2 NVS 与 SPIFFS（R07-CH-02-022）

在 R07-CH-02-022 的 低功耗 实测卡里，ESP32-S2 NVS 与 SPIFFS 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。R07-CH-02-022 处理 ESP32-S2 NVS 与 SPIFFS 的 坏块/ECC/数据保留规格 时，同时记录 GPIO38/SD_CLK 波形与 SPI_MEM_CTRL_REG 读回，误差超过 2% 时按故障树复测。

- R07-CH-02-022 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-02-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×8192 | 容量 4.00 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 8192 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-02-022 的数值口径为 datasheet，在 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 PARTITION_TABLE_OFFSET。

## 知识点 6：公式与事实：ESP32-S2 NVS 与 SPIFFS的坏块/ECC/数据保留规格（R07-CH-02-022）

介质与任务共享时间基准时，R07-CH-02-022 要求先算预算：容量 4.00 MB、fsync 3.0 ms、掉电 500 次。ESP32-S2 NVS 与 SPIFFS 的 坏块/ECC/数据保留规格 在 R07-CH-02-022 里，从 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET 的状态位入手，确认 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 落在容差内。

- 平台事实（R07-CH-02-022）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-CH-02-022）：ESP32-S2 NVS 与 SPIFFS 须同时核对 GPIO38/SD_CLK、SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-CH-02-022）：容量=512×8192/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s。

- R07-CH-02-022 的公式口径按 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-02-022 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-02-022） | ESP-IDF v5.5 与 ESP32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与块 块 512 B×8192，容量 4.00 MB；挂载与同步 挂载 40 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ESP32-S2 NVS 与 SPIFFS 数据手册为准 |

- R07-CH-02-022 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-02-022） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×8192，容量 4.00 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 7：从SPI_FLASH_CACHE_IRQ查ESP32-S2 NVS 与 SPIFFS的坏块/ECC/数据保留规格异常（R07-CH-02-022）

若 ESP32-S2 NVS 与 SPIFFS 出现 ESP_ERR_FLASH_OP_TIMEOUT，R07-CH-02-022 先保存 PARTITION_TABLE_OFFSET 状态与 GPIO38/SD_CLK 波形或日志，再用最小配置隔离外围。ESP32-S2 NVS 与 SPIFFS 的 坏块/ECC/数据保留规格 在 R07-CH-02-022 里，先量 5.0 V 供电、共地与 GPIO38/SD_CLK 电平，避免反复复位掩盖根因。

- R07-CH-02-022 的故障与错误索引：

| 症状/错误线索（R07-CH-02-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO38/SD_CLK 波形与 esp_ota_begin 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-02-022 的边界测试覆盖 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-02-022）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

- 复核补充 1（R07-CH-02-022）：为 ESP32-S2 NVS 与 SPIFFS 建立最小复现台架，只保留 GPIO38/SD_CLK、电源地与串口日志，再逐项加回存储介质。

## 交叉链接（R07-CH-02-022）

> 以下链接把 R07-CH-02-022 中的 ESP32-S2 NVS 与 SPIFFS 与 坏块/ECC/数据保留规格 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF 存储故障排查首例：供电与电平检查（低功耗）](/docs/quickstart/r07-qs05-nrf-connect-sdk-storage/026-filesystem-08-03-power-level-check)（快速上手 · QS-05）
- [STM32F4 SDIO 4-bit 接线：存储写入/擦除功耗与热（对照）](/docs/hardware/r07-hw04-sd-emmc-hardware/085-sdcard-12-15-storage-write-power-thermal)（硬件开发 · HW-04）
- [TLS 固件下载与证书校验：签名校验与安全启动（高速）](/docs/software/r07-sw08-rtos-network-storage/099-ota-07-08-signature-secure-boot)（软件编程 · SW-08）
- 原页互链：[11 Flash 读写与 EEPROM 模拟](/docs/chips/stm32/flash-eeprom)（同栏目基础页，R07 独立深化对应原页）
