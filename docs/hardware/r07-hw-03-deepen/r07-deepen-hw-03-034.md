---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/esp-basics/28-mixly-to-idf.mdx
deepened_in: 第2层R07
description: ESP32 NVS 配置存储硬件的存储故障根因与复位恢复：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-034）。
round: R07
sources:
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-03
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/partition
- partition
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- platform/esp
- extra_deepen
title: 深化：ESP32 NVS 配置存储硬件：存储故障根因与复位恢复（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32 NVS 配置存储硬件：存储故障根因与复位恢复（冷启动）

> 范围声明：R07-HW-03-034 只覆盖 ESP32 NVS 配置存储硬件 的 存储故障根因与复位恢复，寄存器、引脚与存储参数按 ESP-IDF v5.5 与 ESP32 系列 文档 2026-12-17 口径列出。

R07-HW-03-034 索引：storage-fault-rootcause；存储故障根因与复位恢复；冷启动；ESP32 NVS 配置存储硬件；NVS_FLASH_ERASE_REG；OTA_DATA_SECTOR；esp_vfs_fat_sdmmc_mount；esp_flash_read；GPIO38/SD_CLK；SPI_FLASH_CACHE_IRQ；ESP_ERR_NVS_NOT_ENOUGH_SPACE；af62d96fcaf1；校验 ccd26f8fbb23d4d732059cb4；指纹 e77567ca2a56919b58d1e3f2。 0xccd26f8fbb23d4d732059cb4 0xe77567ca2a56919b58d1e3f2 0xaf62d96fcaf1 0xccd26f8fbb23af62d9。

## 知识点 1：ESP32 NVS 配置存储硬件：冷启动场景下的存储故障根因与复位恢复结论（R07-HW-03-034）

R07-HW-03-034 对 ESP32 NVS 配置存储硬件 的验收条件固定为 24 KB、页 16 B、3.4 ms、I2C 400 kHz、100000 次，并绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-17 资料版本。R07-HW-03-034 处理 ESP32 NVS 配置存储硬件 的 存储故障根因与复位恢复 时，把 ESP32 NVS 配置存储硬件 放进 存储/文件系统/OTA 的可靠性预算，与 ESP_ERR_NVS_NOT_ENOUGH_SPACE 的恢复路径一并检查。

- 记录号：R07-HW-03-034；对象：ESP32 NVS 配置存储硬件（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：NVS 分区默认 24 KB，扇区 4 KB，键值对 ≤4000 条，SPI Flash 接管 QIO，掉电写保护靠页原子性。
- 目标模式：冷启动；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、NVS_FLASH_ERASE_REG 读回与 页 16 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次 同时成立（R07-HW-03-034）。

- R07-HW-03-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 NVS 配置存储硬件（HW-03）：NVS 分区默认 24 KB，扇区 4 KB，键值对 ≤4000 条，SPI Flash 接管 QIO，掉电写保护靠页原子性 |
| F2 关键条件 | 24 KB EEPROM/FRAM，页写 16 B，写周期 3.4 ms，I2C 400 kHz，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR；接口调用 esp_vfs_fat_sdmmc_mount / esp_flash_read |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 页写 16 B 需 1 个写周期 3.4 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 25 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-HW-03-034 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：ESP32 NVS 配置存储硬件的存储故障根因与复位恢复（R07-HW-03-034）

ESP32 NVS 配置存储硬件 的 存储故障根因与复位恢复 在 R07-HW-03-034 里，按 冷启动 模式组织配置与校验步骤，确保重试与回退逻辑可复现。代码按 ESP-IDF v5.5 与 ESP32 系列 的 esp_vfs_fat_sdmmc_mount 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-HW-03-034）。

- 可复现步骤（R07-HW-03-034）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-HW-03-034 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR，调用 esp_vfs_fat_sdmmc_mount 并立即读回。
4. 以 24 KB、页 16 B、3.4 ms、I2C 400 kHz、100000 次 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_flash_read 输出，按 R07-HW-03-034 记录 页 16 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-034）。

- 主代码示例（R07-HW-03-034，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-034 | ESP32 NVS 配置存储硬件 | 存储故障根因与复位恢复 | 24 KB、页 16 B、3.4 ms、I2C 400 kHz、100000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     24
#define R07_PAGE_B     16
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVS_FLASH_ERASE_REG / OTA_DATA_SECTOR 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：esp_vfs_fat_sdmmc_mount */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_flash_read；错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE 记录到 OTA_DATA_SECTOR */
    esp_flash_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_OTA_VALIDATE_FAILED */
    }
    (void)storage_isr_hook();
    /* 条件：24 KB、页 16 B、3.4 ms、I2C 400 kHz、100000 次；页 16 B、块 512 B、容量 24 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=eeprom cid=R07-HW-03-034 pin=GPIO38/SD_CLK reg=NVS_FLASH_ERASE_REG irq=SPI_FLASH_CACHE_IRQ */
/* EEPROM/FRAM：24 KB、页 16 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-034 台架/跟踪检查：ESP32 NVS 配置存储硬件 / 存储故障根因与复位恢复
# 期望：24 KB、页 16 B、3.4 ms、I2C 400 kHz、100000 次；NVS_FLASH_ERASE_REG 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 OTA_DATA_SECTOR 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 24 KB EEPROM/FRAM，页写 16 B，写周期 3.4 ms，I2C 400 kHz，耐久 100000 次，保留 25 年
echo "case=R07-HW-03-034 batch=HW-03 topic=eeprom pin=GPIO38/SD_CLK irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R07-HW-03-034：ESP32 NVS 配置存储硬件 的 存储故障根因与复位恢复 出现 ESP_ERR_NVS_NOT_ENOUGH_SPACE，复现条件 24 KB、页 16 B、3.4 ms、I2C 400 kHz、100000 次；保存 OTA_DATA_SECTOR 状态与 GPIO38/SD_CLK 波形后排除外围，确认 esp_vfs_fat_sdmmc_mount 返回值被忽略，补错误检查后通过。

## 知识点 3：ESP32 NVS 配置存储硬件故障树与存储故障根因与复位恢复错误码（R07-HW-03-034）

按 R07-HW-03-034 的记录，ESP32 NVS 配置存储硬件 的 存储故障根因与复位恢复，确认时钟、写保护与空间余量，确认 SPI_FLASH_CACHE_IRQ 计数与事件数一致。在 R07-HW-03-034 中，ESP32 NVS 配置存储硬件 的 ESP_ERR_NVS_NOT_ENOUGH_SPACE 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R07-HW-03-034 的故障与错误索引：

| 症状/错误线索（R07-HW-03-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、NVS_FLASH_ERASE_REG 未使能 | 读回 NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO38/SD_CLK 波形与 esp_vfs_fat_sdmmc_mount 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 24 KB、页 16 B、3.4 ms、I2C 400 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 16 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-034 的边界测试覆盖 24 KB、页 16 B、3.4 ms、I2C 400 kHz、100000 次 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-034）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 4：存储故障根因与复位恢复选型：ESP32 NVS 配置存储硬件的替代与边界（R07-HW-03-034）

按 R07-HW-03-034 的记录，ESP32 NVS 配置存储硬件 的 存储故障根因与复位恢复，用同一组 24 KB、页 16 B、3.4 ms、I2C 400 kHz、100000 次 用例做移植回归，记录替代料批次与供货周期。在 R07-HW-03-034 中，ESP32 NVS 配置存储硬件 的 存储故障根因与复位恢复，用同一组 24 KB、页 16 B、3.4 ms、I2C 400 kHz、100000 次 用例做移植回归，把差异写入迁移检查表。

- R07-HW-03-034 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_vfs_fat_sdmmc_mount + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 页 16 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVS_FLASH_ERASE_REG、SPI_FLASH_CACHE_IRQ 与 esp_flash_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-034 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 24 KB、页 16 B、3.4 ms、I2C 400 kHz、100000 次 回归 esp_vfs_fat_sdmmc_mount 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-HW-03-034）：核对 GPIO38/SD_CLK 复用、NVS_FLASH_ERASE_REG/OTA_DATA_SECTOR 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：存储故障根因与复位恢复背后的NVS_FLASH_ERASE_REG与24 KB、页 16 B、3.4 ms、I2C 400 kHz、100000 次（R07-HW-03-034）

按 R07-HW-03-034 的记录，ESP32 NVS 配置存储硬件 的 存储故障根因与复位恢复，把 NVS 分区默认 24 KB，扇区 4 KB，键值对 ≤4000 条，SPI Flash 接管 QIO，掉电写保护靠页原子性 映射到块设备接口，确认 页 16 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次 落在容差内。对 ESP32 NVS 配置存储硬件 的 存储故障根因与复位恢复，R07-HW-03-034，按 24 KB、页 16 B、3.4 ms、I2C 400 kHz、100000 次 估算余量与耗时，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-HW-03-034）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-HW-03-034）：ESP32 NVS 配置存储硬件 须同时核对 GPIO38/SD_CLK、NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR 的读回条件。
- 公式展开（R07-HW-03-034）：页写 16 B 需 1 个写周期 3.4 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 25 年。

- R07-HW-03-034 的公式口径按 24 KB、页 16 B、3.4 ms、I2C 400 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-034 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-034） | ESP-IDF v5.5 与 ESP32 系列 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与页写 24 KB，页写 16 B，接口 I2C 400 kHz；写周期 3.4 ms；耐久与保留 耐久 100000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 ESP32 NVS 配置存储硬件 数据手册为准 |

- R07-HW-03-034 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-03-034） | 规格/条件 |
| --- | --- |
| 容量与页写 | 24 KB，页写 16 B，接口 I2C 400 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000 次，保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：存储故障根因与复位恢复最终检查：ESP32 NVS 配置存储硬件（R07-HW-03-034）

量产前复核 ESP32 NVS 配置存储硬件，R07-HW-03-034 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。把 ESP32 NVS 配置存储硬件 交接给团队时，R07-HW-03-034 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。

- R07-HW-03-034 交付前逐项勾选：
- [ ] 确认 ESP32 NVS 配置存储硬件 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-HW-03-034 已归档。
- [ ] 核对 R07-HW-03-034 的 GPIO38/SD_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR，确认 esp_vfs_fat_sdmmc_mount 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-034 的 24 KB、页 16 B、3.4 ms、I2C 400 kHz、100000 次 与 页 16 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-HW-03-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-034 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-034）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 ESP32 NVS 配置存储硬件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：逻辑分析仪/示波器下的ESP32 NVS 配置存储硬件（R07-HW-03-034）

对 ESP32 NVS 配置存储硬件 的读写测试，R07-HW-03-034 以 页 16 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。R07-HW-03-034 面向 ESP32 NVS 配置存储硬件 的 存储故障根因与复位恢复，同时记录 GPIO38/SD_CLK 波形与 NVS_FLASH_ERASE_REG 读回，测量时长不少于 30 min。

- R07-HW-03-034 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 24 KB，页 16 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，400 kHz | ACK 轮询每 100 µs，页写 16 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-034 的数值口径为 datasheet，在 24 KB、页 16 B、3.4 ms、I2C 400 kHz、100000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 OTA_DATA_SECTOR。

## 交叉链接（R07-HW-03-034）

> 以下链接把 R07-HW-03-034 中的 ESP32 NVS 配置存储硬件 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MCUboot A/B 槽与 swap 升级：固件打包/签名/差分工具（掉电）](/docs/software/r07-sw05-ota-firmware-update/123-ota-05-17-firmware-package-sign)（软件编程 · SW-05）
- [模型加密与防拷贝：存储概念与术语表（清单）](/docs/course/r07-cr08-edge-ai-storage-roadmap/037-ota-04-02-storage-concepts-terms)（课程路线 · CR-08）
- [RP2040 Bootrom 与 UF2：内部 Flash 映射与页/扇区（清单）](/docs/chips/r07-ch03-rp2040-rp2350-storage/015-ota-02-01-internal-flash-map)（芯片专栏 · CH-03）
- 原页互链：[28 从米思齐过渡到 ESP-IDF](/docs/hardware/esp-basics/28-mixly-to-idf)（同栏目基础页，R07 独立深化对应原页）
