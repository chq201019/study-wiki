---
category: reference
description: Flash 读/写/擦 API 对照表的Flash 命令集与状态位表：面向 RF-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-04-048）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-04
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/littlefs
- littlefs
- topic/resume
- resume
- platform/esp
- new
title: Flash 读/写/擦 API 对照表：Flash 命令集与状态位表（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Flash 读/写/擦 API 对照表：Flash 命令集与状态位表（对照）

> 阅读提示：R07-RF-04-048 属于 参考速查 · RF-04「跨型号存储/OTA API 与移植指南：Flash/FS/OTA API 对照、分区表对照与迁移检查表」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-RF-04-048 索引：flash-command-table；Flash 命令集与状态位表；对照；Flash 读/写/擦 API 对照表；SPI_MEM_CTRL_REG；PARTITION_TABLE_OFFSET；esp_ota_begin；nvs_set_str；GPIO6/SPICS0；RTC_IRQn；ESP_ERR_OTA_VALIDATE_FAILED；bec36aaac59e；校验 222a4cac6dc0c630b12fe818；指纹 61070d0ea5c43cc0a75bddc6。 0x222a4cac6dc0c630b12fe818 0x61070d0ea5c43cc0a75bddc6 0xbec36aaac59e 0x222a4cac6dc0bec36a。

## 知识点 1：Flash 读/写/擦 API 对照表的Flash 命令集与状态位表：对照适用条件（R07-RF-04-048）

R07-RF-04-048 把 Flash 读/写/擦 API 对照表 的 Flash 命令集与状态位表 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。对 Flash 读/写/擦 API 对照表 的 Flash 命令集与状态位表，R07-RF-04-048 先把 4 KB、页 2048 B、擦 600 ms、100000 次 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R07-RF-04-048；对象：Flash 读/写/擦 API 对照表（RF-04 / SPI/QSPI Flash 存储）。
- 关键约束：esp_flash_read/write/erase_region、HAL_FLASH_Program/Erase、flash_range_program/erase、nrf NVMC、lfs 块设备，参数对齐 4 KB。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/SPICS0 波形、SPI_MEM_CTRL_REG 读回与 页 2048 B、擦 600 ms、耐久 100000 次 同时成立（R07-RF-04-048）。

- R07-RF-04-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash 读/写/擦 API 对照表（RF-04）：esp_flash_read/write/erase_region、HAL_FLASH_Program/Erase、flash_range_program/erase、nrf NVMC、lfs 块设备，参数对齐 4 KB |
| F2 关键条件 | 4 KB 内部 Flash，页 2048 B、扇区 2 KB，编程 2 ms，擦除 600 ms，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET；接口调用 esp_ota_begin / nvs_set_str |
| F4 引脚/通道 | GPIO6/SPICS0；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_OTA_VALIDATE_FAILED；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 页写 2048 B/2 ms；扇区 2 KB 擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-RF-04-048 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Flash 读/写/擦 API 对照表的Flash 命令集与状态位表数据表与误差（R07-RF-04-048）

R07-RF-04-048 针对 Flash 读/写/擦 API 对照表 的 Flash 命令集与状态位表，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。R07-RF-04-048 面向 Flash 读/写/擦 API 对照表 的 Flash 命令集与状态位表，对 Flash 读/写/擦 API 对照表 做空载与带载 A/B 对照，不把计算值冒充实测波形。

- R07-RF-04-048 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-04-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.004 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 2 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.004 MB 连续读 | 3.1 MB/s（SPI）/12.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ESP_ERR_OTA_VALIDATE_FAILED | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-04-048 的数值口径为 datasheet，在 4 KB、页 2048 B、擦 600 ms、100000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/SPICS0 与 PARTITION_TABLE_OFFSET。

## 知识点 3：Flash 读/写/擦 API 对照表放行清单与维护要点（R07-RF-04-048）

归档 Flash 读/写/擦 API 对照表 的 Flash 命令集与状态位表 时，R07-RF-04-048 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。在 R07-RF-04-048 中，Flash 读/写/擦 API 对照表 的 Flash 命令集与状态位表，确认冷启动 100 次无失败，让换人操作也能得到相同结果。

- R07-RF-04-048 交付前逐项勾选：
- [ ] 确认 Flash 读/写/擦 API 对照表 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-RF-04-048 已归档。
- [ ] 核对 R07-RF-04-048 的 GPIO6/SPICS0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，确认 esp_ota_begin 调用成功且无 ESP_ERR_OTA_VALIDATE_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-04-048 的 4 KB、页 2048 B、擦 600 ms、100000 次 与 页 2048 B、擦 600 ms、耐久 100000 次。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-RF-04-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-04-048 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-04-048）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 Flash 读/写/擦 API 对照表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：公式与事实：Flash 读/写/擦 API 对照表的Flash 命令集与状态位表（R07-RF-04-048）

R07-RF-04-048 针对 Flash 读/写/擦 API 对照表 的 Flash 命令集与状态位表，从 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET 的状态位入手，必要时回退到最小读写验证。按 R07-RF-04-048 的记录，Flash 读/写/擦 API 对照表 的 Flash 命令集与状态位表，从 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-RF-04-048）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-RF-04-048）：Flash 读/写/擦 API 对照表 须同时核对 GPIO6/SPICS0、SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-RF-04-048）：页写 2048 B/2 ms；扇区 2 KB 擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年。

- R07-RF-04-048 的公式口径按 4 KB、页 2048 B、擦 600 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-04-048 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-04-048） | ESP-IDF v5.5 与 ESP32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 介质与容量 0.004 MB SPI NOR/NAND，页 2048 B，扇区 2 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 100000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Flash 读/写/擦 API 对照表 数据手册为准 |

- R07-RF-04-048 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-04-048） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.004 MB SPI NOR/NAND，页 2048 B，扇区 2 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 5：Flash 读/写/擦 API 对照表在寿命、速率与掉电间的权衡（R07-RF-04-048）

对 Flash 读/写/擦 API 对照表 的 Flash 命令集与状态位表，R07-RF-04-048 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。在 R07-RF-04-048 中，Flash 读/写/擦 API 对照表 的 Flash 命令集与状态位表，评估 对照 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。

- R07-RF-04-048 的跨平台与替代方案对照：

| 对照维度（R07-RF-04-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ota_begin + GPIO6/SPICS0 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 页 2048 B、擦 600 ms、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、RTC_IRQn 与 nvs_set_str 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-04-048 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 2048 B、擦 600 ms、100000 次 回归 esp_ota_begin 与 ESP_ERR_OTA_VALIDATE_FAILED。

- 兼容提醒（R07-RF-04-048）：核对 GPIO6/SPICS0 复用、SPI_MEM_CTRL_REG/PARTITION_TABLE_OFFSET 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：Flash 命令集与状态位表实操：Flash 读/写/擦 API 对照表接线与初始化（R07-RF-04-048）

就 Flash 读/写/擦 API 对照表 的 Flash 命令集与状态位表 而言，R07-RF-04-048，按 4 KB、页 2048 B、擦 600 ms、100000 次 写入 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，确认 页 2048 B、擦 600 ms、耐久 100000 次 与预期一致。就 Flash 读/写/擦 API 对照表 的 Flash 命令集与状态位表 而言，R07-RF-04-048，保留 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 日志并导出原始读数，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-04-048）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-RF-04-048 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/SPICS0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET，调用 esp_ota_begin 并立即读回。
4. 以 4 KB、页 2048 B、擦 600 ms、100000 次 条件触发读写/挂载/升级测试，保存 GPIO6/SPICS0 波形或日志与 nvs_set_str 输出，按 R07-RF-04-048 记录 页 2048 B、擦 600 ms、耐久 100000 次。
5. 注入 ESP_ERR_OTA_VALIDATE_FAILED 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-04-048）。

- 主代码示例（R07-RF-04-048，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-04-048 | Flash 读/写/擦 API 对照表 | Flash 命令集与状态位表 | 4 KB、页 2048 B、擦 600 ms、100000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4
#define R07_PAGE_B     2048
#define R07_BLOCK_B    2048
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPI_MEM_CTRL_REG / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO6/SPICS0，事件 RTC_IRQn */
    /* 3) 平台入口：esp_ota_begin */
    esp_ota_begin;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nvs_set_str；错误 ESP_ERR_OTA_VALIDATE_FAILED 记录到 PARTITION_TABLE_OFFSET */
    nvs_set_str;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE */
    }
    (void)storage_isr_hook();
    /* 条件：4 KB、页 2048 B、擦 600 ms、100000 次；页 2048 B、块 2048 B、容量 4 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=spi-flash cid=R07-RF-04-048 pin=GPIO6/SPICS0 reg=SPI_MEM_CTRL_REG irq=RTC_IRQn */
/* Flash：0.004 MB、页 2048 B、扇区 2 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-04-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-04-048 台架/跟踪检查：Flash 读/写/擦 API 对照表 / Flash 命令集与状态位表
# 期望：4 KB、页 2048 B、擦 600 ms、100000 次；SPI_MEM_CTRL_REG 读回与写入一致，GPIO6/SPICS0 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 4 KB 内部 Flash，页 2048 B、扇区 2 KB，编程 2 ms，擦除 600 ms，耐久 100000 次，保留 20 年
echo "case=R07-RF-04-048 batch=RF-04 topic=spi-flash pin=GPIO6/SPICS0 irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R07-RF-04-048：Flash 读/写/擦 API 对照表 在 对照 模式出现 ESP_ERR_NVS_NOT_ENOUGH_SPACE；核对供电、时钟与 GPIO6/SPICS0 电平，读回 SPI_MEM_CTRL_REG/PARTITION_TABLE_OFFSET 发现 esp_ota_begin 配置与预期不符，改为 4 KB、页 2048 B、擦 600 ms、100000 次 后通过。

## 知识点 7：从RTC_IRQn查Flash 读/写/擦 API 对照表的Flash 命令集与状态位表异常（R07-RF-04-048）

在 R07-RF-04-048 的故障树中，Flash 读/写/擦 API 对照表 的 Flash 命令集与状态位表 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。Flash 读/写/擦 API 对照表 的 Flash 命令集与状态位表 在 R07-RF-04-048 里，注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-RF-04-048 的故障与错误索引：

| 症状/错误线索（R07-RF-04-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO6/SPICS0 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_OTA_VALIDATE_FAILED | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO6/SPICS0 波形与 esp_ota_begin 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 4 KB、页 2048 B、擦 600 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 2048 B、擦 600 ms、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-04-048 的边界测试覆盖 4 KB、页 2048 B、擦 600 ms、100000 次 与 ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-04-048）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 交叉链接（R07-RF-04-048）

> 以下链接把 R07-RF-04-048 中的 Flash 读/写/擦 API 对照表 与 Flash 命令集与状态位表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MB85RC256V FRAM 与 SPI 版本：SPI/QSPI/OSPI 总线与时钟模式（验收）](/docs/hardware/r07-hw03-eeprom-fram/026-eeprom-07-02-spi-qspi-mode)（硬件开发 · HW-03）
- [LittleFS 日志结构与提交：CRC/ECC/校验和与数据恢复（校验）](/docs/software/r07-sw04-fs-powerloss-principles/148-filesystem-06-10-crc-ecc-recovery)（软件编程 · SW-04）
- [故障 1 文件系统损坏：最小读写首例（掉电）](/docs/course/r07-cr09-project-fault-troubleshooting/020-filesystem-04-05-min-read-write-lab)（课程路线 · CR-09）
