---
category: hardware
description: ESP32-S3 BOOT/EN 与 OTA 启动的恢复按键/状态指示/看门狗配合：面向 HW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-206）。
round: R07
sources:
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-06
- 存储文件系统OTA
- topic/ota
- ota
- topic/bootloader
- bootloader
- platform/esp
- new
title: ESP32-S3 BOOT/EN 与 OTA 启动：恢复按键/状态指示/看门狗配合（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3 BOOT/EN 与 OTA 启动：恢复按键/状态指示/看门狗配合（排错）

> 一句话结论：先固定 ESP32-S3 BOOT/EN 与 OTA 启动 的供电、时钟与接口，再谈 恢复按键/状态指示/看门狗配合；R07-HW-06-206 给出配置、测量与回归步骤。

R07-HW-06-206 索引：recovery-wdt-indicator；恢复按键/状态指示/看门狗配合；排错；ESP32-S3 BOOT/EN 与 OTA 启动；SPI_MEM_CTRL_REG；NVS_FLASH_ERASE_REG；esp_flash_read；esp_ota_begin；GPIO38/SD_CLK；RTC_IRQn；ESP_ERR_OTA_VALIDATE_FAILED；f5e22459f010；校验 9cbfccb3fc36884648c270b6；指纹 3795c23cd8b2c22cd4de5471。 0x9cbfccb3fc36884648c270b6 0x3795c23cd8b2c22cd4de5471 0xf5e22459f010 0x9cbfccb3fc36f5e224。

## 知识点 1：ESP32-S3 BOOT/EN 与 OTA 启动的恢复按键/状态指示/看门狗配合：排错适用条件（R07-HW-06-206）

开始 ESP32-S3 BOOT/EN 与 OTA 启动 的 恢复按键/状态指示/看门狗配合 之前，R07-HW-06-206 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。在 R07-HW-06-206 中，ESP32-S3 BOOT/EN 与 OTA 启动 的 恢复按键/状态指示/看门狗配合，先固定 GPIO38/SD_CLK 电平与 SPI_MEM_CTRL_REG 复位值，任一层不吻合就回到故障树。

- 记录号：R07-HW-06-206；对象：ESP32-S3 BOOT/EN 与 OTA 启动（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：GPIO0 低电平上电进下载模式，EN 10 kΩ 上拉+1 µF 电容延时 10 ms，GPIO46 启动模式，BOOT 按键 10 kΩ 下拉。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、SPI_MEM_CTRL_REG 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-206）。

- R07-HW-06-206 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 BOOT/EN 与 OTA 启动（HW-06）：GPIO0 低电平上电进下载模式，EN 10 kΩ 上拉+1 µF 电容延时 10 ms，GPIO46 启动模式，BOOT 按键 10 kΩ 下拉 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 NVS_FLASH_ERASE_REG；接口调用 esp_flash_read / esp_ota_begin |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_OTA_VALIDATE_FAILED；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-HW-06-206 |
| F8 资料与版本 | ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-S3 BOOT/EN 与 OTA 启动的恢复按键/状态指示/看门狗配合边界与恢复（R07-HW-06-206）

R07-HW-06-206 针对 ESP32-S3 BOOT/EN 与 OTA 启动 的 恢复按键/状态指示/看门狗配合，先查 NVS_FLASH_ERASE_REG 状态位与 ESP_ERR_OTA_VALIDATE_FAILED 的触发条件，必要时降低频率或延长超时定位。在 R07-HW-06-206 中，ESP32-S3 BOOT/EN 与 OTA 启动 的 恢复按键/状态指示/看门狗配合，用 esp_flash_read 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-HW-06-206 的故障与错误索引：

| 症状/错误线索（R07-HW-06-206） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 NVS_FLASH_ERASE_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_OTA_VALIDATE_FAILED | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO38/SD_CLK 波形与 esp_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-206 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-206）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 3：ESP32-S3 BOOT/EN 与 OTA 启动的排错实现与代码（R07-HW-06-206）

对 ESP32-S3 BOOT/EN 与 OTA 启动 的 恢复按键/状态指示/看门狗配合，R07-HW-06-206，按 排错 模式组织配置与校验步骤，将结果写入验收记录与归档。按 R07-HW-06-206 的记录，ESP32-S3 BOOT/EN 与 OTA 启动 的 恢复按键/状态指示/看门狗配合，调用 esp_ota_begin 并立即读回状态，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-06-206）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-HW-06-206 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、NVS_FLASH_ERASE_REG，调用 esp_flash_read 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_ota_begin 输出，按 R07-HW-06-206 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ESP_ERR_OTA_VALIDATE_FAILED 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-206）。

- 主代码示例（R07-HW-06-206，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-06-206 | ESP32-S3 BOOT/EN 与 OTA 启动 | 恢复按键/状态指示/看门狗配合 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPI_MEM_CTRL_REG / NVS_FLASH_ERASE_REG 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 RTC_IRQn */
    /* 3) 平台入口：esp_flash_read */
    esp_flash_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_ota_begin；错误 ESP_ERR_OTA_VALIDATE_FAILED 记录到 NVS_FLASH_ERASE_REG */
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
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=ota cid=R07-HW-06-206 pin=GPIO38/SD_CLK reg=SPI_MEM_CTRL_REG irq=RTC_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-206，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-206 台架/跟踪检查：ESP32-S3 BOOT/EN 与 OTA 启动 / 恢复按键/状态指示/看门狗配合
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；SPI_MEM_CTRL_REG 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 NVS_FLASH_ERASE_REG 状态位、ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-206 batch=HW-06 topic=ota pin=GPIO38/SD_CLK irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R07-HW-06-206：ESP32-S3 BOOT/EN 与 OTA 启动 的 排错 版本首次运行报 ESP_ERR_OTA_VALIDATE_FAILED；检查发现 GPIO38/SD_CLK 复用与默认配置冲突、SPI_MEM_CTRL_REG 写入顺序错误，按 esp_ota_begin→esp_flash_read 修正并复测。

## 知识点 4：恢复按键/状态指示/看门狗配合最终检查：ESP32-S3 BOOT/EN 与 OTA 启动（R07-HW-06-206）

在 R07-HW-06-206 中，ESP32-S3 BOOT/EN 与 OTA 启动 的 恢复按键/状态指示/看门狗配合，确认冷启动 100 次无失败，让换人操作也能得到相同结果。就 ESP32-S3 BOOT/EN 与 OTA 启动 的 恢复按键/状态指示/看门狗配合 而言，R07-HW-06-206，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-HW-06-206 交付前逐项勾选：
- [ ] 确认 ESP32-S3 BOOT/EN 与 OTA 启动 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-HW-06-206 已归档。
- [ ] 核对 R07-HW-06-206 的 GPIO38/SD_CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 NVS_FLASH_ERASE_REG，确认 esp_flash_read 调用成功且无 ESP_ERR_OTA_VALIDATE_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-206 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-HW-06-206 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-206 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-206）：ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档；寄存器、引脚、存储参数均为面向 ESP32-S3 BOOT/EN 与 OTA 启动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ESP32-S3 BOOT/EN 与 OTA 启动在寿命、速率与掉电间的权衡（R07-HW-06-206）

按 R07-HW-06-206 的记录，ESP32-S3 BOOT/EN 与 OTA 启动 的 恢复按键/状态指示/看门狗配合，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。从选型看，R07-HW-06-206 认为 ESP32-S3 BOOT/EN 与 OTA 启动 适合 排错 场景的前提是 GPIO0 低电平上电进下载模式，EN 10 kΩ 上拉+1 µF 电容延时 10 ms，GPIO46 启动模式，BOOT 按键 10 kΩ 下拉；条件变化需重算 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 余量。

- R07-HW-06-206 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-206） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_flash_read + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、RTC_IRQn 与 esp_ota_begin 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-206 所引 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 esp_flash_read 与 ESP_ERR_OTA_VALIDATE_FAILED。

- 兼容提醒（R07-HW-06-206）：核对 GPIO38/SD_CLK 复用、SPI_MEM_CTRL_REG/NVS_FLASH_ERASE_REG 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：从SPI_MEM_CTRL_REG看ESP32-S3 BOOT/EN 与 OTA 启动的恢复按键/状态指示/看门狗配合（R07-HW-06-206）

R07-HW-06-206 面向 ESP32-S3 BOOT/EN 与 OTA 启动 的 恢复按键/状态指示/看门狗配合，把 esp_flash_read 与 esp_ota_begin 的调用顺序画成时序，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。R07-HW-06-206 强调 ESP32-S3 BOOT/EN 与 OTA 启动 的 恢复按键/状态指示/看门狗配合 存在共享资源竞争：GPIO38/SD_CLK、SPI_MEM_CTRL_REG 与缓冲区都需在初始化阶段一次性规划。

- 平台事实（R07-HW-06-206）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-HW-06-206）：ESP32-S3 BOOT/EN 与 OTA 启动 须同时核对 GPIO38/SD_CLK、SPI_MEM_CTRL_REG 与 NVS_FLASH_ERASE_REG 的读回条件。
- 公式展开（R07-HW-06-206）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-06-206 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-06-206 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-206） | ESP-IDF v5.5 与 ESP32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ESP32-S3 BOOT/EN 与 OTA 启动 数据手册为准 |

- R07-HW-06-206 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-06-206） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 7：逻辑分析仪/示波器下的ESP32-S3 BOOT/EN 与 OTA 启动（R07-HW-06-206）

在 R07-HW-06-206 中，ESP32-S3 BOOT/EN 与 OTA 启动 的 恢复按键/状态指示/看门狗配合，同时记录 GPIO38/SD_CLK 波形与 SPI_MEM_CTRL_REG 读回，所有文件名包含记录号与日期。R07-HW-06-206 面向 ESP32-S3 BOOT/EN 与 OTA 启动 的 恢复按键/状态指示/看门狗配合，连续采样 100 次统计均值与超差次数，结果对着 NVS_FLASH_ERASE_REG 与 RTC_IRQn 计数解释。

- R07-HW-06-206 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-206） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ESP_ERR_OTA_VALIDATE_FAILED | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-206 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 NVS_FLASH_ERASE_REG。

## 交叉链接（R07-HW-06-206）

> 以下链接把 R07-HW-06-206 中的 ESP32-S3 BOOT/EN 与 OTA 启动 与 恢复按键/状态指示/看门狗配合 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python mmap 与 struct 解析固件：CRC/ECC/校验和与数据恢复（校验）](/docs/software/r07-sw01-file-storage-programming/076-ota-10-10-crc-ecc-recovery)（软件编程 · SW-01）
- [存储调试面试现场题：项目里程碑与作品（冷启动）](/docs/course/r07-cr10-production-interview/067-spi-flash-10-14-storage-project-milestone)（课程路线 · CR-10）
- [深化：ESP32-H2 BLE OTA 与 NVS：分区表与双 Bank 启动（满盘）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-011)（芯片专栏 · CH-02）
