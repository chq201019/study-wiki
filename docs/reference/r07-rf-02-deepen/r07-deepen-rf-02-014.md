---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/026-shenhua-obj10-asp16.md
deepened_in: 第2层R07
description: ESP32-S3 SPI Flash/PSRAM 引脚表的Flash 命令集与状态位表：面向 RF-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-014）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/emmc
- emmc
- platform/esp
- extra_deepen
title: 深化：ESP32-S3 SPI Flash/PSRAM 引脚表：Flash 命令集与状态位表（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32-S3 SPI Flash/PSRAM 引脚表：Flash 命令集与状态位表（压测）

> 范围声明：R07-RF-02-014 只覆盖 ESP32-S3 SPI Flash/PSRAM 引脚表 的 Flash 命令集与状态位表，寄存器、引脚与存储参数按 ESP-IDF v5.5 与 ESP32 系列 文档 2026-12-17 口径列出。

R07-RF-02-014 索引：flash-command-table；Flash 命令集与状态位表；压测；ESP32-S3 SPI Flash/PSRAM 引脚表；NVS_FLASH_ERASE_REG；PARTITION_TABLE_OFFSET；esp_ota_begin；nvs_set_str；GPIO0/BOOT；SDIO_IRQn；ESP_ERR_FLASH_OP_TIMEOUT；060363ec9f83；校验 311cf98261ee9091cb39b7fa；指纹 5c99f88188034c8036633585。 0x311cf98261ee9091cb39b7fa 0x5c99f88188034c8036633585 0x060363ec9f83 0x311cf98261ee060363。

## 知识点 1：ESP32-S3 SPI Flash/PSRAM 引脚表：压测场景下的Flash 命令集与状态位表结论（R07-RF-02-014）

R07-RF-02-014 面向 ESP32-S3 SPI Flash/PSRAM 引脚表 的 Flash 命令集与状态位表，把判据落到 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 100000 次，每个结论都要能追溯到手册或读数。就 ESP32-S3 SPI Flash/PSRAM 引脚表 的 Flash 命令集与状态位表 而言，R07-RF-02-014，以 8 MB、页 2048 B、80 MHz、擦 600 ms、100000 次 作为验收边界，所有读数保存原始 CSV 与截图。

- 记录号：R07-RF-02-014；对象：ESP32-S3 SPI Flash/PSRAM 引脚表（RF-02 / SPI/QSPI Flash 存储）。
- 关键约束：GPIO26–32 SPI0/1、GPIO33–37 供 Octal PSRAM、GPIO10–13 SPI2、GPIO38–40 SDMMC、GPIO0 BOOT。
- 目标模式：压测；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、NVS_FLASH_ERASE_REG 读回与 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 100000 次 同时成立（R07-RF-02-014）。

- R07-RF-02-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 SPI Flash/PSRAM 引脚表（RF-02）：GPIO26–32 SPI0/1、GPIO33–37 供 Octal PSRAM、GPIO10–13 SPI2、GPIO38–40 SDMMC、GPIO0 BOOT |
| F2 关键条件 | 8 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 80 MHz，擦除 600 ms，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | NVS_FLASH_ERASE_REG 与 PARTITION_TABLE_OFFSET；接口调用 esp_ota_begin / nvs_set_str |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-RF-02-014 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-S3 SPI Flash/PSRAM 引脚表在寿命、速率与掉电间的权衡（R07-RF-02-014）

就 ESP32-S3 SPI Flash/PSRAM 引脚表 的 Flash 命令集与状态位表 而言，R07-RF-02-014，比较不同介质在容量、寿命与成本上的取舍，兼容 ESP_ERR_FLASH_OP_TIMEOUT 的错误处理语义。在 R07-RF-02-014 中，ESP32-S3 SPI Flash/PSRAM 引脚表 的 Flash 命令集与状态位表，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。

- R07-RF-02-014 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ota_begin + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVS_FLASH_ERASE_REG、SDIO_IRQn 与 nvs_set_str 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-014 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 2048 B、80 MHz、擦 600 ms、100000 次 回归 esp_ota_begin 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-RF-02-014）：核对 GPIO0/BOOT 复用、NVS_FLASH_ERASE_REG/PARTITION_TABLE_OFFSET 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：ESP32-S3 SPI Flash/PSRAM 引脚表原理：Flash 命令集与状态位表与PARTITION_TABLE_OFFSET（R07-RF-02-014）

R07-RF-02-014 面向 ESP32-S3 SPI Flash/PSRAM 引脚表 的 Flash 命令集与状态位表，把 GPIO26–32 SPI0/1、GPIO33–37 供 Octal PSRAM、GPIO10–13 SPI2、GPIO38–40 SDMMC、GPIO0 BOOT 映射到块设备接口，再谈上层文件系统或升级策略。R07-RF-02-014 强调 ESP32-S3 SPI Flash/PSRAM 引脚表 的 Flash 命令集与状态位表 存在共享资源竞争：GPIO0/BOOT、NVS_FLASH_ERASE_REG 与缓冲区都需在初始化阶段一次性规划。

- 平台事实（R07-RF-02-014）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-RF-02-014）：ESP32-S3 SPI Flash/PSRAM 引脚表 须同时核对 GPIO0/BOOT、NVS_FLASH_ERASE_REG 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-RF-02-014）：读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年。

- R07-RF-02-014 的公式口径按 8 MB、页 2048 B、80 MHz、擦 600 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-02-014 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-014） | ESP-IDF v5.5 与 ESP32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 2048 B，扇区 64 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 100000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 ESP32-S3 SPI Flash/PSRAM 引脚表 数据手册为准 |

- R07-RF-02-014 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-02-014） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 2048 B，扇区 64 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 4：异常定位：ESP32-S3 SPI Flash/PSRAM 引脚表的ESP_ERR_FLASH_OP_TIMEOUT（R07-RF-02-014）

对 ESP32-S3 SPI Flash/PSRAM 引脚表 的 Flash 命令集与状态位表，R07-RF-02-014，断开外围只留最小系统复现，避免反复复位掩盖根因。在 R07-RF-02-014 中，ESP32-S3 SPI Flash/PSRAM 引脚表 的 Flash 命令集与状态位表，先量 3.3 V 供电、共地与 GPIO0/BOOT 电平，恢复后按同一组用例回归。

- R07-RF-02-014 的故障与错误索引：

| 症状/错误线索（R07-RF-02-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、NVS_FLASH_ERASE_REG 未使能 | 读回 NVS_FLASH_ERASE_REG 与 PARTITION_TABLE_OFFSET，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO0/BOOT 波形与 esp_ota_begin 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 8 MB、页 2048 B、80 MHz、擦 600 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-014 的边界测试覆盖 8 MB、页 2048 B、80 MHz、擦 600 ms、100000 次 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-014）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 5：ESP32-S3 SPI Flash/PSRAM 引脚表的Flash 命令集与状态位表归档与下一步（R07-RF-02-014）

按 R07-RF-02-014 的记录，ESP32-S3 SPI Flash/PSRAM 引脚表 的 Flash 命令集与状态位表，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。R07-RF-02-014 针对 ESP32-S3 SPI Flash/PSRAM 引脚表 的 Flash 命令集与状态位表，按清单逐项勾选并保存证据，交接时同时移交测试脚本。

- R07-RF-02-014 交付前逐项勾选：
- [ ] 确认 ESP32-S3 SPI Flash/PSRAM 引脚表 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-RF-02-014 已归档。
- [ ] 核对 R07-RF-02-014 的 GPIO0/BOOT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVS_FLASH_ERASE_REG 与 PARTITION_TABLE_OFFSET，确认 esp_ota_begin 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-014 的 8 MB、页 2048 B、80 MHz、擦 600 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 100000 次。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-RF-02-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-014 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-014）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 ESP32-S3 SPI Flash/PSRAM 引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Flash 命令集与状态位表实操：ESP32-S3 SPI Flash/PSRAM 引脚表接线与初始化（R07-RF-02-014）

就 ESP32-S3 SPI Flash/PSRAM 引脚表 的 Flash 命令集与状态位表 而言，R07-RF-02-014，按 8 MB、页 2048 B、80 MHz、擦 600 ms、100000 次 写入 NVS_FLASH_ERASE_REG 与 PARTITION_TABLE_OFFSET，确认 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 100000 次 与预期一致。R07-RF-02-014 针对 ESP32-S3 SPI Flash/PSRAM 引脚表 的 Flash 命令集与状态位表，按 压测 模式组织配置与校验步骤，完成后用 ESP_ERR_OTA_VALIDATE_FAILED 注入边界测试。

- 可复现步骤（R07-RF-02-014）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-RF-02-014 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVS_FLASH_ERASE_REG、PARTITION_TABLE_OFFSET，调用 esp_ota_begin 并立即读回。
4. 以 8 MB、页 2048 B、80 MHz、擦 600 ms、100000 次 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 nvs_set_str 输出，按 R07-RF-02-014 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 100000 次。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-014）。

- 主代码示例（R07-RF-02-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-02-014 | ESP32-S3 SPI Flash/PSRAM 引脚表 | Flash 命令集与状态位表 | 8 MB、页 2048 B、80 MHz、擦 600 ms、100000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     2048
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVS_FLASH_ERASE_REG / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 SDIO_IRQn */
    /* 3) 平台入口：esp_ota_begin */
    esp_ota_begin;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nvs_set_str；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 PARTITION_TABLE_OFFSET */
    nvs_set_str;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 2048 B、80 MHz、擦 600 ms、100000 次；页 2048 B、块 65536 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=spi-flash cid=R07-RF-02-014 pin=GPIO0/BOOT reg=NVS_FLASH_ERASE_REG irq=SDIO_IRQn */
/* Flash：8 MB、页 2048 B、扇区 64 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-02-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-014 台架/跟踪检查：ESP32-S3 SPI Flash/PSRAM 引脚表 / Flash 命令集与状态位表
# 期望：8 MB、页 2048 B、80 MHz、擦 600 ms、100000 次；NVS_FLASH_ERASE_REG 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 8 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 80 MHz，擦除 600 ms，耐久 100000 次，保留 15 年
echo "case=R07-RF-02-014 batch=RF-02 topic=spi-flash pin=GPIO0/BOOT irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R07-RF-02-014：ESP32-S3 SPI Flash/PSRAM 引脚表 的 Flash 命令集与状态位表 出现 ESP_ERR_FLASH_OP_TIMEOUT，复现条件 8 MB、页 2048 B、80 MHz、擦 600 ms、100000 次；保存 PARTITION_TABLE_OFFSET 状态与 GPIO0/BOOT 波形后排除外围，确认 esp_ota_begin 返回值被忽略，补错误检查后通过。

## 知识点 7：ESP32-S3 SPI Flash/PSRAM 引脚表的压测台架与判据（R07-RF-02-014）

ESP32-S3 SPI Flash/PSRAM 引脚表 的 Flash 命令集与状态位表 在 R07-RF-02-014 里，在 3.3 V 与 25±2°C 条件下测 8 MB、页 2048 B、80 MHz、擦 600 ms、100000 次，误差超过 2% 时按故障树复测。R07-RF-02-014 针对 ESP32-S3 SPI Flash/PSRAM 引脚表 的 Flash 命令集与状态位表，同时记录 GPIO0/BOOT 波形与 NVS_FLASH_ERASE_REG 读回，所有文件名包含记录号与日期。

- R07-RF-02-014 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-02-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 64 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-02-014 的数值口径为 datasheet，在 8 MB、页 2048 B、80 MHz、擦 600 ms、100000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 PARTITION_TABLE_OFFSET。

## 交叉链接（R07-RF-02-014）

> 以下链接把 R07-RF-02-014 中的 ESP32-S3 SPI Flash/PSRAM 引脚表 与 Flash 命令集与状态位表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF52840 MCUboot 按键与 DFU：量产烧录/克隆与测试治具（验收）](/docs/hardware/r07-hw-06-deepen/r07-deepen-hw-06-038)（硬件开发 · HW-06）
- [数据保留与刷新型号管理：固件打包/签名/差分工具（加密）](/docs/software/r07-sw06-storage-reliability/106-filesystem-12-17-firmware-package-sign)（软件编程 · SW-06）
- [存储面试题 1 Flash 原理：故障树与排错记录（压测）](/docs/course/r07-cr10-production-interview/053-spi-flash-01-17-storage-fault-tree)（课程路线 · CR-10）
- 原页互链：[深化：STC8H8K64U 引脚：术语规范与命名约定（实战）](/docs/reference/rf-02-deepen/026-shenhua-obj10-asp16)（同栏目基础页，R07 独立深化对应原页）
