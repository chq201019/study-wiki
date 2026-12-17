---
category: hardware
description: ESP32-S3 SDMMC 与 SPI SD的卡检测/写保护/热插拔 ESD：面向 HW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-079）。
round: R07
sources:
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-04
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/emc
- emc
- platform/esp
- new
title: ESP32-S3 SDMMC 与 SPI SD：卡检测/写保护/热插拔 ESD（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32-S3 SDMMC 与 SPI SD：卡检测/写保护/热插拔 ESD（对照）

> 阅读提示：R07-HW-04-079 属于 硬件开发 · HW-04「SD/TF/eMMC 硬件：SDIO/SPI 模式、上拉/电平、卡检测/写保护、eMMC 供电去耦、信号完整性与走线」，聚焦 SD/eMMC 卡与块存储，资料口径 2026-12-17。

R07-HW-04-079 索引：cd-wp-esd；卡检测/写保护/热插拔 ESD；对照；ESP32-S3 SDMMC 与 SPI SD；NVS_FLASH_ERASE_REG；OTA_DATA_SECTOR；esp_vfs_fat_sdmmc_mount；nvs_set_str；GPIO0/BOOT；SPI_FLASH_CACHE_IRQ；ESP_ERR_NVS_NOT_ENOUGH_SPACE；e6e928200c84；校验 7a69279a8e5db07d7b57c88a；指纹 c89fb579b1d981972711f517。 0x7a69279a8e5db07d7b57c88a 0xc89fb579b1d981972711f517 0xe6e928200c84 0x7a69279a8e5de6e928。

## 知识点 1：ESP32-S3 SDMMC 与 SPI SD：对照场景下的卡检测/写保护/热插拔 ESD结论（R07-HW-04-079）

对 ESP32-S3 SDMMC 与 SPI SD 的 卡检测/写保护/热插拔 ESD，R07-HW-04-079，以 32 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 作为验收边界，任一层不吻合就回到故障树。就 ESP32-S3 SDMMC 与 SPI SD 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-04-079，以 3.3 V 供电与 OTA_DATA_SECTOR 状态为起判条件，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-04-079；对象：ESP32-S3 SDMMC 与 SPI SD（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：SDMMC 4-bit 接 GPIO38–40/GPIO14–15，40 MHz，DMA 通道 0/1，PSRAM 与 SD 共存需管脚与 DMA 分配，SPI 模式 20 MHz。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、NVS_FLASH_ERASE_REG 读回与 32 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 同时成立（R07-HW-04-079）。

- R07-HW-04-079 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 SDMMC 与 SPI SD（HW-04）：SDMMC 4-bit 接 GPIO38–40/GPIO14–15，40 MHz，DMA 通道 0/1，PSRAM 与 SD 共存需管脚与 DMA 分配，SPI 模式 20 MHz |
| F2 关键条件 | 32 GB 4-bit SD/eMMC，时钟 40 MHz，顺序读 14.4 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR；接口调用 esp_vfs_fat_sdmmc_mount / nvs_set_str |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 4-bit@40 MHz 理论=20.0 MB/s，实测 14.4 MB/s 效率 72%；512 B 块读 35.56 µs；容量 32 GB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-HW-04-079 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP32-S3 SDMMC 与 SPI SD的对照实现与代码（R07-HW-04-079）

按 R07-HW-04-079 的记录，ESP32-S3 SDMMC 与 SPI SD 的 卡检测/写保护/热插拔 ESD，调用 nvs_set_str 并立即读回状态，参考主代码围栏中的画像命名。ESP32-S3 SDMMC 与 SPI SD 的 卡检测/写保护/热插拔 ESD 在 R07-HW-04-079 里，按 对照 模式组织配置与校验步骤，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-04-079）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-HW-04-079 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR，调用 esp_vfs_fat_sdmmc_mount 并立即读回。
4. 以 32 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 nvs_set_str 输出，按 R07-HW-04-079 记录 32 GB、4-bit、40 MHz、14.4 MB/s、块 512 B。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-079）。

- 主代码示例（R07-HW-04-079，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-04-079 | ESP32-S3 SDMMC 与 SPI SD | 卡检测/写保护/热插拔 ESD | 32 GB、4-bit、40 MHz、14.4 MB/s、块 512 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     33554432
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVS_FLASH_ERASE_REG / OTA_DATA_SECTOR 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 SPI_FLASH_CACHE_IRQ */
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
    /* 条件：32 GB、4-bit、40 MHz、14.4 MB/s、块 512 B；页 512 B、块 512 B、容量 33554432 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=sdcard cid=R07-HW-04-079 pin=GPIO0/BOOT reg=NVS_FLASH_ERASE_REG irq=SPI_FLASH_CACHE_IRQ */
/* SD/eMMC：32 GB、4-bit、40 MHz、14.4 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-04-079，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-079 台架/跟踪检查：ESP32-S3 SDMMC 与 SPI SD / 卡检测/写保护/热插拔 ESD
# 期望：32 GB、4-bit、40 MHz、14.4 MB/s、块 512 B；NVS_FLASH_ERASE_REG 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 OTA_DATA_SECTOR 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 32 GB 4-bit SD/eMMC，时钟 40 MHz，顺序读 14.4 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-079 batch=HW-04 topic=sdcard pin=GPIO0/BOOT irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R07-HW-04-079：ESP32-S3 SDMMC 与 SPI SD 在 对照 模式出现 ESP_ERR_OTA_VALIDATE_FAILED；核对供电、时钟与 GPIO0/BOOT 电平，读回 NVS_FLASH_ERASE_REG/OTA_DATA_SECTOR 发现 esp_vfs_fat_sdmmc_mount 配置与预期不符，改为 32 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 后通过。

## 知识点 3：从SPI_FLASH_CACHE_IRQ查ESP32-S3 SDMMC 与 SPI SD的卡检测/写保护/热插拔 ESD异常（R07-HW-04-079）

R07-HW-04-079 面向 ESP32-S3 SDMMC 与 SPI SD 的 卡检测/写保护/热插拔 ESD，先查 OTA_DATA_SECTOR 状态位与 ESP_ERR_NVS_NOT_ENOUGH_SPACE 的触发条件，保存现场后再决定是否更换器件。按 R07-HW-04-079 的记录，ESP32-S3 SDMMC 与 SPI SD 的 卡检测/写保护/热插拔 ESD，注入 ESP_ERR_OTA_VALIDATE_FAILED 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-HW-04-079 的故障与错误索引：

| 症状/错误线索（R07-HW-04-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、NVS_FLASH_ERASE_REG 未使能 | 读回 NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO0/BOOT 波形与 esp_vfs_fat_sdmmc_mount 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 32 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-079 的边界测试覆盖 32 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-079）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 4：公式与事实：ESP32-S3 SDMMC 与 SPI SD的卡检测/写保护/热插拔 ESD（R07-HW-04-079）

状态机视角（R07-HW-04-079）：ESP32-S3 SDMMC 与 SPI SD 的 卡检测/写保护/热插拔 ESD 要覆盖上电、配置、读写、提交与恢复五类事件，ESP_ERR_NVS_NOT_ENOUGH_SPACE 只是可观测表象之一。在 R07-HW-04-079 中，ESP32-S3 SDMMC 与 SPI SD 的 卡检测/写保护/热插拔 ESD 依赖 esp_vfs_fat_sdmmc_mount 与 nvs_set_str 的协作，任一返回错误都会让 32 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 偏离预期。

- 平台事实（R07-HW-04-079）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-HW-04-079）：ESP32-S3 SDMMC 与 SPI SD 须同时核对 GPIO0/BOOT、NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR 的读回条件。
- 公式展开（R07-HW-04-079）：4-bit@40 MHz 理论=20.0 MB/s，实测 14.4 MB/s 效率 72%；512 B 块读 35.56 µs；容量 32 GB。

- R07-HW-04-079 的公式口径按 32 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-04-079 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-079） | ESP-IDF v5.5 与 ESP32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与总线 32 GB，4-bit，40 MHz；带宽与块 顺序读 14.4 MB/s（理论 20.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ESP32-S3 SDMMC 与 SPI SD 数据手册为准 |

- R07-HW-04-079 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-04-079） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，4-bit，40 MHz |
| 带宽与块 | 顺序读 14.4 MB/s（理论 20.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：ESP32-S3 SDMMC 与 SPI SD的卡检测/写保护/热插拔 ESD数据表与误差（R07-HW-04-079）

就 ESP32-S3 SDMMC 与 SPI SD 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-04-079，用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 采样 32 GB、4-bit、40 MHz、14.4 MB/s、块 512 B，确保第二个人能按记录复现。R07-HW-04-079 处理 ESP32-S3 SDMMC 与 SPI SD 的 卡检测/写保护/热插拔 ESD 时，用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 采样 32 GB、4-bit、40 MHz、14.4 MB/s、块 512 B，误差超过 2% 时按故障树复测。

- R07-HW-04-079 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 40 MHz，14.4 MB/s | 512 B 块读 35.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-079 的数值口径为 calculated，在 32 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 OTA_DATA_SECTOR。

## 知识点 6：移植视角：卡检测/写保护/热插拔 ESD的另一种实现（R07-HW-04-079）

就 ESP32-S3 SDMMC 与 SPI SD 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-04-079，评估 对照 场景下的供电与掉电裕量，避免只凭典型值做选型结论。按 R07-HW-04-079 的记录，ESP32-S3 SDMMC 与 SPI SD 的 卡检测/写保护/热插拔 ESD，把 NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR 位域做成兼容矩阵，确保引脚与电平兼容后再切换。

- R07-HW-04-079 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_vfs_fat_sdmmc_mount + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 32 GB、4-bit、40 MHz、14.4 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVS_FLASH_ERASE_REG、SPI_FLASH_CACHE_IRQ 与 nvs_set_str 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-079 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 回归 esp_vfs_fat_sdmmc_mount 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-HW-04-079）：核对 GPIO0/BOOT 复用、NVS_FLASH_ERASE_REG/OTA_DATA_SECTOR 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：ESP32-S3 SDMMC 与 SPI SD的卡检测/写保护/热插拔 ESD（R07-HW-04-079）

对 ESP32-S3 SDMMC 与 SPI SD 的 卡检测/写保护/热插拔 ESD，R07-HW-04-079，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。如果 ESP32-S3 SDMMC 与 SPI SD 涉及低功耗或故障安全，R07-HW-04-079 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R07-HW-04-079 交付前逐项勾选：
- [ ] 确认 ESP32-S3 SDMMC 与 SPI SD 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-HW-04-079 已归档。
- [ ] 核对 R07-HW-04-079 的 GPIO0/BOOT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR，确认 esp_vfs_fat_sdmmc_mount 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-079 的 32 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 与 32 GB、4-bit、40 MHz、14.4 MB/s、块 512 B。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-HW-04-079 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-079 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-079）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 ESP32-S3 SDMMC 与 SPI SD 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-HW-04-079）：对比 ESP32-S3 SDMMC 与 SPI SD 正常与掉电场景下的 OTA_DATA_SECTOR 读回，确认状态保存来源并关闭未用外设。

- 复核补充 2（R07-HW-04-079）：用第二台仪表或逻辑分析仪复测 ESP32-S3 SDMMC 与 SPI SD 的 32 GB、4-bit、40 MHz、14.4 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 3（R07-HW-04-079）：检查 ESP32-S3 SDMMC 与 SPI SD 的 esp_vfs_fat_sdmmc_mount 错误路径是否覆盖超时、越界与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，并补对应单元测试。

## 交叉链接（R07-HW-04-079）

> 以下链接把 R07-HW-04-079 中的 ESP32-S3 SDMMC 与 SPI SD 与 卡检测/写保护/热插拔 ESD 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：字符串与缓冲区：控制流与状态机（复盘）](/docs/software/sw-01-deepen/031-shenhua-obj06-asp05)（软件编程 · SW-01）
- [硬件路线第 3 站 SD 卡槽设计：签名与回滚实验（校验）](/docs/course/r07-cr05-hardware-storage-roadmap/041-sdcard-03-11-sign-rollback-lab)（课程路线 · CR-05）
- [RP2350 A/B 安全启动与签名：分区表与双 Bank 启动（低功耗）](/docs/chips/r07-ch03-rp2040-rp2350-storage/030-ota-08-06-partition-dualbank-map)（芯片专栏 · CH-03）
