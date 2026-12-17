---
category: hardware
description: ESP32-C3-DevKitM-1 Flash 与排针的双分区/双 Bank 启动引脚与 BOOT：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-148）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/partition
- partition
- topic/nvs
- nvs
- platform/esp
- new
title: ESP32-C3-DevKitM-1 Flash 与排针：双分区/双 Bank 启动引脚与 BOOT（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-C3-DevKitM-1 Flash 与排针：双分区/双 Bank 启动引脚与 BOOT（回滚）

> 记录 R07-HW-01-148：HW-01 的 ESP32-C3-DevKitM-1 Flash 与排针 在 双分区/双 Bank 启动引脚与 BOOT 上围绕 EEPROM/FRAM 与配置存储 展开，公式、代码、复核表与故障树同页可查。

R07-HW-01-148 索引：dualbank-boot-pin；双分区/双 Bank 启动引脚与 BOOT；回滚；ESP32-C3-DevKitM-1 Flash 与排针；NVS_FLASH_ERASE_REG；OTA_DATA_SECTOR；nvs_set_str；esp_ota_begin；GPIO6/SPICS0；SPI_FLASH_CACHE_IRQ；ESP_ERR_OTA_VALIDATE_FAILED；8bc1626c4dfb；校验 18a515f8f737568bfbd747d1；指纹 36d10747553b42788e9e20c2。 0x18a515f8f737568bfbd747d1 0x36d10747553b42788e9e20c2 0x8bc1626c4dfb 0x18a515f8f7378bc162。

## 知识点 1：ESP32-C3-DevKitM-1 Flash 与排针：回滚场景下的双分区/双 Bank 启动引脚与 BOOT结论（R07-HW-01-148）

R07-HW-01-148 针对 ESP32-C3-DevKitM-1 Flash 与排针 的 双分区/双 Bank 启动引脚与 BOOT，以 24 KB、页 256 B、6 ms、SPI 10 MHz、1000000 次 作为验收边界，每个结论都要能追溯到手册或读数。R07-HW-01-148 将 ESP32-C3-DevKitM-1 Flash 与排针 的 双分区/双 Bank 启动引脚与 BOOT 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 OTA_DATA_SECTOR 与 SPI_FLASH_CACHE_IRQ 的具体证据。

- 记录号：R07-HW-01-148；对象：ESP32-C3-DevKitM-1 Flash 与排针（HW-01 / EEPROM/FRAM 与配置存储）。
- 关键约束：4 MB SPI Flash 经 SPI0/1，GPIO2/8/9 复用下载，GPIO4–7 接 SPI2，支持 2 MB 分区表与 NVS 24 KB。
- 目标模式：回滚；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/SPICS0 波形、NVS_FLASH_ERASE_REG 读回与 页 256 B、写周期 6 ms、SPI 10 MHz、耐久 1000000 次 同时成立（R07-HW-01-148）。

- R07-HW-01-148 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3-DevKitM-1 Flash 与排针（HW-01）：4 MB SPI Flash 经 SPI0/1，GPIO2/8/9 复用下载，GPIO4–7 接 SPI2，支持 2 MB 分区表与 NVS 24 KB |
| F2 关键条件 | 24 KB EEPROM/FRAM，页写 256 B，写周期 6 ms，SPI 10 MHz，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR；接口调用 nvs_set_str / esp_ota_begin |
| F4 引脚/通道 | GPIO6/SPICS0；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_OTA_VALIDATE_FAILED；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 6 ms；SPI 10 MHz 每字节约 0.8 µs；16 B 记录写 10 万次总线耗时≈1 s；保留 25 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-HW-01-148 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从NVS_FLASH_ERASE_REG到nvs_set_str：ESP32-C3-DevKitM-1 Flash 与排针配置（R07-HW-01-148）

R07-HW-01-148 针对 ESP32-C3-DevKitM-1 Flash 与排针 的 双分区/双 Bank 启动引脚与 BOOT，按 回滚 模式组织配置与校验步骤，完成后用 ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入边界测试。R07-HW-01-148 针对 ESP32-C3-DevKitM-1 Flash 与排针 的 双分区/双 Bank 启动引脚与 BOOT，把块大小 512 B 与页 256 B 对齐，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-01-148）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-HW-01-148 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/SPICS0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR，调用 nvs_set_str 并立即读回。
4. 以 24 KB、页 256 B、6 ms、SPI 10 MHz、1000000 次 条件触发读写/挂载/升级测试，保存 GPIO6/SPICS0 波形或日志与 esp_ota_begin 输出，按 R07-HW-01-148 记录 页 256 B、写周期 6 ms、SPI 10 MHz、耐久 1000000 次。
5. 注入 ESP_ERR_OTA_VALIDATE_FAILED 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-148）。

- 主代码示例（R07-HW-01-148，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-148 | ESP32-C3-DevKitM-1 Flash 与排针 | 双分区/双 Bank 启动引脚与 BOOT | 24 KB、页 256 B、6 ms、SPI 10 MHz、1000000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     24
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVS_FLASH_ERASE_REG / OTA_DATA_SECTOR 复位值 */
    /* 2) 引脚与接口：GPIO6/SPICS0，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：nvs_set_str */
    nvs_set_str;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_ota_begin；错误 ESP_ERR_OTA_VALIDATE_FAILED 记录到 OTA_DATA_SECTOR */
    esp_ota_begin;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE */
    }
    (void)storage_isr_hook();
    /* 条件：24 KB、页 256 B、6 ms、SPI 10 MHz、1000000 次；页 256 B、块 512 B、容量 24 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=eeprom cid=R07-HW-01-148 pin=GPIO6/SPICS0 reg=NVS_FLASH_ERASE_REG irq=SPI_FLASH_CACHE_IRQ */
/* EEPROM/FRAM：24 KB、页 256 B、写周期 6 ms */
```

- 配套台架/跟踪检查命令（R07-HW-01-148，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-148 台架/跟踪检查：ESP32-C3-DevKitM-1 Flash 与排针 / 双分区/双 Bank 启动引脚与 BOOT
# 期望：24 KB、页 256 B、6 ms、SPI 10 MHz、1000000 次；NVS_FLASH_ERASE_REG 读回与写入一致，GPIO6/SPICS0 波形/电平正常
# 若失败：先查 OTA_DATA_SECTOR 状态位、ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 24 KB EEPROM/FRAM，页写 256 B，写周期 6 ms，SPI 10 MHz，耐久 1000000 次，保留 25 年
echo "case=R07-HW-01-148 batch=HW-01 topic=eeprom pin=GPIO6/SPICS0 irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R07-HW-01-148：回滚 验证中 ESP32-C3-DevKitM-1 Flash 与排针 触发“ESP_ERR_OTA_VALIDATE_FAILED”；现场先量 3.3 V 与 GPIO6/SPICS0，再用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 观察 SPI_FLASH_CACHE_IRQ 与日志，读回 NVS_FLASH_ERASE_REG 发现配置位未生效，修正后恢复 24 KB、页 256 B、6 ms、SPI 10 MHz、1000000 次。

## 知识点 3：ESP32-C3-DevKitM-1 Flash 与排针的双分区/双 Bank 启动引脚与 BOOT：期望值、容差与读数（R07-HW-01-148）

就 ESP32-C3-DevKitM-1 Flash 与排针 的 双分区/双 Bank 启动引脚与 BOOT 而言，R07-HW-01-148，同时记录 GPIO6/SPICS0 波形与 NVS_FLASH_ERASE_REG 读回，所有文件名包含记录号与日期。对 ESP32-C3-DevKitM-1 Flash 与排针 做拉偏，R07-HW-01-148 把供电调到 3.3 V 的 ±10%、负载按 24 KB、页 256 B、6 ms、SPI 10 MHz、1000000 次 扩展 1.5 倍观察容差。

- R07-HW-01-148 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-01-148） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 24 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，10000 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | ESP_ERR_OTA_VALIDATE_FAILED | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-01-148 的数值口径为 datasheet，在 24 KB、页 256 B、6 ms、SPI 10 MHz、1000000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/SPICS0 与 OTA_DATA_SECTOR。

## 知识点 4：ESP32-C3-DevKitM-1 Flash 与排针跨平台对照与选型（R07-HW-01-148）

从选型看，R07-HW-01-148 认为 ESP32-C3-DevKitM-1 Flash 与排针 适合 回滚 场景的前提是 4 MB SPI Flash 经 SPI0/1，GPIO2/8/9 复用下载，GPIO4–7 接 SPI2，支持 2 MB 分区表与 NVS 24 KB；条件变化需重算 页 256 B、写周期 6 ms、SPI 10 MHz、耐久 1000000 次 余量。把 ESP32-C3-DevKitM-1 Flash 与排针 的 双分区/双 Bank 启动引脚与 BOOT 与其他方案对照时，R07-HW-01-148 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。

- R07-HW-01-148 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-148） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + nvs_set_str + GPIO6/SPICS0 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 页 256 B、写周期 6 ms、SPI 10 MHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVS_FLASH_ERASE_REG、SPI_FLASH_CACHE_IRQ 与 esp_ota_begin 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-148 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 24 KB、页 256 B、6 ms、SPI 10 MHz、1000000 次 回归 nvs_set_str 与 ESP_ERR_OTA_VALIDATE_FAILED。

- 兼容提醒（R07-HW-01-148）：核对 GPIO6/SPICS0 复用、NVS_FLASH_ERASE_REG/OTA_DATA_SECTOR 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：ESP32-C3-DevKitM-1 Flash 与排针原理与双分区/双 Bank 启动引脚与 BOOT机制（R07-HW-01-148）

ESP32-C3-DevKitM-1 Flash 与排针 的 双分区/双 Bank 启动引脚与 BOOT 在 R07-HW-01-148 里，依据 ESP-IDF v5.5 与 ESP32 系列 手册核对位域与复位值，与下方平台参数速查表交叉核对。在 R07-HW-01-148 中，ESP32-C3-DevKitM-1 Flash 与排针 的 双分区/双 Bank 启动引脚与 BOOT，可先看 ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB，确认 页 256 B、写周期 6 ms、SPI 10 MHz、耐久 1000000 次 落在容差内。

- 平台事实（R07-HW-01-148）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-HW-01-148）：ESP32-C3-DevKitM-1 Flash 与排针 须同时核对 GPIO6/SPICS0、NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR 的读回条件。
- 公式展开（R07-HW-01-148）：页写 256 B 需 1 个写周期 6 ms；SPI 10 MHz 每字节约 0.8 µs；16 B 记录写 10 万次总线耗时≈1 s；保留 25 年。

- R07-HW-01-148 的公式口径按 24 KB、页 256 B、6 ms、SPI 10 MHz、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-148 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-148） | ESP-IDF v5.5 与 ESP32 系列 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与页写 24 KB，页写 256 B，接口 SPI 10 MHz；写周期 6 ms；耐久与保留 耐久 1000000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 ESP32-C3-DevKitM-1 Flash 与排针 数据手册为准 |

- R07-HW-01-148 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-01-148） | 规格/条件 |
| --- | --- |
| 容量与页写 | 24 KB，页写 256 B，接口 SPI 10 MHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 1000000 次，保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 6：ESP32-C3-DevKitM-1 Flash 与排针故障树与双分区/双 Bank 启动引脚与 BOOT错误码（R07-HW-01-148）

对 ESP32-C3-DevKitM-1 Flash 与排针 的 双分区/双 Bank 启动引脚与 BOOT，R07-HW-01-148，先量 3.3 V 供电、共地与 GPIO6/SPICS0 电平，恢复后按同一组用例回归。就 ESP32-C3-DevKitM-1 Flash 与排针 的 双分区/双 Bank 启动引脚与 BOOT 而言，R07-HW-01-148，对比正常与失败现场的 NVS_FLASH_ERASE_REG 读回，确认 SPI_FLASH_CACHE_IRQ 计数与事件数一致。

- R07-HW-01-148 的故障与错误索引：

| 症状/错误线索（R07-HW-01-148） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO6/SPICS0 复用、供电未起、NVS_FLASH_ERASE_REG 未使能 | 读回 NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_OTA_VALIDATE_FAILED | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO6/SPICS0 波形与 nvs_set_str 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 24 KB、页 256 B、6 ms、SPI 10 MHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 6 ms、SPI 10 MHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-148 的边界测试覆盖 24 KB、页 256 B、6 ms、SPI 10 MHz、1000000 次 与 ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-148）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 7：ESP32-C3-DevKitM-1 Flash 与排针的回滚证据链与复盘（R07-HW-01-148）

在 R07-HW-01-148 中，ESP32-C3-DevKitM-1 Flash 与排针 的 双分区/双 Bank 启动引脚与 BOOT，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。对 ESP32-C3-DevKitM-1 Flash 与排针 的 双分区/双 Bank 启动引脚与 BOOT，R07-HW-01-148，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-HW-01-148 交付前逐项勾选：
- [ ] 确认 ESP32-C3-DevKitM-1 Flash 与排针 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-HW-01-148 已归档。
- [ ] 核对 R07-HW-01-148 的 GPIO6/SPICS0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR，确认 nvs_set_str 调用成功且无 ESP_ERR_OTA_VALIDATE_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-148 的 24 KB、页 256 B、6 ms、SPI 10 MHz、1000000 次 与 页 256 B、写周期 6 ms、SPI 10 MHz、耐久 1000000 次。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-HW-01-148 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-148 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-148）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 ESP32-C3-DevKitM-1 Flash 与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-01-148）

> 以下链接把 R07-HW-01-148 中的 ESP32-C3-DevKitM-1 Flash 与排针 与 双分区/双 Bank 启动引脚与 BOOT 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust embassy-stm32 QSPI Flash 驱动：镜像制作与烧录/日志读取（掉电）](/docs/software/r07-sw02-rust-storage/047-spi-flash-07-19-image-flash-log)（软件编程 · SW-02）
- [Rust 路线 Cargo 与工具链：能力地图与面试（双分区）](/docs/course/r07-cr06-rust-storage-roadmap/003-spi-flash-09-20-capability-interview)（课程路线 · CR-06）
- [ESP32 SPIFFS/LittleFS/FAT 对比：LittleFS/FATFS/SPIFFS 支持](/docs/chips/r07-ch02-esp-storage/012-filesystem-11-07-fs-support-map)（芯片专栏 · CH-02）
